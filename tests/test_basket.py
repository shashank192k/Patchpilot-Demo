from decimal import Decimal

from orders.basket import Line, build_order


def test_build_order_without_discount():
    order = build_order([Line("A", Decimal("100.00"), 1)])
    assert order.total == Decimal("118.00")


def test_build_order_with_discount():
    order = build_order([Line("A", Decimal("100.00"), 1)], "WELCOME10")
    assert order.total == Decimal("106.20")
