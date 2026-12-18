"""ReportManager"""
from config import (MAX_NAME_LEN)
from utils.validators import (read_line)


class ReportManager:
    def report_current_inventory(self):
        print("\n=== Current Inventory ===")
        self.print_product_table(sorted(self.products.values(), key=lambda p: p["product_id"]))

    def report_low_stock(self):
        print("\n=== Low-Stock Products (quantity <= reorder level) ===")
        low = [p for p in self.products.values() if p["quantity"] <= p["reorder_level"]]
        self.print_product_table(sorted(low, key=lambda p: p["quantity"]),
                                 empty_msg="No products are low on stock.")

    def report_out_of_stock(self):
        print("\n=== Out-of-Stock Products ===")
        out = [p for p in self.products.values() if p["quantity"] == 0]
        self.print_product_table(sorted(out, key=lambda p: p["product_id"]),
                                 empty_msg="No products are out of stock.")

    def report_movement_history(self):
        print("\n=== Stock Movement History ===")
        pid = read_line("Filter by Product ID (Enter for all): ").upper()
        rows = [t for t in self.transactions if not pid or t["product_id"] == pid]
        if not rows:
            print("  No transactions found.")
            return
        header = f"{'Txn ID':<8}{'Product':<12}{'Type':<6}{'Qty':>8}  {'Date'}"
        print(header)
        print("-" * len(header))
        for t in rows:
            print(f"{t['transaction_id']:<8}{t['product_id']:<12}"
                  f"{t['transaction_type']:<6}{t['quantity']:>8}  {t['date']}")
        total_in = sum(t["quantity"] for t in rows if t["transaction_type"] == "IN")
        total_out = sum(t["quantity"] for t in rows if t["transaction_type"] == "OUT")
        print(f"\n  Total IN: {total_in}   Total OUT: {total_out}   Transactions: {len(rows)}")

    def report_total_value(self):
        print("\n=== Total Inventory Value ===")
        total = sum(p["price"] * p["quantity"] for p in self.products.values())
        units = sum(p["quantity"] for p in self.products.values())
        print(f"  Products : {len(self.products)}")
        print(f"  Units    : {units:,}")
        print(f"  Value    : {total:,.2f}")

    def print_product_table(self, products, empty_msg="No products to display."):
        if not products:
            print(f"  {empty_msg}")
            return
        header = (f"{'ID':<16}{'Name':<{MAX_NAME_LEN // 2 + 2}}{'Category':<16}"
                  f"{'Price':>12}{'Qty':>10}{'Reorder':>9}  {'Status'}")
        print(header)
        print("-" * len(header))
        name_w = MAX_NAME_LEN // 2 + 2
        for p in products:
            name = p["name"] if len(p["name"]) < name_w else p["name"][: name_w - 2] + ".."
            cat = p["category"] if len(p["category"]) < 16 else p["category"][:14] + ".."
            print(f"{p['product_id']:<16}{name:<{name_w}}{cat:<16}"
                  f"{p['price']:>12,.2f}{p['quantity']:>10,}{p['reorder_level']:>9,}  "
                  f"{self.status_of(p)}")
        print(f"\n  {len(products)} product(s).")
