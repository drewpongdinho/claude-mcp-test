import pytest

from invoicing import vat_for


def test_vat_simple():
    assert vat_for(100) == 20.00


def test_vat_rounds_half_up():
    # 10.125 * 20% = 2.025 -> HMRC rounds half up to 2.03
    assert vat_for(10.125) == 2.03


@pytest.mark.parametrize(
    "net, expected",
    [
        (0.625, 0.13),  # 0.125 -> 0.13; float round() gave 0.12
        (5.375, 1.08),  # 1.075 -> 1.08; float round() gave 1.07
        (2.675, 0.54),  # 0.535 -> 0.54
        (0.1 + 0.2, 0.06),  # long float repr 0.30000000000000004
        (0.125, 0.03),  # 0.025 -> 0.03
    ],
)
def test_vat_half_up_float_edge_cases(net, expected):
    assert vat_for(net) == expected
