"""Error types.

Every failure in this package raises one of these. Returning None to signal failure is
the thing this module exists to prevent.
"""


class OrdersError(Exception):
    """Base class for every error raised by this package."""


class InvalidAmount(OrdersError):
    """A monetary amount was negative or otherwise unusable."""


class UnknownDiscount(OrdersError):
    """A discount code was not recognised."""


class EmptyBasket(OrdersError):
    """An operation needs at least one line item."""
