"""Pricing and Break-Even Calculator — small, auditable pricing math.

Answer the question every small business has to answer: how many do
I have to sell before I am profitable, and what happens to that number
when costs rise or I discount? Built for fractional CFOs and founders
who set prices on instinct and need the numbers behind the instinct.

No API keys, no network calls, no black box. Every number can be
traced back to its inputs, and every draft summary is marked for
human review before it goes to a board, investor, or lender.
"""

from .commentary import draft_pricing_commentary
from .pricing import (
    break_even,
    break_even_mix,
    check_pricing,
    cost_rise_impact,
    discount_impact,
    margin_of_safety,
    price_to_hold_margin,
    price_to_hold_profit,
)

__all__ = [
    "break_even",
    "break_even_mix",
    "check_pricing",
    "cost_rise_impact",
    "discount_impact",
    "draft_pricing_commentary",
    "margin_of_safety",
    "price_to_hold_margin",
    "price_to_hold_profit",
]

__version__ = "0.1.0"
