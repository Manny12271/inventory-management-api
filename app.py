from flask import Flask, jsonify, request
from inventory import get_all_items, get_item, add_item, update_item, delete_item
from external_api import fetch_product

app = Flask(__name__)

@app.get("/inventory")
def get_inventory():
    return jsonify(get_all_items()), 200

@app.get("/inventory/<int:item_id>")
def get_inventory_item(item_id: int):
    item = get_item(item_id)
    if not item:
        return jsonify({"error": "Not found"}), 404
    return jsonify(item), 200

@app.post("/inventory")
def create_inventory_item():
    data = request.get_json(silent=True) or {}

    if "product_name" not in data:
        return jsonify({"error": "product_name is required"}), 400

    item = {
        "product_name": data.get("product_name"),
        "brands": data.get("brands", ""),
        "ingredients_text": data.get("ingredients_text", ""),
        "price": float(data.get("price", 0.0)),
        "stock": int(data.get("stock", 0)),
    }

    created = add_item(item)
    return jsonify(created), 201

@app.patch("/inventory/<int:item_id>")
def patch_inventory_item(item_id: int):
    data = request.get_json(silent=True) or {}

    allowed_fields = {"product_name", "brands", "ingredients_text", "price", "stock"}
    updates = {k: v for k, v in data.items() if k in allowed_fields}

    if "price" in updates:
        updates["price"] = float(updates["price"])
    if "stock" in updates:
        updates["stock"] = int(updates["stock"])

    updated = update_item(item_id, updates)
    if not updated:
        return jsonify({"error": "Not found"}), 404

    return jsonify(updated), 200

@app.delete("/inventory/<int:item_id>")
def delete_inventory_item(item_id: int):
    if not get_item(item_id):
        return jsonify({"error": "Not found"}), 404

    delete_item(item_id)
    return jsonify({"message": "Deleted"}), 200

@app.post("/inventory/fetch")
def fetch_and_add_item():
    data = request.get_json(silent=True) or {}
    barcode = data.get("barcode")

    if not barcode:
        return jsonify({"error": "barcode is required"}), 400

    product = fetch_product(str(barcode))
    if not product:
        return jsonify({"error": "Product not found"}), 404

    created = add_item(product)
    return jsonify(created), 201

if __name__ == "__main__":
    app.run(debug=True)
