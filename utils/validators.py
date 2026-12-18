"""Input prompts and validation."""
import sys
from config import (PRODUCT_ID_PATTERN, TRANSACTION_TYPES, MAX_QUANTITY, MAX_PRICE)


def read_line(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        print("\nInput closed. Exiting.")
        sys.exit(0)


def prompt_text(label, max_len, allow_blank=False):
    while True:
        value = read_line(f"{label}: ")
        if not value:
            if allow_blank:
                return None
            print("  Value cannot be empty.")
            continue
        if len(value) > max_len:
            print(f"  Too long (max {max_len} characters).")
            continue
        return value


def prompt_product_id(label="Product ID"):
    while True:
        value = read_line(f"{label}: ").upper()
        if PRODUCT_ID_PATTERN.match(value):
            return value
        print("  Invalid ID. Use 1-15 letters, digits, '-' or '_' (e.g. P001).")


def prompt_price(label="Price", allow_blank=False):
    while True:
        raw = read_line(f"{label}: ")
        if not raw and allow_blank:
            return None
        try:
            value = float(raw)
        except ValueError:
            print("  Price must be a number.")
            continue
        if value != value or value in (float("inf"), float("-inf")):
            print("  Price must be a real number.")
        elif value < 0:
            print("  Price cannot be negative.")
        elif value > MAX_PRICE:
            print(f"  Price too large (max {MAX_PRICE:,}).")
        else:
            return round(value, 2)


def prompt_int(label, minimum=0, maximum=MAX_QUANTITY, allow_blank=False):
    while True:
        raw = read_line(f"{label}: ")
        if not raw and allow_blank:
            return None
        try:
            value = int(raw)
        except ValueError:
            print("  Enter a whole number.")
            continue
        if value < minimum:
            print(f"  Value must be at least {minimum}.")
        elif value > maximum:
            print(f"  Value too large (max {maximum:,}).")
        else:
            return value


def prompt_yes_no(question):
    while True:
        answer = read_line(f"{question} (y/n): ").lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


def prompt_transaction_type():
    while True:
        value = read_line("Transaction type (IN/OUT): ").upper()
        if value in TRANSACTION_TYPES:
            return value
        print("  Invalid type. Choose IN or OUT.")
