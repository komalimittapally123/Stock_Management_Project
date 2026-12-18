# Viva Questions and Answers

1. Why can't quantity be edited directly in Update Product?
   So the transaction history always matches current stock (audit trail).
2. How is low stock decided?  quantity <= reorder level.
3. How do you stop negative stock?  `remove_stock` rejects removals larger than available quantity.
4. Why JSON for storage?  Human-readable, built into Python, no database setup.
5. What is an atomic save?  Write to a temp file then replace the original, so a crash cannot corrupt data.
6. How is product ID uniqueness ensured?  Products are stored in a dictionary keyed by ID and checked before adding.
7. What happens when a product is removed?  The product is deleted; its transactions remain.
8. Which transaction types exist?  IN (stock added) and OUT (stock removed).
9. How is total inventory value computed?  Sum of price x quantity over all products.
10. How would you scale this?  Move to SQLite/MySQL, add users, a GUI or a web API.
