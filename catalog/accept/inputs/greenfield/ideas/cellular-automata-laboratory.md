# cellular-automata-laboratory — Cellular automata laboratory

## Persona

Complexity researcher who tests each feature on realistic invented patterns and rules and reports the counts and outcomes that came out.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a complexity researcher and I need a laboratory on my own machine for running and studying grid-based rule systems. The difficulties are that interesting patterns grow without limit so the grid cannot have edges, runs of billions of steps need a clever shortcut that reuses repeated regions, rules come in many families, and finding and classifying moving and repeating patterns is a search problem of its own. The product needs a rule language, a sparse unbounded grid, a fast repeated-pattern algorithm, pattern files and a library, detection of repeating and travelling patterns, multi-state and other neighbourhood variants, rule search, statistics over many runs and experiment records.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grid and simple rules** (add) | Start with a grid of on and off cells where each cell's next state depends on how many of its eight neighbours are on. Let me choose the birth and survival counts and step it. | Under birth on 3 and survival on 2 or 3, the block is unchanged after a step, the blinker returns after two, and the traveller reappears one cell along the diagonal after four. | A generated 64 by 64 grid with a seeded random 30 percent of cells on, plus three hand-made small patterns: a still block, a three-cell blinker and a five-cell traveller. | See S1 | None new |
| 2 | **Rule description language** (add) | Give me a small text language for writing rules, so I can describe more than neighbour counts: conditions on particular neighbours, states and transitions. | The rule file loads, and stepping a 16 by 16 seeded grid with it prints the same result as a hand-coded version of the same rule. | A generated rule file of about 20 lines in the new language describing a three-state rule with conditions on the north and east neighbours. | See S2 | None new |
| 3 | **Sparse infinite grid** (add) | Patterns grow forever. Drop the edges and store only the parts of the plane that have something in them. | After 3,000 steps with no edges the live count equals the count from a bounded grid big enough to hold the pattern, and the extent has grown past 1,000 cells across. | A generated starting pattern of about 40 cells that sends out a new traveller every 30 steps, so the live count grows without end. | See S3 | None new |
| 4 | **Fast repeated-pattern algorithm** (add) | For regular patterns I want to jump ahead billions of steps. Store the plane as nested quarters, share identical quarters, and remember what each one turns into. | Jumping the random field ahead 1,024 steps with the nested-quarters method gives the same live count and checksum as 1,024 plain steps. | The generated ever-growing pattern from the sparse-grid session and a generated 256 by 256 seeded random field. | See S4 | None new |
| 5 | **Pattern files and library** (add) | I need to save and load patterns in a compact run-length text form and in a plain picture-of-characters form. | Each pattern saved in the run-length form and in the character-picture form reloads to the same cells, and the run-length files are smaller for the large ones. | A generated set of 20 patterns from 3 by 3 up to 200 by 200 cells at seeded random densities, each with a rule and two comment lines. | See S5 | None new |
| 6 | **Detect oscillators and gliders** (add) | Find out what a pattern does in the long run: does it die, freeze, repeat, or travel, and with what period and speed. | The tool prints a fate for each of the 12 that matches the known one, with the step at which the fate was settled. | A generated set of 12 small patterns with known fates: three that die, three that freeze, three that repeat with periods 2, 3 and 15, and three that travel. | See S6 | None new |
| 7 | **Multi-state and neighbourhood variants** (add) | Go beyond on and off. Allow many states, fading states, and different ideas of who counts as a neighbour. | Stepping the field 100 times prints the count of cells in each state per step, the four counts always sum to 16,384, and the result matches a hand-coded stepper for that rule. | A generated four-state rule file and a 128 by 128 seeded field with cells spread evenly across the four states. | See S7 | None new |
| 8 | **Rule search by goal** (add) | Search the space of rules for ones that do something I ask for, such as supporting travelling patterns or staying lively without exploding. | Each rule prints a behaviour label and a score, and four known rules planted in the list (one empty, one frozen, one filling the grid, one lively) get the matching labels. | A generated list of 20 seeded random birth and survival rules and, for each, 10 seeded random 128 by 128 starts. | See S8 | None new |
| 9 | **Statistics over many runs** (add) | Measure rules in bulk: density over time, how disorder changes, how fast damage spreads from one flipped cell. | A table prints mean density across the 50 starts at steps 0, 10, 100 and 1,000, falling from 0.5 toward a low steady value. | A generated rule, birth on 3 and survival on 2 or 3, with 50 seeded random starts of 256 by 256 at 50 percent density. | See S9 | None new |
| 10 | **Experiment notebooks and reports** (add) | Keep my experiments in order: a plain-text notebook file that lists the steps of a study, re-runs them, and records the results beside them. | Running the notebook writes a result beside each of the six steps, and the two measured populations match direct runs of the same patterns. | A generated notebook file with six steps: load a rule, load two patterns, run each 1,000 steps, and measure population and bounding box. | See S10 | None new |

