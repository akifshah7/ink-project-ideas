# cellular-automata-laboratory — Cellular automata laboratory

## Persona

Complexity researcher who tests each feature on realistic invented patterns and rules and reports the counts and outcomes that came out.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The folder starts as a Cargo binary with src/main.rs for a command called `calab`; the first smoke check steps a three-cell blinker twice under birth on 3 and survival on 2 or 3 and prints that it is back where it started. Use only the Rust standard library, no outside crates and no network. Generated grids, big pattern files, search results and timing files go in scratch/, which is not kept in the repository, and the original rules and patterns that ship with the laboratory live in rules/ and patterns/.

## Product thinking

I am a complexity researcher and I need a laboratory on my own machine for running and studying grid-based rule systems. The difficulties are that interesting patterns grow without limit so the grid cannot have edges, runs of billions of steps need a clever shortcut that reuses repeated regions, rules come in many families, and finding and classifying moving and repeating patterns is a search problem of its own. The product needs a rule language, a sparse unbounded grid, a fast repeated-pattern algorithm, pattern files and a library, detection of repeating and travelling patterns, multi-state and other neighbourhood variants, rule search, statistics over many runs and experiment records.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grid and simple rules** (add) | I want to make calab, a cellular automata laboratory in Rust for running and studying grid-based rule systems. Start with a grid of on and off cells where each cell's next state depends on how many of its eight neighbours are on. Let me choose the birth and survival counts and step it. | Under birth on 3 and survival on 2 or 3, the block is unchanged after a step, the blinker returns after two, and the traveller reappears one cell along the diagonal after four. | A generated 64 by 64 grid with a seeded random 30 percent of cells on, plus three hand-made small patterns: a still block, a three-cell blinker and a five-cell traveller. | See S1 | None new |
| 2 | **Rule language, states and neighbourhoods** (add) | Give me a small text language for writing rules, so I can describe more than neighbour counts: conditions on particular neighbours, named states and transitions. It should go beyond on and off, allowing several states, fading states, and different ideas of who counts as a neighbour. | The rule file loads, and stepping a 16 by 16 seeded grid with it prints the same result as a hand-coded version of the same rule. | A generated rule file of about 20 lines in the new language describing a three-state rule with conditions on the north and east neighbours, and a 16 by 16 seeded grid to step it on. | See S2 | None new |
| 3 | **Sparse infinite grid** (add) | Patterns grow forever. Drop the edges and store only the parts of the plane that have something in them. | After 3,000 steps with no edges the live count equals the count from a bounded grid big enough to hold the pattern, and the extent has grown past 1,000 cells across. | A generated starting pattern of about 40 cells that sends out a new traveller every 30 steps, so the live count grows without end. | See S3 | None new |
| 4 | **Fast repeated-pattern algorithm** (add) | For regular patterns I want to jump ahead billions of steps. Store the plane as nested quarters, share identical quarters, and remember what each one turns into. | Jumping the random field ahead 1,024 steps with the nested-quarters method gives the same live count and checksum as 1,024 plain steps. | The generated ever-growing pattern from the sparse-grid session and a generated 256 by 256 seeded random field. | See S4 | None new |
| 5 | **Speed and memory of the two engines** (optimise) | Both engines work; now make them quick. Measure first: time the plain sparse stepper on a 4,096 by 4,096 random field for 1,000 steps, and the nested-quarters method taking the ever-growing pattern to step one trillion, and tell me cells per second, peak memory and where the time goes in each. Then make them faster, report the numbers before and after, and show the checksums and populations are unchanged. | The reply gives a breakdown of where the time went for each engine, run time and peak memory before and after, and the checksum of the random field and the exact trillion-step population match the saved ones. | A generated 4,096 by 4,096 seeded random field at 30 percent density and the ever-growing pattern from the sparse-grid session, with the checksum after 1,000 steps and the exact population at step one trillion saved to scratch/ before any change. | See S5 | None new |
| 6 | **Pattern files, library and long-run fates** (add) | I need to save and load patterns in a compact run-length text form and in a plain picture-of-characters form, and keep them in a library. Then find out what a pattern does in the long run: does it die, freeze, repeat, or travel, and with what period and speed. | Each pattern saved in the run-length form and in the character-picture form reloads to the same cells, and the run-length files are smaller for the large ones. The tool prints a fate for each of the 12 known patterns that matches the known one, with the step at which the fate was settled. | A generated set of 20 patterns from 3 by 3 up to 200 by 200 cells at seeded random densities, each with a rule and two comment lines. Plus a generated set of 12 small patterns with known fates: three that die, three that freeze, three that repeat with periods 2, 3 and 15, and three that travel. | See S6 | None new |
| 7 | **One way to run any rule on any engine** (refactor) | There are now three engines (the packed bounded grid, the sparse plane and the nested-quarters method) and several kinds of rule (count strings, numbered one-dimensional rules, language rules with many states, backward-running ones), and each pairing was wired up by hand, with fate detection knowing too much about which engine is underneath. Tidy this so there is one way to say run this pattern under this rule for this many steps, whichever engine does it. Searching thousands of rules next depends on that. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date. | The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one way of running a rule and what each engine must provide. | A set of 40 seeded sample commands covering every feature so far (each engine, each kind of rule, edge choices, big jumps, far coordinates, the three file forms, library searches, fate detection, a census), with their outputs and checksums saved to scratch/ before the tidy-up. | See S7 | None new |
| 8 | **Rule search and statistics over many runs** (add) | Search the space of rules for ones that do something I ask for, such as supporting travelling patterns or staying lively without exploding. And measure rules in bulk: density over time, and how fast damage spreads from one flipped cell. | Each rule prints a behaviour label and a score, and four known rules planted in the list (one empty, one frozen, one filling the grid, one lively) get the matching labels. For the 50 starts a table prints mean density at steps 0, 10, 100 and 1,000, falling from 0.5 toward a low steady value. | A generated list of 20 seeded random birth and survival rules and, for each, 10 seeded random 128 by 128 starts. Plus the rule with birth on 3 and survival on 2 or 3 with 50 seeded random starts of 256 by 256 at 50 percent density. | See S8 | None new |
| 9 | **Hardening engines, files and verdicts** (reliability) | I am about to base written studies on this, so go looking for faults yourself across everything built so far: broken rule and pattern files, patterns and rules at the awkward extremes, very large fields, saves interrupted partway, and above all the engines and the fate verdicts checked against the slowest, simplest way of getting the same answer. Fix what you find, each fix with a test that would have caught it, and tell me what you found. | The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its position and a non-zero code, and no run ends in a crash or a silent wrong count. | Generated copies of every kind of file (rule files, patterns in all three forms, the library index), each damaged on purpose in many ways and kept in scratch/. Plus 1,000 seeded random pattern-and-rule cases placed across region borders, power-of-two boundaries and far coordinates, a 100,000,000-cell random field, and awkward cases: an empty pattern, a single cell, a rule that switches empty space on. | See S9 | None new |
| 10 | **Experiment notebooks and reports** (add) | Keep my experiments in order: a plain-text notebook file that lists the steps of a study, re-runs them, and records the results beside them. | Running the notebook writes a result beside each of the six steps, and the two measured populations match direct runs of the same patterns. | A generated notebook file with six steps: load a rule, load two patterns, run each 1,000 steps, and measure population and bounding box. | See S10 | None new |

