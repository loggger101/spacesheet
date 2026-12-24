"""Rules the three scripts' own source is held to."""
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


def test_a_printed_location_opens_its_file():
    """`resolve_loc` is the inverse of `loc_path`, in every place a page cites."""
    import verification_sheet as V
    for path in (V.calc_path(), V.derivation_path(), V.cargo_path(), V.PUBLISHED_CSV):
        assert V.same_file(V.resolve_loc(V.loc_path(path)), path)
    assert V.loc_path(V.derivation_path()) == "spacesheet/worked_calculation.py"
    assert V.loc_path(V.calc_path()) == "economicspace/modules/calc.py"


def test_the_register_reads_this_repository():
    """published.csv, the works it names and the keys it answers are all found.

    The `row:` keys name Stage 3 rows, which a checkout that has run nothing
    does not hold; `--self-test` covers them where the tables are.
    """
    import verification_sheet as V
    keys = [k for k in V.published_lines() if not k.startswith("row:")]
    assert keys
    assert V.dead_keys(keys) == []


def test_no_number_typed_into_prose():
    """Every digit in a sentence the document renders is derived, or has a row
    on `TYPED_OK` saying why it cannot rot.  Was economicspace's verify_docs
    check 14."""
    assert W.prose_numbers(str(HERE / "worked_calculation_doc.py")) == []


def test_every_definition_has_a_docstring():
    """Every module, class and function, nested ones included."""
    files = [p.relative_to(HERE).as_posix() for p in HERE.rglob("*.py")
             if ".venv" not in p.parts]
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
