"""Deterministic draft commentary for a pricing picture.

The text only repeats numbers the calculator actually produced. It
never invents a reason costs rose or customers left, and it is always
marked for human review before it goes to a board, investor, or lender.
"""

from __future__ import annotations

from .pricing import check_pricing


def draft_pricing_commentary(fixed_costs: float, price: float,
                             variable_cost: float, actual_units: float,
                             discount_pct: float | None = None) -> str:
    """Write a first-draft, one-paragraph summary of the pricing."""
    check = check_pricing(fixed_costs, price, variable_cost, actual_units)
    lines = [
        f"Draft pricing summary: at ${price:,.2f} with variable cost "
        f"${variable_cost:,.2f}, each sale contributes "
        f"${check['contribution_per_unit']:,.2f} "
        f"({check['contribution_margin_pct']}% margin).",
    ]
    if check["break_even_units"] is not None:
        lines.append(
            f"Break-even is {check['break_even_units']} units "
            f"(${check['break_even_revenue']:,.0f} revenue) against "
            f"current sales of {actual_units:,.0f} units.")
    if check["margin_of_safety"] is not None:
        lines.append(
            f"Margin of safety is {check['margin_of_safety']['margin_of_safety_pct']}% "
            f"({check['margin_of_safety']['margin_of_safety_units']:,.0f} units).")
    if check["warnings"]:
        lines.append("Flags: " + " ".join(check["warnings"]))
    lines.append("Human review required before sharing — "
                 "check every cost, price, and sales figure.")
    return " ".join(lines)
