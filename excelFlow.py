"""
ExcelFlow API routes (Express-style router).
Accepts Excel rows and markup, runs same logic as process_price_items_payload,
adds zuperSellingPrice = zuperPurchasePrice * (1 + markup/100).
"""
import copy
import time
from flask import Blueprint, jsonify, request
import requests

excel_flow_bp = Blueprint("excel_flow", __name__, url_prefix="/api/excel-flow")

# Default Zuper product category when Category is empty (from sample curl)
DEFAULT_PRODUCT_CATEGORY = "0bfb588f-436a-4fa1-8431-65a7cd8d60ab"

# Excel column -> internal key for process_price_items_payload
EXCEL_TO_INTERNAL = {
    "Material Price": "Price",
    "Labor": "Labour",
    "Price": "TotalPrice",
    "Margin": "Markup",
}


def _is_blank(val):
    """True if value is None or empty/whitespace string (e.g. from Excel)."""
    if val is None:
        return True
    if isinstance(val, str) and str(val).strip() == "":
        return True
    return False


def _numeric(val):
    """Return numeric value; treat None and "" (Excel empty) as 0."""
    if val is None:
        return 0
    if isinstance(val, str) and str(val).strip() == "":
        return 0
    if isinstance(val, (int, float)):
        return val
    try:
        return float(val)
    except (TypeError, ValueError):
        return 0


def _map_excel_row_to_internal(row):
    """Map Excel column names to internal keys (Price, Labour, TotalPrice, Markup). Keeps all other keys."""
    if not isinstance(row, dict):
        return row
    out = {k: v for k, v in row.items() if k not in EXCEL_TO_INTERNAL}
    for excel_key, internal_key in EXCEL_TO_INTERNAL.items():
        if excel_key in row:
            out[internal_key] = row[excel_key]
    return out


