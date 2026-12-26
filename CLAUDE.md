# CLAUDE.md: working in this repo

This repository derives one economicspace mission from the equations and holds
it to the row the model wrote. README.md says what it does and how to run it.
"master v1.x" and "calc 1.x" below are economicspace's releases, and its
`versions.md` has the long form of each.

| file | is the authority for |
|---|---|
| `README.md` | what each script does and what its checks hold |
| `CITATIONS.md` | the published works a page names; the model's own constants are cited in spacemission's, and the data it reads in economicspace's |
| `published.csv` | the nearest published figure for each quantity |
| `roots.py` | where the checkout is, how a path prints, the calc release checked against |
| `frozen/*/PROVENANCE.md` | corrections to a frozen row, never made in the CSV's bytes |

## Before you change anything

- **Nothing here may write to the checkout.** Paths come from `roots`:
  `MODEL`, `RECORDS`, `LEDGER` and `FROZEN`, never a path built from `__file__` or the
  current folder.
- **`import roots` comes first**, and `ui_meta` and `master` before spacecost,
  spacevalue or samebytes: importing them holds each package to the tag that
  checkout pins. No package is pinned here.
- **`frozen/` is history.** The tables are what old runs read. Never refresh or
  reformat them; a correction to a row's provenance goes in `PROVENANCE.md`.
- **A constant cited by line moves with its line.** The page finds the line
  each time, so nothing breaks, but a page built before and after an edit to
  `worked_calculation.py` differs wherever one is cited.
- **Before and after any change that should not move a page**, build the pages
  with `tools/capture_pages.py` and compare them with `tools/compare_pages.py
  --same-repo`.
- **Reading an archive downloads it.** economicspace's `campaign/cells/` is
  tens of gigabytes and online-only on a synced machine. Name one file with
  `--catalog`; run `--every-winner` or `--sweep` only where they are on disk.
- Tests: `py -m pytest -q`, with economicspace beside this folder or
  `ECONOMICSPACE_DIR` set. They read no catalog.

## With an economicspace release

- **Before a calc change merges there**, run `py verification_sheet.py --check`
  here against that branch, on a row it wrote. If the change moved an equation,
  its change here is ready first and merges just after.
- **Raise `DERIVES_CALC` in `roots.py`** only when `--check` is clean in every
  other respect (exit 3) on a row the new release wrote. Until then pages say
  they are unchecked.
- **Before a repin of either package or of the price release there**, add the
  day the new one came into force to `PRICE_RELEASE_IN_FORCE` or
  `TRANSPORT_STAMP_IN_FORCE` in `worked_calculation.py`; an unlisted one is
  refused. A spacecost repin that moves a table also needs the outgoing Stage 3
  set frozen as `frozen/stage3/spacecost-<version>/`, or the rows that read it
  can no longer be derived.
- **What is read from there is on a list there**: `WORKSHEET_READS` in its
  `verify_docs.py`, which its check 18 resolves. `tests/test_contract.py` holds
  the list to what the scripts read, both ways. A new name is added there, and
  merged, first.
- **The model may be a package there** (spacemission), in several files. Take
  them from `model_files()`, `calc_path()` and `cargo_path()`, never from
  `modules/calc.py`, which may only hand over to it; `model_constant()` says
  which file assigns a constant.

## The derivation and the worksheet

`worked_calculation.py` re-derives every figure of one archived
mission from the equations and compares 88+ quantities with its row.
`verification_sheet.py` renders the same derivation as a
pen-and-paper worksheet and `--check` re-evaluates every printed substitution.

- **The stage that burns on the way home flies home** (calc 1.47.0,
  derived since master v1.99.10): the shared stage whole or the return unit
  of two, solved inside the return dry mass and out of the hardware, and
  every later solve and repair carries it there. It and the entry-speed
  shield are settled off the row by their compared columns
  (`ep_return_unit_kg`, `tps_frac`). Write a power as calc does, `m ve ve`,
  a square `v * v`, and a running `+=` where the model keeps one: each was a
  last bit the gap hid.
- **Derive from what the run read, as it read it** (master v1.99.13): the
  catalog body parsed by Stage 4's plain `read_csv` (`read_exact` is for the
  archived row), its `estimated_mass_kg` and not the sphere, a raw hold as
  payload times blend, and a sale no ceiling binds reported whole, as calc's
  fast path reports it. Each was a last bit, and each a step the page showed.
  A choice the search makes (the apsis, under `offer_both_apsides`) is read
  off the row; a rule reproduces it only when the search did not price both.
- **A repair is one link of a chain** (master v1.99.15): each solve that
  breaks a ceiling is solved again under it, and that solve can break
  another, so the page works out every link (`repair_chain`) in the model's
  order, and shows what a search choice beat (the loads tried under the body
  budget, both relaxed re-solves). A repair inside a re-solve carries no
  relax rule, as calc's `_solved_under` passes none.
- **The row decides the run, never this process.** Destination, ore state,
  market tier, depletion cap, prices, Stage 2 epoch and Stage 3 tables are read
  off the row or the file it came from (`run_setting`, `dials_in_force`,
  `run_could_read`, `transport_tables_for`); the live config is the last
  resort. Do not add `preflight()`: it would refuse the archives this exists
  to read. Every path that picks a row goes through `run_winner`, which
  attaches the file's provenance; a shortcut returning a bare row silently
  falls back to the live config.
