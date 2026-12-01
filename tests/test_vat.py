import pytest

from invoicing import vat_for


def test_vat_simple():
    assert vat_for(100) == 20.00


def test_vat_rounds_half_up():
    # 10.125 * 20% = 2.025 -> HMRC rounds half up to 2.03
    assert vat_for(10.125) == 2.03


@pytest.mark.parametrize(
    "net, expected",
    [(0.725, 0.15), (1.525, 0.31), (3.125, 0.63), (7.725, 1.55)],
)
def test_vat_half_penny_always_rounds_up(net, expected):
    # Regression: float round() sent these half-pennies down (e.g. 0.145 -> 0.14).
    assert vat_for(net) == expected
