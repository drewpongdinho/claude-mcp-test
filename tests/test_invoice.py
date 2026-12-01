import pytest

from invoicing import Invoice


def test_invoice_total():
    inv = Invoice("acme")
    inv.add_line("widget", 4, 25.00)  # 100.00 subtotal -> 5% off -> 95.00 net
    assert inv.subtotal() == 100.00


@pytest.mark.parametrize(
    "subtotal, net, total",
    [
        (100.00, 95.00, 114.00),     # 5% tier at threshold
        (500.00, 450.00, 540.00),    # 10% tier at threshold
        (1000.00, 850.00, 1020.00),  # 15% tier at threshold
    ],
)
def test_invoice_total_at_tier_threshold(subtotal, net, total):
    # Regression: discount must apply at exactly the threshold, then VAT on net.
    inv = Invoice("acme", lines=[])
    inv.add_line("widget", 1, subtotal)
    assert inv.net() == net
    assert inv.total() == total
