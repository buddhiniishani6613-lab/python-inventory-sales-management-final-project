
import json
import os

FILE_NAME = "inventory.json"


# Load data from JSON file
def load_data():
    """Load products and sales from the JSON file."""

    if not os.path.exists(FILE_NAME):
        return {"products": [], "sales": []}

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid data format")

        data.setdefault("products", [])
        data.setdefault("sales", [])

        return data

    except (json.JSONDecodeError, OSError, ValueError):
        print("Warning: Could not read inventory file. Starting with empty data.")
        return {"products": [], "sales": []}


# Save data to JSON file
def save_data():
    """Save all current data to the JSON file."""

    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        return True

    except OSError:
        print("Error: Could not save data.")
        return False


# Find product by ID
def find_product(product_id):
    """Return a product dictionary if its ID exists."""

    for product in data["products"]:
        if product["id"] == product_id:
            return product

    return None


# Add a new product
def add_product():
    product_id = input("Enter product ID: ").strip()

    if not product_id:
        print("Product ID cannot be empty.")
        return

    if find_product(product_id):
        print("A product with this ID already exists.")
        return

    name = input("Enter product name: ").strip()

    if not name:
        print("Product name cannot be empty.")
        return

    try:
        price = float(input("Enter unit price: "))
        quantity = int(input("Enter opening quantity: "))

        if price <= 0 or quantity < 0:
            print("Price must be above 0 and quantity cannot be negative.")
            return

    except ValueError:
        print("Please enter a valid price and whole-number quantity.")
        return

    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "quantity": quantity
    }

    data["products"].append(product)

    if save_data():
        print("Product added and saved successfully.")


# View all products
def view_products():
    if not data["products"]:
        print("No products available.")
        return

    print("\n--- INVENTORY ---")

    for product in data["products"]:
        print(
            "ID:", product["id"],
            "| Name:", product["name"],
            "| Price:", format(product["price"], ".2f"),
            "| Stock:", product["quantity"]
        )


# Search a product
def search_product():
    product_id = input("Enter product ID to search: ").strip()
    product = find_product(product_id)

    if product:
        print("ID:", product["id"])
        print("Name:", product["name"])
        print("Price:", format(product["price"], ".2f"))
        print("Stock:", product["quantity"])

    else:
        print("Product not found.")


# Update product details
def update_product():
    product_id = input("Enter product ID to update: ").strip()
    product = find_product(product_id)

    if not product:
        print("Product not found.")
        return

    print("Leave a field blank to keep its current value.")

    new_name = input("New name: ").strip()
    new_price = input("New price: ").strip()
    new_quantity = input("New stock quantity: ").strip()

    if new_name:
        product["name"] = new_name

    try:
        if new_price:
            price_value = float(new_price)

            if price_value <= 0:
                print("Price must be above 0. Update cancelled.")
                return

            product["price"] = price_value

        if new_quantity:
            quantity_value = int(new_quantity)

            if quantity_value < 0:
                print("Quantity cannot be negative. Update cancelled.")
                return

            product["quantity"] = quantity_value

    except ValueError:
        print("Invalid number. Update cancelled.")
        return

    if save_data():
        print("Product updated successfully.")


# Delete a product
def delete_product():
    product_id = input("Enter product ID to delete: ").strip()
    product = find_product(product_id)

    if not product:
        print("Product not found.")
        return

    confirm = input("Delete this product? (y/n): ").strip().lower()

    if confirm == "y":
        data["products"].remove(product)

        if save_data():
            print("Product deleted.")

    else:
        print("Delete cancelled.")


# Record a sale
def record_sale():
    product_id = input("Enter product ID to sell: ").strip()
    product = find_product(product_id)

    if not product:
        print("Product not found.")
        return

    try:
        quantity_sold = int(input("Enter quantity sold: "))

        if quantity_sold <= 0:
            print("Sale quantity must be above 0.")
            return

    except ValueError:
        print("Please enter a whole number.")
        return

    if quantity_sold > product["quantity"]:
        print("Not enough stock available.")
        return

    total = product["price"] * quantity_sold
    product["quantity"] -= quantity_sold

    sale = {
        "product_id": product["id"],
        "product_name": product["name"],
        "quantity": quantity_sold,
        "unit_price": product["price"],
        "total": total
    }

    data["sales"].append(sale)

    if save_data():
        print("Sale recorded successfully.")
        print("Sale total:", format(total, ".2f"))
        print("Remaining stock:", product["quantity"])


# View sales history
def view_sales():
    if not data["sales"]:
        print("No sales recorded.")
        return

    print("\n--- SALES HISTORY ---")

    for number, sale in enumerate(data["sales"], start=1):
        print(
            number,
            "| Product:", sale["product_name"],
            "| Quantity:", sale["quantity"],
            "| Total:", format(sale["total"], ".2f")
        )


# Calculate total sales
def show_total_sales():
    total_sales = 0

    for sale in data["sales"]:
        total_sales += sale["total"]

    print("Total sales:", format(total_sales, ".2f"))


# Main menu
def main():
    while True:
        print("\n===== INVENTORY & SALES MANAGEMENT =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Record Sale")
        print("7. View Sales History")
        print("8. Show Total Sales")
        print("9. Exit")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        if choice == 1:
            add_product()

        elif choice == 2:
            view_products()

        elif choice == 3:
            search_product()

        elif choice == 4:
            update_product()

        elif choice == 5:
            delete_product()

        elif choice == 6:
            record_sale()

        elif choice == 7:
            view_sales()

        elif choice == 8:
            show_total_sales()

        elif choice == 9:
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Select 1 to 9.")


# Load existing data
data = load_data()


# Run the program
if __name__ == "__main__":
    main()
