# spacesheet

Works one mission out by hand, from the equations, and holds every figure to
what [economicspace](https://github.com/loggger101/economicspace) computed.

economicspace is an asteroid-mining model: a run prices hundreds of thousands
of missions and writes one row for each. This repository takes one of those
rows, derives it again without calling the model's solvers, compares the two
column by column, and prints the working in two forms:

- **`verification_sheet.py`**: a pen-and-paper worksheet. Every input is tagged
  and opens on the file, row and column it was read from; every step names the
  tags it spends; nothing is elided.
- **`worked_calculation.py`**: the same derivation as a narrative that explains
  the model as it goes. `worked_calculation_doc.py` renders it.

Both read one derivation (`worked_calculation.build`), so they cannot disagree.

It was part of economicspace until master v1.102.0. Its history came with it.

## What it needs

A checkout of economicspace, with the inputs and the run you want to check.
The first of these that is given decides:

1. `--economicspace PATH` on either script,
2. the `ECONOMICSPACE_DIR` environment variable,
3. a folder named `economicspace` beside this one.

A path that is not an economicspace checkout stops with its name; it never
falls through to the next. No package is pinned here: importing the checkout's
`master` installs and holds spacecost, spacevalue and samebytes at the versions
that checkout pins. The worksheet only reads the checkout, and writes its pages
here.

`--cell` also needs the campaign ledger, which is in
[spaceruns](https://github.com/loggger101/spaceruns): `--records PATH`, else
`SPACERUNS_DIR`, else a folder named `spaceruns` beside this one. Without it
everything else runs, but `--sweep` and the choice of the best mission look at
none of the archived cells, and say how many they passed over.

## Running it

```
py verification_sheet.py                       # the best mission on disk, as a page
py verification_sheet.py --check               # check everything, write nothing
py verification_sheet.py --pdf                 # and print it with Chrome
py verification_sheet.py --pdf --font 8.6      # larger type, more pages
py verification_sheet.py --print-test          # the page as the printer lays it out
py verification_sheet.py --every-winner        # --check the best row of every run on disk
py verification_sheet.py --sweep               # one worksheet per architecture
py verification_sheet.py --self-test           # plant wrong answers and see each caught

py worked_calculation.py                       # the narrative document
py worked_calculation.py --verify --audit      # check it, and check it is complete
py worked_calculation.py --sweep --audit       # one mission per architecture
```

Both take `--catalog FILE` (a Stage 4 output, `.csv` or `.csv.gz`), `--cell
NAME` (a campaign cell) and `--designation BODY`. Pages are written beside the
scripts and are not committed.

`--check` and `--verify` exit 0 when everything holds, 1 when anything is
wrong, and 3 when the only complaint is that the row was written by a calc
release newer than the newest one this worksheet was checked against
(`DERIVES_CALC` in `roots.py`). A page built from such a row says so under its
subject.

## The worksheet

### Where a number comes from

Every input opens on the exact place its value was read from: the file this run
read, from its repository's root (`economicspace/...` or `spacesheet/...`), or
from site-packages for an installed package's code; then its row and column, or
the line and the name defined on it. The citations are derived rather than
listed: the `notes` and `reference_year` of each Stage 3 row, the price-source
columns of the Stage 2 table, the provenance columns Stage 1 writes, and the
comment above each config field.

The parts follow the model's own order: what the body fixes before any
candidate, the transfer, the fixed point and the stage its last pass sizes, the
settle-up (payload, hold, return stack, power), the stack, the clock, the
winning rung's market and cost, the answer, and last the two searches that
chose the ratio and the programme.

An archived row is derived from the inputs its run read. Each
`asteroid_pipeline/_inputs_backup_<date>*` keeps the catalog in force until
that date, as the CSV Stage 4 read (with its `catalog_composition.csv` beside
it, if that catalog was split) or as the release's parquet beside the
manifest that names its sha256, and it is used only where the body there agrees
with every body column the row recorded. Runs before economicspace's master
v1.59.0 read hand-frozen Stage 2 and Stage 3 tables, which are kept in
`frozen/`.

### What `--check` holds

A substitution can omit a term, or round an operand past reproducing its own
answer, while every derived quantity is still right. So the page is checked as
well as the model:

- every substitution is evaluated and held to the value printed beside it;
- every input's cited file is opened and the value found there (a constant is
  evaluated in its module, a literal read off its line), and a citation that
  names a repository in prose instead of a file is refused;
- every number on the page is traced to a tagged input, a step's value, an
  operand or a claimed table cell, at the precision it is printed to;
- every number a step spends is found in a row or tagged table that step
  cites, or in its formula, and an input no step spends is refused.

The tables that are the derivation run again at another setting (the fixed
point's earlier passes, both relaxed re-solves, the smaller loads priced under
the body's budget, the concentration ladder, the programme ladders) are excused
by name on the page and in the count. A payload priced again under a ceiling is
worked out link by link, in the model's order. `--self-test` perturbs a printed
value and plants wrong citations and references, and confirms each check goes
red.

### Published sources

A step whose relation a published work states (the rocket equation, vis-viva,
Hohmann's ellipse and the rest of `RELATIONS`) names the relation and its works
on its own row. The last part, "References", prints each work the page names in
full, from [CITATIONS.md](CITATIONS.md); `--check` reads that register both
ways.

The part "Backing, row by row" gives every tagged row an entry: where it was
read from, the published source it rests on, and how the page verifies it. The
source comes from `published.csv`, one line per quantity: the work, the page or
table, the published figure or range, its unit, and what it measured. The page
works out how the value sits against it. Inside a figure for the same quantity
(`states`) the input is sourced; outside it, or beside the nearest figure for
another one (`near`), it is marked **(judgement)** with the gap; a choice about
the search is marked **(setting)**; and an input nothing was found for is
marked **(needs backing)**, as is a step that spends one.

### On paper

It is set for US letter, or for A4 with `--paper A4`, and prints in black. The
page count follows the table font, not the body font; `--font` takes that
trade. Nothing is truncated, screen furniture is hidden by the print rules, and
a non-neutral colour or a fill is refused. `--print-test` lays the page out as
the printer does, so clipping is measured rather than assumed.

## The derivation

Every destination the model has, both ore states, both programme settings, aerocapture and
the heat shield, propellant made on site, chemical and electric propulsion,
radioisotope power, boil-off, all four market models and insurance are derived.
A shape the cascade does not cover is refused by name.

Which of the run's settings can make a page wrong was measured by flipping each
one:

| | |
|---|---|
| **read off the row** | the destination, the market model, insurance, reliability, the learning curve, the cost of capital, the surplus flag, the programme search and its N, tank mass, eclipse power, low-thrust time, launch windows, and the propellant price (from the outbound leg's cost over its mass) |
| **refused by name** | an unknown destination, a power source that is not solar, RTG or fission, the fallback delta-v pair, `model_rig_service_life` off |
| **read from the live config, and caught** | `max_fleet_ships`, `programme_search_steps`, `refine_every_fleet_size`, `concentration_search_steps`, `concentration_narrowing_rounds`, `demand_elasticity`, `surplus_price_fraction`, `model_rig_trip_limit` and every physical scalar: each has a compared column that fails loudly when it disagrees |

`model_rig_trip_limit` is the one dial a row cannot settle: wherever the
calendar bound binds first the two readings differ only in the salvage credit.
Do not "fix" it by trying both and keeping whichever matches.

What it borrows from the model is derived, not typed. `BORROWED` is the
register, `model_borrows` walks the file's own syntax tree against it, and the
document's footer prints what it finds. The programme ladder's rungs are
borrowed on purpose; every value at every rung is priced here.

### `--sweep`: one mission per architecture

It reads every Stage 4 output on disk once, keeps the cheapest mission of each
distinct architecture, and derives a cover of the axis values between them. The
axes are `row_shape`'s, the ones the renderer branches on. Every document is
rendered under a tracer, and the report names the renderer functions no swept
mission reached. A refusal and an axis value left underived are both results,
and both exit 1.

- A branch nothing on disk reaches is still unverified: insurance, and the
  `unbounded` and `single_mission` market models, are off in every archived
  cell. `--source FILE` sweeps a cell built with a term on, ahead of
  everything else, and `--max-sources 0` sweeps only the named ones. Build such
  a cell with `output_dir` repointed and `input_dir` left alone, or it replaces
  the live catalog.
- Every Stage 4 output is called `profitability_catalog.csv`, so a source is
  keyed by its path and labelled by its folder.
- Cells archived in 2026-09 were run at `max_mining_fraction` 0.05, and the
  default is 1.0 now: sweep them with `--max-mining-fraction 0.05`. One value
  covers every source, so a sweep mixing old and current cells cannot be right
  for both.

### `--audit`: is the page complete?

A clean check says the page is correct and says nothing about whether it is
whole: a quantity never displayed is never compared. The audit renders the
page, pulls every number out of it, and asks whether it shows every column of
the row and every reference constant the derivation read. The list of constants
is recorded as they are read, so a new one joins with no edit. It prints what
moving every number by a third does to its own matcher, which is what the
answer is worth.

## What is here

| | |
|---|---|
| `worked_calculation.py` | the derivation, its comparison with the row, the sweep and the audit |
| `worked_calculation_doc.py` | the narrative document |
| `verification_sheet.py` | the worksheet and its checks |
| `published.csv` | the nearest published figure for each quantity |
| `CITATIONS.md` | the works the pages cite |
| `roots.py` | where economicspace is, and how a path prints |
| `frozen/` | the tables the runs before master v1.59.0 read, and what is known about them |
| `tools/` | build every page before and after a change, and compare them |
| `tests/` | the rules above that need no run |
