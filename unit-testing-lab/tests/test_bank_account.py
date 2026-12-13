import pytest

from app.bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount(100)


def test_new_account_has_zero_balance_by_default():
    assert BankAccount().get_balance() == 0


def test_account_keeps_initial_balance():
    assert BankAccount(100).get_balance() == 100


def test_deposit_increases_balance(account):
    account.deposit(50)

    assert account.get_balance() == 150


def test_withdraw_whole_balance(account):
    account.withdraw(100)

    assert account.get_balance() == 0


@pytest.mark.parametrize(
    ("amount", "expected"),
    [(100, True), (101, False)],
)
def test_can_withdraw(account, amount, expected):
    assert account.can_withdraw(amount) is expected


def test_withdraw_more_than_balance_raises_error_and_keeps_balance(account):
    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(101)

    assert account.get_balance() == 100


@pytest.mark.parametrize("balance", [-1, 1.5, "100", None, True])
def test_invalid_initial_balance_raises_error(balance):
    with pytest.raises(ValueError, match="Invalid initial balance"):
        BankAccount(balance)


@pytest.mark.parametrize("amount", [0, -1, 1.5, "10", None])
def test_invalid_amount_raises_error_and_keeps_balance(account, amount):
    with pytest.raises(ValueError, match="Amount must be positive"):
        account.deposit(amount)
    with pytest.raises(ValueError, match="Amount must be positive"):
        account.withdraw(amount)
    with pytest.raises(ValueError, match="Amount must be positive"):
        account.can_withdraw(amount)

    assert account.get_balance() == 100


def test_operations_are_independent_between_accounts(account):
    other = BankAccount(100)

    account.deposit(50)

    assert other.get_balance() == 100
