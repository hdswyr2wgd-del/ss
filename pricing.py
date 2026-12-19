"""Pricing helpers."""


def final_price(price, is_member):
    """Return the final price in yuan.

    Regular users pay the full price; members get a 10% discount.
    The result is not rounded.
    """
    if is_member:
        return price * 9 / 10
    return price
