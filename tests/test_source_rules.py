"""Rules the three scripts' own source is held to."""
import os
import pathlib
import re

import pytest
from samebytes import source

import roots
import worked_calculation as W

HERE = pathlib.Path(roots.HERE)
SCRIPTS = ("worked_calculation.py", "worked_calculation_doc.py", "verification_sheet.py")


@pytest.mark.parametrize("name", SCRIPTS)
def test_no_old_locations(name):
    """Nothing still names a moved file by the folder it left."""
    text = (HERE / name).read_text(encoding="utf-8")
    old = re.findall(
        r"campaign/(?:stage[23]|worked_calculation|verification_sheet|published)", text)
    assert old == []


def test_reader_filter_keeps_the_prefix():
    """A path on this machine prints as the repository's own, not a bare tail."""
    import verification_sheet as V
    machine = "C:\\Users\\x\\GitHub\\"
    assert (V.for_a_reader(machine + "economicspace\\modules/calc.py")
            == "economicspace/modules/calc.py")
    assert V.for_a_reader(machine + "spacesheet\\published.csv") == "spacesheet/published.csv"
    assert (V.for_a_reader("spacesheet/frozen/stage3/x.csv")
            == "spacesheet/frozen/stage3/x.csv")
    assert V.for_a_reader("at site-packages/spacemission/calc.py:251.") == "at spacemission/calc.py:251."


def test_a_printed_location_opens_its_file():
    """`resolve_loc` is the inverse of `loc_path`, in every place a page cites."""
    import verification_sheet as V
    for path in (V.calc_path(), V.derivation_path(), V.cargo_path(), V.PUBLISHED_CSV):
        assert V.same_file(V.resolve_loc(V.loc_path(path)), path)
    assert V.loc_path(V.derivation_path()) == "spacesheet/worked_calculation.py"


def test_the_model_is_cited_where_it_is_written():
    """`modules/calc.py` in the checkout, or the package that file hands over to
    since calc moved to spacemission: a constant is read from the file that
    assigns it, never from the adapter."""
    import verification_sheet as V
    model = V.model_module()
    assert V.same_file(V.calc_path(), model.__file__)
    line = V.py_line(V.calc_path(), "G0_M_S2")
    text = pathlib.Path(V.calc_path()).read_text(encoding="utf-8").splitlines()[line - 1]
    name, _equals, value = text.partition("#")[0].partition("=")
    assert name.strip() == "G0_M_S2" and float(value) == model.G0_M_S2


def test_the_register_reads_this_repository():
    """published.csv, the works it names and the keys it answers are all found.

    The `row:` keys name Stage 3 rows, which a checkout that has run nothing
    does not hold; `--self-test` covers them where the tables are.
    """
    import verification_sheet as V
    keys = [k for k in V.published_lines() if not k.startswith("row:")]
    assert keys
    assert V.dead_keys(keys) == []


def test_a_package_in_a_checkouts_own_environment_is_a_package(monkeypatch):
    """`.venv` inside economicspace does not make spacecost economicspace's."""
    import verification_sheet as V
    site = os.path.join(roots.MODEL, ".venv", "Lib", "site-packages")
    monkeypatch.setattr(V, "_PURELIB", site)
    path = os.path.join(site, "spacecost", "tables.py")
    assert V.loc_path(path) == "site-packages/spacecost/tables.py"
    assert V.same_file(V.resolve_loc(V.loc_path(path)), path)


@pytest.mark.parametrize("code, answer", [(0, 0), (3, 0), (1, 1), (2, 1)])
def test_every_winner_does_not_fail_on_a_merely_newer_row(monkeypatch, capsys, code, answer):
    """3 is `roots.verdict`'s for a row nothing is wrong with but its release."""
    import subprocess
    import types
    import verification_sheet as V
    monkeypatch.setattr(V, "every_winner_sources", lambda extra=None: ["a.csv"])
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: types.SimpleNamespace(
        returncode=code, stdout="", stderr=""))
    args = types.SimpleNamespace(max_mining_fraction=None, source=None, workers=1)
    assert V.every_winner(args) == answer
    assert ("1 newer than calc" in capsys.readouterr().out) == (code == 3)


def test_no_number_typed_into_prose():
    """Every digit in a sentence the document renders is derived, or has a row
    on `TYPED_OK` saying why it cannot rot.  Was economicspace's verify_docs
    check 14."""
    assert W.prose_numbers(str(HERE / "worked_calculation_doc.py")) == []


def test_every_definition_has_a_docstring():
    """Every module, class and function, nested ones included."""
    files = [p.relative_to(HERE).as_posix() for p in HERE.rglob("*.py")
             if not {".venv", "venv"} & set(p.parts)]
    assert len(files) > 8
    bad, _checked = source.docstrings(str(HERE), files)
    assert bad == []


def test_a_newer_row_says_so_on_the_page():
    """The notice is roots' sentence in the page's own markup, or nothing."""
    import verification_sheet as V
    assert V.version_notice(roots.DERIVES_CALC) == ""
    said = V.version_notice("99.0.0")
    assert said.startswith("<p class='blurb'>") and said.endswith("</p>")
    assert roots.unchecked("99.0.0") in said


@pytest.mark.parametrize("wrong, stamp, code, printed", [
    (False, roots.DERIVES_CALC, 0, False),
    (False, "99.0.0", 3, True),
    (True, "99.0.0", 1, True),
    (True, roots.DERIVES_CALC, 1, False),
])
def test_checking_a_newer_row_fails_last(capsys, wrong, stamp, code, printed):
    """3 when the version is the only complaint, 1 when anything else is wrong."""
    assert roots.verdict(wrong, stamp) == code
    assert ("NOT CHECKED AT THIS VERSION" in capsys.readouterr().out) is printed


def test_a_newer_row_says_so_in_the_narrative(monkeypatch):
    """The other document carries the same sentence, above its first section."""
    import worked_calculation_doc as D
    monkeypatch.setattr(D, "SECTION_ORDER", [])
    for name in ("s_header", "s_footer", "architecture", "shape_sentence"):
        monkeypatch.setattr(D, name, lambda _: "")
    late = D.document({"designation": "x", "terms": {"stamp": "99.0.0"}})
    known = D.document({"designation": "x", "terms": {"stamp": roots.DERIVES_CALC}})
    assert roots.unchecked("99.0.0") in late
    assert "newest release this worksheet" not in known


def test_a_named_source_is_the_callers_file(tmp_path, monkeypatch):
    """`--source` is read by a child in another folder, so it goes absolute."""
    import verification_sheet as V
    (tmp_path / "run.csv").write_text("x", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert V.every_winner_sources(["run.csv"])[0] == str(tmp_path / "run.csv")
