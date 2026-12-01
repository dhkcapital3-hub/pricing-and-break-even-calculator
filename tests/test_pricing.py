"""Tests for pricing-and-break-even-calculator v0.1.0."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pricing_break_even import (
    break_even,
    break_even_mix,
    check_pricing,
    cost_rise_impact,
    discount_impact,
    draft_pricing_commentary,
    margin_of_safety,
    price_to_hold_margin,
    price_to_hold_profit,
)
from pricing_break_even.cli import main

FIXED = 8000
PRICE = 50
VC = 30
UNITS = 500


def test_example_break_even():
    be = break_even(FIXED, PRICE, VC)
    assert be["contribution_per_unit"] == 20.0
    assert be["contribution_margin_pct"] == 40.0
    assert be["markup_pct"] == 66.7
    assert be["break_even_units"] == 400
    assert be["break_even_revenue"] == 20000.0


def test_margin_of_safety_is_20_percent():
    safety = margin_of_safety(UNITS, 400)
    assert safety["margin_of_safety_units"] == 100
    assert safety["margin_of_safety_pct"] == 20.0


def test_cost_rise_10_percent():
    impact = cost_rise_impact(FIXED, PRICE, VC, 10, UNITS)
    assert impact["new_variable_cost"] == 33.0
    assert impact["new_contribution_per_unit"] == 17.0
    assert impact["new_break_even_units"] == 471
    assert impact["price_to_hold_margin"] == 55.0
    assert impact["price_to_hold_profit"] == 53.0
    assert impact["current_profit"] == 2000.0


def test_discount_10_percent_needs_a_third_more_units():
    disc = discount_impact(PRICE, VC, 10, UNITS)
    assert disc["discounted_price"] == 45.0
    assert disc["new_contribution_per_unit"] == 15.0
    assert disc["units_needed"] == 667
    assert disc["extra_units_pct"] == 33.3


def test_price_to_hold_profit_directly():
    assert price_to_hold_profit(FIXED, 33, UNITS, 2000) == 53.0
    assert price_to_hold_margin(33, 40) == 55.0


def test_mix_break_even_revenue():
    mix = break_even_mix([
        {"product": "A", "price": 50, "variable_cost": 30, "monthly_units": 500},
        {"product": "B", "price": 120, "variable_cost": 70, "monthly_units": 100},
    ], FIXED)
    assert mix["total_revenue"] == 37000.0
    assert mix["total_contribution"] == 15000.0
    assert mix["weighted_contribution_margin_pct"] == 40.5
    assert mix["break_even_revenue"] == 19733.3


def test_price_below_variable_cost_is_flagged():
    check = check_pricing(FIXED, 25, VC, UNITS)
    assert check["break_even_units"] is None
    assert any("loses money" in w for w in check["warnings"])


def test_break_even_above_current_sales_is_flagged():
    check = check_pricing(FIXED, PRICE, VC, 300)
    assert check["break_even_units"] == 400
    assert any("above current sales" in w for w in check["warnings"])


def test_commentary_repeats_real_numbers_and_requires_human_review():
    text = draft_pricing_commentary(FIXED, PRICE, VC, UNITS)
    assert "$20.00" in text
    assert "400 units" in text
    assert "20.0%" in text
    assert "Human review required" in text


def test_cli_example_runs():
    assert main(["--example"]) == 0
