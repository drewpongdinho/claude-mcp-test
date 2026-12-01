from invoicing import Invoice


def test_invoice_total():
    inv = Invoice("acme")
    inv.add_line("widget", 4, 25.00)  # 100.00 subtotal -> 5% off -> 95.00 net
    assert inv.subtotal() == 100.00


def test_invoice_total_at_exact_discount_threshold():
    # Exactly £100 gets the 5% tier: 95.00 net + 19.00 VAT
    inv = Invoice("acme", [])
    inv.add_line("widget", 4, 25.00)
    assert inv.discount() == 5.00
    assert inv.net() == 95.00
    assert inv.total() == 114.00
