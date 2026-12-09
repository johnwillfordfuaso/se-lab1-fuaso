import pytest

from grades import average


def test_normal_list():
    assert average([80, 90, 100]) == 90


def test_single_grade():
    assert average([75]) == 75


def test_empty_list():
    # Rule for this lab: an empty list returns 0
    assert average([]) == 0


# My own test: decimal grades whose average isn't a whole number.
# Uses pytest.approx because floating-point math can be slightly off.
def test_decimal_grades():
    assert average([85.5, 90.25, 77]) == pytest.approx(84.25)
