import pytest

from app.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_new_cart_total_is_zero(cart):
    assert cart.total() == 0


def test_add_two_products(cart):
    cart.add("A", 10, 2)
    cart.add("B", 20, 1)

    assert cart.total() == 40


def test_adding_same_product_increases_quantity(cart):
    cart.add("A", 10, 2)
    cart.add("A", 10, 1)

    assert cart.total() == 30


def test_update_quantity(cart):
    cart.add("A", 10, 2)

    cart.update_quantity("A", 1)

    assert cart.total() == 10


def test_remove_product(cart):
    cart.add("A", 10)

    cart.remove("A")

    assert cart.total() == 0


def test_remove_missing_product_raises_key_error(cart):
    with pytest.raises(KeyError):
        cart.remove("B")


def test_clear_empties_cart(cart):
    cart.add("A", 10, 2)
    cart.add("B", 5)

    cart.clear()

    assert cart.total() == 0


def test_adding_with_different_price_raises_error_and_keeps_total(cart):
    cart.add("A", 10, 2)

    with pytest.raises(ValueError, match="Price mismatch"):
        cart.add("A", 15)

    assert cart.total() == 20


@pytest.mark.parametrize(
    ("name", "price", "quantity", "message"),
    [
        ("", 10, 1, "Invalid product name"),
        ("   ", 10, 1, "Invalid product name"),
        (None, 10, 1, "Invalid product name"),
        ("A", 0, 1, "Invalid price"),
        ("A", -5, 1, "Invalid price"),
        ("A", 1.5, 1, "Invalid price"),
        ("A", 10, 0, "Invalid quantity"),
        ("A", 10, 1.5, "Invalid quantity"),
    ],
)
def test_add_rejects_invalid_data(cart, name, price, quantity, message):
    with pytest.raises(ValueError, match=message):
        cart.add(name, price, quantity)

    assert cart.total() == 0


def test_update_quantity_to_zero_raises_error_and_keeps_total(cart):
    cart.add("A", 10, 2)

    with pytest.raises(ValueError, match="Invalid quantity"):
        cart.update_quantity("A", 0)

    assert cart.total() == 20


def test_update_quantity_of_missing_product_raises_key_error(cart):
    with pytest.raises(KeyError):
        cart.update_quantity("B", 1)


def test_removing_one_product_keeps_others(cart):
    cart.add("A", 10)
    cart.add("B", 20)

    cart.remove("A")

    assert cart.total() == 20
