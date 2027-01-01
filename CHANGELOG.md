# Changelog

## v0.4.0 (2027-01-01)

- **Derives calc 1.52.0's electric stage.** It is sized on the fuel the mission
  burns, made at the body or not. Where the load does not fill the rocket the page
  shows each try at the stage that flies its own fuel, works the last one out, and
  shows that it gives itself back. The thrust time in the mission clock is worked
  from the fuel and the thrust, one unit after the other where there are two. Two units
  are split so that the pair weighs least, the fuel the return unit takes for itself
  counted: the page works out the return fuel with no unit aboard first.
- **A setting whose value is empty text says so** in the table of settings. `hub_results` is
  the first, and its blank cell failed the page's own check.
- **Derives the sizing loop's extra passes**: a loop that backed off and has not
  settled doubles its step.
- **Reads the mining rig off the row** (`mining_rig_kg`), where the run searched
  its size. A row without that column has the config's one size, as before.
- **Derives the price that falls past a market's ceiling** (`surplus_price_curve`).
  Each phase sold past one shows how many ceilings were sold before it and after it,
  and what that stretch of the demand curve is worth. The row's calc stamp says
  whether its run had it.
- **Reads what else the run searched off the row**: the burn time the electric stage is
  sized for (`ep_burn_limit_yr`), and the load and the concentration ratio of a mission
  that carries less than it could (`load_limit_kg`, `load_limit_ratio`). The page prices
  that load as one more rung beside the full ones, so it still has to win.
- **Derives a mission on a reactor** (`power_source` fission): one specific mass for the
  plant and the electric stage, its fixed mass on the return vehicle, its own price a
  watt. The worked calculation refuses one by name.
- **Derives the stage that lands the cargo on the Moon and Mars** (`land_on_rockets`):
  its fuel, its dry mass and, at Mars, the entry system that holds the cargo to the
  share that goods from Earth land with. What it weighs is carried from departure, so
  the page works it out before the return vehicle, and prices it on its own. The row's
  `landing_stage_kg` column says whether its run had it.
- **Derives fuel depots.** A ship filled by several launches is sized for all of them and
  pays for those it needs, with a licence and a docking for each after the first
  (`launches_per_ship`). A ship that flies again (`ships_built`, `reflown_share`): the
  page lists which ship takes each launch, works out the fuel it needs from the depot and
  what bringing it there costs, and shows what flying again saves. The price of that
  freight is read back out of Stage 2's own prices, as the model reads it. Rigs that
  follow one another (`rigs_in_a_row`) are one more table under the fleet's.
- **Derives a hold in pieces** (`hold_pieces`). A ship that stays in orbit may bring up its
  hold in as many pieces as it has launches. The page reads how many the row filled, works
  out how many its cargo needs, and counts a launch for each.
- **Derives a mission from all of an asteroid** (`full_makeup`): every mineral that
  `comp_makeup` names, the two pure ends of a mineral sold as the one good it is.
- **Holds a price to what a base there would pay to make the thing itself**
  (`local_supply_usd_per_kg`, Stage 2 from 1.26.0), which on the Moon and Mars is less
  than the freight for most goods.
- **The worked calculation shows the landing stage**, which only the verification page did.
- Held to 192 missions of a second trial run with all of that on, twelve leading and
  twelve ordinary ones at each of the eight destinations, 191 of them to the bit and one
  to its last digits. Every one the pages were made for, 6 to 9 a destination, passes
  their checks; 36 rows of calc 1.51.0 derive to the bit, as before.
- Held to 168 missions of a trial run at the eight destinations, six of them on a
  reactor, all 96 quantities to the bit, and to 72 at the two surfaces with the
  landing stage.
- **A load just past its market's ceiling is worked out to more figures.** The page
  took the small difference of two large rounded numbers, and `--sweep` failed on two
  such missions at geo and leo.
- An older row's page is the same but for the tables of settings and of names,
  which gain the two switches and one constant, and those extra figures.

## v0.3.0 (2026-12-26)

- **Derives calc 1.51.0's two finer searches.** The concentration sweep ends with
  the rounds that narrow in on its best ratio, each ratio worked out from the two
  it is the middle of, and the fleet table lists every size between the rungs on
  either side of the best one. The row's calc stamp says whether its run had
  them, so an older row is derived as before.
- **Checked at calc 1.51.0** (`DERIVES_CALC`): the best mission at each of the eight
  destinations, all 96 quantities to the bit, and a sweep of five architectures. The
  same eight from calc 1.50.1 still derive to the bit.
- **The most campaigns a ship can fly is worked out where the body sets it.** On a
  body too small to feed every trip the page printed the answer inside its own
  working, and `--sweep` failed on it.
- Reads a model from before spacemission 0.5.0 as well, which has neither
  setting.

## v0.2.7 (2026-12-26)

- **A page of a whole catalog says that it read no table of compositions.** It
  stopped at the model's `composition_file` setting, which a whole catalog has no
  file for, as soon as the dashboard listed that setting among the paths:
  economicspace's master v1.109.0, on a catalog installed before it. No equation or
  value changed.

