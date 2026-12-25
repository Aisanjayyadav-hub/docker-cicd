class ATMSystemError(Exception):
    """Base exception class for all errors raised by the NextGen ATM system."""
    pass


class InvalidPinError(ATMSystemError):
    """Raised when a customer enters an incorrect 4-digit PIN or invalid PIN format."""
    pass


class CardBlockedError(ATMSystemError):
    """Raised when a card is locked after 3 consecutive failed PIN attempts."""
    pass


class InvalidAmountError(ATMSystemError):
    """Raised when transaction amount is zero, negative, or violates ATM note rules."""
    pass


class InsufficientFundsError(ATMSystemError):
    """Raised when withdrawal breaches available balance or minimum balance rules."""
    pass


class DailyLimitError(ATMSystemError):
    """Raised when cumulative daily cash withdrawals exceed the allowed daily cap."""
    pass
