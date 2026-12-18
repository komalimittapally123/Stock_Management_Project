"""Automated tests for the business rules. Run:  python -m unittest discover tests"""
import builtins, io, os, sys, tempfile, unittest, contextlib

TMP = tempfile.mkdtemp()
os.environ["INVENTORY_DATA_DIR"] = TMP
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import config  # noqa: E402
from models.inventory_system import InventorySystem  # noqa: E402


def run(system, method, *answers):
    """Call a system method feeding scripted keyboard input; return printed text."""
    it = iter(answers)
    real = builtins.input
    builtins.input = lambda prompt="": next(it)
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            getattr(system, method)()
    finally:
        builtins.input = real
    return out.getvalue()


class InventoryTests(unittest.TestCase):
    def setUp(self):
        for f in (config.PRODUCTS_FILE, config.TRANSACTIONS_FILE):
            if os.path.exists(f):
                os.remove(f)
        self.s = InventorySystem()
        run(self.s, "add_product", "p001", "Rice", "Grocery", "1200", "20", "5")

    def test_id_is_normalised_and_unique(self):
        self.assertIn("P001", self.s.products)
        text = run(self.s, "add_product", "P001")
        self.assertIn("already exists", text)
        self.assertEqual(len(self.s.products), 1)

    def test_negative_and_invalid_price_rejected(self):
        run(self.s, "add_product", "P002", "Sugar", "Grocery", "-5", "abc", "45", "10", "2")
        self.assertEqual(self.s.products["P002"]["price"], 45.0)

    def test_opening_stock_creates_in_transaction(self):
        self.assertEqual(self.s.transactions[0]["transaction_type"], "IN")
        self.assertEqual(self.s.transactions[0]["quantity"], 20)

    def test_add_stock_increases(self):
        run(self.s, "add_stock", "P001", "10")
        self.assertEqual(self.s.products["P001"]["quantity"], 30)

    def test_remove_stock_decreases(self):
        run(self.s, "remove_stock", "P001", "15")
        self.assertEqual(self.s.products["P001"]["quantity"], 5)
        self.assertEqual(self.s.transactions[-1]["transaction_type"], "OUT")

    def test_cannot_remove_more_than_available(self):
        text = run(self.s, "remove_stock", "P001", "21")
        self.assertIn("Rejected", text)
        self.assertEqual(self.s.products["P001"]["quantity"], 20)
        self.assertEqual(len(self.s.transactions), 1)

    def test_status_uses_reorder_level(self):
        p = self.s.products["P001"]
        self.assertEqual(self.s.status_of(p), "OK")
        p["quantity"] = 5
        self.assertEqual(self.s.status_of(p), "LOW")
        p["quantity"] = 0
        self.assertEqual(self.s.status_of(p), "OUT OF STOCK")

    def test_total_value(self):
        text = run(self.s, "report_total_value")
        self.assertIn("24,000.00", text)

    def test_data_persists_to_files(self):
        run(self.s, "remove_stock", "P001", "4")
        again = InventorySystem()
        self.assertEqual(again.products["P001"]["quantity"], 16)
        self.assertEqual(len(again.transactions), 2)

    def test_update_does_not_change_quantity(self):
        run(self.s, "update_product", "P001", "Basmati Rice", "", "1300", "8")
        p = self.s.products["P001"]
        self.assertEqual((p["name"], p["price"], p["reorder_level"], p["quantity"]),
                         ("Basmati Rice", 1300.0, 8, 20))

    def test_remove_product_keeps_history(self):
        run(self.s, "remove_product", "P001", "y")
        self.assertNotIn("P001", self.s.products)
        self.assertEqual(len(self.s.transactions), 1)


if __name__ == "__main__":
    unittest.main()
