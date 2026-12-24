"""Finding the economicspace checkout, and naming every path from it."""
import argparse
import os
import subprocess
import sys

import pytest

import roots


def fake(folder):
    """A folder that passes for an economicspace checkout."""
    (folder / "modules").mkdir(parents=True)
    (folder / "master.py").write_text("")
    (folder / "modules" / "calc.py").write_text("")
    return folder


def same(a, b):
    """Whether two paths name one place."""
    return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))


def test_flag_beats_env_beats_sibling(tmp_path):
    """The flag, then the environment, then the folder beside this one."""
    flag, env, sibling = (fake(tmp_path / n) for n in ("flag", "env", "economicspace"))
    here = str(tmp_path / "spacesheet")
    given = {"ECONOMICSPACE_DIR": str(env)}
    assert same(roots.find_model(["--economicspace", str(flag)], given, here), flag)
    assert same(roots.find_model(["--economicspace=%s" % flag], given, here), flag)
    assert same(roots.find_model(["--check"], given, here), env)
    assert same(roots.find_model([], {}, here), sibling)


def test_a_wrong_flag_never_falls_through(tmp_path):
    """A named folder that is not economicspace stops, whatever else is valid."""
    env = fake(tmp_path / "env")
    fake(tmp_path / "economicspace")
    bad = tmp_path / "bad"
    bad.mkdir()
    with pytest.raises(SystemExit) as stop:
        roots.find_model(["--economicspace", str(bad)],
                         {"ECONOMICSPACE_DIR": str(env)}, str(tmp_path / "spacesheet"))
    said = str(stop.value)
    assert str(bad) in said
    assert "--economicspace" in said and "ECONOMICSPACE_DIR" in said


def test_a_wrong_env_never_falls_through(tmp_path):
    """Nor does the environment variable hand over to the sibling."""
    fake(tmp_path / "economicspace")
    with pytest.raises(SystemExit):
        roots.find_model([], {"ECONOMICSPACE_DIR": str(tmp_path / "gone")},
                         str(tmp_path / "spacesheet"))


def test_a_flag_with_no_path_stops(tmp_path):
    """`--economicspace` as the last word names nothing, and says so."""
    fake(tmp_path / "economicspace")
    with pytest.raises(SystemExit):
        roots.find_model(["--economicspace"], {}, str(tmp_path / "spacesheet"))


def test_relative_flag_becomes_absolute(tmp_path, monkeypatch):
    """A child process runs somewhere else, so a relative path is resolved here."""
    fake(tmp_path / "es")
    (tmp_path / "work").mkdir()
    monkeypatch.chdir(tmp_path / "work")
    got = roots.find_model(["--economicspace=../es"], {}, str(tmp_path / "spacesheet"))
    assert os.path.isabs(got) and same(got, tmp_path / "es")


def test_children_inherit_the_checkout(tmp_path):
    """A child started elsewhere, told nothing, reads the same checkout."""
    assert os.environ["ECONOMICSPACE_DIR"] == roots.MODEL
    child = subprocess.run(
        [sys.executable, "-c",
         "import sys; sys.path.insert(0, %r); import roots; print(roots.MODEL)"
         % roots.HERE],
        cwd=str(tmp_path), capture_output=True, text=True, check=True)
    assert child.stdout.strip() == roots.MODEL


def test_label_ignores_the_folder_name(monkeypatch, tmp_path):
    """A worktree or a clone under another name still prints as economicspace."""
    monkeypatch.setattr(roots, "MODEL", str(tmp_path / "some-worktree"))
    assert (roots.label(str(tmp_path / "some-worktree" / "modules" / "calc.py"))
            == "economicspace/modules/calc.py")
    monkeypatch.setattr(roots, "HERE", str(tmp_path / "sheet-clone"))
    assert (roots.label(str(tmp_path / "sheet-clone" / "published.csv"))
            == "spacesheet/published.csv")


def test_label_outside_is_none():
    """A sibling with a longer name and another drive are outside, quietly."""
    assert roots.label(roots.MODEL + "-old/modules/calc.py") is None
    other = "Q:/other/calc.py" if os.name == "nt" else "/other/calc.py"
    assert roots.label(other) is None