## Session plans

### S1 — Grid and simple rules (add)

**Turn-1 intent:** I want to make calab, a cellular automata laboratory in Rust for running and studying grid-based rule systems. Start with a grid of on and off cells where each cell's next state depends on how many of its eight neighbours are on. Let me choose the birth and survival counts and step it.

**Fixtures:** A generated 64 by 64 grid with a seeded random 30 percent of cells on, plus three hand-made small patterns: a still block, a three-cell blinker and a five-cell traveller.

**Hidden checks:** Under birth on 3 and survival on 2 or 3, the block is unchanged after a step, the blinker returns after two, and the traveller reappears one cell along the diagonal after four.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print a small grid as text, and report live-cell count per step for a 1,000 by 1,000 random start over 500 steps. | A 10 by 10 grid prints as ten lines of two characters, and a file of 500 rows gives the live count per step for the 1,000 by 1,000 seeded start. |
| With live counts written for all 500 steps | Offer edge choices: wrap around, dead border, or mirrored, and show they differ on a pattern that reaches the edge. | A traveller sent toward the edge gives three different live counts after 100 steps under the three edge choices, all printed. |
| Now that the three edge choices give three different answers | Pack cells into bits and step many at once, and report cells per second before and after. | Cells per second print before and after packing, with the after figure higher and the 500-step live counts unchanged. |
| Given a packed stepper that is faster with the same counts | Prove the fast stepper equals the simple one on 200 random grids and rules. | A test over 200 seeded random grids and rules reports zero differing cells between the two steppers. |
| As soon as the two steppers agree on every random grid and rule | Add one-dimensional rules by number as well, printing each step as a line of text. | A numbered one-dimensional rule prints 40 text lines from a single on cell, matching a hand-worked first eight lines for two rule numbers. |
| When one-dimensional rules match the hand-worked lines | Reject a rule string that makes no sense, with a clear message. | Rule strings with a count of 9, a missing separator and stray letters are each rejected with a message naming the bad part. |

