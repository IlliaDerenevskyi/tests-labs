import pytest

from app.temperature_converter import TemperatureConverter


@pytest.mark.parametrize(("c", "f"), [(0, 32), (-273.15, -459.67)])
def test_celsius_to_fahrenheit(c, f):
    assert TemperatureConverter().celsius_to_fahrenheit(c) == pytest.approx(f)


@pytest.mark.parametrize(("f", "c"), [(32, 0), (-459.67, -273.15)])
def test_fahrenheit_to_celsius(f, c):
    assert TemperatureConverter().fahrenheit_to_celsius(f) == pytest.approx(c)


@pytest.mark.parametrize(("c", "k"), [(0, 273.15), (-273.15, 0)])
def test_celsius_to_kelvin(c, k):
    assert TemperatureConverter().celsius_to_kelvin(c) == pytest.approx(k)


@pytest.mark.parametrize(("k", "c"), [(273.15, 0), (0, -273.15)])
def test_kelvin_to_celsius(k, c):
    assert TemperatureConverter().kelvin_to_celsius(k) == pytest.approx(c)


@pytest.mark.parametrize(
    ("method", "value"),
    [
        ("celsius_to_fahrenheit", -274),
        ("fahrenheit_to_celsius", -460),
        ("celsius_to_kelvin", -274),
        ("kelvin_to_celsius", -1),
    ],
)
def test_values_below_minimum_raise_error(method, value):
    with pytest.raises(ValueError, match="Invalid temperature"):
        getattr(TemperatureConverter(), method)(value)


@pytest.mark.parametrize("value", ["0", None, True])
def test_non_number_raises_error(value):
    with pytest.raises(ValueError, match="Temperature must be a number"):
        TemperatureConverter().kelvin_to_celsius(value)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_nan_and_infinity_raise_error(value):
    with pytest.raises(ValueError, match="Invalid temperature"):
        TemperatureConverter().kelvin_to_celsius(value)


def test_round_trip_celsius_fahrenheit():
    converter = TemperatureConverter()

    fahrenheit = converter.celsius_to_fahrenheit(36.6)

    assert converter.fahrenheit_to_celsius(fahrenheit) == pytest.approx(36.6)
