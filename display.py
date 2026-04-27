"""Business logic layer — bridges account data and display layer."""

from atm.account import Account
from atm import display


def check_balance(account: Account) -> None:
    display.show_balance(account.balance)


def deposit(account: Account) -> None:
    amount = display.get_amount("Enter deposit amount")
    if amount <= 0:
        display.show_error("Invalid amount. Please enter a positive number.")
        return

    success = account.deposit(amount)
    if success:
        display.show_success(f"₹{amount:,.2f} deposited successfully.")
        display.show_balance(account.balance)
    else:
        display.show_error("Deposit failed. Please try again.")


def withdraw(account: Account) -> None:
    amount = display.get_amount("Enter withdrawal amount")
    if amount <= 0:
        display.show_error("Invalid amount. Please enter a positive number.")
        return

    if amount > account.balance:
        display.show_error(
            f"Insufficient funds. Available balance: ₹{account.balance:,.2f}"
        )
        return

    success = account.withdraw(amount)
    if success:
        display.show_success(f"₹{amount:,.2f} withdrawn successfully.")
        display.show_balance(account.balance)
    else:
        display.show_error("Withdrawal failed. Please try again.")


def view_statement(account: Account) -> None:
    display.show_statement(account.transactions, account.account_holder)