### S2 — Rule language, states and neighbourhoods (add)

**Turn-1 intent:** Give me a small text language for writing rules, so I can describe more than neighbour counts: conditions on particular neighbours, named states and transitions. It should go beyond on and off, allowing several states, fading states, and different ideas of who counts as a neighbour.

**Fixtures:** A generated rule file of about 20 lines in the new language describing a three-state rule with conditions on the north and east neighbours, and a 16 by 16 seeded grid to step it on.

**Hidden checks:** The rule file loads, and stepping a 16 by 16 seeded grid with it prints the same result as a hand-coded version of the same rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a rule file that matches its hand-coded twin | Parse rule files with helpful errors giving line and column and what was expected. | Five rule files with planted mistakes each produce a message with the right line, column and the expected item. |
| Provided mistakes are reported with line, column and what was expected | Let a rule name its states and say which arrangements of neighbours count as the same under turning and flipping. | A rule declaring turn and flip symmetry gives the same result as the same rule written out with all eight arrangements listed. |
| With turn and flip symmetry declared in one line | Turn a rule into a lookup table for speed and report the table size. | The lookup table's printed entry count equals states to the power of the neighbourhood size, and the table stepper matches the direct one on 50 grids. |
| Once the lookup table steps the same as the direct rule | Add fading rules where a cell that dies passes through ageing states before it is empty. | Under a fading rule with five ageing states, a single dying cell is logged passing through each ageing state in order before becoming empty. |
| Assuming a dying cell fades through each ageing state in order | Add four-neighbour, six-neighbour on a honeycomb, and wider-range neighbourhoods. | A single on cell under a count-any rule has 4, 6 and 24 on neighbours counted around it for the four-neighbour, honeycomb and range-two choices. |
| Next, with four-neighbour, honeycomb and wider neighbourhoods counted correctly | Add rules that can be run backwards, and check a run forward then backward returns to the start. | A seeded field run 500 steps forward then 500 backward has zero cells different from the start. |

### S3 — Sparse infinite grid (add)

**Turn-1 intent:** Patterns grow forever. Drop the edges and store only the parts of the plane that have something in them.

**Fixtures:** A generated starting pattern of about 40 cells that sends out a new traveller every 30 steps, so the live count grows without end.

