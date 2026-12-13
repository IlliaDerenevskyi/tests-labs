import pytest

from app.parking_calculator import ParkingCalculator


@pytest.mark.parametrize(
    ("tariff", "expected"),
    [("standard", 30), ("premium", 50)],
)
def test_hourly_rate(tariff, expected):
    assert ParkingCalculator().hourly_rate(tariff) == expected


def test_unknown_tariff_raises_error():
    with pytest.raises(ValueError, match="Unknown tariff"):
        ParkingCalculator().hourly_rate("unknown")


@pytest.mark.parametrize(
    ("minutes", "expected"),
    [(0, 0), (15, 0), (16, 1), (75, 1), (76, 2)],
)
def test_billable_hours(minutes, expected):
    assert ParkingCalculator().billable_hours(minutes) == expected


@pytest.mark.parametrize(
    ("minutes", "tariff", "expected"),
    [(16, "standard", 30), (16, "premium", 50), (1440, "premium", 200)],
)
def test_daily_price(minutes, tariff, expected):
    assert ParkingCalculator().daily_price(minutes, tariff) == expected


@pytest.mark.parametrize(
    ("minutes", "expected"),
    [(0, 0), (15, 0), (16, 30), (75, 30), (76, 60)],
)
def test_calculate_short_stay(minutes, expected):
    assert ParkingCalculator().calculate(minutes, "standard") == expected


@pytest.mark.parametrize("minutes", [-1, 1.5, "30", None])
def test_billable_hours_rejects_invalid_duration(minutes):
    with pytest.raises(ValueError, match="Invalid duration"):
        ParkingCalculator().billable_hours(minutes)


@pytest.mark.parametrize("minutes", [1441, -1, 1.5, "30"])
def test_daily_price_rejects_invalid_duration(minutes):
    with pytest.raises(ValueError, match="Invalid daily duration"):
        ParkingCalculator().daily_price(minutes)


def test_daily_price_unknown_tariff_raises_error():
    with pytest.raises(ValueError, match="Unknown tariff"):
        ParkingCalculator().daily_price(60, "vip")


@pytest.mark.parametrize(
    ("minutes", "expected"),
    [(1440, 200), (1455, 200), (1456, 230), (2880, 400)],
)
def test_calculate_several_days(minutes, expected):
    assert ParkingCalculator().calculate(minutes, "standard") == expected


@pytest.mark.parametrize(
    ("minutes", "tariff"),
    [(-1, "standard"), (1.5, "standard"), (0, "unknown"), (60, "unknown")],
)
def test_calculate_rejects_invalid_data(minutes, tariff):
    with pytest.raises(ValueError):
        ParkingCalculator().calculate(minutes, tariff)


def test_calculate_premium_default_tariff_is_standard():
    calculator = ParkingCalculator()

    assert calculator.calculate(16) == calculator.calculate(16, "standard") == 30
    assert calculator.calculate(16, "premium") == 50
