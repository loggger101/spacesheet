"""calc 1.52.0's electric stage that flies its own fuel, worked by hand."""
import math
from types import SimpleNamespace

import pytest

import worked_calculation as W

C = {"cfg": SimpleNamespace(return_vehicle_dry_kg=500.0), "tps_frac": 0.0,
     "isru": False}


def ratios(out, ret):
    """The two legs, with no tanks."""
    return {"k_ret": 1.0, "k_out": 1.0, "R_out": out, "R_ret": ret, "t": 0.0}


def one(per_fuel, share):
    """A stage of `per_fuel` kilograms a kilogram of fuel, left or flown home."""
    return lambda loads, _bare: {"mass": per_fuel * loads["m_prop"], "share": share}


def two(rate, drag=1.4):
    """A unit a leg, `rate` kilograms a kilogram of fuel burnt in one time unit;
    `drag` is what `ratios(1.5, 1.4)` launches a kilogram flown home."""
    def size(loads, bare):
        """The time split that weighs least, the return unit's own ride in it."""
        a_out = math.sqrt(loads["ep_out"])
        a_ret = loads["ep_ret"] * math.sqrt(drag / bare)
        out = rate * loads["ep_out"] * (a_out + a_ret) / a_out
        ret = rate * loads["ep_ret"] * (a_out + a_ret) / a_ret
        return {"mass": out + ret, "share": ret / (out + ret)}
    return size


@pytest.mark.parametrize("size", [one(0.3, 0.0), one(0.3, 1.0), two(0.2)])
def test_the_stage_is_what_its_own_fuel_asks_for(size):
    """Aboard, the solved stage gives itself back; the fuel of a bare one does not."""
    ep = W._ep_solved(C, ratios(1.5, 1.4), 300.0, 2000.0, 0.15, size)
    s = ep["solve"]
    again = size(W._flown_loads(C, ratios(1.5, 1.4), 300.0, 2000.0 + s["left"],
                                500.0 + s["home"], 0.15), s["tries"][0]["m_ret"])
    assert again["mass"] == pytest.approx(s["left"] + s["home"], rel=2e-6)
    assert s["tries"][0]["mass"] < 0.95 * ep["mass"]


def test_left_at_the_body_it_is_one_division():
    """fuel = (m + stage) p and stage = r fuel, so stage = r m p / (1 - r p)."""
    ep = W._ep_solved(C, ratios(1.5, 1.0), 0.0, 2000.0, 0.0, one(0.5, 0.0))
    assert ep["mass"] == pytest.approx(0.5 * 2500.0 * 0.5 / (1.0 - 0.25), rel=1e-6)


@pytest.mark.parametrize("size", [one(2.5, 0.0), one(2.5, 1.0), two(2.0)])
def test_a_stage_that_cannot_push_itself_is_no_mission(size):
    """Each kilogram of it asks for more than a kilogram."""
    assert W._ep_solved(C, ratios(1.5, 1.4), 300.0, 2000.0, 0.15, size) is None
