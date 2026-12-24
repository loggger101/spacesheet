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
