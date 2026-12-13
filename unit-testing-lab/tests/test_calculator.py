import pytest

from app.calculator import Calculator


def test_add():
    # Arrange
    calculator = Calculator()

    # Act
    result = calculator.add(2, 3)

    # Assert
    assert result == 5


def test_divide_by_zero():
    calculator = Calculator()

    with pytest.raises(ZeroDivisionError):
        calculator.divide(10, 0)


def test_add_negative_numbers_gives_zero():
    assert Calculator().add(-2, 2) == 0


def test_subtract():
    assert Calculator().subtract(2, 3) == -1


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(-2, 3, -6), (5, 0, 0)],
)
def test_multiply(a, b, expected):
    assert Calculator().multiply(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(-6, 3, -2), (1, 2, 0.5)],
)
def test_divide(a, b, expected):
    assert Calculator().divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(("a", "b"), [("2", 3), (2, "3"), (None, 1), (True, 1)])
def test_add_rejects_non_numbers(a, b):
    with pytest.raises(TypeError):
        Calculator().add(a, b)


@pytest.mark.parametrize("method", ["subtract", "multiply", "divide"])
def test_other_operations_reject_non_numbers(method):
    with pytest.raises(TypeError, match="a must be a number"):
        getattr(Calculator(), method)("2", 3)

    with pytest.raises(TypeError, match="b must be a number"):
        getattr(Calculator(), method)(2, "3")
