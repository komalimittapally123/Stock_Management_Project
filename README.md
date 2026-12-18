# Inventory & Stock Management System

A console-based inventory application written in Python (standard library only, Python 3.6+).
Runs on Windows, macOS, Linux, Replit, Google Colab and online Python IDEs. No installation needed.

## Run
```
python main.py        # Windows may use:  py main.py   (or double-click run.bat)
./run.sh                   # macOS / Linux
```

## Try it with sample data
Copy `products.json` and `transactions.json` from `sample_data/` into the `data/` folder before starting. It loads a small kirana-shop example.

## Run the tests
```
python -m unittest discover tests
```

## Features
- Products: add, view, search (ID / name / category), update, remove
- Stock: add stock, remove stock, view current stock, low-stock identification
- Every stock change is recorded as a transaction (ID, product, IN/OUT, quantity, date)
- Reports: current inventory, low-stock, out-of-stock, movement history, total inventory value
- Data saved automatically to `data/`

## Business rules enforced
| Rule | Where |
|---|---|
| Product ID unique | `add_product` |
| Price cannot be negative | `prompt_price` |
| Quantity cannot go negative / removal cannot exceed stock | `remove_stock` |
| Add increases, remove decreases | `add_stock`, `remove_stock` |
| Low stock = quantity <= reorder level | `status_of` |

## Design notes
- Quantity changes only via stock transactions, so history always explains current stock.
- Opening quantity on a new product is logged as an IN transaction.
- Removing a product keeps its transaction history.
- Files are written atomically; a corrupt file is renamed to `*.corrupt` instead of being lost.
- Set the `INVENTORY_DATA_DIR` environment variable to store data in another folder.

