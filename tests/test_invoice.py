from invoicing import Invoice


def test_invoice_total():
    inv = Invoice("acme")
    inv.add_line("widget", 4, 25.00)  # 100.00 subtotal -> 5% off -> 95.00 net
    assert inv.subtotal() == 100.00


def test_invoice_total_with_discount_and_vat():
    # Pass lines explicitly: Invoice's default lines=[] is shared between instances.
    inv = Invoice("acme", lines=[])
    inv.add_line("widget", 4, 50.65)
    inv.add_line("gadget", 3, 12.99)
    assert inv.subtotal() == 241.57
    assert inv.discount() == 12.08  # 5% of 241.57 = 12.0785
    assert inv.net() == 229.49
    assert inv.total() == 275.39  # VAT 45.898 -> 45.90