@pytest.mark.parametrize("path", [
    os.path.join(roots.HERE, "roots.py"),
    os.path.join(roots.FROZEN, "stage3", "PROVENANCE.md"),
    os.path.join(roots.MODEL, "modules", "calc.py"),
])
def test_label_and_resolve_are_inverses(path):
    """A printed label opens the file it was printed for."""
    assert os.path.exists(path)
    assert same(roots.resolve(roots.label(path)), path)


def test_resolve_leaves_other_text_alone():
    """A label of neither repository is not a path here."""
    assert roots.resolve("site-packages/spacecost/delivery.py") is None
    assert roots.resolve("economicspace-old/modules/calc.py") is None


def test_unchecked():
    """A stamp newer than the checked one, or unreadable, is named."""
    assert roots.unchecked(roots.DERIVES_CALC) == ""
    assert roots.unchecked("1.17.7") == ""
    assert roots.unchecked("1.9.0") == ""
    said = roots.unchecked("99.0.0")
    assert "99.0.0" in said and roots.DERIVES_CALC in said
    assert roots.unchecked("?") != ""
    assert roots.unchecked(None) != ""


def test_an_abbreviated_flag_is_refused():
    """argparse accepts `--econ PATH`; the checkout was chosen before it ran."""
    assert roots.given(roots.MODEL) == roots.MODEL
    with pytest.raises(argparse.ArgumentTypeError):
        roots.given(roots.MODEL + "-old")


def test_the_models_own_folder_is_the_checkouts(tmp_path):
    """The model reads and makes `asteroid_pipeline` in the checkout, wherever
    the worksheet was started: by itself it takes the current folder."""
    env = dict(os.environ)
    env.pop("ASTEROID_PIPELINE_OUTPUT_DIR", None)
    done = subprocess.run(
        [sys.executable, "-c",
         "import sys; sys.path.insert(0, %r)\n"
         "import roots, master\n"
         "print('DIR', master.CALC_CONFIG.output_dir)" % roots.HERE],
        cwd=str(tmp_path), env=env, capture_output=True, text=True, encoding="utf-8")
    where = [l[4:] for l in done.stdout.splitlines() if l.startswith("DIR ")]
    assert where and same(where[0], os.path.join(roots.MODEL, "asteroid_pipeline")), done.stderr
    assert os.listdir(str(tmp_path)) == []


def test_a_named_output_folder_stands(tmp_path):
    """ASTEROID_PIPELINE_OUTPUT_DIR, when the caller set it, is the caller's."""
    env = dict(os.environ, ASTEROID_PIPELINE_OUTPUT_DIR=str(tmp_path / "mine"))
    done = subprocess.run(
        [sys.executable, "-c",
         "import sys; sys.path.insert(0, %r)\n"
         "import roots, os; print(os.environ['ASTEROID_PIPELINE_OUTPUT_DIR'])" % roots.HERE],
        cwd=str(tmp_path), env=env, capture_output=True, text=True, encoding="utf-8")
    assert done.stdout.strip() == str(tmp_path / "mine")


def test_a_stamp_that_is_no_release_is_not_called_newer():
    """A row with no version on it is unchecked, but not for being newer."""
    said = roots.unchecked("unknown")
    assert "unknown" in said and "newer" not in said.split(",")[0]


def runs(folder):
    """A folder that passes for a spaceruns checkout."""
    (folder / "history").mkdir(parents=True)
    (folder / "history" / "results.csv").write_text("cell,rc,winner\nx,0,A1\n")
    return folder


def test_records_flag_beats_env_beats_sibling(tmp_path):
    """The same three ways, in the same order, as the economicspace checkout."""
    flag, env, sibling = (runs(tmp_path / n) for n in ("flag", "env", "spaceruns"))
    here = str(tmp_path / "spacesheet")
    given = {"SPACERUNS_DIR": str(env)}
    assert same(roots.find_records(["--records", str(flag)], given, here), flag)
    assert same(roots.find_records(["--records=%s" % flag], given, here), flag)
    assert same(roots.find_records([], given, here), env)
    assert same(roots.find_records([], {}, here), sibling)


