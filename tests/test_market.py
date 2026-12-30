"""Tests for market.py.

Alan wrote market.py, with VS Code autocomplete.
The tests in this file are AI-written.

Run from the project folder with:  python -m pytest
"""

import pytest

from market import best_reply, demand, monopoly_price, nash_price, profit


def test_equal_split_when_everything_is_equally_attractive():
    # Both prices equal quality (2), so both firms tie with buying nothing.
    assert demand(2.0, 2.0) == pytest.approx(1 / 3)


def test_cheaper_firm_sells_more():
    assert demand(1.5, 2.0) > demand(2.0, 1.5)


def test_raising_my_price_loses_customers():
    assert demand(1.6, 1.5) < demand(1.5, 1.5)


def test_rival_raising_their_price_helps_me():
    assert demand(1.5, 1.6) > demand(1.5, 1.5)


def test_some_customers_buy_nothing():
    assert 0 < demand(1.5, 1.8) + demand(1.8, 1.5) < 1


def test_exact_value_at_unequal_prices():
    # Computed separately from equation (5) with a=2, a0=0, mu=0.25.
    assert demand(1.5, 2.0) == pytest.approx(0.786986, abs=1e-6)


def test_no_profit_when_price_equals_cost():
    # Lots of customers, but nothing earned on each one.
    assert profit(1.0, 2.0) == pytest.approx(0)


def test_selling_below_cost_loses_money():
    assert profit(0.9, 2.0) < 0


def test_profit_uses_margin_not_price():
    # Margin is 2 - 1 = 1 and the share is 1/3.
    assert profit(2.0, 2.0) == pytest.approx(1 / 3)


def test_profit_exact_value_at_unequal_prices():
    # Computed separately from (p - c) * q with c=1.
    assert profit(1.5, 2.0) == pytest.approx(0.393493, abs=1e-6)


def test_best_reply_known_values():
    # Checked separately on a price grid with steps of 0.001.
    assert best_reply(2.0) == pytest.approx(1.687, abs=0.002)
    assert best_reply(1.5) == pytest.approx(1.484, abs=0.002)


def test_best_reply_beats_nearby_prices():
    best = best_reply(1.8)
    assert profit(best, 1.8) > profit(best - 0.05, 1.8)
    assert profit(best, 1.8) > profit(best + 0.05, 1.8)


def test_nash_price_matches_published_value():
    assert nash_price(2.0) == pytest.approx(1.473, abs=0.002)


def test_nash_price_does_not_depend_on_the_start():
    assert nash_price(1.1) == pytest.approx(nash_price(2.0), abs=0.002)


def test_nobody_wants_to_leave_the_nash_price():
    # The best reply to the Nash price is the Nash price itself.
    price = nash_price(2.0)
    assert best_reply(price) == pytest.approx(price)


def test_monopoly_price_maximizes_combined_profit():
    price = monopoly_price()
    team_profit = 2 * profit(price, price)

    assert price > nash_price(2.0)
    assert team_profit > 2 * profit(1.473, 1.473)
    assert team_profit > 2 * profit(1.7, 1.7)


def test_monopoly_price_matches_published_value():
    assert monopoly_price() == pytest.approx(1.925, abs=0.002)
