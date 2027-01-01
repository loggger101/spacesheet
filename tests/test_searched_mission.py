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


@dataclasses.dataclass
class Lander(Cfg):
    """And what a landing reads."""
    delivery_destination: str = "lunar_surface"
    return_structure_frac_of_payload: float = 0.15
    heat_shield_frac_of_payload: float = 0.15
    mars_landed_fraction: float = 0.30
    mars_entry_system_usd_per_kg: float = 49976.0


FUEL = {"name": W.LANDING_PROPELLANT, "isp_vac_s": 321.0, "cost_usd_per_kg": 250.0,
        "tank_kg_per_L": 0.025, "density_kg_per_L": 1.25}


def landing(cfg, aero, kg=1.0):
    """The derivation's landing stage, on one row of a table."""
    import pandas as pd
    return W.landing_stage({"landing_stage_kg": kg}, cfg, aero, pd.DataFrame([FUEL]),
                           lambda _row: 6000.0)


def test_a_moon_lander_carries_the_fuel_of_its_descent():
    """The rocket equation, on what it sets down."""
    stage = landing(Lander(), False)
    down = 500.0 + 1.15 * 20000.0
    fuel = (stage["fixed"] + stage["per"] * 20000.0) / (1.0 + 0.02)
    assert (321.0 * W.G0 * math.log((down + fuel) / down)
            == pytest.approx(1000.0 * W.DV_LUNAR_DESCENT))
    assert stage["usd"] == pytest.approx((250.0 + 0.02 * 6000.0) / 1.02)
    assert stage["leg"] == "ret_lunar_orbit_prop"
    assert (W.DV_NRHO_TO_LLO + W.DV_LUNAR_DESCENT) == W.DV_NRHO_TO_LUNAR_SURFACE


def test_mars_throws_away_seven_tenths_of_what_enters():
    """And lands on fuel only where that share is turned off."""
    stage = landing(Lander(delivery_destination="mars_surface"), True)
    assert 1.0 / ((1.15 + stage["per"]) * 1.15) == pytest.approx(0.30)
    assert (stage["fixed"], stage["leg"]) == (0.0, "ret_mars_entry_aero")
    light = landing(Lander(delivery_destination="mars_surface",
                           mars_landed_fraction=0.0), True)
    assert (light["dv"], light["leg"]) == (0.8, "ret_mars_entry_aero")
    airless = landing(Lander(delivery_destination="mars_surface"), False)
    assert (airless["dv"], airless["leg"]) == (4.1, "ret_mars_low_orbit_prop")


@pytest.mark.parametrize("kg", [None, math.nan, 0.0])
def test_a_row_that_landed_on_its_cruise_engine_has_no_stage(kg):
    """An older row, a depot, or the switch turned off."""
    assert landing(Lander(), False, kg) is None
