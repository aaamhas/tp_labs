import logging
from decimal import Decimal


logger = logging.getLogger(__name__)


class BankAccount:
    def __init__(self, accountNumber: str, balance: float = 0.0):
        initial_balance = Decimal(str(balance))
        if not initial_balance.is_finite() or initial_balance < 0:
            raise ValueError("Initial balance must be finite and non-negative")
        self._account_number = accountNumber
        self._balance = initial_balance

    def deposit(self, amount: float) -> None:
        value = self._positive_amount(amount)
        self._balance += value
        logger.info("Deposit %s to account %s", value, self._account_number)

    def withdraw(self, amount: float) -> None:
        value = self._positive_amount(amount)
        if value > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= value
        logger.info("Withdrawal %s from account %s", value, self._account_number)

    def getBalance(self) -> float:
        return float(self._balance)

    @staticmethod
    def _positive_amount(amount: float) -> Decimal:
        value = Decimal(str(amount))
        if not value.is_finite() or value <= 0:
            raise ValueError("Amount must be finite and positive")
        return value
