from decimal import Decimal

import pytest

from orders.errors import EmptyBasket, UnknownDiscount
from orders.pricing import add_gst, apply_discount, cheapest_line, line_total


def test_line_total_multiplies():
    assert line_total(Decimal("10.00"), 3) == Decimal("30.00")


def test_line_total_rejects_zero_quantity():
    with pytest.raises(EmptyBasket):
        line_total(Decimal("10.00"), 0)


def test_apply_discount_reduces():
    assert apply_discount(Decimal("100.00"), "WELCOME10") == Decimal("90.00")


def test_apply_discount_rejects_unknown_code():
    with pytest.raises(UnknownDiscount):
        apply_discount(Decimal("100.00"), "NOPE")


def test_add_gst():
    assert add_gst(Decimal("100.00")) == Decimal("118.00")


def test_cheapest_line_of_empty_basket_raises():
    with pytest.raises(EmptyBasket):
        cheapest_line([])
