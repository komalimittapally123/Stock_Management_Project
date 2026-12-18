"""Inventory & Stock Management System - start here."""
from config import (DATA_DIR)
from utils.validators import (read_line)
from models.inventory_system import InventorySystem
from ui import run_menu


def main():
    system = InventorySystem()

    product_menu = [
        ("Add product", system.add_product),
        ("View products", system.view_products),
        ("Search product", system.search_products),
        ("Update product", system.update_product),
        ("Remove product", system.remove_product),
    ]
    stock_menu = [
        ("Add stock", system.add_stock),
        ("Remove stock", system.remove_stock),
        ("View current stock", system.view_current_stock),
        ("Identify low-stock products", system.report_low_stock),
    ]
    report_menu = [
        ("Current inventory", system.report_current_inventory),
        ("Low-stock products", system.report_low_stock),
        ("Out-of-stock products", system.report_out_of_stock),
        ("Stock movement history", system.report_movement_history),
        ("Total inventory value", system.report_total_value),
    ]

    print("=" * 44)
    print("   INVENTORY & STOCK MANAGEMENT SYSTEM")
    print("=" * 44)
    print(f"Data folder: {DATA_DIR}")

    while True:
        print("\n===== MAIN MENU =====")
        print("  1. Product Management")
        print("  2. Stock Management")
        print("  3. Reports")
        print("  0. Exit")
        choice = read_line("Select an option: ")
        if choice == "1":
            run_menu("PRODUCT MANAGEMENT", product_menu)
        elif choice == "2":
            run_menu("STOCK MANAGEMENT", stock_menu)
        elif choice == "3":
            run_menu("REPORTS", report_menu)
        elif choice == "0":
            system.save()
            print("Data saved. Goodbye!")
            break
        else:
            print("  Invalid selection.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")
