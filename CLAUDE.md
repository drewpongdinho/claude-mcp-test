# invoicing

Small billing library: invoice lines -> volume discount -> VAT -> total.

## Commands
- Run tests: `.venv/bin/python -m pytest -q`
- Setup: `python3 -m venv .venv && .venv/bin/pip install pytest`

## Layout
- `invoicing/invoice.py`: `Invoice` and `Line` (subtotal, discount, net, total)
- `invoicing/discounts.py`: volume discount tiers
- `invoicing/vat.py`: VAT at 20%
- `tests/`: pytest, one file per module

## Business rules
- Money is GBP. Round to the penny with **round half up** (HMRC), never Python's `round()` on floats.
- Discount tiers are **inclusive**: £100 or more gets 5%, £500 or more gets 10%, £1000 or more gets 15%.
- VAT is charged on the net amount, after the discount.

## How we work
- Fix bugs **test-first**: write a failing regression test, then the fix.
- Keep fixes minimal. No unrelated refactors.
- Branches are named `fix/<short-name>`. Commit messages reference the issue (`Fixes #3`).
- Never push to `main`. Open a PR instead. CI runs pytest on every PR.
- GitHub work (issues, PRs, CI status) goes through the `github` MCP server.
