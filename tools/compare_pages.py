"""Hold the pages built before the split to the pages built after it.

The split renames files, so a page's printed paths change and nothing else on
it may.  `REWRITES` is the whole list of what may change, applied to the page
built before; every other byte must match.  Never add a line for a value.

    py tools/compare_pages.py BEFORE AFTER
    py tools/compare_pages.py --same-repo ONE TWO   # no rewrites: a rebuild
"""
import argparse
import os
import re
import sys

# A path starts here only when nothing before it makes it part of a longer one.
_START = r"(?<![\w./\\-])"
REWRITES = tuple((re.compile(pattern), put) for pattern, put in (
    # The footer: one commit becomes two, and the command loses its folder.
    (r" at economicspace commit <code>",
     " at spacesheet commit <code>-</code> and economicspace commit <code>"),
    (r"<code>py campaign/verification_sheet\.py</code>",
     "<code>py verification_sheet.py</code>"),
    # What moved here.
    (_START + r"campaign/(worked_calculation|verification_sheet|published)",
     r"spacesheet/\1"),
    (_START + r"campaign/(stage[23])", r"spacesheet/frozen/\1"),
    (r"as CITATIONS\.md section 4 lists them", "as spacesheet/CITATIONS.md lists them"),
    # What stayed.
    (_START + r"(campaign/|modules/|asteroid_pipeline\b|CITATIONS\.md)",
     r"economicspace/\1"),
))

# The day a page was built and the commits it was built at.
VOLATILE = (
    (re.compile(r"Generated \d{4}-\d\d-\d\d"), "Generated DATE"),
    (re.compile(r"(<td>built</td><td><b>)\d{4}-\d\d-\d\d"), r"\1DATE"),
    (re.compile(r"((?:economicspace|spacesheet) commit <code>)[^<]*"), r"\1COMMIT"),
)


def expected(html):
    """The page built before, as the split should have left it."""
    for pattern, put in REWRITES:
        html = pattern.sub(put, html)
    return html


def expected_file(name, text):
    """`expected`, but for the one line in which capture_pages names the job:
    that is the tool's own, and no script printed it."""
    if name.endswith(".html"):
        return expected(text)
    return "".join(
        line if line.startswith(' "source": ') or (n == 0 and name.endswith(".refused.txt"))
        else expected(line) for n, line in enumerate(text.splitlines(keepends=True)))


def strip_volatile(html):
    """A page without its build date and its commits."""
    for pattern, put in VOLATILE:
        html = pattern.sub(put, html)
    return html


def first_difference(want, got):
    """The first place two pages part, with a little of each around it."""
    at = next((i for i, (a, b) in enumerate(zip(want, got)) if a != b),
              min(len(want), len(got)))
    return at, want[max(0, at - 60):at + 60], got[max(0, at - 60):at + 60]


def read_pages(folder):
    """{name: text} of every file directly in `folder`."""
    out = {}
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if os.path.isfile(path) and name.endswith((".html", ".json", ".refused.txt")):
            with open(path, encoding="utf-8", newline="") as fh:
                out[name] = fh.read()
    return out


def main(argv=None):
    """Compare two folders of pages; 0 only when every page matches."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--same-repo", action="store_true",
                    help="apply no rewrites: both sides came from one repository")
    args = ap.parse_args(argv)
    before, after = read_pages(args.before), read_pages(args.after)
    bad = 0
    for name in sorted(set(before) | set(after)):
        if name not in before or name not in after:
            print("  ! %-28s only in %s" % (name, "before" if name in before else "after"))
            bad += 1
            continue
        want = before[name] if args.same_repo else expected_file(name, before[name])
        want, got = strip_volatile(want), strip_volatile(after[name])
        if want != got:
            at, a, b = first_difference(want, got)
            print("  ! %-28s differs at character %d" % (name, at))
            print(("      want %r" % a).encode("ascii", "replace").decode())
            print(("      got  %r" % b).encode("ascii", "replace").decode())
            bad += 1
    total = len(set(before) | set(after))
    print("  %d file(s) compared, %d equal, %d not" % (total, total - bad, bad))
    if not total:
        print("  *** NOTHING TO COMPARE ***")
    return 1 if bad or not total else 0


if __name__ == "__main__":
    sys.exit(main())
