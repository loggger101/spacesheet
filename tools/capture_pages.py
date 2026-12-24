"""Build both documents for a list of missions, and keep the pages.

    py capture_pages.py --scripts DIR --make-jobs jobs.json [--cover cover.json]
    py capture_pages.py --scripts DIR --jobs jobs.json --out DIR [--workers N]

DIR holds worked_calculation.py, worked_calculation_doc.py and
verification_sheet.py.  A job is an archive's path, from the economicspace
root, and a designation, or null for the archive's best row.  Each runs in its
own process, because a derivation adopts its row's configuration, and leaves

    NNN.sheet.html  the worksheet, before `typeset` cuts its long words
    NNN.doc.html    the narrative document
    NNN.json        which mission it was, what the derivation's check counted,
                    and whether `typeset` ran on the page

or NNN.refused.txt when the script refuses the row.  Any other failure stops
with the traceback, and nothing is written for that job, so running the same
command again builds only what is missing.
"""
import argparse
import contextlib
import io
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor


def scripts(folder):
    """The three scripts, imported from `folder`."""
    sys.path.insert(0, os.path.abspath(folder))
    import verification_sheet as V
    import worked_calculation as W
    import worked_calculation_doc as D
    return W, D, V


def make_jobs(folder, out, cover):
    """The best row of every Stage 4 output on disk, then the missions of `cover`."""
    W, _D, V = scripts(folder)
    jobs = [[os.path.relpath(path, W.ROOT).replace(os.sep, "/"), None]
            for path in V.every_winner_sources()]
    if cover:
        with open(cover, encoding="utf-8") as fh:
            jobs += [list(job) for job in json.load(fh)]
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(jobs, fh, indent=1)
    print("%d jobs" % len(jobs))


def write(path, text):
    """Write whole or not at all."""
    with open(path + ".part", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.replace(path + ".part", path)


def build_one(folder, name, designation, stem):
    """One mission's pages, or the refusal in the script's own words."""
    # Not as a path: the comparison rewrites paths, and this one is the tool's.
    job = " ".join(name.split("/"))
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        W, D, V = scripts(folder)
        try:
            row = W.run_winner(os.path.join(W.ROOT, *name.split("/")), designation)
            out = W.build(row, os.path.basename(name))
            sheet = V.document(out, V.build_sheet(out))
            doc = D.document(out)
        except SystemExit as stop:
            write(stem + ".refused.txt", "%s %s\n%s\n" % (job, designation, stop))
            return
        check = dict(out["check"])
        check["bad"] = [[str(cell) for cell in line] for line in check["bad"]]
        kept = {k: v for k, v in check.items() if isinstance(v, (int, float, str, list))}
        try:
            V.typeset(sheet)
            typeset = "ran"
        except Exception as exc:  # recorded, so a page that stops printing shows
            typeset = "%s: %s" % (type(exc).__name__, exc)
    write(stem + ".sheet.html", sheet)
    write(stem + ".doc.html", doc)
    write(stem + ".json", json.dumps(
        {"source": job, "designation": str(out["designation"]), "check": kept,
         "typeset": typeset}, indent=1, sort_keys=True, default=str) + "\n")


def run_all(args):
    """Every job in its own process; returns the number that failed."""
    with open(args.jobs, encoding="utf-8") as fh:
        jobs = json.load(fh)
    os.makedirs(args.out, exist_ok=True)

    def one(numbered):
        """(number, exit code, what it said) for one job."""
        n, (name, designation) = numbered
        stem = os.path.join(os.path.abspath(args.out), "%03d" % n)
        if os.path.exists(stem + ".json") or os.path.exists(stem + ".refused.txt"):
            return n, name, 0, ""
        done = subprocess.run(
            [sys.executable, os.path.abspath(__file__), "--scripts",
             os.path.abspath(args.scripts), "--one", name, designation or "", stem],
            capture_output=True, text=True, encoding="utf-8", errors="replace")
        return n, name, done.returncode, done.stderr[-3000:]

    failed = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for n, name, code, said in pool.map(one, enumerate(jobs)):
            print("  %03d  %s  %s" % (n, "ok    " if code == 0 else "FAILED", name),
                  flush=True)
            if code:
                failed += 1
                print(said, flush=True)
    print("%d jobs, %d failed" % (len(jobs), failed))
    return failed


def main():
    """See the top of the file."""
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scripts", required=True)
    ap.add_argument("--make-jobs")
    ap.add_argument("--cover")
    ap.add_argument("--jobs")
    ap.add_argument("--out")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--one", nargs=3, help=argparse.SUPPRESS)
    args = ap.parse_args()
    given, sys.argv[1:] = args, []      # the scripts read sys.argv on import
    if given.one:
        build_one(given.scripts, given.one[0], given.one[1] or None, given.one[2])
        return 0
    if given.make_jobs:
        make_jobs(given.scripts, given.make_jobs, given.cover)
        return 0
    if not (given.jobs and given.out):
        ap.error("--jobs and --out go together")
    return 1 if run_all(given) else 0


if __name__ == "__main__":
    sys.exit(main())
