import pytest

from app.discount_calculator import DiscountCalculator


@pytest.mark.parametrize(
    ("amount", "expected"),
    [(0, 0), (999, 0), (1000, 5), (1999, 5), (2000, 10), (4999, 10), (5000, 15)],
)
def test_base_discount_thresholds(amount, expected):
    assert DiscountCalculator().base_discount(amount) == expected


@pytest.mark.parametrize(("loyal", "expected"), [(True, 10), (False, 0)])
def test_loyalty_discount(loyal, expected):
    assert DiscountCalculator().loyalty_discount(loyal) == expected


@pytest.mark.parametrize(
    ("amount", "loyal", "expected"),
    [(1000, True, 15), (5000, True, 20), (2000, True, 20)],
)
def test_total_discount_is_limited_to_twenty_percent(amount, loyal, expected):
    assert DiscountCalculator().total_discount(amount, loyal) == expected


@pytest.mark.parametrize(
    ("args", "expected"),
    [((1000,), 950), ((5000, True), 4000), ((0,), 0)],
)
def test_final_price(args, expected):
    assert DiscountCalculator().final_price(*args) == expected


@pytest.mark.parametrize("amount", [-1, 1.5, "1000", None, True])
def test_base_discount_rejects_invalid_amount(amount):
    with pytest.raises(ValueError, match="Invalid order amount"):
        DiscountCalculator().base_discount(amount)


@pytest.mark.parametrize("loyal", [1, 0, "yes", None])
def test_loyalty_discount_rejects_non_bool(loyal):
    with pytest.raises(ValueError, match="Invalid loyalty flag"):
        DiscountCalculator().loyalty_discount(loyal)


@pytest.mark.parametrize("args", [(-1,), (1000, "yes")])
def test_final_price_rejects_invalid_data(args):
    with pytest.raises(ValueError):
        DiscountCalculator().final_price(*args)


def test_final_price_is_rounded_to_two_decimals():
    # 1999 грн, знижка 5% -> 1899.05
    assert DiscountCalculator().final_price(1999) == 1899.05
