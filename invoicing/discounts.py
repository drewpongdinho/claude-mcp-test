# Volume discounts. Business rule (see pricing policy):
#   £100 or more  ->  5%
#   £500 or more  -> 10%
#   £1000 or more -> 15%
TIERS = [(1000, 0.15), (500, 0.10), (100, 0.05)]


def discount_rate(subtotal):
    for threshold, rate in TIERS:
        if subtotal >= threshold:
            return rate
    return 0.0
