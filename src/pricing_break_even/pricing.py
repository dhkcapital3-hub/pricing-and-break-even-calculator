"""Pricing and break-even: what a price has to cover, and what it costs
to get it wrong.

The core question for a small business is not "am I profitable?"
but "how many do I have to sell before I am?" This module answers it
for one product, for a product mix, and for the two mistakes founders
make most: raising costs without repricing, and discounting without
counting the extra units the discount has to buy back.
"""

from __future__ import annotations

import math


def _require_positive(name: str, value: float) -> float:
    value = float(value)
    if value <= 0:
        raise ValueError(f"{name} must be above 0, got {value}")
    return value


def break_even(fixed_costs: float, price: float, variable_cost: float) -> dict:
    """Break-even for one product.

    fixed_costs: monthly fixed costs (rent, salaries, software).
    price: selling price per unit. variable_cost: cost per unit.
    """
    fixed = float(fixed_costs)
    price = _require_positive("price", price)
    variable_cost = float(variable_cost)
    if fixed < 0:
        raise ValueError(f"fixed_costs must not be negative, got {fixed}")
    if variable_cost < 0:
        raise ValueError(f"variable_cost must not be negative, got {variable_cost}")
    contribution = round(price - variable_cost, 2)
    cm_ratio = round(contribution / price * 100, 1) if price else 0.0
    markup_pct = round(contribution / variable_cost * 100, 1) if variable_cost else None
    if contribution <= 0:
        return {
            "contribution_per_unit": contribution,
            "contribution_margin_pct": cm_ratio,
            "markup_pct": markup_pct,
            "break_even_units": None,
            "break_even_revenue": None,
        }
    be_units = math.ceil(fixed / contribution)
    return {
        "contribution_per_unit": contribution,
        "contribution_margin_pct": cm_ratio,
        "markup_pct": markup_pct,
        "break_even_units": be_units,
        "break_even_revenue": round(be_units * price, 2),
    }


def margin_of_safety(actual_units: float, break_even_units: float) -> dict:
    """How far sales can fall before the business stops breaking even."""
    actual = float(actual_units)
    be = float(break_even_units)
    units = round(actual - be, 1)
    pct = round(units / actual * 100, 1) if actual else 0.0
    return {"margin_of_safety_units": units, "margin_of_safety_pct": pct}


def price_to_hold_margin(variable_cost: float, margin_pct: float) -> float:
    """The price that keeps a given margin when the cost changes.

    price = variable_cost / (1 - margin). A 40% margin on a $33 cost
    needs a $55 price.
    """
    variable_cost = float(variable_cost)
    margin = float(margin_pct) / 100
    if not 0 <= margin < 1:
        raise ValueError(f"margin_pct must be between 0 and 100, got {margin_pct}")
    return round(variable_cost / (1 - margin), 2)


def price_to_hold_profit(fixed_costs: float, variable_cost: float,
                         units: float, target_profit: float) -> float:
    """The price that keeps a target monthly profit at a given volume."""
    fixed = float(fixed_costs)
    variable_cost = float(variable_cost)
    units = _require_positive("units", units)
    return round((fixed + float(target_profit)) / units + variable_cost, 2)


def discount_impact(price: float, variable_cost: float,
                    discount_pct: float, current_units: float) -> dict:
    """What a discount really costs.

    A 10% discount does not cost 10% of profit — it costs a chunk of
    the contribution margin, and the units needed to earn it back grow
    fast. Returns the discounted price, the new contribution, and how
    many units it takes to hold the same total contribution.
    """
    price = _require_positive("price", price)
    variable_cost = float(variable_cost)
    discount = float(discount_pct)
    if not 0 <= discount < 100:
        raise ValueError(f"discount_pct must be between 0 and 100, got {discount_pct}")
    current = _require_positive("current_units", current_units)
    discounted_price = round(price * (1 - discount / 100), 2)
    new_contribution = round(discounted_price - variable_cost, 2)
    total_contribution = round((price - variable_cost) * current, 2)
    if new_contribution <= 0:
        return {
            "discounted_price": discounted_price,
            "new_contribution_per_unit": new_contribution,
            "total_contribution_now": total_contribution,
            "units_needed": None,
            "extra_units_pct": None,
        }
    exact_needed = total_contribution / new_contribution
    return {
        "discounted_price": discounted_price,
        "new_contribution_per_unit": new_contribution,
        "total_contribution_now": total_contribution,
        "units_needed": math.ceil(exact_needed),
        "extra_units_pct": round((exact_needed / current - 1) * 100, 1),
    }


