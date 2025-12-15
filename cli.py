import requests

BASE_URL = "http://127.0.0.1:5000"


def menu():
    print("""
Inventory CLI
1) View inventory (GET /inventory)
2) View single item (GET /inventory/<id>)
3) Add item (POST /inventory)
4) Update item (PATCH /inventory/<id>)
5) Delete item (DELETE /inventory/<id>)
6) Fetch item from OpenFoodFacts + add (POST /inventory/fetch)
0) Exit
""")


def safe_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def safe_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def main():
    while True:
        menu()
        choice = input("Choose: ").strip()

        try:
            # View all inventory
            if choice == "1":
                r = requests.get(f"{BASE_URL}/inventory")
                print(r.status_code, r.json())

            # View single item
            elif choice == "2":
                item_id = safe_int("Enter item id: ")
                r = requests.get(f"{BASE_URL}/inventory/{item_id}")
                print(r.status_code, r.json())

            # Add item
            elif choice == "3":
                name = input("Product name: ")
                price = safe_float("Price: ")
                stock = safe_int("Stock: ")

                payload = {
                    "product_name": name,
                    "price": price,
                    "stock": stock
                }

                r = requests.post(f"{BASE_URL}/inventory", json=payload)
                print(r.status_code, r.json())

            # Update item
            elif choice == "4":
                item_id = safe_int("Enter item id: ")
                new_price = input("New price (leave blank to skip): ").strip()
                new_stock = input("New stock (leave blank to skip): ").strip()

                updates = {}
                if new_price:
                    updates["price"] = float(new_price)
                if new_stock:
                    updates["stock"] = int(new_stock)

                r = requests.patch(
                    f"{BASE_URL}/inventory/{item_id}",
                    json=updates
                )
                print(r.status_code, r.json())

            # Delete item
            elif choice == "5":
                item_id = safe_int("Enter item id: ")
                r = requests.delete(f"{BASE_URL}/inventory/{item_id}")
                print(r.status_code, r.json())

            # Fetch from OpenFoodFacts
            elif choice == "6":
                barcode = input("Enter barcode: ")
                r = requests.post(
                    f"{BASE_URL}/inventory/fetch",
                    json={"barcode": barcode}
                )
                print(r.status_code, r.json())

            # Exit
            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid option.")

        except requests.RequestException:
            print("Error: Could not connect to the API. Is Flask running?")


if __name__ == "__main__":
    main()
