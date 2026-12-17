import pytest

from shop.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


# FR-01, FR-06
def test_add_item(cart):
    cart.add_item("Mouse", 30_000, 2)

    assert cart.item_count() == 2
    assert cart.subtotal() == 60_000


# FR-01
def test_default_quantity_is_one(cart):
    cart.add_item("Mouse", 30_000)

    assert cart.item_count() == 1


# FR-01, FR-06
def test_add_several_items(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Keyboard", 50_000)

    assert cart.item_count() == 3
    assert cart.subtotal() == 110_000


# FR-02
@pytest.mark.parametrize("name", ["", "   ", None, 123])
def test_invalid_name(cart, name):
    with pytest.raises(ValueError):
        cart.add_item(name, 1000)

    assert cart.item_count() == 0


# FR-02
@pytest.mark.parametrize("price", [0, -1, 2.5, True, "100", None])
def test_invalid_price(cart, price):
    with pytest.raises(ValueError):
        cart.add_item("Mouse", price)

    assert cart.item_count() == 0


# FR-02
@pytest.mark.parametrize("quantity", [0, -1, 2.5, True, "2", None])
def test_invalid_quantity(cart, quantity):
    with pytest.raises(ValueError):
        cart.add_item("Mouse", 1000, quantity)

    assert cart.item_count() == 0


# FR-03
def test_adding_same_item_increases_quantity(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Mouse", 30_000, 3)

    assert cart.item_count() == 5
    assert cart.subtotal() == 150_000


# FR-03, FR-10
def test_adding_same_item_with_other_price_raises_error(cart):
    cart.add_item("Mouse", 30_000, 2)

    with pytest.raises(ValueError):
        cart.add_item("Mouse", 25_000)

    assert cart.item_count() == 2
    assert cart.subtotal() == 60_000


# FR-03 (регістр і пробіли в назві мають значення)
def test_item_names_are_case_and_space_sensitive(cart):
    cart.add_item("Mouse", 1000)
    cart.add_item("mouse", 2000)
    cart.add_item("Mouse ", 3000)

    assert cart.item_count() == 3
    assert cart.subtotal() == 6000


# FR-04
def test_remove_item(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Keyboard", 50_000)

    cart.remove_item("Mouse")

    assert cart.item_count() == 1
    assert cart.subtotal() == 50_000


# FR-04
@pytest.mark.parametrize("name", ["Mouse", None, 123])
def test_remove_missing_item(cart, name):
    with pytest.raises(ValueError):
        cart.remove_item(name)


# FR-05
def test_update_quantity(cart):
    cart.add_item("Mouse", 30_000, 2)

    cart.update_quantity("Mouse", 5)

    assert cart.item_count() == 5
    assert cart.subtotal() == 150_000


# FR-05, FR-10
@pytest.mark.parametrize(
    ("name", "quantity"),
    [("Keyboard", 1), (None, 1), ("Mouse", 0), ("Mouse", -1), ("Mouse", 2.5), ("Mouse", True)],
)
def test_update_quantity_invalid_data(cart, name, quantity):
    cart.add_item("Mouse", 30_000, 2)

    with pytest.raises(ValueError):
        cart.update_quantity(name, quantity)

    assert cart.item_count() == 2


# FR-06
def test_empty_cart_has_zero_count_and_subtotal(cart):
    assert cart.item_count() == 0
    assert cart.subtotal() == 0


# FR-07, FR-08
@pytest.mark.parametrize(
    ("subtotal_price", "percent", "expected"),
    [
        (100_000, 0, 100_000),
        (100_000, 10, 90_000),
        (100_000, 20, 80_000),
        (100_000, 30, 70_000),
        (1_999, 15, 1_700),  # знижка 299 (округлення вниз від 299.85)
        (999, 10, 900),      # знижка 99 (округлення вниз від 99.9)
    ],
)
def test_total_with_discount(cart, subtotal_price, percent, expected):
    cart.add_item("Item", subtotal_price)
    cart.apply_discount(percent)

    assert cart.total() == expected


# FR-08
def test_total_without_discount_equals_subtotal(cart):
    cart.add_item("Mouse", 30_000, 2)

    assert cart.total() == cart.subtotal() == 60_000


# FR-08
def test_total_of_empty_cart_is_zero(cart):
    cart.apply_discount(10)

    assert cart.total() == 0


# FR-07
@pytest.mark.parametrize("percent", [-1, 31, 100, 2.5, True, "10", None])
def test_invalid_discount(cart, percent):
    cart.add_item("Mouse", 10_000)

    with pytest.raises(ValueError):
        cart.apply_discount(percent)

    assert cart.total() == 10_000


# FR-07
def test_new_discount_replaces_previous(cart):
    cart.add_item("Mouse", 10_000)
    cart.apply_discount(20)

    cart.apply_discount(10)

    assert cart.total() == 9_000


# FR-10
def test_invalid_discount_keeps_previous_discount(cart):
    cart.add_item("Mouse", 10_000)
    cart.apply_discount(10)

    with pytest.raises(ValueError):
        cart.apply_discount(99)

    assert cart.total() == 9_000


# FR-09
def test_clear_removes_items_and_resets_discount(cart):
    cart.add_item("Mouse", 10_000, 2)
    cart.apply_discount(20)

    cart.clear()
    cart.add_item("Keyboard", 5_000)

    assert cart.item_count() == 1
    assert cart.total() == 5_000


# FR-09
def test_clear_can_be_repeated(cart):
    cart.clear()
    cart.clear()

    assert cart.item_count() == 0