## v0.2.6 (2026-12-26)

- **Reads a split catalog.** Stage 1 can install the catalog as two files, the
  bodies and what each class of them is made of (`catalog_composition.csv`), and
  spacemission 0.3.0 reads either. A page joins them as text before it reads a
  number, so it derives from the same row; and it cites a composition in the
  table that has it, by the body's class.
- A page stops where the table is missing, is another catalog's, or lacks the
  body's class.
- 41 missions, one of every class and diameter source in the sample, drawn from
  both forms: both documents of each are the same but for where a composition is
  cited.

## v0.2.5 (2026-12-25)

Reads a model from before spacemission 0.2.0 or after it. No equation or value
changed.

- **A constant is cited in the file that assigns it.** spacemission 0.2.0 moves
  its settings and its trajectory formulas out of `calc.py`, and the cargo
  valuation in from spacevalue. The page looked for each in one named file.
- The pages of 16 missions, two at each destination, were built on both. The
  narrative documents are the same, and the worksheets differ only in the file
  and line cited: 142 lines, each saying the same in its new place.

## v0.2.4 (2026-12-25)

- **Checked at calc 1.50.1**, the stamp of the model flown on the price release
  `prices-2026-12-02c`. `--check` is clean on the best mission of 20,000 bodies
  at `cislunar` and at `earth_surface`. No equation or value changed.

## v0.2.3 (2026-12-25)

- **The price release `prices-2026-12-02c` is known**, in force from
  2026-12-25, economicspace's master v1.107.0. An unlisted release is refused,
  so this comes before the repin there. A row written before that day is still
  derived from `prices-2026-12-02b`, which carries the same quotes' date. No
  equation or value changed.

## v0.2.2 (2026-12-24)

What the review of the move left open. No equation or value changed.

- **An installed package's file prints as `site-packages/...`** also when the
  environment is a folder inside the checkout, and a checkout inside this
  folder prints under its own name.
- **`--every-winner` no longer fails on a row that is only newer** than the
  worksheet; it says how many there were.
- **`--catalog` takes the `economicspace/...` name the tools print.**
- README says letter is the default paper, and the frozen tables' provenance
  names the files where they are now.

## v0.2.1 (2026-12-24)

- **The model's lines are cited in the file that holds them.** economicspace's
  Stage 4 moves to a package, spacemission, and its `modules/calc.py` hands
  over to it. A page names the file the model was imported from:
  `spacemission/calc.py:251` there, and `economicspace/modules/calc.py:251` in
  a checkout from before the move, as it always has.
- No page moved. The best mission of 32 Stage 4 outputs, four at each
  destination, was built three ways. On the older checkout the 64 pages are the
  same bytes as v0.2.0's but for the footer's commit. On the newer one each
  cited line of the model holds the same text, and everything else is the same.

## v0.2.0 (2026-12-24)

- **The campaign ledger is read from
  [spaceruns](https://github.com/loggger101/spaceruns)**, where economicspace's
  run records moved: `--records PATH`, `SPACERUNS_DIR`, or the folder beside
  this one. `--cell` needs it. Without it the best mission and `--sweep` look
  in economicspace's live result only, and say how many archives they passed
  over.
- No page moved: ten missions rebuilt, and one `--cell` page with the ledger in
  its old place and its new one, all the same.

## v0.1.0 (2026-12-24)

The verification worksheet, split out of economicspace with its history.

**Nothing on a page moved but its paths.** Both documents were built by
economicspace's own scripts at `ba26677` and again by these, from the same
inputs, and compared byte for byte. The paths and the footer's commits may
differ, by the fixed list in `tools/compare_pages.py`, and nothing else.

- 171 missions: the best row of all 157 Stage 4 outputs on disk (calc 1.17.7
  to 1.50.0, every destination), and 14 more, so that every vehicle, propellant,
  return mode and other choice found among their 1,629 architectures is on at
  least one page. 342 pages and 171 check records, all equal; no mission
  refused on either side.
- They were built from archives and catalogs cut to the rows a page reads. Six
  missions built from the whole files as well differ from those in one figure,
  the number of bodies in the file, and match before and after.
- `--every-winner`: 157 clean, on both sides. `--self-test`, both `--sweep`s
  and `frozen/stage2/mineral_value-1.7.1/replay.py` say the same on both.
- Five pages printed: nothing past the paper's edge. They are one or two sheets
  longer (33 to 34, 61 to 62, 45 to 46, 55 to 56, 66 to 68), because
  `economicspace/` in front of a path takes room.
- One price in a frozen table changed by a dollar in a copy of this repository:
  both pages differ and `--check` fails with 7 of 96 quantities off.

Two things are new. The narrative says under its subject when its row was
written by a calc release newer than the newest one checked here, as the sheet
does. And `--every-winner --source FILE` reads the file named from the folder it
is run in, which is no longer always the checkout.

`--self-test` and `--sweep` exit 1 on a row delivered to `earth_surface`, here
as before: nothing on such a page is routed home, so the test of that branch
says it could not run.
