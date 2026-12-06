from invoicing import vat_for


def test_vat_simple():
    assert vat_for(100) == 20.00


def test_vat_rounds_half_up():
    # 10.125 * 20% = 2.025 -> HMRC rounds half up to 2.03
    assert vat_for(10.125) == 2.03


def test_vat_half_penny_on_small_amount_rounds_up():
    # 0.025 * 20% = 0.005 -> 0.01
    assert vat_for(0.025) == 0.01


def test_vat_rounds_up_to_whole_pound():
    # 99.99 * 20% = 19.998 -> 20.00
    assert vat_for(99.99) == 20.00


def test_vat_below_half_rounds_down():
    # 10.124 * 20% = 2.0248 -> 2.02
    assert vat_for(10.124) == 2.02
