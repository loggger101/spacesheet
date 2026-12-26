"""A catalog with its compositions in a table of their own gives a page the same body,
and the page cites each value in the file that has it."""
import csv

import pandas as pd
import pytest

import verification_sheet as V
import worked_calculation as W

STAMPS = {"catalog_date": "2026-12-03", "pipeline_version": "1.13.0"}
KINDS = {
    "S": {"comp_group": "S-complex", "comp_ice_fraction": "0",
          "comp_phases": '{"olivine":0.30000000000000004,"water":0.1}', "comp_notes": 'a, "b"'},
    "Ch": {"comp_group": "C-complex", "comp_ice_fraction": "0.1", "comp_phases": "",
           "comp_notes": ""},
}
BODIES = [("69260", "S"), ("2018 DT", "Ch"), ("169260", "S")]


def write(path, rows):
    """Dicts as a CSV, the way Stage 1's are."""
    with open(path, "w", encoding="utf-8", newline="") as fh:
        out = csv.DictWriter(fh, list(rows[0]), lineterminator="\r\n")
        out.writeheader()
        out.writerows(rows)
    return str(path)


@pytest.fixture
def folders(tmp_path):
    """The same three bodies: one file in `whole`, two in `split`."""
    for name in ("whole", "split"):
        (tmp_path / name).mkdir()
    rows = [{"designation": des, "semi_major_axis_au": "1.0000000000000002", "comp_class": kind,
             **KINDS[kind], **STAMPS} for des, kind in BODIES]
    whole = write(tmp_path / "whole" / "asteroid_catalog.csv", rows)
    small = write(tmp_path / "split" / "asteroid_catalog.csv",
                  [{k: v for k, v in row.items() if k not in KINDS["S"]} for row in rows])
    table = write(tmp_path / "split" / "catalog_composition.csv",
                  [{"comp_class": kind, **told, **STAMPS} for kind, told in KINDS.items()])
    return whole, small, table


@pytest.mark.parametrize("wanted", [["69260"], ["2018 DT"], ["2018 DT", "169260", "69260"]])
def test_the_body_is_the_same(folders, wanted):
    """Every column, type and value: the few lines are parsed as they were."""
    whole, small, _table = folders
    one, two = W.catalog_bodies(wanted, whole), W.catalog_bodies(wanted, small)
    for des in wanted:
        assert set(one[des].index) == set(two[des].index)
        pd.testing.assert_series_equal(one[des], two[des][one[des].index])


def test_which_columns_are_the_classs(folders):
    """None in a whole catalog; in a split one, the table's own."""
    whole, small, table = folders
    assert W.composition_beside(whole) == (None, ())
    path, columns = W.composition_beside(small)
    assert path == table and set(columns) == set(KINDS["S"])


def test_a_whole_catalog_ignores_a_table_beside_it(folders, tmp_path):
    """One left over is another catalog's."""
    whole, _small, _table = folders
    write(tmp_path / "whole" / "catalog_composition.csv", [{"comp_class": "S", "comp_group": "no"}])
    assert W.catalog_bodies(["69260"], whole)["69260"]["comp_group"] == "S-complex"


@pytest.mark.parametrize("rows, says", [
    (None, "missing"),
    ([{"comp_class": "S", **KINDS["S"], **STAMPS}], "Ch"),
    ([{"comp_class": kind, **told, **STAMPS, "catalog_date": "2026-01-01"}
      for kind, told in KINDS.items()], "2026-01-01"),
])
def test_a_body_without_its_composition_stops_the_page(folders, rows, says, tmp_path):
    """The table gone, without the class, or of another day's build."""
    _whole, small, table = folders
    (tmp_path / "split" / "catalog_composition.csv").unlink()
    if rows:
        write(table, rows)
    with pytest.raises(SystemExit, match=says):
        W.catalog_bodies(["2018 DT"], small)


@pytest.mark.parametrize("column, value, home", [
    ("semi_major_axis_au", 1.0000000000000002, ("asteroid_catalog.csv", "2018 DT")),
    ("comp_ice_fraction", 0.1, ("catalog_composition.csv", "Ch")),
])
def test_a_value_is_cited_where_it_is(folders, monkeypatch, column, value, home):
    """And the citation opens: that file has that row, and the value in it."""
    _whole, small, table = folders
    files = {"asteroid_catalog_file": small, "composition_file": table}
    monkeypatch.setattr(V, "_HERE", {"files": files, "rows": {}})
    C = {"files": files, "body": W.catalog_bodies(["2018 DT"], small)["2018 DT"],
         "by_class": W.composition_beside(small)[1]}
    source = V.cite_body(C, column)
    (loc,) = V.parse_locs(source)
    assert loc["file"].endswith(home[0]) and loc["row"] == home[1]
    assert V.origin_problem(source, value) == ""
    assert V.origin_problem(source, value + 1.0)


def test_the_settings_page_says_where_each_table_was_read_from():
    """Both forms, and a whole catalog has no table of compositions to name."""
    split = {"asteroid_catalog_file": "bodies.csv", "composition_file": "classes.csv"}
    assert "classes.csv" in V.file_read_through("composition_file", split)
    whole = {"asteroid_catalog_file": "bodies.csv"}
    assert "the body's own row" in V.file_read_through("composition_file", whole)
    assert "function of the body's orbit" in V.file_read_through("delta_v_segments_file", whole)
    with pytest.raises(AssertionError, match="propellants_file"):
        V.file_read_through("propellants_file", whole)
    with pytest.raises(AssertionError, match="composition_file"):
        V.file_read_through("composition_file", {})
