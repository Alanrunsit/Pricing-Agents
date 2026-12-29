"""Tests for market.py. Written by an AI assistant (Claude). Alan writes market.py.

Run from the project folder with:  python -m pytest
"""

import pytest

from market import demand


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
