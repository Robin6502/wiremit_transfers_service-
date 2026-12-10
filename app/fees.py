from decimal import Decimal, ROUND_HALF_UP

MIN_AMOUNT = Decimal("10.00")
MAX_AMOUNT = Decimal("1000.00")
FEE_RATE = Decimal("0.03")
MIN_FEE = Decimal("2.00")
CENT = Decimal("0.01")


def calculate_fee(amount: Decimal) -> Decimal:
    if not (MIN_AMOUNT <= amount <= MAX_AMOUNT):
        raise ValueError("Amount must be between 10 and 1000 USD")
    fee = (amount * FEE_RATE).quantize(CENT, rounding=ROUND_HALF_UP)
    return max(fee, MIN_FEE)


def calculate_total(amount: Decimal) -> Decimal:
    return amount + calculate_fee(amount)