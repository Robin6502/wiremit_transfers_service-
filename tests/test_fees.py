from decimal import Decimal
import pytest
from app.fees import calculate_fee, calculate_total


@pytest.mark.parametrize("amount, expected_fee", [
    ("10.00", "2.00"),      # minimum amount, minimum fee
    ("50.00", "2.00"),      # 3% = 1.50, so min fee applies
    ("66.67", "2.00"),      # 3% = 2.0001, rounds to 2.00
    ("66.68", "2.00"),      # 3% = 2.0004, rounds to 2.00
    ("66.84", "2.01"),   # <- new: first amount where 3% beats the minimum
    ("100.00", "3.00"),
    ("1000.00", "30.00"),   # maximum amount
])
def test_fee_values(amount, expected_fee):
    assert calculate_fee(Decimal(amount)) == Decimal(expected_fee)


@pytest.mark.parametrize("amount", ["9.99", "0", "-5", "1000.01"])
def test_out_of_range_rejected(amount):
    with pytest.raises(ValueError):
        calculate_fee(Decimal(amount))


def test_total_is_amount_plus_fee():
    assert calculate_total(Decimal("100.00")) == Decimal("103.00")