# Pricing and Break-Even Calculator

[![Tests](https://github.com/dhkcapital3-hub/pricing-and-break-even-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/dhkcapital3-hub/pricing-and-break-even-calculator/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](pyproject.toml)

Small, auditable pricing math for startups and fractional CFOs.

No API keys. No network calls. No black box. Every number can be
traced back to its inputs, and every draft summary is marked
for human review before it goes to a board, investor, or lender.

Built by Diana Kwon.

## Who it's for

The founder or fractional CFO who sets prices on instinct and needs
the numbers behind the instinct — before a discount or a cost rise
quietly eats the margin.

## What it does

- **Break-even** — contribution per unit, contribution margin %,
  markup %, break-even units and revenue, and margin of safety.
- **Cost-rise impact** — when the variable cost rises 10% and the
  price does not, the new break-even, and the price that would hold
  today's margin and today's profit.
- **Discount impact** — a 10% discount does not cost 10% of profit.
  It shows the new contribution and how many more units it takes to
  earn the same total back.
- **Product mix** — weighted contribution margin and break-even
  revenue across several products.
- **Draft pricing commentary** — deterministic first-draft text with
  the exact numbers filled in. It never invents a reason costs rose
  or customers left.

## Install

```bash
pip install git+https://github.com/dhkcapital3-hub/pricing-and-break-even-calculator.git
```

Or from source:

```bash
git clone https://github.com/dhkcapital3-hub/pricing-and-break-even-calculator.git
cd pricing-and-break-even-calculator
pip install -e ".[dev]"
```

## Quick start

```bash
python -m pricing_break_even.cli --example
```

Or with your own product list (`product,price,variable_cost,monthly_units`):

```bash
python -m pricing_break_even.cli --csv examples/sample_products.csv --fixed-costs 8000
```

The example: $50 price, $30 variable cost, $8,000 fixed costs a
month, 500 units sold. Each sale contributes $20 (40% margin), so
break-even is 400 units ($20,000 revenue) and the margin of safety
is 20%. If the variable cost rises 10% to $33, break-even climbs to
471 units — the price would have to be $55 to hold the 40% margin,
or $53 to hold the same $2,000 profit. And a 10% discount, to $45,
would need 667 units — a third more sales — to earn the same money
back.

In Python:

```python
from pricing_break_even import break_even

be = break_even(fixed_costs=8000, price=50, variable_cost=30)
print(be["break_even_units"])  # 400
print(be["break_even_revenue"])  # 20000.0
```

## Tests

```bash
python -m pytest tests -q
```

Tests also run automatically on every push via GitHub Actions.

## Companion tools

[ai-cfo-toolkit](https://github.com/dhkcapital3-hub/ai-cfo-toolkit)
— the monthly close: budget vs actual variance, bear/base/bull
forecasts, cash runway, and a one-page monthly CFO pack.

[annual-budget-builder](https://github.com/dhkcapital3-hub/annual-budget-builder)
— turn last year's actuals into next year's monthly budget: growth
per line, seasonality phasing, quarterly totals, and a draft summary.

[cash-flow-forecaster](https://github.com/dhkcapital3-hub/cash-flow-forecaster)
— the 13-week cash view: weekly receipts and payments, rolling
ending cash, and the week the cash goes negative.

[accounts-receivable-tracker](https://github.com/dhkcapital3-hub/accounts-receivable-tracker)
— who owes what, how late it is, and who to call first: aging
buckets, DSO, and a ranked collections chase list.

## Status

v0.1.0 — early, focused, and intentionally small. The next steps
are real-world use: try it on your real prices, file issues for the
margin rules and discount policies your business actually needs,
and tell us what the calculator is missing.

## License

MIT — see `LICENSE`.