**Hidden checks:** After 3,000 steps with no edges the live count equals the count from a bounded grid big enough to hold the pattern, and the extent has grown past 1,000 cells across.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Run a pattern that grows steadily for 20,000 steps and report its extent and memory used. | After 20,000 steps the output prints the bounding box, live count and memory used, with the box growing in step with time. |
| With the bounding box growing in step with time | Release empty regions as they are left behind and show memory stays flat for a travelling pattern. | For a lone traveller run 100,000 steps, memory printed every 10,000 steps stays level and the stored-region count stays small. |
| Should memory stay level behind a lone traveller | Handle coordinates far from the origin, beyond the range of ordinary whole numbers, without error. | A traveller placed at a coordinate beyond the 64-bit range steps 1,000 times and prints its new coordinate exactly, shifted by 250 on each axis. |
| Now that coordinates beyond the ordinary range step exactly | Skip regions that are stable or repeating with period two, and report the speed gain on a mostly settled field. | On a settled field with one active corner, steps per second with skipping print several times higher than without, and the live counts match. |
| Given settled regions that are skipped | Step the active regions on several processor cores with results identical to one core. | A checksum of the grid after 2,000 steps on several cores equals the one-core checksum. |
| Then, with several cores matching the one-core checksum | Report bounding box, population and active-region count at any step. | A query at steps 0, 100 and 1,000 prints bounding box, population and active-region count, matching a brute-force count on the same pattern. |

### S4 — Fast repeated-pattern algorithm (add)

**Turn-1 intent:** For regular patterns I want to jump ahead billions of steps. Store the plane as nested quarters, share identical quarters, and remember what each one turns into.

**Fixtures:** The generated ever-growing pattern from the sparse-grid session and a generated 256 by 256 seeded random field.

**Hidden checks:** Jumping the random field ahead 1,024 steps with the nested-quarters method gives the same live count and checksum as 1,024 plain steps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Jump a growing pattern ahead by a power-of-two number of steps and check population against the plain stepper where both can run. | The growing pattern jumped ahead 65,536 steps prints the same population as the plain stepper run for the same count. |
| When the jump and the plain stepper agree on population | Advance by any exact step count, not just powers of two. | Advancing by 1,000,003 steps in one call gives the same checksum as plain stepping, and by 12,345 the same as 12,345 single steps. |
| As soon as any exact step count works | Report population at step one trillion of a steadily growing pattern as an exact big number. | The population at step 1,000,000,000,000 prints as an exact whole number that fits the pattern's steady growth formula checked at three smaller steps. |
| Having seen the trillion-step population as an exact number | Free unused stored quarters when memory passes a limit, without losing correctness. | With a memory limit set, the log shows stored quarters being freed, peak memory under the limit, and the same final population as the unlimited run. |
| With memory held under a limit | Support up to 256 states with rules from the language, in both the sparse grid and the fast algorithm. | A 256-state rule gives the same checksum after 200 steps in the sparse grid and in the fast algorithm. |
| Before moving on, provided many-state rules match in both engines | Choose between this method and the plain stepper automatically from how the run behaves, and say which was chosen. | The regular pattern prints that the nested method was chosen and the random field prints that the plain stepper was chosen, both with correct populations. |

### S5 — Speed and memory of the two engines (optimise)

**Turn-1 intent:** Both engines work; now make them quick. Measure first: time the plain sparse stepper on a 4,096 by 4,096 random field for 1,000 steps, and the nested-quarters method taking the ever-growing pattern to step one trillion, and tell me cells per second, peak memory and where the time goes in each. Then make them faster, report the numbers before and after, and show the checksums and populations are unchanged.

**Fixtures:** A generated 4,096 by 4,096 seeded random field at 30 percent density and the ever-growing pattern from the sparse-grid session, with the checksum after 1,000 steps and the exact population at step one trillion saved to scratch/ before any change.

**Hidden checks:** The reply gives a breakdown of where the time went for each engine, run time and peak memory before and after, and the checksum of the random field and the exact trillion-step population match the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | In the plain stepper, look at the work done at the borders between stored regions, where a cell's neighbours live next door. Measure its share of the time and cut it. | The share of time spent on region borders and cells per second print before and after, and the 1,000-step checksum is unchanged. |
| With the plain stepper's borders dealt with | Report how many distinct quarters and remembered results exist, and the hit rate. | The figures line prints distinct quarters, remembered results and hit rate, with the hit rate above 90 percent on the regular pattern. |
| Should looking up remembered results be the next slow spot | Count the look-ups and the steps each one takes in the store of shared quarters, and rebuild the store so a look-up is short even when it holds millions of entries. | Look-ups, mean steps per look-up and total time print before and after for the trillion-step run, and the exact population is unchanged. |
| Now that look-ups are short | Cut the memory each stored quarter takes: report bytes per quarter and peak memory before and after. | Bytes per quarter and peak memory print before and after, the after peak is under the stated limit, and the population matches. |
| Where exact big numbers are used even for small values | Measure what the big-number sums for populations and far coordinates cost, and use ordinary numbers whenever the value fits, switching over only when it must. | The share of time in big-number sums prints before and after, and populations and coordinates print exactly as before, including the case beyond the 64-bit range. |
| Before leaving speed work | Add a timing command that runs a fixed set of standard workloads (bounded field, sparse traveller, random field, trillion-step jump) and writes the times to a file, so a later slowdown is noticed at once. | The timing command prints one row per workload, writes them to a file, and a second run prints the percent change against that file for each row. |

