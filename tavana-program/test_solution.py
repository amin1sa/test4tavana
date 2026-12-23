import pytest

from solution import add


def test_add_positive_integers():
    assert add(3, 4) == 7


def test_add_negative_number():
    assert add(-8, 3) == -5


def test_add_zero():
    assert add(0, 0) == 0


def test_add_integer_and_float():
    assert add(2, 0.5) == 2.5


def test_reject_text():
    with pytest.raises(TypeError):
        add(2, "3")