def cost_rise_impact(fixed_costs: float, price: float,
                     variable_cost: float, rise_pct: float,
                     current_units: float) -> dict:
    """What happens when the variable cost rises and the price does not.

    Returns the new variable cost, the new break-even, and the price
    that would hold today's margin and today's profit at today's volume.
    """
    variable_cost = float(variable_cost)
    rise = float(rise_pct)
    new_vc = round(variable_cost * (1 + rise / 100), 2)
    original = break_even(fixed_costs, price, variable_cost)
    be = break_even(fixed_costs, price, new_vc)
    current_profit = round((price - variable_cost) * float(current_units)
                           - float(fixed_costs), 2)
    return {
        "new_variable_cost": new_vc,
        "new_contribution_per_unit": be["contribution_per_unit"],
        "new_break_even_units": be["break_even_units"],
        "new_break_even_revenue": be["break_even_revenue"],
        "price_to_hold_margin": price_to_hold_margin(
            new_vc, original["contribution_margin_pct"]),
        "price_to_hold_profit": price_to_hold_profit(
            fixed_costs, new_vc, current_units, current_profit),
        "current_profit": current_profit,
    }


def break_even_mix(products: list[dict], fixed_costs: float) -> dict:
    """Break-even for a product mix, by weighted contribution margin.

    Each product is a dict with price, variable_cost, monthly_units.
    The weighted contribution margin ratio is total contribution over
    total revenue; break-even revenue is fixed costs over that ratio.
    """
    fixed = float(fixed_costs)
    if fixed < 0:
        raise ValueError(f"fixed_costs must not be negative, got {fixed}")
    built = []
    total_revenue = 0.0
    total_contribution = 0.0
    for p in products:
        price = _require_positive("price", p["price"])
        variable_cost = float(p["variable_cost"])
        units = float(p["monthly_units"])
        revenue = round(price * units, 2)
        contribution = round((price - variable_cost) * units, 2)
        built.append({
            "product": p["product"],
            "price": price,
            "variable_cost": variable_cost,
            "monthly_units": units,
            "revenue": revenue,
            "contribution": contribution,
        })
        total_revenue += revenue
        total_contribution += contribution
    total_revenue = round(total_revenue, 2)
    total_contribution = round(total_contribution, 2)
    cm_ratio = round(total_contribution / total_revenue * 100, 1) if total_revenue else 0.0
    be_revenue = (round(fixed / (total_contribution / total_revenue), 1)
                  if total_contribution > 0 else None)
    return {
        "products": built,
        "total_revenue": total_revenue,
        "total_contribution": total_contribution,
        "weighted_contribution_margin_pct": cm_ratio,
        "break_even_revenue": be_revenue,
    }


def check_pricing(fixed_costs: float, price: float, variable_cost: float,
                  actual_units: float) -> dict:
    """Check a price for the things a CFO would flag first.

    Facts only — no invented causes. A warning is raised when the price
    is below the variable cost, when break-even sits above current
    sales, or when the contribution margin is under 20%.
    """
    be = break_even(fixed_costs, price, variable_cost)
    warnings = []
    if be["contribution_per_unit"] <= 0:
        warnings.append(
            f"Price ${price:,.2f} is at or below variable cost "
            f"${variable_cost:,.2f} — every sale loses money.")
    elif be["break_even_units"] is not None and be["break_even_units"] > actual_units:
        warnings.append(
            f"Break-even is {be['break_even_units']} units, above current "
            f"sales of {actual_units:,.0f} units.")
    if be["contribution_margin_pct"] < 20:
        warnings.append(
            f"Contribution margin is only {be['contribution_margin_pct']}%.")
    safety = None
    if be["break_even_units"] is not None:
        safety = margin_of_safety(actual_units, be["break_even_units"])
    return {
        "contribution_per_unit": be["contribution_per_unit"],
        "contribution_margin_pct": be["contribution_margin_pct"],
        "break_even_units": be["break_even_units"],
        "break_even_revenue": be["break_even_revenue"],
        "margin_of_safety": safety,
        "warnings": warnings,
    }
