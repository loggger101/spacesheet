"""calc 1.52.0's depots: ships filled by several launches and flown again."""
import dataclasses

import pytest

import worked_calculation as W


@dataclasses.dataclass
class Cfg:
    """The settings the depot's terms read."""
    max_launches_per_ship: int = 8
    programme_launch_years: float = 30.0
    ship_life_yr: float = 30.0
    ship_refit_fraction: float = 0.10
    ship_turnaround_yr: float = 0.5


ORBIT = {"returns_to_earth": False, "needs_lander": False}
ROW = {"launches_per_ship": 3.0, "rigs_in_a_row": 2.0, "ships_built": 4.0}
PRICES = {
    "water": {"gross": 601.0, "terrestrial": 1.0, "utility": 0.6, "route": "used in space"},
    "iron": {"gross": 400.0, "terrestrial": 0.0, "utility": 0.5, "route": "used in space"},
    "gold": {"gross": 9e4, "terrestrial": 9e4, "utility": 0.1, "route": "shipped to Earth"}}


def test_the_ship_was_sized_for_the_try_that_holds_its_launches():
    """The search tries 1, 2, 4 and 8, and a setting between them ends the list."""
    def slots(took, most):
        """The try a row with `took` launches came from."""
        row = {**ROW, "launches_per_ship": took}
        return W.depot_terms(row, Cfg(max_launches_per_ship=most), PRICES, ORBIT)["slots"]
    assert [slots(n, 8) for n in (1.0, 2.0, 3.0, 5.0)] == [1, 2, 4, 8]
    assert slots(5.0, 6) == 6


def test_the_freight_is_read_back_from_the_dearest_reading():
    """A base's own supply can only hold a price down, so the highest is the freight."""
    good = W.depot_terms(ROW, Cfg(), PRICES, ORBIT)["freight"]
    assert (good["name"], good["usd"]) == ("water", pytest.approx(1000.0))
    for arch in ({**ORBIT, "needs_lander": True}, {**ORBIT, "returns_to_earth": True}):
        assert W.depot_terms(ROW, Cfg(), PRICES, arch)["freight"] is None


def test_an_older_row_had_none_of_it():
    """No column, no term: one launch, one rig after another never, no second flight."""
    got = W.depot_terms({"launches_per_ship": float("nan")}, Cfg(), PRICES, ORBIT)
    assert (got["slots"], got["filled"], got["launch_years"], got["freight"]) == (
        1, False, 0.0, None)


def test_launches_are_counted_by_the_kilogram():
    """A ship exactly full needs no launch more than it is sized for."""
    C = {"leo_cap": 400.0, "depot": {"slots": 4}}
    assert [W.launches_for(C, kg) for kg in (1.0, 100.0, 100.1, 400.0, 400.0 + 1e-9)] == [
        1, 1, 2, 4, 4]


def test_a_ship_that_is_back_takes_the_next_launch():
    """Away for two launches, good for three flights: two ships fly six."""
    built, rigs, log = W.ships_in_a_row(6, 6, 2, 3, True)
    assert (built, rigs) == (2, 0)
    assert [entry["ship"] for entry in log] == [1, 2, 1, 2, 1, 2]
    assert W.ships_in_a_row(7, 7, 2, 3, True)[0] == 3       # the first two are worn out


def test_a_new_rig_wants_a_new_ship_where_the_old_one_has_no_room():
    """The rig wears out after three launches."""
    built, rigs, _log = W.ships_in_a_row(6, 3, 1, 9, True)
    assert (built, rigs) == (1, 1)
    built, rigs, _log = W.ships_in_a_row(6, 3, 1, 9, False)
    assert (built, rigs) == (2, 0)


def test_a_makeup_row_reads_the_makeup_and_nothing_else():
    """The body is trimmed by the row, whatever the catalog here also carries."""
    body = W.pd.Series({W.MAKEUP_COL: "{}", W.DETAILED_COL: "{}", W.PHASES_COL: "{}"})
    assert list(W.body_for_run({"full_makeup": True}, body).index) == [W.MAKEUP_COL]
    assert W.MAKEUP_COL not in W.body_for_run({"full_makeup": False}, body)
    assert W.MAKEUP_COL not in W.body_for_run({}, body)
    with pytest.raises(SystemExit, match="full|FULL"):
        W.body_for_run({"full_makeup": "True"}, body.drop(W.MAKEUP_COL))


def test_both_ends_of_a_mineral_are_one_good():
    """At their weighted price, and a mineral with no kind of its own passes through."""
    wh = {"forsterite": 1.0, "fayalite": 3.0}
    got = W.merge_inseparable(
        [("forsterite", 0.3, 10.0), ("water", 0.5, 5.0), ("fayalite", 0.1, 30.0)], wh,
        {"forsterite": "olivine", "fayalite": "olivine"})
    assert [name for name, _f, _v in got] == ["olivine", "water"]
    assert got[0][1:] == (pytest.approx(0.4), pytest.approx(15.0))
    assert wh["olivine"] == pytest.approx(1.5)
