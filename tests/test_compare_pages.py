"""The comparison of pages before and after the split, held to known cases."""

import pytest

from compare_pages import expected, main, strip_volatile

FOOT_BEFORE = ("<p>Generated 2026-12-22 from <code>x.csv</code> at economicspace "
               "commit <code>abc</code>.  Re-run "
               "<code>py campaign/verification_sheet.py</code></p>")
FOOT_AFTER = ("<p>Generated 2026-12-25 from <code>x.csv</code> at spacesheet "
              "commit <code>def with uncommitted edits</code> and economicspace "
              "commit <code>abc</code>.  Re-run "
              "<code>py verification_sheet.py</code></p>")


@pytest.mark.parametrize("old, new", [
    ("campaign/worked_calculation.py:105", "spacesheet/worked_calculation.py:105"),
    ("campaign/verification_sheet.py", "spacesheet/verification_sheet.py"),
    ("campaign/published.csv", "spacesheet/published.csv"),
    ("campaign/stage2/PROVENANCE.md", "spacesheet/frozen/stage2/PROVENANCE.md"),
    ("campaign/stage3, frozen spacecost 0.3.x",
     "spacesheet/frozen/stage3, frozen spacecost 0.3.x"),
    ("campaign/stage3/spacecost-0.23.0/propellants.csv",
     "spacesheet/frozen/stage3/spacecost-0.23.0/propellants.csv"),
    ("campaign/cells/x.csv.gz", "economicspace/campaign/cells/x.csv.gz"),
    ("modules/calc.py:251", "economicspace/modules/calc.py:251"),
    ("asteroid_pipeline/transportation/propellants.csv",
     "economicspace/asteroid_pipeline/transportation/propellants.csv"),
    ("<b>CITATIONS.md</b> section 1", "<b>economicspace/CITATIONS.md</b> section 1"),
    ("CITATIONS.md says outright", "economicspace/CITATIONS.md says outright"),
    ("as CITATIONS.md section 4 lists them", "as spacesheet/CITATIONS.md lists them"),
    ("site-packages/x/modules/calc.py", "site-packages/x/modules/calc.py"),
])
def test_expected_rewrites(old, new):
    """Each written rewrite does what it says, and nothing it does not."""
    assert expected(old) == new


def test_a_changed_number_is_not_hidden():
    """A value that moved survives both the rewrites and the date strip."""
    assert strip_volatile(expected("<td>1.5</td>")) != strip_volatile("<td>1.6</td>")


def test_dates_and_commits_are_not_a_difference():
    """The footer differs only by date, commit and the split's own wording."""
    assert strip_volatile(expected(FOOT_BEFORE)) == strip_volatile(FOOT_AFTER)


def test_a_date_that_is_not_the_build_date_is_kept():
    """A table's own date is data: only the page's build date is dropped."""
    assert strip_volatile("written 2026-12-08") != strip_volatile("written 2026-12-09")


def _pair(tmp_path, before, after):
    """Two folders holding the named pages."""
    for side, pages in (("before", before), ("after", after)):
        (tmp_path / side).mkdir()
        for name, text in pages.items():
            (tmp_path / side / name).write_text(text, encoding="utf-8")
    return [str(tmp_path / "before"), str(tmp_path / "after")]


def test_equal_pages_pass(tmp_path):
    """Two folders equal under the rewrites are equal."""
    assert main(_pair(tmp_path, {"a.html": "campaign/published.csv 1"},
                      {"a.html": "spacesheet/published.csv 1"})) == 0


def test_a_missing_page_fails(tmp_path):
    """A page with no counterpart is a failure, in either direction."""
    assert main(_pair(tmp_path, {"a.html": "1"}, {})) == 1


def test_an_extra_page_fails(tmp_path):
    """A page only the second folder holds is a failure too."""
    assert main(_pair(tmp_path, {"a.html": "1"}, {"a.html": "1", "b.html": "1"})) == 1


def test_two_empty_folders_fail(tmp_path):
    """Nothing compared is not a pass."""
    assert main(_pair(tmp_path, {}, {})) == 1


def test_same_repo_applies_no_rewrites(tmp_path):
    """`--same-repo` holds a path to itself."""
    both = _pair(tmp_path, {"a.html": "modules/calc.py"}, {"a.html": "modules/calc.py"})
    assert main(["--same-repo"] + both) == 0
    assert main(both) == 1


def test_the_tools_own_job_line_is_not_a_path(tmp_path):
    """The line naming the job is capture_pages' own, the same on both sides."""
    job = ' "source": "asteroid_pipeline profitability_catalog.csv",\n'
    refused = "asteroid_pipeline profitability_catalog.csv None\n"
    assert main(_pair(tmp_path,
                      {"a.json": job + ' "x": "modules/calc.py"', "b.refused.txt": refused + "campaign/cells"},
                      {"a.json": job + ' "x": "economicspace/modules/calc.py"',
                       "b.refused.txt": refused + "economicspace/campaign/cells"})) == 0


def test_a_different_job_is_a_difference(tmp_path):
    """The job line is still compared."""
    assert main(_pair(tmp_path, {"a.json": ' "source": "one"\n'}, {"a.json": ' "source": "two"\n'})) == 1