## Session plans

### S1 — Grid and simple rules (add)

**Turn-1 intent:** Start with a grid of on and off cells where each cell's next state depends on how many of its eight neighbours are on. Let me choose the birth and survival counts and step it.

**Fixtures:** A generated 64 by 64 grid with a seeded random 30 percent of cells on, plus three hand-made small patterns: a still block, a three-cell blinker and a five-cell traveller.

**Hidden checks:** Under birth on 3 and survival on 2 or 3, the block is unchanged after a step, the blinker returns after two, and the traveller reappears one cell along the diagonal after four.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print a small grid as text, and report live-cell count per step for a 1,000 by 1,000 random start over 500 steps. | A 10 by 10 grid prints as ten lines of two characters, and a file of 500 rows gives the live count per step for the 1,000 by 1,000 seeded start. |
| If counts print | Offer edge choices: wrap around, dead border, or mirrored, and show they differ on a pattern that reaches the edge. | A traveller sent toward the edge gives three different live counts after 100 steps under the three edge choices, all printed. |
| Once edges work | Pack cells into bits and step many at once, and report cells per second before and after. | Cells per second print before and after packing, with the after figure higher and the 500-step live counts unchanged. |
| If packing is faster | Prove the fast stepper equals the simple one on 200 random grids and rules. | A test over 200 seeded random grids and rules reports zero differing cells between the two steppers. |
| Once they are equal | Add one-dimensional rules by number as well, printing each step as a line of text. | A numbered one-dimensional rule prints 40 text lines from a single on cell, matching a hand-worked first eight lines for two rule numbers. |
| If one-dimensional rules run | Reject a rule string that makes no sense, with a clear message. | Rule strings with a count of 9, a missing separator and stray letters are each rejected with a message naming the bad part. |

### S2 — Rule description language (add)

**Turn-1 intent:** Give me a small text language for writing rules, so I can describe more than neighbour counts: conditions on particular neighbours, states and transitions.

**Fixtures:** A generated rule file of about 20 lines in the new language describing a three-state rule with conditions on the north and east neighbours.

**Hidden checks:** The rule file loads, and stepping a 16 by 16 seeded grid with it prints the same result as a hand-coded version of the same rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Parse rule files with helpful errors giving line and column and what was expected. | Five rule files with planted mistakes each produce a message with the right line, column and the expected item. |
| If errors are helpful | Let a rule name its states and say which arrangements of neighbours count as the same under turning and flipping. | A rule declaring turn and flip symmetry gives the same result as the same rule written out with all eight arrangements listed. |
| Once symmetry is declared | Turn a rule into a lookup table for speed and report the table size. | The lookup table's printed entry count equals states to the power of the neighbourhood size, and the table stepper matches the direct one on 50 grids. |
| If tables work | Warn when a rule leaves some case undefined or defines it twice with different results. | A rule with one case left out and one case defined twice with different results prints two warnings naming the cases. |
| Once the warnings work | Print any rule back in a tidy standard form that parses to the same rule. | Each of 20 generated rules printed in standard form parses back to a rule with an identical lookup table, and printing again gives the same text. |
| If printing reparses | Include a starter set of ten original rules written in the language, each with a short description and a test. | The starter folder has ten rule files, each with a description line, and all ten tests pass. |

### S3 — Sparse infinite grid (add)

**Turn-1 intent:** Patterns grow forever. Drop the edges and store only the parts of the plane that have something in them.

**Fixtures:** A generated starting pattern of about 40 cells that sends out a new traveller every 30 steps, so the live count grows without end.

