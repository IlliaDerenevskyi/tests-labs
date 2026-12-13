import pytest

from app.password_validator import PasswordValidator


@pytest.mark.parametrize(
    ("password", "expected"),
    [("Abcde1!", False), ("Abcdef1!", True)],
)
def test_has_min_length(password, expected):
    assert PasswordValidator().has_min_length(password) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [("abc", False), ("abC", True)],
)
def test_has_uppercase(password, expected):
    assert PasswordValidator().has_uppercase(password) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [("abc", False), ("ab1", True)],
)
def test_has_digit(password, expected):
    assert PasswordValidator().has_digit(password) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [("abc", False), ("a!", True), ("a_", False)],
)
def test_has_special(password, expected):
    assert PasswordValidator().has_special(password) is expected


def test_is_valid_accepts_correct_password():
    assert PasswordValidator().is_valid("Abcdef1!") is True


@pytest.mark.parametrize(
    "password",
    ["Abcde1!", "abcdef1!", "Abcdefg!", "Abcdef12", ""],
)
def test_is_valid_rejects_password_breaking_one_rule(password):
    assert PasswordValidator().is_valid(password) is False


@pytest.mark.parametrize("password", [None, 12345678, ["Abcdef1!"]])
def test_is_valid_rejects_non_string(password):
    with pytest.raises(TypeError, match="Password must be a string"):
        PasswordValidator().is_valid(password)


def test_has_min_length_boundary_values():
    validator = PasswordValidator()

    assert validator.has_min_length("a" * 7) is False
    assert validator.has_min_length("a" * 8) is True


@pytest.mark.parametrize("char", list("!@#$%&*?"))
def test_all_special_characters_are_accepted(char):
    assert PasswordValidator().has_special("a" + char) is True
