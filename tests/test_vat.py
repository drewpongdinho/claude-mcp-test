from invoicing import vat_for


def test_vat_simple():
    assert vat_for(100) == 20.00


def test_vat_rounds_half_up():
    # 10.125 * 20% = 2.025 -> HMRC rounds half up to 2.03
    assert vat_for(10.125) == 2.03
