"""Pricing rules."""

from decimal import Decimal

from orders.errors import EmptyBasket, UnknownDiscount
from orders.money import to_money

#: Discount code -> percentage off, as a whole number.
DISCOUNTS: dict[str, int] = {
    "WELCOME10": 10,
    "DIWALI25": 25,
    "STAFF50": 50,
}

GST_RATE = Decimal("0.18")


def line_total(unit_price: Decimal, quantity: int) -> Decimal:
    """Total for one basket line."""
    if quantity < 1:
        raise EmptyBasket("a line needs at least one unit")
    return to_money(unit_price * quantity)


def apply_discount(subtotal: Decimal, code: str) -> Decimal:
    """Apply a named discount code to a subtotal."""
    if code not in DISCOUNTS:
        raise UnknownDiscount(f"unknown discount code: {code}")
    percent = DISCOUNTS[code]
    factor = (Decimal(100) - Decimal(percent)) / Decimal(100)
    return to_money(subtotal * factor)


def add_gst(amount: Decimal) -> Decimal:
    """Add GST to a pre-tax amount."""
    return to_money(amount * (Decimal(1) + GST_RATE))


def cheapest_line(lines: list[Decimal]) -> Decimal:
    """The lowest line total in a basket."""
    if not lines:
        raise EmptyBasket("no lines to compare")
    lowest = lines[0]
    for line in lines[1:]:
        if line < lowest:
            lowest = line
    return lowest
