"""All print / UI functions live here — keeps main.py and operations.py clean."""

LINE = "=" * 45


def clear_screen() -> None:
    print("\n" * 2)


def show_header(account_holder: str) -> None:
    print(LINE)
    print("        🏦  PYTHON ATM SIMULATOR")
    print(f"        Welcome, {account_holder}")
    print(LINE)


def show_menu() -> None:
    print("\n  [1]  Check Balance")
    print("  [2]  Deposit Money")
    print("  [3]  Withdraw Money")
    print("  [4]  View Statement")
    print("  [5]  Exit")
    print(LINE)


def show_balance(balance: float) -> None:
    print(f"\n  💰  Current Balance : ₹{balance:,.2f}")


def show_success(message: str) -> None:
    print(f"\n  ✅  {message}")


def show_error(message: str) -> None:
    print(f"\n  ❌  {message}")


def show_statement(transactions: list[dict], account_holder: str) -> None:
    print(f"\n{LINE}")
    print(f"  ACCOUNT STATEMENT — {account_holder}")
    print(LINE)

    if not transactions:
        print("  No transactions yet.")
    else:
        print(f"  {'DATE & TIME':<22} {'TYPE':<12} {'AMOUNT':>10} {'BALANCE':>10}")
        print("  " + "-" * 57)
        for txn in transactions:
            print(
                f"  {txn['timestamp']:<22} "
                f"{txn['type']:<12} "
                f"₹{txn['amount']:>9,.2f} "
                f"₹{txn['balance_after']:>9,.2f}"
            )
    print(LINE)


def get_amount(prompt: str) -> float:
    """Safely parse a positive float from user input. Returns -1 on bad input."""
    try:
        value = float(input(f"\n  {prompt}: ₹"))
        return value
    except ValueError:
        return -1.0
