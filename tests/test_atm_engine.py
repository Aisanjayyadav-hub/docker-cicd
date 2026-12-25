import pytest
from src.account import BankAccount, TransactionType
from src.atm_terminal import ATMTerminal
from src.exceptions import (
    InvalidPinError,
    CardBlockedError,
    InvalidAmountError,
    InsufficientFundsError,
    DailyLimitError,
)


@pytest.fixture
def atm_context():
    """Provides a fresh ATMTerminal and BankAccount (INR 15,000) for each unit test."""
    atm = ATMTerminal(terminal_id="ATM-QA-01", branch_name="QA Lab")
    account = BankAccount(
        account_number="TEST10001",
        holder_name="QA User",
        pin="1234",
        initial_balance=15000.0,
    )
    return atm, account


def test_balance_inquiry_success(atm_context):
    """Verify balance inquiry returns accurate balance with valid PIN."""
    atm, account = atm_context
    assert atm.check_balance(account, "1234") == 15000.0


def test_wrong_pin_raises_invalid_pin_error(atm_context):
    """Verify single incorrect PIN raises InvalidPinError."""
    atm, account = atm_context
    with pytest.raises(InvalidPinError):
        atm.check_balance(account, "9999")


def test_card_blocks_after_three_failed_pin_attempts(atm_context):
    """Verify ATM card locks automatically on the 3rd consecutive wrong PIN."""
    atm, account = atm_context
    with pytest.raises(InvalidPinError):
        atm.check_balance(account, "0001")
    with pytest.raises(InvalidPinError):
        atm.check_balance(account, "0002")
    with pytest.raises(CardBlockedError):
        atm.check_balance(account, "0003")
    assert account.is_blocked is True


def test_deposit_credit_increases_balance(atm_context):
    """Verify valid cash deposit increases account balance."""
    atm, account = atm_context
    assert atm.deposit(account, "1234", 5000.0) == 20000.0


def test_deposit_zero_or_negative_rejected(atm_context):
    """Verify zero or negative deposit raises InvalidAmountError."""
    atm, account = atm_context
    with pytest.raises(InvalidAmountError):
        atm.deposit(account, "1234", 0)
    with pytest.raises(InvalidAmountError):
        atm.deposit(account, "1234", -500.0)


def test_withdraw_debit_success(atm_context):
    """Verify valid withdrawal in multiples of 100 deducts funds properly."""
    atm, account = atm_context
    assert atm.withdraw(account, "1234", 3500.0) == 11500.0


def test_withdraw_non_multiple_of_100_rejected(atm_context):
    """Verify amounts not divisible by 100 raise InvalidAmountError."""
    atm, account = atm_context
    with pytest.raises(InvalidAmountError):
        atm.withdraw(account, "1234", 550.0)


def test_withdraw_minimum_balance_guardrail(atm_context):
    """Verify withdrawal leaving less than INR 1,000 minimum balance is blocked."""
    atm, account = atm_context
    with pytest.raises(InsufficientFundsError):
        atm.withdraw(account, "1234", 14500.0)


def test_withdraw_daily_limit_guardrail():
    """Verify cumulative withdrawals above INR 25,000 daily cap raise DailyLimitError."""
    atm = ATMTerminal(terminal_id="ATM-QA-02", branch_name="Corporate Branch")
    high_value_acc = BankAccount("TEST99999", "Corporate User", "5678", initial_balance=60000.0)
    atm.withdraw(high_value_acc, "5678", 20000.0)
    with pytest.raises(DailyLimitError):
        atm.withdraw(high_value_acc, "5678", 6000.0)


def test_mini_statement_chronological_records(atm_context):
    """Verify mini-statement captures opening credit, deposit, and withdrawal in order."""
    atm, account = atm_context
    atm.deposit(account, "1234", 2000.0)
    atm.withdraw(account, "1234", 1000.0)
    statement = atm.get_mini_statement(account, "1234")

    assert len(statement) == 3
    assert statement[0].tx_type == TransactionType.OPENING_CREDIT
    assert statement[1].tx_type == TransactionType.CREDIT
    assert statement[2].tx_type == TransactionType.DEBIT
    assert statement[2].balance_after == 16000.0
