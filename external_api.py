import requests


def fetch_product(barcode: str):
    """
    Fetch product details from OpenFoodFacts by barcode.
    Returns a dict shaped for our inventory, or None if not found.
    """
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    data = response.json()
    if data.get("status") != 1:
        return None

    product = data.get("product", {})
    return {
        "product_name": product.get("product_name") or "Unknown",
        "brands": product.get("brands") or "",
        "ingredients_text": product.get("ingredients_text") or "",
        "price": 0.0,
        "stock": 0
    }