### S6 — Pattern files, library and long-run fates (add)

**Turn-1 intent:** I need to save and load patterns in a compact run-length text form and in a plain picture-of-characters form, and keep them in a library. Then find out what a pattern does in the long run: does it die, freeze, repeat, or travel, and with what period and speed.

**Fixtures:** A generated set of 20 patterns from 3 by 3 up to 200 by 200 cells at seeded random densities, each with a rule and two comment lines. Plus a generated set of 12 small patterns with known fates: three that die, three that freeze, three that repeat with periods 2, 3 and 15, and three that travel.

**Hidden checks:** Each pattern saved in the run-length form and in the character-picture form reloads to the same cells, and the run-length files are smaller for the large ones. The tool prints a fate for each of the 12 known patterns that matches the known one, with the step at which the fate was settled.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report bad files clearly: wrong sizes, unknown characters, missing end mark. | Files with a wrong stated size, an unknown character and a missing end mark each give a message naming the fault and its position. |
| With faulty pattern files explained by fault and position | Save very large patterns in the nested-quarter form so a pattern with trillions of cells is a small file. | A pattern of over a trillion cells saves to a file under one megabyte and reopens with the same exact population. |
| Given a trillion-cell pattern that saves small and reopens exactly | Keep a library folder with an index: name, rule, size, population, notes, and search it by any of these. | The library index lists 30 generated patterns, and searches by name, rule, size range, population range and a word in the notes each return the expected entries. |
| Once the library can be searched five ways | Detect that a pattern repeats in place, and report its period, for periods up to several thousand. | A generated long-period pattern is reported as repeating in place with its exact period, and the cells at step zero and one period later are identical. |
| Now that long periods are found exactly | Detect patterns that repeat shifted, and report the direction and speed as a fraction. | Three travellers print direction and speed as fractions, such as one cell diagonally every four steps and one cell sideways every two. |
| Finally, with direction and speed printed as fractions | Split a settled field into its separate objects and count each kind, on a 2,000 by 2,000 random start. | The census of the settled 2,000 by 2,000 field prints a count per object kind, and the cells in all objects sum to the field's population. |

### S7 — One way to run any rule on any engine (refactor)

**Turn-1 intent:** There are now three engines (the packed bounded grid, the sparse plane and the nested-quarters method) and several kinds of rule (count strings, numbered one-dimensional rules, language rules with many states, backward-running ones), and each pairing was wired up by hand, with fate detection knowing too much about which engine is underneath. Tidy this so there is one way to say run this pattern under this rule for this many steps, whichever engine does it. Searching thousands of rules next depends on that. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date.

**Fixtures:** A set of 40 seeded sample commands covering every feature so far (each engine, each kind of rule, edge choices, big jumps, far coordinates, the three file forms, library searches, fate detection, a census), with their outputs and checksums saved to scratch/ before the tidy-up.

