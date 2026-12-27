"""calc 1.52.0's falling price, and what its search leaves on the row."""
import dataclasses
import math

import pytest

import worked_calculation as W


def sold(mix, frac, caps, keys, price):
    """A hold's sale: `raw_sale` on kilograms by phase."""
    phases = [(n, 0.1, price[n]) for n in mix]
    load = {"mix": mix, "loaded": sum(mix.values())}
    return W.raw_sale(load, phases, caps, keys, frac)


@pytest.mark.parametrize("elasticity", [0.3, 0.5, 1.0, 2.0])
def test_the_price_falls_as_the_demand_curve_says(elasticity):
    """Against the same area added up in slices."""
    n = 200000
    slices = sum((1.0 + 3.0 * (i + 0.5) / n) ** (-1.0 / elasticity)
                 for i in range(n)) * 3.0 / n
    assert W.curve_ceilings(1.0, 4.0, elasticity) == pytest.approx(slices, rel=1e-8)


def test_one_market_falls_once_and_the_dearer_phase_goes_first():
    """A second phase goes on from where the first one stopped."""
    got = sold({"poor": 500.0, "rich": 1500.0}, -0.5, {"m": 1000.0},
               {"poor": "m", "rich": "m"}, {"poor": 1.0, "rich": 3.0})
    rich, poor = got["walk"]
    assert (rich["phase"], rich["full"], rich["over"]) == ("rich", 1000.0, 500.0)
    assert (rich["curve"]["start"], rich["curve"]["end"]) == (1.0, 1.5)
    assert (poor["full"], poor["curve"]["start"], poor["curve"]["end"]) == (0.0, 1.5, 2.0)
    # at an elasticity of 0.5 x ceilings add up to 2 - 1/x
    assert got["value"] == pytest.approx(3000.0 * (2 - 1 / 1.5)
                                         + 1000.0 * (1 / 1.5 - 1 / 2.0))
    assert got["surplus"] == 1000.0 and got["unsold"] == 0.0


def test_a_flat_fraction_and_a_wall_are_as_they_were():
    """The two prices an older row sold at."""
    args = ({"a": 1500.0}, {"m": 1000.0}, {"a": "m"}, {"a": 2.0})
    mix, caps, keys, price = args
    assert sold(mix, 0.5, caps, keys, price)["value"] == 2500.0
    wall = sold(mix, 0.0, caps, keys, price)
    assert (wall["value"], wall["unsold"]) == (2000.0, 500.0)


def test_a_market_that_buys_nothing_leaves_the_cargo_unsold():
    """No ceiling to count in, so no price to fall."""
    got = sold({"a": 10.0}, -0.5, {"m": 0.0}, {"a": "m"}, {"a": 2.0})
    assert (got["value"], got["unsold"], got["surplus"]) == (0.0, 10.0, 0.0)


@dataclasses.dataclass
class Cfg:
    """The three settings a row can change."""
    ep_target_thrust_yr: float = 3.0
    return_vehicle_dry_kg: float = 500.0
    reactor_fixed_kg: float = 220.0


def test_the_burn_time_and_the_reactor_come_off_the_row():
    """And a row without them leaves the config alone."""
    cfg = Cfg()
    assert W.searched_settings({}, cfg, "solar") is cfg
    assert W.searched_settings({"ep_burn_limit_yr": 4.24}, cfg,
                               "solar").ep_target_thrust_yr == 4.24
    got = W.searched_settings({"ep_burn_limit_yr": math.nan}, cfg, "fission")
    assert (got.ep_target_thrust_yr, got.return_vehicle_dry_kg) == (3.0, 720.0)
