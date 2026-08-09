# Contributing

## Reporting a bug
Open an issue with a minimal reproduction.

## Code style
- Every money value is a `Decimal`. Never a `float` — see `orders/money.py`.
- Public functions carry type annotations.
- Errors raise a subclass of `OrdersError`; never return `None` to signal failure.

## Conduct
Be kind to each other.
