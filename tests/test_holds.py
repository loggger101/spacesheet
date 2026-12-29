"""calc 1.52.0's hold: as many pieces as the ship has launches, joined in orbit."""
import dataclasses

import worked_calculation as W


@dataclasses.dataclass
class Cfg:
    """The settings the hold reads."""
    max_launches_per_ship: int = 8
    hold_fairing_share: float = 0.25


class Old:
    """The settings of a model from before the hold's."""
    max_launches_per_ship = 1


ORBIT = {"returns_to_earth": False, "needs_lander": False}
ROCKET = {"fairing_volume_m3": 400.0}


def hold(pieces, cfg=None, arch=ORBIT, aero=False, load=1.0):
    """The hold of a row that filled `pieces`; None is a row without the column."""
    row = {"max_payload_kg": load}
    if pieces is not None:
        row["hold_pieces"] = pieces
    return W.hold_terms(row, cfg or Cfg(), arch, aero, ROCKET, 2.0)


def test_the_hold_was_sized_for_the_try_that_holds_its_pieces():
    """1, 2, 4 and 8 are tried, and a setting between them ends the list."""
    assert [hold(n)["most"] for n in (1.0, 2.0, 3.0, 5.0)] == [1, 2, 4, 8]
    assert hold(5.0, Cfg(max_launches_per_ship=6))["most"] == 6
    assert hold(3.0)["usable"] == 400.0


def test_a_load_that_fits_once_concentrated_still_needed_the_larger_hold():
    """It was held to the hold as ore, of which a piece takes 200 tonnes here."""
    assert [hold(1.0, load=t * 1e3)["most"] for t in (199.0, 200.0, 201.0, 500.0)] == [1, 1, 2, 4]
    assert hold(1.0, arch={**ORBIT, "needs_lander": True}, load=5e5)["most"] == 1


def test_a_row_without_the_column_had_one_piece():
    """A quarter of the fairing, from before the share was a setting."""
    got = hold(None, Old())
    assert (got["told"], got["most"], got["usable"]) == (False, 1, 100.0)


def test_pieces_are_counted_by_the_cubic_metre():
    """A piece exactly full needs no second one."""
    C = {"hold": hold(4.0)}
    assert [W.hold_pieces(C, m3) for m3 in (1.0, 100.0, 100.1, 250.0, 400.0)] == [1, 1, 2, 3, 4]