**Hidden checks:** After 3,000 steps with no edges the live count equals the count from a bounded grid big enough to hold the pattern, and the extent has grown past 1,000 cells across.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run a pattern that grows steadily for 20,000 steps and report its extent and memory used. | After 20,000 steps the output prints the bounding box, live count and memory used, with the box growing in step with time. |
| If it grows without trouble | Release empty regions as they are left behind and show memory stays flat for a travelling pattern. | For a lone traveller run 100,000 steps, memory printed every 10,000 steps stays level and the stored-region count stays small. |
| Once memory stays flat | Handle coordinates far from the origin, beyond the range of ordinary whole numbers, without error. | A traveller placed at a coordinate beyond the 64-bit range steps 1,000 times and prints its new coordinate exactly, shifted by 250 on each axis. |
| If far coordinates work | Skip regions that are stable or repeating with period two, and report the speed gain on a mostly settled field. | On a settled field with one active corner, steps per second with skipping print several times higher than without, and the live counts match. |
| Once settled regions are skipped | Step the active regions on several processor cores with results identical to one core. | A checksum of the grid after 2,000 steps on several cores equals the one-core checksum. |
| If parallel stepping matches | Report bounding box, population and active-region count at any step. | A query at steps 0, 100 and 1,000 prints bounding box, population and active-region count, matching a brute-force count on the same pattern. |

### S4 — Fast repeated-pattern algorithm (add)

**Turn-1 intent:** For regular patterns I want to jump ahead billions of steps. Store the plane as nested quarters, share identical quarters, and remember what each one turns into.

**Fixtures:** The generated ever-growing pattern from the sparse-grid session and a generated 256 by 256 seeded random field.

**Hidden checks:** Jumping the random field ahead 1,024 steps with the nested-quarters method gives the same live count and checksum as 1,024 plain steps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Jump a growing pattern ahead by a power-of-two number of steps and check population against the plain stepper where both can run. | The growing pattern jumped ahead 65,536 steps prints the same population as the plain stepper run for the same count. |
| If the two agree | Advance by any exact step count, not just powers of two. | Advancing by 1,000,003 steps in one call gives the same checksum as plain stepping, and by 12,345 the same as 12,345 single steps. |
| Once any step count works | Report population at step one trillion of a steadily growing pattern as an exact big number. | The population at step 1,000,000,000,000 prints as an exact whole number that fits the pattern's steady growth formula checked at three smaller steps. |
| If the big number prints | Free unused stored quarters when memory passes a limit, without losing correctness. | With a memory limit set, the log shows stored quarters being freed, peak memory under the limit, and the same final population as the unlimited run. |
| Once memory is bounded | Report how many distinct quarters and remembered results exist, and the hit rate. | The figures line prints distinct quarters, remembered results and hit rate, with the hit rate above 90 percent on the regular pattern. |
| If the figures print | Choose between this method and the plain stepper automatically from how the run behaves, and say which was chosen. | The regular pattern prints that the nested method was chosen and the random field prints that the plain stepper was chosen, both with correct populations. |

### S5 — Pattern files and library (add)

**Turn-1 intent:** I need to save and load patterns in a compact run-length text form and in a plain picture-of-characters form.

**Fixtures:** A generated set of 20 patterns from 3 by 3 up to 200 by 200 cells at seeded random densities, each with a rule and two comment lines.

**Hidden checks:** Each pattern saved in the run-length form and in the character-picture form reloads to the same cells, and the run-length files are smaller for the large ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read and write both forms, with the rule and comments kept, and round-trip 500 random patterns. | A round trip of 500 random patterns through both forms reports zero cell differences, with rule and comments kept. |
| If round trips match | Report bad files clearly: wrong sizes, unknown characters, missing end mark. | Files with a wrong stated size, an unknown character and a missing end mark each give a message naming the fault and its position. |
| Once bad files are explained | Save very large patterns in the nested-quarter form so a pattern with trillions of cells is a small file. | A pattern of over a trillion cells saves to a file under one megabyte and reopens with the same exact population. |
| If the large form reopens | Keep a library folder with an index: name, rule, size, population, notes, and search it by any of these. | The library index lists 30 generated patterns, and searches by name, rule, size range, population range and a word in the notes each return the expected entries. |
| Once the library searches | Recognise the same pattern when turned, flipped or shifted, and refuse duplicates in the library. | Adding each of the eight turned and flipped copies and a shifted copy of a stored pattern is refused with the existing entry named. |
| If duplicates are caught | Place, turn and combine library patterns at given positions with a small script to build bigger set-ups. | A ten-line script placing four library patterns with turns produces a grid whose population equals the sum of the parts and whose saved file matches a stored expected file. |

