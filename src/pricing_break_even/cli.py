"""Command line: run the example pricing picture and print the summary.

Usage:
    python -m pricing_break_even.cli --example
    python -m pricing_break_even.cli --csv examples/sample_products.csv --fixed-costs 8000
"""

from __future__ import annotations

import argparse
import csv
import json
import sys

from .commentary import draft_pricing_commentary
from .pricing import (
    break_even_mix,
    check_pricing,
    cost_rise_impact,
    discount_impact,
)

EXAMPLE = {"fixed_costs": 8000, "price": 50, "variable_cost": 30,
           "actual_units": 500}


def _example() -> None:
    e = EXAMPLE
    check = check_pricing(e["fixed_costs"], e["price"],
                          e["variable_cost"], e["actual_units"])
    print(f"Pricing: ${e['price']:,.2f} price, "
          f"${e['variable_cost']:,.2f} variable cost, "
          f"${e['fixed_costs']:,.0f} fixed costs/month, "
          f"{e['actual_units']:,.0f} units/month")
    print(f"Contribution: ${check['contribution_per_unit']:,.2f}/unit "
          f"({check['contribution_margin_pct']}% margin)")
    print(f"Break-even: {check['break_even_units']} units "
          f"(${check['break_even_revenue']:,.0f} revenue)")
    print(f"Margin of safety: {check['margin_of_safety']['margin_of_safety_pct']}% "
          f"({check['margin_of_safety']['margin_of_safety_units']:,.0f} units)")

    rise = cost_rise_impact(e["fixed_costs"], e["price"],
                            e["variable_cost"], 10, e["actual_units"])
    print(f"\nIf variable cost rises 10% (to ${rise['new_variable_cost']:,.2f}):")
    print(f"  New break-even: {rise['new_break_even_units']} units")
    print(f"  Price to hold 40% margin: ${rise['price_to_hold_margin']:,.2f}")
    print(f"  Price to hold ${rise['current_profit']:,.0f} profit: "
          f"${rise['price_to_hold_profit']:,.2f}")

    disc = discount_impact(e["price"], e["variable_cost"], 10, e["actual_units"])
    print(f"\nA 10% discount (to ${disc['discounted_price']:,.2f}):")
    print(f"  Contribution falls to ${disc['new_contribution_per_unit']:,.2f}/unit")
    print(f"  Units needed to hold the same profit: {disc['units_needed']} "
          f"(+{disc['extra_units_pct']}%)")

    print("\nChecks")
    print(json.dumps(check, indent=2))
    print("\n" + draft_pricing_commentary(
        e["fixed_costs"], e["price"], e["variable_cost"], e["actual_units"]))


def _from_csv(path: str, fixed_costs: float) -> None:
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    products = [{
        "product": r["product"],
        "price": float(r["price"]),
        "variable_cost": float(r["variable_cost"]),
        "monthly_units": float(r["monthly_units"]),
    } for r in rows]
    mix = break_even_mix(products, fixed_costs)
    for p in mix["products"]:
        print(f"  {p['product']}: ${p['price']:,.2f} price, "
              f"${p['variable_cost']:,.2f} cost, "
              f"{p['monthly_units']:,.0f} units, "
              f"${p['revenue']:,.0f} revenue, "
              f"${p['contribution']:,.0f} contribution")
    print(f"\nTotal revenue: ${mix['total_revenue']:,.0f}")
    print(f"Total contribution: ${mix['total_contribution']:,.0f} "
          f"({mix['weighted_contribution_margin_pct']}% margin)")
    print(f"Break-even revenue: ${mix['break_even_revenue']:,.0f}")


def main(argv=None):
    p = argparse.ArgumentParser(description="Pricing and Break-Even Calculator")
    p.add_argument("--example", action="store_true", help="Run the built-in example")
    p.add_argument("--csv", help="Path to a products CSV "
                   "(product,price,variable_cost,monthly_units)")
    p.add_argument("--fixed-costs", type=float, default=8000,
                   help="Monthly fixed costs (default 8000)")
    args = p.parse_args(argv)
    if args.example:
        _example()
        return 0
    if args.csv:
        _from_csv(args.csv, args.fixed_costs)
        return 0
    p.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
