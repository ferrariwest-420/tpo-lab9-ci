"""Parameterized unit tests: normal values, boundaries and exceptions."""

import pytest

from calculator import Calculator


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5), (0, 0, 0), (0, 7, 7), (-2, -3, -5),
    (-2, 3, 1), (2, -2, 0), (1.5, 2.25, 3.75),
    (0.1, 0.2, 0.3), (10**12, 1, 10**12 + 1),
])
def test_add(a, b, expected):
    actual = Calculator.add(a, b)
    if isinstance(expected, int):
        assert actual == expected
    else:
        assert actual == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (6, 3, 2), (7, 2, 3.5), (0, 5, 0), (-6, 3, -2),
    (6, -3, -2), (-6, -3, 2), (1, 3, 1 / 3),
    (0.3, 0.1, 3), (5, 1, 5), (1, 10**6, 0.000001),
])
def test_divide(a, b, expected):
    assert Calculator.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b", [
    (5, 0), (0, 0), (-5, 0), (1.5, 0.0), (5, -0.0),
])
def test_divide_by_zero(a, b):
    with pytest.raises(ZeroDivisionError,
                       match="^Division by zero is not allowed$"):
        Calculator.divide(a, b)


@pytest.mark.parametrize("n,expected", [
    (-7, False), (-1, False), (0, False), (1, False),
    (2, True), (3, True), (4, False), (5, True),
    (9, False), (15, False), (25, False), (49, False),
    (97, True), (121, False), (997, True), (1024, False),
])
def test_is_prime_number(n, expected):
    assert Calculator.is_prime_number(n) is expected


@pytest.mark.parametrize("n", [2.0, 2.5, "7", None, True, False])
def test_is_prime_number_invalid_type(n):
    with pytest.raises(TypeError, match="^n must be an integer$"):
        Calculator.is_prime_number(n)
