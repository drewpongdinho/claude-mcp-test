import pytest

from invoicing import discount_rate


@pytest.mark.parametrize(
    "subtotal, expected",
    [(50, 0.0), (99.99, 0.0), (100, 0.05), (250, 0.05), (500, 0.10), (1000, 0.15)],
)
def test_discount_tiers(subtotal, expected):
    assert discount_rate(subtotal) == expected


@pytest.mark.parametrize(
    "subtotal, expected",
    [(99.99, 0.0), (499.99, 0.05), (999.99, 0.10), (1000.01, 0.15)],
)
def test_discount_just_below_and_above_tier_boundaries(subtotal, expected):
    # Regression: tiers are inclusive at the threshold, but only at the threshold.
    assert discount_rate(subtotal) == expected
