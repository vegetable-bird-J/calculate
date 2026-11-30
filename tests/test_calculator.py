
import pytest

from core import calculate


def test_add():
    assert calculate(10, 20, "+") == 30


def test_subtract():
    assert calculate(10, 20, "-") == -10


def test_multiply():
    assert calculate(10, 20, "*") == 200


def test_divide():
    assert calculate(10, 20, "/") == 0.5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        calculate(10, 0, "/")


def test_invalid_operator():
    with pytest.raises(ValueError):
        calculate(10, 20, "%")
