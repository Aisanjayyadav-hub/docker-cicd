from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import List
from src.exceptions import InvalidPinError, CardBlockedError, InvalidAmountError


class TransactionType(Enum):
    """Enumeration defining standardized banking ledger transaction types."""
    OPENING_CREDIT = "OPENING_CREDIT"
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"


@dataclass(frozen=True)
class TransactionRecord:
    """Immutable data object representing a single ATM receipt/ledger entry."""
    timestamp: str
    tx_type: TransactionType
    amount: float
    balance_after: float


class BankAccount:
    """
    Represents a customer bank account with strict OOP encapsulation.
    Protects sensitive attributes (__pin, __balance, __is_blocked) from direct modification.
    """

    MAX_PIN_ATTEMPTS: int = 3

    def __init__(self, account_number: str, holder_name: str, pin: str, initial_balance: float = 0.0):
        # Enforce 4-digit numeric PIN rule during account creation
        if not (pin.isdigit() and len(pin) == 4):
            raise InvalidPinError("Account setup failed: PIN must be a 4-digit number.")

        # Prevent negative initial deposit
        if initial_balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative.")

        # Public metadata attributes
        self.account_number: str = account_number
        self.holder_name: str = holder_name

        # Private encapsulated attributes (data hiding)
        self.__pin: str = pin
        self.__balance: float = float(initial_balance)
        self.__daily_withdrawn: float = 0.0
        self.__failed_attempts: int = 0
        self.__is_blocked: bool = False
        self.__transactions: List[TransactionRecord] = []

        # Record opening credit if initial balance is positive
        if initial_balance > 0:
            self._append_record(TransactionType.OPENING_CREDIT, initial_balance)

    @property
    def balance(self) -> float:
        """Read-only property exposing current account balance safely."""
        return self.__balance

    @property
    def daily_withdrawn(self) -> float:
        """Read-only property exposing total amount withdrawn today."""
        return self.__daily_withdrawn

    @property
    def is_blocked(self) -> bool:
        """Read-only property indicating whether the ATM card is blocked."""
        return self.__is_blocked

    def authenticate(self, entered_pin: str) -> None:
        """
        Validates the entered PIN.
        Automatically blocks the card after 3 consecutive incorrect PIN attempts.
        """
        if self.__is_blocked:
            raise CardBlockedError("ATM Card is BLOCKED due to 3 failed PIN attempts.")

        if entered_pin != self.__pin:
            self.__failed_attempts += 1
            remaining = self.MAX_PIN_ATTEMPTS - self.__failed_attempts
            if remaining <= 0:
                self.__is_blocked = True
                raise CardBlockedError("Incorrect PIN. Card is now BLOCKED for security.")
            raise InvalidPinError(f"Incorrect PIN. {remaining} attempt(s) remaining.")

        # Reset failed attempt counter on successful authentication
        self.__failed_attempts = 0

    def apply_credit(self, amount: float) -> float:
        """Credits valid funds to private balance and records ledger entry."""
        self.__balance += amount
        self._append_record(TransactionType.CREDIT, amount)
        return self.__balance

    def apply_debit(self, amount: float) -> float:
        """Debits valid funds from private balance, updates daily usage, and logs ledger."""
        self.__balance -= amount
        self.__daily_withdrawn += amount
        self._append_record(TransactionType.DEBIT, amount)
        return self.__balance

    def _append_record(self, tx_type: TransactionType, amount: float) -> None:
        """Internal helper to create and store an immutable TransactionRecord."""
        record = TransactionRecord(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            tx_type=tx_type,
            amount=round(amount, 2),
            balance_after=round(self.__balance, 2),
        )
        self.__transactions.append(record)

    def get_statement(self) -> List[TransactionRecord]:
        """Returns a copy of all transaction records to prevent external mutation."""
        return list(self.__transactions)
