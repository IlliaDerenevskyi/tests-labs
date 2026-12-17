import pytest

from shop.order_service import OrderService
from shop.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


@pytest.fixture
def order():
    return OrderService()


# IT-01 (FR-01, FR-12, FR-15, FR-16, FR-17)
def test_it01_create_and_confirm_order(cart, order):
    cart.add_item("Mouse", 30_000, 2)

    order.create_order(cart, "Lviv, 1")
    assert order.status() == "CREATED"
    assert order.total() == 68_000

    order.confirm()
    assert order.status() == "CONFIRMED"


# IT-02 (FR-07, FR-08, FR-15, FR-16)
def test_it02_discount_and_delivery(cart, order):
    cart.add_item("Monitor", 110_000)
    cart.apply_discount(20)
    assert cart.total() == 88_000

    order.create_order(cart, "Lviv, 1")

    assert order.calculate_delivery(88_000) == 8_000
    assert order.total() == 96_000


# IT-03 (FR-13)
def test_it03_empty_cart(cart, order):
    with pytest.raises(ValueError):
        order.create_order(cart, "Lviv, 1")

    assert order.status() == "NEW"
    assert order.total() == 0


# FR-16: кошик після створення не впливає на фіксовану суму
def test_order_total_is_fixed_after_cart_changes(cart, order):
    cart.add_item("Mouse", 30_000, 2)
    order.create_order(cart, "Lviv, 1")

    cart.add_item("Keyboard", 50_000)
    cart.update_quantity("Mouse", 10)
    cart.apply_discount(30)
    assert order.total() == 68_000

    cart.clear()
    assert order.total() == 68_000


# FR-15, FR-16: безкоштовна доставка рівно від 1000 грн після знижки
def test_free_delivery_exactly_on_threshold_after_discount(cart, order):
    cart.add_item("Monitor", 125_000)
    cart.apply_discount(20)  # 125000 - 25000 = 100000
    assert cart.total() == 100_000

    order.create_order(cart, "Lviv, 1")

    assert order.total() == 100_000


# FR-12, FR-18
def test_create_then_cancel_order(cart, order):
    cart.add_item("Mouse", 30_000)
    order.create_order(cart, "Lviv, 1")

    order.cancel()

    assert order.status() == "CANCELLED"
    assert order.total() == 38_000
