"""
Flask app for SumoQuote to Zuper migration tool.
"""
import copy
import requests
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes and origins

# Register route modules (Express-style)
from excelFlow import excel_flow_bp
from sumoquote_migration import sumoquote_migration_bp

app.register_blueprint(excel_flow_bp)
app.register_blueprint(sumoquote_migration_bp)


def _numeric(val):
    """Return numeric value; treat None as 0."""
    if val is None:
        return 0
    if isinstance(val, (int, float)):
        return val
    try:
        return float(val)
    except (TypeError, ValueError):
        return 0


def process_price_items_payload(payload):
    """
    Iterate payload and set zuperType (and optionally bundleName / duplicates) per item.
    Returns a new list (may be longer due to bundle splits).
    """
    if not isinstance(payload, list):
        return []

    result = []
    for item in payload:
        if not isinstance(item, dict):
            result.append(item)
            continue

        labour = item.get("Labour")
        price = item.get("Price")
        labour_num = _numeric(labour)
        price_num = _numeric(price)
        labour_null = labour is None
        price_null = price is None

        # 1) Both null -> zuperType 'part' or 'service' if Name/Description contains 'LABOR'
        if labour_null and price_null:
            new_item = copy.deepcopy(item)
            name = (new_item.get("Name") or "").upper()
            desc = (new_item.get("Description") or "").upper()
            new_item["zuperType"] = "service" if "LABOR" in name or "LABOR" in desc else "part"
            total_price = _numeric(new_item.get("TotalPrice"))
            if total_price == 0:
                new_item["zuperPurchasePrice"] = 0
            else:
                markup = _numeric(new_item.get("Markup"))
                new_item["zuperPurchasePrice"] = total_price / (1 + markup / 100)
            result.append(new_item)
            continue

        # 2) Price > 0 and (Labour 0 or null) -> zuperType 'part'
        if price_num > 0 and (labour_null or labour_num == 0):
            new_item = copy.deepcopy(item)
            new_item["zuperType"] = "part"
            new_item["zuperPurchasePrice"] = new_item.get("Price", 0 )
            result.append(new_item)
            continue

        # 3) Labour > 0 and (Price 0 or null) -> zuperType 'service'
        if labour_num > 0 and (price_null or price_num == 0):
            new_item = copy.deepcopy(item)
            new_item["zuperType"] = "service"
            new_item["zuperPurchasePrice"] = new_item.get("Labour", 0 )
            result.append(new_item)
            continue

        # 4) Both zero or more than zero: bundle + Part duplicate + Service duplicate
        if not labour_null and not price_null and labour_num >= 0 and price_num >= 0:
            # 4a) Original: bundleName = Name, zuperType = 'bundle'
            bundle_item = copy.deepcopy(item)
            bundle_item["bundleName"] = bundle_item.get("Name", "")
            bundle_item["zuperType"] = "bundle"

            result.append(bundle_item)

            # 4b) Duplicate: Name += ' - Part', zuperType = 'part'
            part_item = copy.deepcopy(item)
            part_item["Name"] = (part_item.get("Name") or "") + " - Part"
            part_item["zuperType"] = "part"
            part_item["TotalPrice"] =   part_item.get("Price", 0) +    ( part_item.get("Price", 0) * part_item.get("Markup", 0))/100
            part_item["zuperPurchasePrice"] = part_item.get("Price", 0 )
            result.append(part_item)

            # 4c) Duplicate: Name += ' - Service', zuperType = 'service'
            service_item = copy.deepcopy(item)
            service_item["Name"] = (service_item.get("Name") or "") + " - Service"
            service_item["zuperType"] = "service"
            service_item["TotalPrice"] = service_item.get("Labour", 0) + (service_item.get("Labour", 0) * service_item.get("Markup", 0))/100
            service_item["zuperPurchasePrice"] = service_item.get("Labour", 0 )
            result.append(service_item)
            continue

        # Fallback: treat as part
        new_item = copy.deepcopy(item)
        new_item["zuperType"] = "part"
        result.append(new_item)

    return result


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"})


@app.route("/api/call", methods=["POST"])
def call_api():
    """
    Call an external API with a bearer token in the Authorization header.
    Body (JSON): { "url": "https://...", "bearer_token": "..." }
    Optional: "method" (default "GET"), "headers" (extra headers), "timeout" (seconds, default 30).
    Returns the response body and status code from the target API.
    """
    print("call_api")
    body = request.get_json(silent=True) or {}
    url = body.get("url")
    if not url or not str(url).strip():
        return jsonify({
            "status": "error",
            "message": "URL is required",
        }), 400

    bearer_token = body.get("bearer_token") or body.get("bearerToken")
    if not bearer_token or not str(bearer_token).strip():
        return jsonify({
            "status": "error",
            "message": "Bearer token is required",
        }), 401

    method = (body.get("method") or "GET").upper()
    timeout = body.get("timeout", 30)
    if not isinstance(timeout, (int, float)) or timeout <= 0:
        timeout = 30

    headers = {"Authorization": f"Bearer {bearer_token.strip()}"}
    extra_headers = body.get("headers")
    if isinstance(extra_headers, dict):
        headers.update(extra_headers)

    try:
        resp = requests.request(
            method,
            url.strip(),
            headers=headers,
            timeout=float(timeout),
            json=body.get("json") if "json" in body else None,
            data=body.get("data") if "data" in body else None,
        )
        # Try to parse as JSON; otherwise return text
        try:
            data = resp.json()
        except Exception:
            data = resp.text

        return jsonify({
            "status": "success",
            "status_code": resp.status_code,
            "response": data,
        }), 200
    except requests.RequestException as e:
        status = e.response.status_code if e.response is not None else 500
        return jsonify({
            "status": "error",
            "message": str(e),
        }), status
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e),
        }), 500


