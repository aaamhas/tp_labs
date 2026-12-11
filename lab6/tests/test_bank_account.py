import unittest
from decimal import Decimal
from unittest.mock import call, patch

from bank_account import BankAccount


class BankAccountTests(unittest.TestCase):
    def test_initial_balance(self):
        self.assertIsInstance(BankAccount("001").getBalance(), float)
        self.assertEqual(BankAccount("001").getBalance(), 0.0)
        self.assertEqual(BankAccount("002", 120.50).getBalance(), 120.50)

    def test_invalid_initial_balance(self):
        for balance in (-1, float("nan"), float("inf")):
            with self.subTest(balance=balance), self.assertRaises(ValueError):
                BankAccount("001", balance)

    def test_deposit(self):
        account = BankAccount("001", 100)
        account.deposit(25.50)
        self.assertEqual(account.getBalance(), 125.50)

    def test_invalid_deposit_keeps_balance(self):
        account = BankAccount("001", 100)
        for amount in (0, -5, float("nan"), float("inf")):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    account.deposit(amount)
                self.assertEqual(account.getBalance(), 100)

    def test_withdraw(self):
        account = BankAccount("001", 100)
        account.withdraw(30)
        self.assertEqual(account.getBalance(), 70)
        account.withdraw(70)
        self.assertEqual(account.getBalance(), 0)

    def test_withdraw_more_than_balance(self):
        account = BankAccount("001", 100)
        with self.assertRaisesRegex(ValueError, "^Insufficient funds$"):
            account.withdraw(100.01)
        self.assertEqual(account.getBalance(), 100)

    def test_invalid_withdrawal_keeps_balance(self):
        account = BankAccount("001", 100)
        for amount in (0, -5, float("nan"), float("inf")):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    account.withdraw(amount)
                self.assertEqual(account.getBalance(), 100)

    def test_fractional_operations(self):
        account = BankAccount("001", 0.1)
        account.deposit(0.2)
        account.withdraw(0.3)
        self.assertEqual(account.getBalance(), 0.0)

    @patch("bank_account.logger", autospec=True)
    def test_logs_successful_operations(self, logger):
        account = BankAccount("001", 100)
        account.deposit(15.50)
        account.withdraw(20)
        self.assertEqual(
            logger.info.call_args_list,
            [
                call("Deposit %s to account %s", Decimal("15.5"), "001"),
                call("Withdrawal %s from account %s", Decimal("20"), "001"),
            ],
        )

    @patch("bank_account.logger", autospec=True)
    def test_failed_operations_are_not_logged_as_success(self, logger):
        account = BankAccount("001", 10)
        with self.assertRaises(ValueError):
            account.deposit(0)
        with self.assertRaises(ValueError):
            account.withdraw(0)
        with self.assertRaisesRegex(ValueError, "^Insufficient funds$"):
            account.withdraw(20)
        logger.info.assert_not_called()
