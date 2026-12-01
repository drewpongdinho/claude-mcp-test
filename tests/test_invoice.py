from invoicing import Invoice


def test_invoice_total():
    inv = Invoice("acme")
    inv.add_line("widget", 4, 25.00)  # 100.00 subtotal -> 5% off -> 95.00 net
    assert inv.subtotal() == 100.00


def test_subtotal_rounds_half_up():
    # 3 x 33.335 = 100.005 -> HMRC rounds half up to 100.01
    inv = Invoice("acme", lines=[])
    inv.add_line("widget", 3, 33.335)
    assert inv.subtotal() == 100.01


def test_discount_rounds_half_up():
    # 100.10 x 5% = 5.005 -> HMRC rounds half up to 5.01
    inv = Invoice("acme", lines=[])
    inv.add_line("widget", 1, 100.10)
    assert inv.discount() == 5.01
    assert inv.net() == 95.09
    assert inv.total() == 114.11  # 95.09 + VAT 19.018 -> 19.02