**Hidden checks:** The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one way of running a rule and what each engine must provide.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Now that every engine is driven the same way | Each kind of rule is still turned into something steppable by its own code. Give all of them one prepared form that every engine accepts, with the lookup table as one choice inside it. | The reply names the per-rule code paths removed, a test runs each kind of rule on each engine that supports it through the one form, and the 40 samples are byte-identical. |
| With rules prepared one way | Coordinates and populations are ordinary numbers in some places and exact big numbers in others, with conversions scattered about. Give them one type each, used everywhere. | The reply lists the conversions removed, the far-coordinate and trillion-step samples print exactly as before, and the tests pass. |
| Where three file forms are read and written by unrelated code | Put the run-length, character-picture and nested-quarter forms behind one common shape for reading and writing, with the form picked from the file itself. | A command reads each sample pattern without being told its form and writes it in each of the three, the round-trip tests are unchanged, and the samples match. |
| Seeing errors reported differently by each command | Give named errors and exit codes one list and one way of reporting, with the wording unchanged. | A printed list shows every named error with its exit code, each still reached by a test, and the bad-input outputs are identical to before. |
| Once errors share one list | Split the code by subject (rules, rule language, engines, big numbers, pattern files, library, fates, commands) with a short note at the top of each part saying what belongs there. | The reply lists each part with its line count and purpose, no part is over the stated size, and the samples and tests are unchanged. |
| Before rule search goes in | Tidy the tests too: one shared test that puts every engine through the same seeded grids and rules against the simplest stepper, shared helpers for small patterns, and no copies of the same check. | The test list prints with the count before and after, every engine appears in the shared test's output, every removed test is named beside the one that covers it, and the suite passes. |

### S8 — Rule search and statistics over many runs (add)

**Turn-1 intent:** Search the space of rules for ones that do something I ask for, such as supporting travelling patterns or staying lively without exploding. And measure rules in bulk: density over time, and how fast damage spreads from one flipped cell.

**Fixtures:** A generated list of 20 seeded random birth and survival rules and, for each, 10 seeded random 128 by 128 starts. Plus the rule with birth on 3 and survival on 2 or 3 with 50 seeded random starts of 256 by 256 at 50 percent density.

**Hidden checks:** Each rule prints a behaviour label and a score, and four known rules planted in the list (one empty, one frozen, one filling the grid, one lively) get the matching labels. For the 50 starts a table prints mean density at steps 0, 10, 100 and 1,000, falling from 0.5 toward a low steady value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Score a rule by long-run behaviour from random starts: dies, freezes, explodes or stays active. | The score table shows for each rule the share of starts that die, freeze, explode or stay active, with shares summing to 100 percent. |
| With die, freeze, explode and stay-active shares summing to 100 percent | Scan 10,000 seeded random rules across processor cores and list the 50 most active-but-bounded. | The scan writes 50 rules sorted by score, and the list from several cores is byte-identical to the one-core list for the same seed. |
| As soon as the 10,000-rule scan gives the same list on any number of cores | Search within one rule for small travelling patterns by trying all starts up to a given size. | Every traveller printed for the chosen rule is confirmed by stepping it for its period and finding the same shape shifted. |
| Given travellers confirmed by stepping them through their period | Run 500 seeded random starts of a rule and report mean and spread of density at chosen steps. | The 500-start table adds a spread column, and rerunning with the same seeds prints the same digits. |
| Assuming the same seeds print the same density digits | Flip one cell and track how the difference spreads, giving a spreading speed. | The count of differing cells and the radius of the difference print over time for 100 single-cell flips, with a mean spreading speed in cells per step. |
| Then, with a spreading speed measured from single-cell flips | Sweep starting density from 1 to 99 percent and report the final state at each. | A 99-row table gives final density and fate for each starting density, with the extreme rows ending empty. |

### S9 — Hardening engines, files and verdicts (reliability)

**Turn-1 intent:** I am about to base written studies on this, so go looking for faults yourself across everything built so far: broken rule and pattern files, patterns and rules at the awkward extremes, very large fields, saves interrupted partway, and above all the engines and the fate verdicts checked against the slowest, simplest way of getting the same answer. Fix what you find, each fix with a test that would have caught it, and tell me what you found.

**Fixtures:** Generated copies of every kind of file (rule files, patterns in all three forms, the library index), each damaged on purpose in many ways and kept in scratch/. Plus 1,000 seeded random pattern-and-rule cases placed across region borders, power-of-two boundaries and far coordinates, a 100,000,000-cell random field, and awkward cases: an empty pattern, a single cell, a rule that switches empty space on.

