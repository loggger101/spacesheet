"""Where everything is, decided once, and how a path prints.

This repository holds the worksheet, `published.csv` and the frozen tables.
The model, its inputs and the archived runs are an economicspace checkout,
named by `--economicspace PATH`, else the ECONOMICSPACE_DIR environment
variable, else the folder `economicspace` beside this one.  The first one
given decides, right or wrong: a wrong path stops rather than quietly reading
another checkout.

Import this before spacecost, spacevalue or samebytes.  Importing `master` or
`ui_meta` from the checkout holds each package to the tag that checkout pins,
so this repository pins none of its own.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(HERE, "frozen")

# The newest calc release this worksheet has been checked against.  Raise it
# only when `verification_sheet.py --check` is clean, in every other respect,
# on a row that release wrote.
DERIVES_CALC = "1.50.0"

_FLAG = "--economicspace"
_ENV = "ECONOMICSPACE_DIR"


def find_model(argv, env, here):
    """The economicspace checkout to read, as an absolute path, or exit."""
    given = [argv[n + 1] if n + 1 < len(argv) else ""
             for n, word in enumerate(argv) if word == _FLAG]
    given += [word[len(_FLAG) + 1:] for word in argv
              if word.startswith(_FLAG + "=")]
    if given:
        path, how = given[-1], _FLAG
    elif env.get(_ENV):
        path, how = env[_ENV], _ENV
    else:
        path, how = os.path.join(here, os.pardir, "economicspace"), "the default"
    full = os.path.abspath(path) if path else ""
    if not (full and os.path.isfile(os.path.join(full, "master.py"))
            and os.path.isfile(os.path.join(full, "modules", "calc.py"))):
        sys.exit("no economicspace checkout at %s (from %s): it has no "
                 "master.py and modules/calc.py.\nName one with %s PATH or "
                 "the %s environment variable, or clone it beside this "
                 "repository as `economicspace`."
                 % (full or "an empty path", how, _FLAG, _ENV))
    return full


MODEL = find_model(sys.argv[1:], os.environ, HERE)
RECORDS = os.path.join(MODEL, "campaign")
# For the processes `--sweep` and `--every-winner` start, wherever they run.
os.environ[_ENV] = MODEL
# The model puts `asteroid_pipeline` in the current folder unless told
# otherwise, so started from here it would read, and make, an empty one.
os.environ.setdefault("ASTEROID_PIPELINE_OUTPUT_DIR",
                      os.path.join(MODEL, "asteroid_pipeline"))
for _root in (MODEL, HERE):
    while _root in sys.path:
        sys.path.remove(_root)
    sys.path.insert(0, _root)


def given(path):
    """argparse's type for the flag: the checkout this process already read."""
    if os.path.normcase(os.path.abspath(path)) != os.path.normcase(MODEL):
        raise argparse.ArgumentTypeError(
            "%s was not read; write %s in full" % (path, _FLAG))
    return MODEL


def under(path, base):
    """`path` relative to `base` with forward slashes, or None when outside."""
    path, base = os.path.abspath(path), os.path.abspath(base)
    if os.path.splitdrive(path)[0].lower() != os.path.splitdrive(base)[0].lower():
        return None
    rel = os.path.relpath(path, base).replace(os.sep, "/")
    return None if rel == ".." or rel.startswith("../") else rel


def label(path):
    """`path` as a page prints it, or None when it is in neither repository."""
    for name, base in (("spacesheet", HERE), ("economicspace", MODEL)):
        rel = under(path, base)
        if rel is not None:
            return name if rel == "." else "%s/%s" % (name, rel)
    return None


def resolve(text):
    """The path a printed label names, or None when it is not one of ours."""
    name, _slash, rest = str(text).partition("/")
    base = {"spacesheet": HERE, "economicspace": MODEL}.get(name)
    return None if base is None else os.path.join(base, *rest.split("/"))


def _release(stamp):
    """A calc stamp as a comparable tuple, or None when it does not parse."""
    try:
        return tuple(int(piece) for piece in str(stamp).split("."))
    except ValueError:
        return None


def unchecked(stamp):
    """Why a row at calc `stamp` is not one this worksheet was checked on, or ''."""
    got = _release(stamp)
    if got is None:
        return ("this row's calc version, %s, is not a release, so nothing "
                "says whether this worksheet, checked up to calc %s, covers it"
                % (stamp, DERIVES_CALC))
    if got <= _release(DERIVES_CALC):
        return ""
    return ("calc %s is newer than calc %s, the newest release this worksheet "
            "has been checked against" % (stamp, DERIVES_CALC))


def verdict(wrong, stamp):
    """A check's exit code, saying last when the row is too new to vouch for.

    3 when that is the only complaint and 1 when anything else is wrong, so a
    calc release that changed no equation can be told from one that did.
    """
    late = unchecked(stamp)
    if late:
        print("\n*** NOT CHECKED AT THIS VERSION: %s ***" % late)
    return 1 if wrong else 3 if late else 0
