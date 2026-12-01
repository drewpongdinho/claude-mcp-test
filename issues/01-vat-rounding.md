# VAT is a penny short on some invoices

Finance spotted invoices where VAT is 1p lower than HMRC expects.

Example: net £10.125 should give VAT £2.03 (round half up) but we charge £2.02.

`tests/test_vat.py::test_vat_rounds_half_up` reproduces it.
