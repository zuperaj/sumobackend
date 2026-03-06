"""
Flask app for SumoQuote to Zuper migration tool.
"""
import requests
from flask import Flask, jsonify, request

app = Flask(__name__)



@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"})


DEFAULT_PRICE_API_URL = "https://internal.sumoquote.com/api/v1/price/priceitems"


@app.route("/api/price-items", methods=["POST"])
def get_price_items():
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
