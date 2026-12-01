from invoicing import Invoice


def test_invoice_total():
    inv = Invoice("acme")
    inv.add_line("widget", 4, 25.00)  # 100.00 subtotal -> 5% off -> 95.00 net
    assert inv.subtotal() == 100.00
