from .money import round_money, to_decimal

VAT_RATE = 0.20


def vat_for(net):
    """VAT due on a net amount, rounded to the penny.

    HMRC rule: round half up (e.g. 2.025 -> 2.03).
    """
    return round_money(to_decimal(net) * to_decimal(VAT_RATE))