### S6 — Detect oscillators and gliders (add)

**Turn-1 intent:** Find out what a pattern does in the long run: does it die, freeze, repeat, or travel, and with what period and speed.

**Fixtures:** A generated set of 12 small patterns with known fates: three that die, three that freeze, three that repeat with periods 2, 3 and 15, and three that travel.

**Hidden checks:** The tool prints a fate for each of the 12 that matches the known one, with the step at which the fate was settled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect that a pattern repeats in place, and report its period, for periods up to several thousand. | A generated long-period pattern is reported as repeating in place with its exact period, and the cells at step zero and one period later are identical. |
| If periods are found | Detect patterns that repeat shifted, and report the direction and speed as a fraction. | Three travellers print direction and speed as fractions, such as one cell diagonally every four steps and one cell sideways every two. |
| Once travellers are found | Split a settled field into its separate objects and count each kind, on a 2,000 by 2,000 random start. | The census of the settled 2,000 by 2,000 field prints a count per object kind, and the cells in all objects sum to the field's population. |
| If the census prints | Recognise objects from the library by name in that census and list unknown ones separately. | The census names objects found in the library and lists the rest under unknown with their cell pictures as text. |
| Once objects are named | Detect patterns whose population grows steadily forever and report the growth rate per step. | For the ever-growing pattern the output prints a fate of steady growth with the cells added per step as a fraction. |
| If growth is detected | Classify 1,000 small random starts by their fate and print the share of each fate. | A table gives the share of 1,000 seeded small starts ending in each fate, the shares sum to 100 percent, and the same seed repeats the table. |

### S7 — Multi-state and neighbourhood variants (add)

**Turn-1 intent:** Go beyond on and off. Allow many states, fading states, and different ideas of who counts as a neighbour.

**Fixtures:** A generated four-state rule file and a 128 by 128 seeded field with cells spread evenly across the four states.

**Hidden checks:** Stepping the field 100 times prints the count of cells in each state per step, the four counts always sum to 16,384, and the result matches a hand-coded stepper for that rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support up to 256 states with rules from the language, in both the sparse grid and the fast algorithm. | A 256-state rule gives the same checksum after 200 steps in the sparse grid and in the fast algorithm. |
| If many states work | Add fading rules where a cell that dies passes through ageing states before it is empty. | Under a fading rule with five ageing states, a single dying cell is logged passing through each ageing state in order before becoming empty. |
| Once fading works | Add four-neighbour, six-neighbour on a honeycomb, and wider-range neighbourhoods. | A single on cell under a count-any rule has 4, 6 and 24 on neighbours counted around it for the four-neighbour, honeycomb and range-two choices. |
| If neighbourhoods work | Add rules that depend on the exact arrangement of neighbours, not only the count. | Two starts with the same neighbour count but different arrangements give different next states under an arrangement rule and the same under a count rule. |
| Once arrangement rules work | Add rules that can be run backwards, and check a run forward then backward returns to the start. | A seeded field run 500 steps forward then 500 backward has zero cells different from the start. |
| If backward runs return | Add rules that alternate between two different rules on odd and even steps. | A run alternating two rules matches a hand-coded loop applying the first on odd steps and the second on even steps, by checksum at step 101. |

### S8 — Rule search by goal (add)

**Turn-1 intent:** Search the space of rules for ones that do something I ask for, such as supporting travelling patterns or staying lively without exploding.

**Fixtures:** A generated list of 20 seeded random birth and survival rules and, for each, 10 seeded random 128 by 128 starts.

