from decimal import Decimal, ROUND_HALF_UP

VAT_RATE = 0.20


def vat_for(net):
    """VAT due on a net amount, rounded to the penny.

    HMRC rule: round half up (e.g. 2.025 -> 2.03).
    """
    vat = Decimal(str(net)) * Decimal(str(VAT_RATE))
    return float(vat.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
