"""Menu display."""
from utils.validators import (read_line)


def run_menu(title, options):
    """options: list of (label, callable). Returns when user picks Back."""
    while True:
        print(f"\n===== {title} =====")
        for i, (label, _) in enumerate(options, 1):
            print(f"  {i}. {label}")
        print("  0. Back")
        choice = read_line("Select an option: ")
        if choice == "0":
            return
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            options[int(choice) - 1][1]()
        else:
            print("  Invalid selection.")
