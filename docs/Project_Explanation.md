# Project Explanation

## Problem
A business must track products entering and leaving inventory, know the current stock,
and be warned when items run low.

## Data
Product: ID, name, category, price, quantity, reorder level  (products.json)
Transaction: transaction ID, product ID, type (IN/OUT), quantity, date  (transactions.json)

## Code layers
1. File handling: `load_json_list`, `save_json_list` (atomic save).
2. Input validation: `prompt_product_id`, `prompt_price`, `prompt_int`, `prompt_transaction_type`.
3. `InventorySystem` class: business logic (products, stock, reports).
4. Menus: `run_menu` and `main`.

## Stock status
- OUT OF STOCK: quantity = 0
- LOW: quantity <= reorder level
- OK: otherwise

## Flow
Start -> load files -> main menu (Products / Stock / Reports / Exit) -> action -> validate input
-> update memory -> log transaction (for stock changes) -> save files -> back to menu.

## Possible extensions
CSV export, supplier details, reorder suggestions, transaction notes, login system, GUI/web front end.
