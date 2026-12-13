import pytest

from app.grade_calculator import GradeCalculator


def test_validate_accepts_boundary_grades():
    assert GradeCalculator().validate([0, 100]) is None


@pytest.mark.parametrize(
    ("grades", "expected"),
    [([0, 100], 50), ([60, 61], 60.5)],
)
def test_average(grades, expected):
    assert GradeCalculator().average(grades) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("grades", "expected"),
    [
        ([90], "A"), ([89], "B"), ([82], "B"), ([81], "C"), ([74], "C"), ([73], "D"),
        ([64], "D"), ([63], "E"), ([60], "E"), ([59], "FX"), ([35], "FX"), ([34], "F"),
    ],
)
def test_ects_scale(grades, expected):
    assert GradeCalculator().ects(grades) == expected


@pytest.mark.parametrize(
    ("grades", "expected"),
    [([59], False), ([60], True), ([59, 60], False)],
)
def test_is_passed(grades, expected):
    assert GradeCalculator().is_passed(grades) is expected


@pytest.mark.parametrize(
    "grades",
    [[], [-1], [101], [1.5], [True], ["90"], None, (90, 80), "90"],
)
def test_validate_rejects_invalid_grades(grades):
    with pytest.raises(ValueError):
        GradeCalculator().validate(grades)


@pytest.mark.parametrize("method", ["average", "ects", "is_passed"])
def test_methods_reject_empty_list(method):
    with pytest.raises(ValueError, match="nonempty list"):
        getattr(GradeCalculator(), method)([])


def test_invalid_grade_message():
    with pytest.raises(ValueError, match="Invalid grade"):
        GradeCalculator().average([50, 101])


def test_average_is_not_rounded_before_ects():
    # середнє 89.5 має дати B, а не A
    assert GradeCalculator().ects([89, 90]) == "B"
