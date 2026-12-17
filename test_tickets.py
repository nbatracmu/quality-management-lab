import pytest
from tickets import calculate_total

def test_valid_total():
    assert calculate_total(2, 50) == 100

def test_invalid_quantity():
    with pytest.raises(ValueError):
        calculate_total(0, 50)

def test_invalid_price():
    with pytest.raises(ValueError):
        calculate_total(2, -50)
