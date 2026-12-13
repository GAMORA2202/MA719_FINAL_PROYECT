
from helpers import calculate_difference, classify_weight


def test_difference_positive():
    assert calculate_difference(4500, 3800) == 700


def test_classify_exact_boundary():
    assert classify_weight(4500) == "Heavy"


def test_classify_below_boundary():
    assert classify_weight(4499) == "Standard"
