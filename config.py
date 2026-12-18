"""Settings and limits."""
import os
import re

try:
    _BASE_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:  # Jupyter / Colab / some online IDEs
    _BASE_DIR = os.getcwd()
DATA_DIR = os.environ.get("INVENTORY_DATA_DIR", os.path.join(_BASE_DIR, "data"))
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
TRANSACTIONS_FILE = os.path.join(DATA_DIR, "transactions.json")
PRODUCT_ID_PATTERN = re.compile(r"^[A-Z0-9][A-Z0-9_-]{0,14}$")
TRANSACTION_TYPES = ("IN", "OUT")
MAX_NAME_LEN = 60
MAX_CATEGORY_LEN = 30
MAX_QUANTITY = 10_000_000
MAX_PRICE = 100_000_000
