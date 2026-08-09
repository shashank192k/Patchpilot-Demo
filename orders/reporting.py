"""Revenue reporting."""

from decimal import Decimal

from orders.money import to_money
from orders.pricing import add_gst, apply_discount


def gross_revenue(subtotals: list[Decimal]) -> Decimal:
    return to_money(sum(subtotals, Decimal(0)))


def revenue_after_staff_discount(subtotals: list[Decimal]) -> Decimal:
    """What staff orders are worth after their discount."""
    return to_money(sum((apply_discount(s, "STAFF50") for s in subtotals), Decimal(0)))


def taxed_revenue(subtotals: list[Decimal]) -> Decimal:
    return to_money(sum((add_gst(s) for s in subtotals), Decimal(0)))
