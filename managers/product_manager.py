"""ProductManager"""
from config import (MAX_NAME_LEN, MAX_CATEGORY_LEN)
from utils.validators import (read_line, prompt_text, prompt_product_id, prompt_price, prompt_int, prompt_yes_no)


class ProductManager:
    def find_product(self, product_id):
        product = self.products.get(product_id)
        if product is None:
            print(f"  No product found with ID '{product_id}'.")
        return product

    def add_product(self):
        print("\n--- Add Product ---")
        product_id = prompt_product_id()
        if product_id in self.products:
            print(f"  Product ID '{product_id}' already exists. IDs must be unique.")
            return
        name = prompt_text("Product name", MAX_NAME_LEN)
        category = prompt_text("Category", MAX_CATEGORY_LEN)
        price = prompt_price()
        quantity = prompt_int("Opening quantity", minimum=0)
        reorder = prompt_int("Reorder level", minimum=0)

        self.products[product_id] = {
            "product_id": product_id,
            "name": name,
            "category": category,
            "price": price,
            "quantity": quantity,
            "reorder_level": reorder,
        }
        if quantity > 0:
            self.record_transaction(product_id, "IN", quantity)
        self.save()
        print(f"  Product '{name}' added.")
        if self.status_of(self.products[product_id]) != "OK":
            print(f"  Note: status is {self.status_of(self.products[product_id])}.")

    def view_products(self):
        print("\n--- All Products ---")
        self.print_product_table(sorted(self.products.values(), key=lambda p: p["product_id"]))

    def search_products(self):
        print("\n--- Search Products ---")
        print("  1. By Product ID")
        print("  2. By name (partial match)")
        print("  3. By category (partial match)")
        choice = read_line("Choose: ")
        if choice == "1":
            pid = prompt_product_id()
            results = [self.products[pid]] if pid in self.products else []
        elif choice in ("2", "3"):
            term = prompt_text("Search term", MAX_NAME_LEN).lower()
            key = "name" if choice == "2" else "category"
            results = [p for p in self.products.values() if term in p[key].lower()]
        else:
            print("  Invalid choice.")
            return
        results.sort(key=lambda p: p["product_id"])
        self.print_product_table(results, empty_msg="No matching products found.")

    def update_product(self):
        print("\n--- Update Product ---")
        product = self.find_product(prompt_product_id())
        if not product:
            return
        print("  Press Enter to keep the current value.")
        print("  (Quantity is changed through Add/Remove Stock only.)")

        name = prompt_text(f"Name [{product['name']}]", MAX_NAME_LEN, allow_blank=True)
        category = prompt_text(f"Category [{product['category']}]", MAX_CATEGORY_LEN, allow_blank=True)
        price = prompt_price(f"Price [{product['price']:.2f}]", allow_blank=True)
        reorder = prompt_int(f"Reorder level [{product['reorder_level']}]", minimum=0, allow_blank=True)

        if name is not None:
            product["name"] = name
        if category is not None:
            product["category"] = category
        if price is not None:
            product["price"] = price
        if reorder is not None:
            product["reorder_level"] = reorder
        self.save()
        print("  Product updated.")

    def remove_product(self):
        print("\n--- Remove Product ---")
        product = self.find_product(prompt_product_id())
        if not product:
            return
        warning = ""
        if product["quantity"] > 0:
            warning = f" It still has {product['quantity']} units in stock."
        if prompt_yes_no(f"Remove '{product['name']}'?{warning}"):
            del self.products[product["product_id"]]
            self.save()
            print("  Product removed (its transaction history is kept).")
        else:
            print("  Cancelled.")