- A run cannot read a file written after it ended: `run_could_read` compares
  dates. The catalog build it did read is kept: each
  `asteroid_pipeline/_inputs_backup_<date>*` holds the build in force until
  that date (`run_catalog`, `catalog_builds`), so never delete one; a
  release's parquet there is trusted only at its manifest's sha256, and a split
  catalog needs its `catalog_composition.csv` beside it.
- A split catalog is joined as **text**, before `read_csv` (`_whole_lines`): a
  join of parsed frames types a column from the table's few rows and not from the
  body's, and a page would differ from the whole catalog's in how it prints.
  `C["by_class"]` says which columns a page cites in the table.
- When the model reads a dial on the **config** and the derivation on
  the **row**, they agree at the top and diverge in the tail.
- Propellant price is recovered from the row's **outbound** cost / mass, snapped
  to the table's float where they agree. The Stage 2 pricing model is chosen by
  the table's stamp and checked against its `used in space` prices.
- `--audit` checks completeness: every non-zero column and every rate the
  derivation read (recorded, not listed) must appear on the page, pinned
  within 1% of the page's printed precision; numbers inside text cells match
  as printed. The perturbation figure it prints is what that answer is worth.
- `--sweep` derives one mission per architecture (axes from `row_shape`,
  including market, plant, capture and optional terms), traces renderer
  coverage, and reports what is not on disk. `--source` adds a cell built with
  a term on; `--max-sources 0` sweeps only named sources. State that belongs to
  one document (`RATE_LOG`) resets per document.
- A sentence asserting a value or a property of the file is a claim nothing
  executes: digits in prose go on `TYPED_OK` (`tests/test_source_rules.py`), model calls on
  `BORROWED` (`tests/test_contract.py`). Sections are numbered from one ordered list; each
  must emit its anchor exactly once.
- Reproduce the fixed point's stopping test term for term: the loop keeps its
  last pass, so the exit condition decides which mission you get.
- `water_liberated_kg` holds both waters or neither since calc 1.35.0, and the
  search goes on past purity when no rung below it closes: the derivation
  must do both, or an ISRU row with a dry hold comes out lighter.
- The sheet: a token's tolerance is the precision it was printed at; a
  subtraction that cancels prints operands as `repr(float)`; computed table
  cells go through `claim()`. Check a page against a row where the clamps
  **bind** (synodic cap, salvage at N = 1, the payload's four ceilings), never
  only the best case. Its "dials" part ledgers every `CalcConfig` field, after the calculation. PDFs are
  measured at the print stylesheet's width (`report_paper`); if the page count
  does not move with `--font`, the browser is shrinking an overflow. Never edit
  the file while a sweep runs.
- A step cites every row and table its numbers come from (`S.block(key=)`
  tags a table); `report_operands` holds each operand to them. A number Stage
  2 works out is a step here too, on spacevalue's and spacecost's constants,
  and falls back to its cell where those do not reproduce it.
- A sheet input opens with `read_from`: the file the run read, its row and
  column, or `file:line`; `origins` opens it and finds the value there (a
  constant evaluated in its module, a literal read off its line), and a
  constant is cited where calc assigns it. Never cite a
  package or repository in prose, and put a cell on the page as the cell
  holds it (a unit change or a sum of rows is a step).
- A source is the published work, not the file: a cited line's comment is
  quoted where it names one, and an equation a published work states names
  it on its own row (`RELATIONS`), the work listed in this repository's CITATIONS.md,
  which the page reads for its References part. Add the entry there first.
- A named work is not a source for the value until it **gives** the value
  (master v1.99.17): notes describe a whole row, so iodine's tank mass once
  read as sourced to the paper on its first flight. `published.csv`
  holds one published figure per quantity, keyed on the row, field, constant
  or column the input opens on, and speaks before any quotation; the page
  works out the verdict (`set_beside`), so never type one. `states` is the
  same quantity, `near` another one, and only a value inside a `states`
  figure counts as sourced. A new input, row or column needs a line there,
  its work an entry in CITATIONS.md, and its figure read from the
  work, never remembered.
- The page is for a reader outside the project (master v1.99.18): the
  published work leads an input and the file that holds the value follows
  (`source_first`), and `for_a_reader` drops review ids (`rc-...`),
  provenance-file asides, paths into the pinned packages and paths on this
  machine. An unbreakable path
  shrank every printed page while `report_paper` passed.

## Docs and environment

- A docstring on every definition, nested ones included.
- **A new check gets a planted fault.** Feed it the wrong answer it exists to
  catch, in a copy, and see that test fail before trusting its pass.
- The tree lives in a synced folder. `*-DESKTOP-*` files are sync-conflict
  copies: diff, then delete; never commit one. Never `git stash`.
  `.githooks/` is samebytes' stat-cache hook (opt in with `git config
  core.hooksPath .githooks`); CI holds the copy to samebytes'.
- A release adds a CHANGELOG entry and a tag `vX.Y.Z`.