@pytest.mark.parametrize("argv, env", [(["--records", "gone"], {}), (["--records"], {}),
                                       ([], {"SPACERUNS_DIR": "gone"})])
def test_wrong_records_never_fall_through(tmp_path, argv, env):
    """A named folder with no ledger stops, though the sibling has one."""
    runs(tmp_path / "spaceruns")
    with pytest.raises(SystemExit) as stop:
        roots.find_records(argv, env, str(tmp_path / "spacesheet"))
    assert "--records" in str(stop.value) and "SPACERUNS_DIR" in str(stop.value)


def test_only_the_sibling_may_be_missing(tmp_path):
    """Most of the worksheet needs no ledger, so none beside it is not an error."""
    assert roots.find_records([], {}, str(tmp_path / "spacesheet")) is None


def test_the_ledger_is_asked_for_by_name(monkeypatch):
    """What needs the ledger stops and says how to name it; what does not goes on."""
    import worked_calculation as W
    monkeypatch.setattr(roots, "LEDGER", "")
    monkeypatch.setattr(W, "LEDGER", "")
    with pytest.raises(SystemExit) as stop:
        W.ledger_rows()
    said = str(stop.value)
    assert "spaceruns" in said and "--records" in said and "SPACERUNS_DIR" in said
    assert isinstance(W.unseen_archives(), list)



@pytest.mark.parametrize("there", [True, False])
def test_archives_nobody_can_place_are_counted_aloud(tmp_path, monkeypatch, capsys, there):
    """A sweep without the ledger scans none of the archives, and says so; with
    no archives nothing is missed and nothing is said."""
    import worked_calculation as W
    (tmp_path / "cells").mkdir()
    for name in ("a.csv.gz", "b.csv.gz") if there else ():
        (tmp_path / "cells" / name).write_bytes(b"")
    monkeypatch.setattr(W, "LEDGER", "")
    monkeypatch.setattr(W, "CAMP", str(tmp_path))
    monkeypatch.setattr(W, "CATALOG", str(tmp_path / "none.csv"))
    for looked in (W.sweep_sources, lambda: W.candidate_sources(W.CATALOG)):
        assert looked() == []
        said = capsys.readouterr().out
        assert ("2 archives" in said and "--records" in said) if there else not said


def test_the_ledger_is_the_records_repositorys(tmp_path):
    """Read by a process told where it is, whatever the checkout still holds."""
    code = "import worked_calculation as W; print([r['cell'] for r in W.ledger_rows()])"
    done = subprocess.run([sys.executable, "-c", code], cwd=roots.HERE, capture_output=True,
                          text=True, env={**os.environ, "PYTHONIOENCODING": "utf-8",
                                          "SPACERUNS_DIR": str(runs(tmp_path / "r"))})
    assert done.stdout.strip().endswith("['x']"), done.stdout + done.stderr


def test_a_checkout_inside_another_keeps_its_own_name(monkeypatch, tmp_path):
    """The nearest repository names a file, whichever of the two holds the other."""
    outer, inner = str(tmp_path), str(tmp_path / "inner")
    for here, model, wanted in ((outer, inner, "economicspace"), (inner, outer, "spacesheet")):
        monkeypatch.setattr(roots, "HERE", here)
        monkeypatch.setattr(roots, "MODEL", model)
        assert roots.label(os.path.join(inner, "a.py")) == wanted + "/a.py"


def test_a_printed_label_may_be_typed_back(monkeypatch, tmp_path):
    """`--catalog` takes what the tools print, and leaves anything else alone."""
    monkeypatch.setattr(roots, "MODEL", str(tmp_path))
    kept = tmp_path / "campaign" / "cells" / "a.csv.gz"
    kept.parent.mkdir(parents=True)
    kept.write_text("")
    assert same(roots.typed("economicspace/campaign/cells/a.csv.gz"), kept)
    assert roots.typed(str(kept)) == str(kept)
    for absent in ("economicspace/campaign/cells/b.csv.gz", "b.csv.gz"):
        assert roots.typed(absent) == absent
