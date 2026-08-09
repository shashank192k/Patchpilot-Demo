"""Assembling an order from basket lines."""

from dataclasses import dataclass
from decimal import Decimal

from orders.errors import EmptyBasket
from orders.money import to_money
from orders.pricing import add_gst, apply_discount, line_total


@dataclass(frozen=True)
class Line:
    sku: str
    unit_price: Decimal
    quantity: int


@dataclass(frozen=True)
class Order:
    subtotal: Decimal
    discount_applied: str | None
    total: Decimal


def subtotal_of(lines: list[Line]) -> Decimal:
    if not lines:
        raise EmptyBasket("cannot price an empty basket")
    return to_money(sum(line_total(line.unit_price, line.quantity) for line in lines))


def build_order(lines: list[Line], discount_code: str | None = None) -> Order:
    """Price a basket end to end."""
    subtotal = subtotal_of(lines)
    discounted = apply_discount(subtotal, discount_code) if discount_code else subtotal
    return Order(subtotal=subtotal, discount_applied=discount_code, total=add_gst(discounted))