def process_price_items_payload(payload,markup):
    """
    Same logic as app.process_price_items_payload: set zuperType and zuperPurchasePrice.
    Expects items with Price (= Material Price), Labour (= Labor), TotalPrice (= Price).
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
        labour_null = _is_blank(labour)
        price_null = _is_blank(price)
        item["Markup"] = {
                            "markup_type": "PERCENTAGE",
                            "markup_value": markup
                        }

        if labour_null and price_null:
            new_item = copy.deepcopy(item)
            name = (new_item.get("Name") or "").upper()
            desc = (new_item.get("Description") or "").upper()
            new_item["zuperType"] = "service" if "LABOR" in name or "LABOR" in desc else "part"
            total_price = _numeric(new_item.get("TotalPrice"))
            new_item["zuperPurchasePrice"] = 0
            result.append(new_item)
            continue

        if price_num > 0 and (labour_null or labour_num == 0):
            new_item = copy.deepcopy(item)
            new_item["zuperType"] = "part"
            new_item["zuperPurchasePrice"] = _numeric(new_item.get("Price"))
            result.append(new_item)
            continue

        if labour_num > 0 and (price_null or price_num == 0):
            new_item = copy.deepcopy(item)
            new_item["zuperType"] = "service"
            new_item["zuperPurchasePrice"] = _numeric(new_item.get("Labour"))
            result.append(new_item)
            continue

        if not labour_null and not price_null and labour_num >= 0 and price_num >= 0:
            bundle_item = copy.deepcopy(item)
            bundle_item["bundleName"] = bundle_item.get("Name", "")
            bundle_item["zuperType"] = "bundle"
            result.append(bundle_item)

            part_item = copy.deepcopy(item)
            part_item["Name"] = (part_item.get("Name") or "") + " - Part"
            part_item["zuperType"] = "part"
            part_price = _numeric(part_item.get("Price"))
            part_markup = _numeric(part_item.get("Markup"))
            # part_item["TotalPrice"] = part_price + (part_price * part_markup) / 100
            part_item["zuperPurchasePrice"] = part_price
            result.append(part_item)

            service_item = copy.deepcopy(item)
            service_item["Name"] = (service_item.get("Name") or "") + " - Service"
            service_item["zuperType"] = "service"
            service_labour = _numeric(service_item.get("Labour"))
            service_markup = _numeric(service_item.get("Markup"))
            # service_item["TotalPrice"] = service_labour + (service_labour * service_markup) / 100
            service_item["zuperPurchasePrice"] = service_labour
            result.append(service_item)
            continue

        new_item = copy.deepcopy(item)
        new_item["zuperType"] = "part"
        result.append(new_item)

    return result


def apply_markup_to_items(items, markup_pct):
    """Add zuperSellingPrice = zuperPurchasePrice * (1 + markup_pct/100) to each item."""
    markup_pct = _numeric(markup_pct)
    factor = 1 + markup_pct / 100
    for item in items:
        if isinstance(item, dict) and "zuperPurchasePrice" in item:
            item["zuperSellingPrice"] = round(_numeric(item["zuperPurchasePrice"]) * factor, 2)
    return items


@excel_flow_bp.route("/test", methods=["GET"])
def test():
    """Test GET API - returns hello world message."""
    return jsonify({"msg": "hello world"})


@excel_flow_bp.route("/process-rows", methods=["POST"])
def process_rows():
    """
    Accept Excel rows and markup; run same logic as process_price_items_payload,
    add zuperSellingPrice = zuperPurchasePrice * (1 + markup/100).

    Body (JSON): { "data": [...], "markup": 0 }
    - data: array of row objects (Excel columns: ID, Name, Description, Unit,
      Material Price, Labor, Margin, Price, Tax Exempt Status, Category)
    - markup: percentage (e.g. 20 for 20%)

    Mappings: Material Price -> Price, Labor -> Labour, Price -> TotalPrice.
    """
    body = request.get_json(silent=True) or {}
    data = body.get("data")
    markup = body.get("markup", 0)

    if not isinstance(data, list):
        return jsonify({
            "data": [],
            "status": "error",
            "message": "data must be an array",
        }), 400

    # Map Excel columns to internal keys
    mapped = [_map_excel_row_to_internal(row) for row in data]

    # Same logic as process_price_items_payload
    processed = process_price_items_payload(mapped,markup)

    # Add zuperSellingPrice from user markup (percentage)
    # apply_markup_to_items(processed, markup)

    return jsonify({
        "data": processed,
        "status": "success",
    })


def _item_to_zuper_product(item, product_id):
    """Build Zuper API product payload from a processed row."""
    zuper_type = (item.get("zuperType") or "part").lower()
    product_type = "PARTS" if zuper_type == "part" else "SERVICE"
    category = item.get("Category") or item.get("product_category")
    if _is_blank(category):
        category = DEFAULT_PRODUCT_CATEGORY
    return {
        "product": {
            "product_name": item.get("Name") or "",
            "product_id": product_id,
            "product_category": str(category).strip(),
            "price": _numeric(item.get("zuperSellingPrice")),
            "product_type": product_type,
            "purchase_price": _numeric(item.get("zuperPurchasePrice")),
            "has_custom_tax": False,
            "markup": _numeric(item.get("Markup")),
            "product_description": item.get("Description") or item.get("Name") or "",
        },
        "vendor": [],
    }


def _item_to_zuper_bundle(bundle_item, product_id):
    """Build Zuper API bundle product payload. Requires bundle_item['zuper_uuids'] with 'part' and 'service' UUIDs."""
    zuper_uuids = bundle_item.get("zuper_uuids") or {}
    part_uid = zuper_uuids.get("part") or ""
    service_uid = zuper_uuids.get("service") or ""
    category = bundle_item.get("Category") #or bundle_item.get("product_category")
    # if _is_blank(category):
    #     category = DEFAULT_PRODUCT_CATEGORY
    return {
        "product": {
            "product_name": bundle_item.get("Name") or "",
            "product_id": product_id,
            "product_category": str(category).strip(),
            "product_type": "BUNDLE",
            "pricing_level": "ROLLUP",
            "has_custom_tax": False,
            "product_description": bundle_item.get("Description") or bundle_item.get("Name") or "",
            "associated_products": [
                {"product_uid": part_uid, "quantity": 1},
                {"product_uid": service_uid, "quantity": 1},
            ],
        },
        "vendor": [],
    }


@excel_flow_bp.route("/upload-products", methods=["POST"])
def upload_products():
    """
    Filter data to part/service only, then POST each to Zuper /api/product in batches.

    Body (JSON): {
      "data": [...],           // processed rows with zuperType, zuperPurchasePrice, zuperSellingPrice
      "zuper_url": "",          // e.g. https://stagingv2.zuperpro.com
      "api_key": "",
      "batch_size": 10,         // optional, default 10
      "batch_delay_ms": 1000    // optional, delay in ms after each batch
    }
    """
    print("upload_products")
    body = request.get_json(silent=True) or {}
    data = body.get("data")
    zuper_url = (body.get("zuper_url") or body.get("zuperUrl") or "").strip().rstrip("/")
    api_key = (body.get("api_key") or body.get("apiKey") or "").strip()
    batch_size = body.get("batch_size", 10)
    batch_delay_ms =  5000 # body.get("batch_delay_ms", 1000)
    
    print("zuper_url: " + zuper_url)
    print("api_key: " + api_key)
    print("batch_size: " + str(batch_size))
    print("batch_delay_ms: " + str(batch_delay_ms))

    if not isinstance(data, list):
        return jsonify({
            "status": "error",
            "message": "data must be an array",
            "results": [],
        }), 400
    if not zuper_url:
        return jsonify({
            "status": "error",
            "message": "zuper_url is required",
            "results": [],
        }), 400
    if not api_key:
        return jsonify({
            "status": "error",
            "message": "api_key is required",
            "results": [],
        }), 400

    batch_size = max(1, int(batch_size)) if isinstance(batch_size, (int, float)) else 10
    batch_delay_ms = max(0, int(batch_delay_ms)) if isinstance(batch_delay_ms, (int, float)) else 1000

    # Precompute bundle rows by ID so we can attach UUIDs for part/service rows
    bundle_by_id = {}
    for row in data:
        if isinstance(row, dict) and (row.get("zuperType") or "").lower() == "bundle":
            bundle_id = row.get("ID")
            if bundle_id is not None:
                bundle_by_id[bundle_id] = row

    # Generate product_id: P0001, P0002 for part; S0001, S0002 for service
    part_seq = 0
    service_seq = 0
    processed_count = 0
    url = f"{zuper_url}/api/product"
    headers = {"x-api-key": api_key, "Content-Type": "application/json"}

    for idx, item in enumerate(data):
        if not isinstance(item, dict):
            continue

        zuper_type = (item.get("zuperType") or "").lower()

        # Skip bundles and any rows that are not part/service
        if zuper_type == "bundle" or zuper_type not in ("part", "service"):
            continue

        if zuper_type == "part":
            part_seq += 1
            product_id = f"P{part_seq:04d}"
        else:
            service_seq += 1
            product_id = f"S{service_seq:04d}"

        payload = _item_to_zuper_product(item, product_id)
        product_uid = None
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=30)
            print("Response for part " + product_id + " " + str(resp.status_code))
            success = 200 <= resp.status_code < 300
            item["product_id"] = product_id
            item["status_code"] = resp.status_code
            item["success"] = success
            item["response"] = None
            if success:
                try:
                    print(product_id + "is upadoded")
                    body = resp.json()
                    if isinstance(body, dict):
                        dataResp = body.get("data")
                        if isinstance(dataResp, dict):
                            product_uid = dataResp.get("product_uid")
                    if product_uid is not None:
                        item["product_uid"] = product_uid
                except (ValueError, TypeError):
                    pass
            else:
                # For error responses, capture text (trimmed) for debugging
                item["response"] = resp.text[:500]
                print("Response for part " + product_id + " " + str(resp.text[:500]))
            # If we have a product_uid, also attach it to the corresponding bundle row
            if product_uid is not None:
                bundle_id = item.get("ID")
                bundle_row = bundle_by_id.get(bundle_id)
                if bundle_row is not None:
                    zuper_uuids = bundle_row.get("zuper_uuids")
                    if not isinstance(zuper_uuids, dict):
                        zuper_uuids = {}
                    if zuper_type == "part":
                        zuper_uuids["part"] = product_uid
                    elif zuper_type == "service":
                        zuper_uuids["service"] = product_uid
                    bundle_row["zuper_uuids"] = zuper_uuids

            processed_count += 1
        except requests.RequestException as e:
            item["product_id"] = product_id
            item["status_code"] = None
            item["success"] = False
            item["response"] = str(e)
            item["product_uid"] = None
            print("Error for part " + product_id + " " + str(e))

        # After each batch_size requests, wait
        if processed_count > 0 and processed_count % batch_size == 0:
            print("Timed delay for part")
            time.sleep(batch_delay_ms / 1000.0)

    # Phase 2: upload bundles (only rows with zuperType "bundle" and zuper_uuids present)
    bundle_seq = 0
    bundle_processed_count = 0
    # print("Category: " + str(category))
    for item in data:
        if not isinstance(item, dict):
            continue
        if (item.get("zuperType") or "").lower() != "bundle":
            continue
        zuper_uuids = item.get("zuper_uuids")
        if not isinstance(zuper_uuids, dict) or not zuper_uuids.get("part") or not zuper_uuids.get("service"):
            continue

        bundle_seq += 1
        product_id = f"B{bundle_seq:04d}"
        payload = _item_to_zuper_bundle(item, product_id)
        product_uid = None
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=30)
            success = 200 <= resp.status_code < 300
            item["product_id"] = product_id
            item["status_code"] = resp.status_code
            item["success"] = success
            item["response"] = None
            if success:
                try:
                    print(product_id + "is upadoded")
                    body = resp.json()
                    if isinstance(body, dict):
                        dataResp = body.get("data")
                        if isinstance(dataResp, dict):
                            product_uid = dataResp.get("product_uid")
                    if product_uid is not None:
                        item["product_uid"] = product_uid
                except (ValueError, TypeError):
                    pass
            else:
                item["response"] = resp.text[:500]
            bundle_processed_count += 1
        except requests.RequestException as e:
            item["product_id"] = product_id
            item["status_code"] = None
            item["success"] = False
            item["response"] = str(e)
            item["product_uid"] = None
            bundle_processed_count += 1

        if bundle_processed_count > 0 and bundle_processed_count % batch_size == 0:
            print("Timed delay for bundle")
            time.sleep(batch_delay_ms / 1000.0)

    return jsonify({
        "status": "success",
        "total": processed_count,
        "data": data,
    })
