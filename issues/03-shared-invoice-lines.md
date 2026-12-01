# New invoices contain line items from previous invoices

Support report: when the billing job creates several invoices in one run,
the second customer's invoice also lists the first customer's items.

Steps to reproduce:

```python
from invoicing import Invoice
a = Invoice("acme");  a.add_line("widget", 1, 10.0)
b = Invoice("bobco"); b.add_line("gadget", 1, 5.0)
print(len(b.lines))  # expected 1, got 2
```

There is no test covering this yet.
