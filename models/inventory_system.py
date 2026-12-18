"""Core class combining the three modules."""
from config import (PRODUCTS_FILE, TRANSACTIONS_FILE)
from utils.file_handler import (load_json_list, save_json_list)
from managers.product_manager import ProductManager
from managers.stock_manager import StockManager
from managers.report_manager import ReportManager


class InventorySystem(ProductManager, StockManager, ReportManager):
    def __init__(self):
        self.products = {p["product_id"]: p for p in load_json_list(PRODUCTS_FILE)}
        self.transactions = load_json_list(TRANSACTIONS_FILE)

    def save(self):
        save_json_list(PRODUCTS_FILE, list(self.products.values()))
        save_json_list(TRANSACTIONS_FILE, self.transactions)

    @staticmethod
    def status_of(product):
        qty, level = product["quantity"], product["reorder_level"]
        if qty == 0:
            return "OUT OF STOCK"
        if qty <= level:
            return "LOW"
        return "OK"
