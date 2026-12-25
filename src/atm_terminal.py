from typing import List
from src.account import BankAccount, TransactionRecord
from src.exceptions import (
    InvalidAmountError,
    InsufficientFundsError,
    DailyLimitError,
)


class ATMTerminal:
    """
    Service layer representing a physical ATM machine.
    Coordinates authentication, cash credit, cash debit, balance inquiry, and mini-statements.
    """

    # ATM operational constants
    MIN_BALANCE_LIMIT: float = 1000.0
    DAILY_WITHDRAWAL_LIMIT: float = 25000.0

    def __init__(self, terminal_id: str, branch_name: str):
        self.terminal_id: str = terminal_id
        self.branch_name: str = branch_name

    def check_balance(self, account: BankAccount, pin: str) -> float:
        """Authenticates PIN and returns the current account balance."""
        account.authenticate(pin)
        return account.balance

    def deposit(self, account: BankAccount, pin: str, amount: float) -> float:
        """Authenticates PIN and credits a positive amount into the account."""
        account.authenticate(pin)

        # Reject zero or negative deposit amounts
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than zero.")

        return account.apply_credit(amount)

    def withdraw(self, account: BankAccount, pin: str, amount: float) -> float:
        """
        Authenticates PIN and dispenses cash after enforcing:
        1. Positive amount in multiples of INR 100
        2. Daily withdrawal cap (INR 25,000)
        3. Minimum balance protection (INR 1,000)
        """
        account.authenticate(pin)

        # Rule 1: ATM dispenses notes only in multiples of 100
        if amount <= 0 or amount % 100 != 0:
            raise InvalidAmountError("Withdrawal amount must be a positive multiple of 100.")

        # Rule 2: Enforce daily ATM withdrawal limit
        if (account.daily_withdrawn + amount) > self.DAILY_WITHDRAWAL_LIMIT:
            raise DailyLimitError(
                f"Daily withdrawal limit of INR {self.DAILY_WITHDRAWAL_LIMIT:.2f} exceeded."
            )

        # Rule 3: Ensure minimum account balance remains after withdrawal
        if (account.balance - amount) < self.MIN_BALANCE_LIMIT:
            raise InsufficientFundsError(
                f"Insufficient balance. Minimum balance of INR {self.MIN_BALANCE_LIMIT:.2f} required."
            )

        return account.apply_debit(amount)

    def get_mini_statement(self, account: BankAccount, pin: str) -> List[TransactionRecord]:
        """Authenticates PIN and returns chronological transaction history."""
        account.authenticate(pin)
        return account.get_statement()