**Hidden checks:** Each rule prints a behaviour label and a score, and four known rules planted in the list (one empty, one frozen, one filling the grid, one lively) get the matching labels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Score a rule by long-run behaviour from random starts: dies, freezes, explodes or stays active. | The score table shows for each rule the share of starts that die, freeze, explode or stay active, with shares summing to 100 percent. |
| If scores print | Scan 10,000 seeded random rules across processor cores and list the 50 most active-but-bounded. | The scan writes 50 rules sorted by score, and the list from several cores is byte-identical to the one-core list for the same seed. |
| Once the scan finishes | Search within one rule for small travelling patterns by trying all starts up to a given size. | Every traveller printed for the chosen rule is confirmed by stepping it for its period and finding the same shape shifted. |
| If travellers are found | Improve promising rules by small changes and reselection over many rounds, with a seed, and report the best score each round. | The best score per round prints for 30 rounds, never falls, and the same seed repeats the same lines. |
| Once the rounds improve | Let me state a goal as a small expression over measured features and search for it. | A goal expression such as density between two values and period above ten returns rules whose measured features satisfy it when re-measured. |
| If goal search works | Save search progress so a long search can be stopped and resumed with the same final result. | A search stopped at round 12 and resumed ends with a result file byte-identical to an unbroken run's. |

### S9 — Statistics over many runs (add)

**Turn-1 intent:** Measure rules in bulk: density over time, how disorder changes, how fast damage spreads from one flipped cell.

**Fixtures:** A generated rule, birth on 3 and survival on 2 or 3, with 50 seeded random starts of 256 by 256 at 50 percent density.

**Hidden checks:** A table prints mean density across the 50 starts at steps 0, 10, 100 and 1,000, falling from 0.5 toward a low steady value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run 500 seeded random starts of a rule and report mean and spread of density at chosen steps. | The 500-start table adds a spread column, and rerunning with the same seeds prints the same digits. |
| If densities print | Measure disorder of small blocks over time and report whether it falls, holds or rises. | A disorder value for 2 by 2 blocks prints at ten step marks with a verdict of falls, holds or rises matching the trend in the numbers. |
| Once disorder is measured | Flip one cell and track how the difference spreads, giving a spreading speed. | The count of differing cells and the radius of the difference print over time for 100 single-cell flips, with a mean spreading speed in cells per step. |
| If spreading speed prints | Sweep starting density from 1 to 99 percent and report the final state at each. | A 99-row table gives final density and fate for each starting density, with the extreme rows ending empty. |
| Once the sweep runs | Measure the sizes and lifetimes of bursts of activity and test whether they follow a power-law shape. | A file of burst sizes and lifetimes is written, and the report prints the fitted slope on log scales with a goodness figure and a yes or no verdict. |
| If the bursts are measured | Write all measures to comma-separated files and reload them to reprint any table. | All measures are written as comma-separated files, and tables reprinted from the reloaded files are byte-identical to the first prints. |

### S10 — Experiment notebooks and reports (add)

**Turn-1 intent:** Keep my experiments in order: a plain-text notebook file that lists the steps of a study, re-runs them, and records the results beside them.

**Fixtures:** A generated notebook file with six steps: load a rule, load two patterns, run each 1,000 steps, and measure population and bounding box.

**Hidden checks:** Running the notebook writes a result beside each of the six steps, and the two measured populations match direct runs of the same patterns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define the notebook layout: rule, patterns, runs, measurements, and run one from start to finish. | A notebook using all four section kinds runs from start to finish, and one with an unknown section name is rejected with its line. |
| If the notebook runs | Re-run only steps whose inputs changed and mark the rest as reused. | After editing one pattern, the re-run marks the steps depending on it as run and the other steps as reused. |
| Once reuse works | Record seeds, settings and file checksums so the same notebook gives the same digits elsewhere. | The notebook's record lists seeds, settings and a checksum per file, and a run in a fresh folder gives a byte-identical results file. |
| If runs repeat exactly | Write a plain-text report with tables and small character pictures of key patterns. | The report file has a table per measurement and a character picture of each key pattern whose on-cell count equals the reported population. |
| Once the report is written | Compare two notebook results and list which numbers changed. | Comparing two results that differ in one seed lists exactly the numbers that changed with old and new values. |
| If the comparison prints | Add a self-test that runs a set of short notebooks and compares them with stored results. | The self-test runs five short notebooks, prints pass or fail for each against stored results, and exits zero when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
