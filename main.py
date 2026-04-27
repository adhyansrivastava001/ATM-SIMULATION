"""
main.py — Entry point ONLY. No business logic here.

Package Architecture:
    atm/
    ├── __init__.py       → marks the folder as a package
    ├── account.py        → Account class (data / state)
    ├── operations.py     → business logic (deposit, withdraw …)
    └── display.py        → all print / UI functions
"""

from atm.account import Account
from atm import display, operations


def main() -> None:
    # ── Setup ─────────────────────────────────────────────────────────────────
    name = input("Enter your name: ").strip() or "Customer"
    account = Account(account_holder=name, initial_balance=10_000.00)

    # ── Infinite menu loop ────────────────────────────────────────────────────
    while True:
        display.clear_screen()
        display.show_header(account.account_holder)
        display.show_menu()

        choice = input("  Enter your choice (1-5): ").strip()

        if choice == "1":
            operations.check_balance(account)

        elif choice == "2":
            operations.deposit(account)

        elif choice == "3":
            operations.withdraw(account)

        elif choice == "4":
            operations.view_statement(account)

        elif choice == "5":
            print("\n  Thank you for using Python ATM. Goodbye! 👋\n")
            break

        else:
            display.show_error("Invalid choice. Please select between 1 and 5.")

        input("\n  Press ENTER to continue...")


if __name__ == "__main__":
    main()
