"""Money handling.

Every amount in this service is a Decimal. Floats are banned: 0.1 + 0.2 is not 0.3, and
an accounting system that is wrong by a hundredth of a rupee per order is wrong.
"""

from decimal import ROUND_HALF_UP, Decimal

from orders.errors import InvalidAmount

PAISE = Decimal("0.01")


def to_money(value: str | int | Decimal) -> Decimal:
    """Coerce a value to a rounded Decimal amount."""
    amount = Decimal(str(value))
    if amount < 0:
        raise InvalidAmount(f"amount may not be negative: {amount}")
    return amount.quantize(PAISE, rounding=ROUND_HALF_UP)


def format_money(amount: Decimal) -> str:
    return f"Rs {amount:,.2f}"
