"""StockManager"""
import re
from datetime import datetime
from config import (MAX_QUANTITY)
from utils.validators import (read_line, prompt_product_id, prompt_int)


class StockManager:
    def next_transaction_id(self):
        highest = 0
        for t in self.transactions:
            match = re.fullmatch(r"T(\d+)", str(t.get("transaction_id", "")))
            if match:
                highest = max(highest, int(match.group(1)))
        return f"T{highest + 1:04d}"

    def record_transaction(self, product_id, tx_type, quantity):
        tx = {
            "transaction_id": self.next_transaction_id(),
            "product_id": product_id,
            "transaction_type": tx_type,
            "quantity": quantity,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        self.transactions.append(tx)
        return tx

    def add_stock(self):
        print("\n--- Add Stock ---")
        product = self.find_product(prompt_product_id())
        if not product:
            return
        qty = prompt_int("Quantity to add", minimum=1)
        if product["quantity"] + qty > MAX_QUANTITY:
            print(f"  Rejected: stock would exceed the maximum of {MAX_QUANTITY:,}.")
            return
        product["quantity"] += qty
        tx = self.record_transaction(product["product_id"], "IN", qty)
        self.save()
        print(f"  Added {qty}. New quantity: {product['quantity']} "
              f"[{self.status_of(product)}]  (Transaction {tx['transaction_id']})")

    def remove_stock(self):
        print("\n--- Remove Stock ---")
        product = self.find_product(prompt_product_id())
        if not product:
            return
        print(f"  Available: {product['quantity']}")
        if product["quantity"] == 0:
            print("  Nothing to remove - product is out of stock.")
            return
        qty = prompt_int("Quantity to remove", minimum=1)
        if qty > product["quantity"]:
            print(f"  Rejected: cannot remove {qty}; only {product['quantity']} available.")
            return
        product["quantity"] -= qty
        tx = self.record_transaction(product["product_id"], "OUT", qty)
        self.save()
        print(f"  Removed {qty}. New quantity: {product['quantity']} "
              f"[{self.status_of(product)}]  (Transaction {tx['transaction_id']})")
        if product["quantity"] <= product["reorder_level"]:
            print("  *** Alert: stock is at or below the reorder level! ***")

    def view_current_stock(self):
        print("\n--- Current Stock ---")
        pid = read_line("Product ID (Enter for all products): ").upper()
        if not pid:
            self.report_current_inventory()
            return
        product = self.find_product(pid)
        if product:
            print(f"  {product['name']} ({pid}): {product['quantity']} units, "
                  f"reorder level {product['reorder_level']}, status {self.status_of(product)}")