**Hidden checks:** The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its position and a non-zero code, and no run ends in a crash or a silent wrong count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Having heard the first list of faults | Go through every way a rule file, a pattern file in any of the three forms or the library index can be malformed: cut off halfway, a run count of zero or far too large, a stated size that does not match, a state number the rule does not have, an empty file. Make sure each gives a clear message with the position, not a crash. | A table lists each kind of damage tried on each kind of file with the message it now gives, every case exits with a non-zero code, and each has a test. |
| With broken files answered clearly | Put all three engines and every kind of rule through 1,000 seeded cases against the simplest stepper, with patterns set deliberately across region borders, across power-of-two boundaries, at far coordinates, and for step counts of zero, one and odd numbers. | The run prints the number of cases per engine and zero differing cells, with a test added for every case that had to be fixed. |
| For patterns and rules at the awkward extremes | Hunt for trouble at the edges: an empty pattern, a single cell, a rule under which empty space switches on so the whole unbounded plane changes at once, a step count beyond the 64-bit range, a jump on a pattern that dies. Each must give a right answer or a named refusal. | A printed list of the extreme cases shows each one giving a result checked by hand or a named message, with tests for those that were wrong before. |
| Whenever a save could be cut off halfway | Let a long rule scan save its progress so it can be stopped and resumed, and make that and the saving of a pattern and of the library index safe against being interrupted: cut the write at many points and show that either the old file is whole or the new one is, and that a scan stopped and resumed ends the same as one never stopped. | A test cuts the write at 200 points and each time the file loads as old, loads as new or is refused by name, and a 10,000-rule scan stopped partway and resumed gives a list byte-identical to an unbroken run's. |
| Now that interrupted saves are safe | Try a 100,000,000-cell random field in each engine and a random field in the nested-quarters method, where nothing repeats and its store can balloon. Each must work within a stated memory limit, fall back to the plain stepper, or stop with a clear message. | Each case prints its time and peak memory with the engine finally used or a named limit message, and the populations agree wherever two engines finish. |
| Should a fate verdict ever claim more than was proved | Check the fate detector for overconfidence: on patterns whose period or settling time lies beyond the steps it looked at, it must say undecided with the number of steps tried, never a wrong fate. Compare its verdicts with brute-force stepping on 200 seeded small patterns. | The comparison prints the count of verdicts agreeing with brute force, zero wrong fates, and the undecided cases each with the step limit that was reached. |

### S10 — Experiment notebooks and reports (add)

**Turn-1 intent:** Keep my experiments in order: a plain-text notebook file that lists the steps of a study, re-runs them, and records the results beside them.

**Fixtures:** A generated notebook file with six steps: load a rule, load two patterns, run each 1,000 steps, and measure population and bounding box.

**Hidden checks:** Running the notebook writes a result beside each of the six steps, and the two measured populations match direct runs of the same patterns.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Define the notebook layout: rule, patterns, runs, measurements, and run one from start to finish. | A notebook using all four section kinds runs from start to finish, and one with an unknown section name is rejected with its line. |
| When a notebook using all four section kinds runs end to end | Re-run only steps whose inputs changed and mark the rest as reused. | After editing one pattern, the re-run marks the steps depending on it as run and the other steps as reused. |
| With unchanged steps marked as reused | Record seeds, settings and file checksums so the same notebook gives the same digits elsewhere. | The notebook's record lists seeds, settings and a checksum per file, and a run in a fresh folder gives a byte-identical results file. |
| Once a fresh folder gives a byte-identical results file | Write a plain-text report with tables and small character pictures of key patterns. | The report file has a table per measurement and a character picture of each key pattern whose on-cell count equals the reported population. |
| Following a report whose pictures match the reported populations | Compare two notebook results and list which numbers changed. | Comparing two results that differ in one seed lists exactly the numbers that changed with old and new values. |
| Last of all, with two results compared number by number | Add a self-test that runs a set of short notebooks and compares them with stored results. | The self-test runs five short notebooks, prints pass or fail for each against stored results, and exits zero when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
