from decimal import ROUND_HALF_UP, Decimal


def to_decimal(value):
    """Exact decimal for a money amount or rate (floats go via their repr)."""
    return value if isinstance(value, Decimal) else Decimal(str(value))


def round_money(value):
    """Round to the penny, half up (HMRC). Returns a float."""
    return float(to_decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