@app.route("/api/call-zuper", methods=["POST"])
def call_zuper():
    """
    Call Zuper API with URL and x-api-key.
    Body (JSON): { "zuperUrl": "https://...", "zuperApiKey": "..." }
    Returns the response body and status code from the Zuper API.
    """
    body = request.get_json(silent=True) or {}
    zuper_url = body.get("zuperUrl") 
    zuper_api_key = body.get("zuperApiKey") 

    if not zuper_url or not str(zuper_url).strip():
        return jsonify({
            "status": "error",
            "message": "zuperUrl is required",
        }), 400

    if not zuper_api_key or not str(zuper_api_key).strip():
        return jsonify({
            "status": "error",
            "message": "zuperApiKey is required",
        }), 400

    headers = {"x-api-key": zuper_api_key.strip()}

    try:
        resp = requests.get(zuper_url.strip(), headers=headers, timeout=30)
        try:
            data = resp.json()
        except Exception:
            data = resp.text

        return jsonify({
            "status": "success",
            "status_code": resp.status_code,
            "response": data,
        }), 200
    except requests.RequestException as e:
        status = getattr(e.response, "status_code", None) if e.response is not None else 500
        return jsonify({
            "status": "error",
            "message": str(e),
        }), status or 500
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e),
        }), 500


DEFAULT_PRICE_API_URL = "https://internal.sumoquote.com/api/v1/price/priceitems"


@app.route("/api/price-items", methods=["POST"])
def get_price_items():
    """
    Fetch price items from SumoQuote API, then process Payload with zuperType rules.
    Body (JSON): { "api_url": "https://...", "bearer_token": "..." } — bearer_token required.
    Returns { "data": [...], "status": "success"|"error", "message": "..." }.
    """
    body = request.get_json(silent=True) or {}
    api_url = body.get("api_url") or body.get("apiUrl")
    if not api_url or not str(api_url).strip():
        api_url = DEFAULT_PRICE_API_URL

    bearer_token = body.get("bearer_token") or body.get("bearerToken")
    if not bearer_token or not str(bearer_token).strip():
        return jsonify({
            "data": [],
            "status": "error",
            "message": "Bearer token is required",
        }), 401

    headers = {"Authorization": f"Bearer {bearer_token.strip()}"}

    try:
        resp = requests.get(api_url, headers=headers, timeout=30)
        resp.raise_for_status()
        raw = resp.json()

        # Unwrap SumoQuote response: data.Data.Payload
        payload = []
        if isinstance(raw, dict):
            inner = raw.get("data", raw)
            if isinstance(inner, dict):
                data_obj = inner.get("Data", inner)
                if isinstance(data_obj, dict):
                    payload = data_obj.get("Payload") or []
        if isinstance(raw, list):
            payload = raw

        if not isinstance(payload, list):
            return jsonify({
                "data": [],
                "status": "error",
                "message": "Invalid response: Payload is not an array",
            }), 200

        processed = process_price_items_payload(payload)
        return jsonify({
            "data": processed,
            "status": "success",
        })

    except requests.RequestException as e:
        status = e.response.status_code if e.response is not None else 500
        return jsonify({
            "data": [],
            "status": "error",
            "message": str(e),
        }), status
    except Exception as e:
        return jsonify({
            "data": [],
            "status": "error",
            "message": str(e),
        }), 500









@app.route("/api/list-items", methods=["POST"])
def get_list_items():
    """
    Fetch price items from SumoQuote API.
    Body (JSON): { "api_url": "https://...", "bearer_token": "..." } — bearer_token required.
    If api_url null/empty, uses default URL. Returns { "data": [...] } on success,
    { "data": [], "error": "message" } on error.
    """
    body = request.get_json(silent=True) or {}
    api_url = body.get("api_url") or body.get("apiUrl")
    if not api_url or not str(api_url).strip():
        api_url = DEFAULT_PRICE_API_URL

    bearer_token = body.get("bearer_token") or body.get("bearerToken")
    if not bearer_token or not str(bearer_token).strip():
        return jsonify({"data": [], "error": "Bearer token is required"}), 401

    headers = {"Authorization": f"Bearer {bearer_token.strip()}"}

    try:
        resp = requests.get(api_url, headers=headers, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        return jsonify({"data": data if isinstance(data, list) else data})
    except requests.RequestException as e:
        status = e.response.status_code if e.response is not None else 500
        return jsonify({"data": [], "error": str(e)}), status
    except Exception as e:
        return jsonify({"data": [], "error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
