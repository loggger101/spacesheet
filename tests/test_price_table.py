# -*- coding: utf-8 -*-
"""Which Stage 2 table a row's prices are read from."""

import pytest

import roots  # noqa: F401  (first: it says where the checkout is)
import worked_calculation as w


@pytest.mark.parametrize("rows, places", [
    ("name,delivery_destination\niron,geo\nnickel,geo\n", {"geo"}),
    ("name,delivery_destination\niron,geo\niron,leo\n", {"geo", "leo"}),
    ("name,price_usd_per_kg\niron,1.0\n", set()),
], ids=["one place", "the solar system's", "from before the column"])
def test_a_table_says_every_place_it_is_for(tmp_path, rows, places):
    """`priced_for` reads the whole column, not its first row."""
    path = tmp_path / "mineral_value_catalog.csv"
    path.write_text(rows)
    assert w.priced_for(str(path)) == places
