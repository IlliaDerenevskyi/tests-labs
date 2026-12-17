from unittest.mock import Mock

import pytest

from shop.order_service import OrderService


@pytest.fixture
def order():
    return OrderService()


def make_cart(count=1, total=10_000):
    """Ізольований кошик-заглушка з заданими item_count() та total()."""
    cart = Mock()
    cart.item_count.return_value = count
    cart.total.return_value = total
    return cart


@pytest.fixture
def created_order(order):
    order.create_order(make_cart(2, 60_000), "Lviv, 1")
    return order


# FR-11
def test_new_order_has_status_new_and_zero_total(order):
    assert order.status() == "NEW"
    assert order.total() == 0


# FR-12, FR-15, FR-16
def test_create_order_with_paid_delivery(order):
    order.create_order(make_cart(2, 60_000), "Lviv, 1")

    assert order.status() == "CREATED"
    assert order.total() == 68_000


# FR-12, FR-15, FR-16
def test_create_order_with_free_delivery(order):
    order.create_order(make_cart(2, 150_000), "Lviv, 1")

    assert order.status() == "CREATED"
    assert order.total() == 150_000


# FR-13
def test_create_order_with_empty_cart(order):
    with pytest.raises(ValueError):
        order.create_order(make_cart(0, 0), "Lviv, 1")

    assert order.status() == "NEW"
    assert order.total() == 0


# FR-13
@pytest.mark.parametrize("address", ["", "   ", None, 123])
def test_create_order_with_invalid_address(order, address):
    with pytest.raises(ValueError):
        order.create_order(make_cart(), address)

    assert order.status() == "NEW"
    assert order.total() == 0


# FR-13
def test_repeated_create_order_raises_error(created_order):
    with pytest.raises(ValueError):
        created_order.create_order(make_cart(1, 500_000), "Kyiv, 2")

    assert created_order.status() == "CREATED"
    assert created_order.total() == 68_000


# FR-14
@pytest.mark.parametrize(
    ("amount", "expected"),
    [(0, False), (99_999, False), (100_000, True), (100_001, True)],
)
def test_is_free_delivery_boundaries(order, amount, expected):
    assert order.is_free_delivery(amount) is expected


# FR-14, FR-15
@pytest.mark.parametrize("amount", [-1, 1.5, True, "1000", None])
def test_invalid_amount(order, amount):
    with pytest.raises(ValueError):
        order.is_free_delivery(amount)
    with pytest.raises(ValueError):
        order.calculate_delivery(amount)


# FR-15
@pytest.mark.parametrize(
    ("amount", "expected"),
    [(0, 8_000), (99_999, 8_000), (100_000, 0), (100_001, 0)],
)
def test_calculate_delivery(order, amount, expected):
    assert order.calculate_delivery(amount) == expected


# FR-17
def test_confirm_order(created_order):
    created_order.confirm()

    assert created_order.status() == "CONFIRMED"


# FR-17
def test_confirm_twice_raises_error(created_order):
    created_order.confirm()

    with pytest.raises(ValueError):
        created_order.confirm()

    assert created_order.status() == "CONFIRMED"


# FR-17
def test_confirm_new_order_raises_error(order):
    with pytest.raises(ValueError):
        order.confirm()

    assert order.status() == "NEW"


# FR-18
def test_cancel_created_order(created_order):
    created_order.cancel()

    assert created_order.status() == "CANCELLED"


# FR-18
def test_cancel_new_order_raises_error(order):
    with pytest.raises(ValueError):
        order.cancel()

    assert order.status() == "NEW"


# FR-18, FR-19
def test_cancel_twice_raises_error(created_order):
    created_order.cancel()

    with pytest.raises(ValueError):
        created_order.cancel()

    assert created_order.status() == "CANCELLED"


# FR-18, FR-19: CONFIRMED є кінцевим станом, скасування заборонене
def test_cancel_confirmed_order_raises_error(created_order):
    created_order.confirm()

    with pytest.raises(ValueError):
        created_order.cancel()

    assert created_order.status() == "CONFIRMED"


# FR-19
def test_cancelled_order_cannot_be_confirmed_or_recreated(created_order):
    created_order.cancel()

    with pytest.raises(ValueError):
        created_order.confirm()
    with pytest.raises(ValueError):
        created_order.create_order(make_cart(), "Lviv, 1")

    assert created_order.status() == "CANCELLED"


# FR-19
def test_confirmed_order_cannot_be_recreated(created_order):
    created_order.confirm()

    with pytest.raises(ValueError):
        created_order.create_order(make_cart(), "Lviv, 1")

    assert created_order.status() == "CONFIRMED"


# FR-16: сума не змінюється при зміні статусу
def test_total_is_not_changed_by_status_change(created_order):
    created_order.confirm()

    assert created_order.total() == 68_000
