# tower-defence-simulator — Tower defence simulator

## Persona

Level designer who tries each change on a realistic level and reports what happened.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The folder starts as a Cargo binary with src/main.rs and one test. The program is called towersim, and its first smoke check reads a 5 by 3 level grid written inside the test and prints the enemy path from the entry to the base with its length in squares. Use only the Rust standard library, no outside crates and no network access. Hand-written levels go in levels/ and tower and enemy tables in data/, while generated levels, wave files, build lists and run results go in scratch/, which is not kept in the repository.

## Product thinking

I design levels for an original tower defence game and I need a simulator that plays a level without anyone at the controls and tells me whether it is fair. The difficulty is that everything interacts: enemy speed against tower range, slowing and splash effects stacking, money arriving just in time or one wave too late, and flying or splitting enemies that break a layout built for walkers. I need maps and paths, waves, towers with targeting rules, upgrades and an economy, a wave editor driven by text commands, a solver that searches for a winning build, a difficulty grade for each level, and level packs with replays. Runs must be exact and repeatable so two results can be compared number for number.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map and paths** (add) | I'm working on towersim, a tower defence simulator in Rust that plays a level without anyone at the controls and tells whether the level is fair. Levels are drawn as text grids. To begin, read a level file with ground, blocked squares, places where towers may be built, entry points and the base, and work out the path enemies will walk. | For each level the command prints the path as a list of squares from entry to base and its length, and a test confirms each step is to a neighbouring open square. | Three generated level grids of 20 by 15 squares, each with one entry, one base, about 40 blocked squares and 25 build squares. | See S1 | None new |
| 2 | **Enemies and waves** (add) | Now the enemies. Define enemy kinds in a data file with health, speed, armour and reward, and waves as groups that start at set times, then run the clock and report who reaches the base. | With no towers the run reports all 120 enemies reaching the base, each with an arrival time equal to its start time plus path length divided by speed. | A generated enemy file of 5 kinds with health 20 to 400 and speed 1 to 4, and a wave file of 6 waves totalling 120 enemies. | See S2 | None new |
| 3 | **Towers and targeting** (add) | Add towers. Each kind has range, damage, firing rate and cost from a data file; I place them from a build list and they shoot enemies in range. | The run prints kills and leaks that sum to 30, and a test with one tower and one enemy confirms the shot count equals time in range times firing rate. | A generated tower file of 4 kinds with range 2 to 6 and cost 50 to 300, a build list of 8 placements, and one wave of 30 enemies. | See S3 | None new |
| 4 | **Upgrades and economy** (add) | Bring in money. I start with some gold, kills pay rewards, towers cost gold, and each tower has upgrade steps that cost more and improve it. A build list says what to buy and when. | The run prints gold after every purchase and kill, the balance never goes below zero, and final gold equals start plus rewards minus spending. | A generated level with 200 starting gold, 4 tower kinds each with 3 upgrade steps, 10 waves, and a build list of 12 timed purchases. | See S4 | None new |
| 5 | **Hardening round** (reliability) | I am about to pile effects and odd enemies on top of this, so first go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Begin with the files I write by hand: go through every way a level grid, an enemy table, a tower table, a wave file and a build list can be malformed (empty, cut off halfway, ragged rows, a negative number, a huge number, a name used twice, a purchase on a square that is not a build square) and make sure each gives a clear message with file, line and column, never a crash. Tell me what you found. | Every damaged file ends with a message naming the file, line and column and a non-zero exit, none ends in a panic, and the reply lists each fault found with the test added for it. | A generated folder scratch/broken/ of at least 60 damaged files, a dozen for each of the five kinds of file, each made from a good file by one named kind of damage. | See S5 | None new |
| 6 | **Special effects and unusual enemies** (add) | Towers need more than damage, and I need the enemies that break my layouts. Add slowing, poison over time, splash damage in a radius, stun and armour breaking, each with a strength and a length of time. Then add flyers that ignore the path and go straight for the base, and splitters that break into smaller enemies when killed. | Single-tower tests show speed cut by the stated share for the stated time, poison total equal to rate times time, splash hitting every enemy within the radius, a stunned enemy not moving and armour lowered; flyer arrival times equal straight-line distance divided by speed, and killing all splitters produces 20 children with 30 enemies counted for that wave. | A generated set of 5 effect towers (slow, poison, splash, stun, armour break) with one wave of 40 enemies in a tight group, and a generated level with a winding 60-square path, one wave of 20 flyers and one wave of 10 splitters that each break into 2 smaller enemies. | See S6 | None new |
| 7 | **Tidy-up of the simulation core** (refactor) | The solver I want next will need to run a level thousands of times, stop at a wave, change the build and carry on. I doubt the code can do that as it has grown: I expect one long step routine where movement, targeting, shots, effects, abilities and gold are tangled together, tied to the command that prints the report. Tidy it. A run should be something the rest of the program calls with a level and a build and gets back a result record; the whole state of a run should be one value that can be copied at a wave boundary and continued later; and each effect and enemy ability should be one entry in a table. No number in any report may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the same 40 runs give byte-identical report files before and after the tidy-up, and a test copies a run's state at the end of wave 5, continues both copies and gets the same final result as a straight run. | A generated folder scratch/before/ holding the full reports (timeline, tower report, economy report, effect report) of 40 runs made with the code as it stands, covering every tower kind, effect, enemy ability, flyer and splitter on levels of three sizes. | See S7 | None new |
| 8 | **Automatic solver and difficulty grading** (add) | This is the big one. Given a level, search for a build list that wins without losing a life, and tell me the cheapest one you can find. Then use the solver to grade the level: how much spare gold the best build has, how many different builds win, and how exact the timing has to be. | The solver prints a build list and its cost, and running that list through the simulator ends with zero lives lost; the grade printout gives spare gold, count of winning builds and timing slack for each of the four levels, in the order easy, medium, hard, with the last marked as not winnable. | A generated level of 15 by 12 squares with 10 waves, 400 starting gold, 3 tower kinds and 20 build squares, and four generated levels of 10 waves each built to be easy, medium, hard and unwinnable by scaling enemy health. | See S8 | None new |
| 9 | **Speed pass on solving and grading** (optimise) | Solving and grading are where the waiting will be, so do a speed pass. Time the search on a 30-wave level with a fixed seed and budget of tries, and time the grading of 20 levels; tell me where the time goes (running waves, finding targets, copying state, the search itself), then make both clearly faster. I want the numbers before and after, and the build found and every grade must be the same. | The reply says where the time went, prints simulated waves per second and total time before and after for both jobs with the later figures clearly better, and the build list and all 20 grade printouts are byte-identical to the kept ones. | A generated 30-wave level of 25 by 20 squares with 5 tower kinds, and a generated folder of 20 levels of 10 waves each, with the solver's build list and the 20 grade printouts from the code as it stands kept in scratch/ for comparison. | See S9 | None new |
| 10 | **Wave editor, level packs and replays** (add) | Wrap it up with the tools I will use every day. First an editor driven by text commands so I do not hand-type wave files: add, copy, move and remove groups, change counts and timings, and save the result. Then packs: a folder of levels with shared tower and enemy files and an order, with one command to check, grade and summarise the whole pack, and replays of any run. | The wave file saved by the editor holds exactly the groups, counts and times a test expects after the 20 commands and loads in the simulator; the pack command prints a check, grade and summary line for four levels and reports the planted error in the fifth by file and line, and a replay of one run prints the same final lives and gold. | A generated starting wave file of 5 waves with 3 groups each and a script of 20 editor commands, plus a generated pack folder of 5 levels with shared tower and enemy files, an order file and one level with a planted error. | See S10 | None new |

## Session plans

### S1 — Map and paths (add)

**Turn-1 intent:** I'm working on towersim, a tower defence simulator in Rust that plays a level without anyone at the controls and tells whether the level is fair. Levels are drawn as text grids. To begin, read a level file with ground, blocked squares, places where towers may be built, entry points and the base, and work out the path enemies will walk.

**Fixtures:** Three generated level grids of 20 by 15 squares, each with one entry, one base, about 40 blocked squares and 25 build squares.

**Hidden checks:** For each level the command prints the path as a list of squares from entry to base and its length, and a test confirms each step is to a neighbouring open square.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report level file mistakes with line and column: no entry, no base, a row of the wrong length, an unknown symbol, or an entry that cannot reach the base. | Five faulty level files (no entry, no base, short row, unknown symbol, walled-in entry) each give a message with the line and column of the fault. |
| With the path found | Support several entries and several bases, send each enemy to its nearest base by walking distance, and print each path length. | A level with three entries and two bases prints one path per entry with its length, and each ends at the base with the smaller walking distance. |
| Now that several paths print | Add terrain that changes walking speed (mud, road) and choose the quickest path instead of the shortest, showing both when they differ. | On a level with mud and road the output prints both the shortest and the quickest path with their travel times, and the quickest has the lower time. |
| Where quickest and shortest differ correctly | Let towers block ground on open-field levels: re-route enemies when a tower is placed and refuse a placement that would seal off the base. | Placing a tower on the path prints a new longer path, and a placement that would seal the base is refused with the path left unchanged. |
| As soon as blocking placements are refused | Add fixed waypoint paths as a second level style, where the file lists the route and enemies follow it smoothly between points at exact distances. | A waypoint level's enemy position printed at set times lies on the listed route, and the distance travelled equals speed times time within a small tolerance. |
| Should a 200 by 200 level take long to path | Speed it up and report the time before and after. | Pathing a 200 by 200 level prints times before and after, with the later one lower and the same path length. |

### S2 — Enemies and waves (add)

**Turn-1 intent:** Now the enemies. Define enemy kinds in a data file with health, speed, armour and reward, and waves as groups that start at set times, then run the clock and report who reaches the base.

**Fixtures:** A generated enemy file of 5 kinds with health 20 to 400 and speed 1 to 4, and a wave file of 6 waves totalling 120 enemies.

**Hidden checks:** With no towers the run reports all 120 enemies reaching the base, each with an arrival time equal to its start time plus path length divided by speed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Run in fixed small time steps so the result is exactly the same every time, and print a timeline of entries, positions at chosen times and arrivals. | Two runs print identical timelines, with every entry, the positions at times 10, 20 and 30, and every arrival. |
| Given a timeline that repeats exactly | Add wave details: gaps between enemies, mixed groups, a delay before a group, different entries, and a wave that starts early when the field is empty. | A wave file using gaps, a mixed group, a delayed group, a second entry and an early-start rule produces entry times in the timeline that match hand-worked values in a test. |
| When mixed waves run | Add base lives, a different life cost per enemy kind, and defeat when lives run out, with the time and the enemy that ended it. | With 20 base lives and per-kind life costs the run ends in defeat, printing the time and the enemy kind that took the last life. |
| Provided defeat is reported | Check wave files on load: unknown enemy kind, negative gap, a group sent to an entry that does not exist, each with its line. | A wave file with an unknown kind, a negative gap and a missing entry reports all three with their line numbers. |
| With wave mistakes reported by line | Add scaling: each later wave can multiply health and count by a rule in the file, and a command prints a table of total health and reward per wave for 50 waves. | The 50-wave table prints total health and reward per wave, and rows 1, 10 and 50 match the scaling rule worked by hand. |
| For 20,000 enemies on the field that run slowly | Speed the run up, with results unchanged, and report steps per second before and after. | A 20,000-enemy run prints steps per second before and after, the later figure higher, with identical arrival counts and times. |

### S3 — Towers and targeting (add)

**Turn-1 intent:** Add towers. Each kind has range, damage, firing rate and cost from a data file; I place them from a build list and they shoot enemies in range.

**Fixtures:** A generated tower file of 4 kinds with range 2 to 6 and cost 50 to 300, a build list of 8 placements, and one wave of 30 enemies.

**Hidden checks:** The run prints kills and leaks that sum to 30, and a test with one tower and one enemy confirms the shot count equals time in range times firing rate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add targeting rules I can set per tower: first along the path, last, strongest, weakest, nearest. Show on one test wave that each rule picks a different enemy. | On one test wave with a fixed moment in time, the five targeting rules print five different chosen enemy numbers. |
| Assuming the rules pick differently | Add shots that take time to fly: a shot can miss a fast enemy or land on one that is already dead, and wasted shots are counted. | With shot flight time on, the run reports a count of missed and wasted shots above zero for a fast enemy kind, and total damage dealt drops accordingly. |
| With flying shots counted | Add armour and damage types (piercing, blast, fire) with a table of how each type does against each armour, read from a file. | A damage table file of 3 types by 3 armours loads, and single-shot tests show damage equal to base damage times the table entry. |
| After the damage table applies | Add a per-tower report after a run: shots, hits, damage dealt, kills, time spent idle and damage wasted on overkill. | The tower report has a row per tower, and the sums of kills and damage across towers equal the run's totals, with overkill shown separately. |
| Now that the tower report prints | Add turning time and a minimum range for some towers, and blocked squares that stop line of sight for towers that need it. | A slow-turning tower fires later than an instant one in the timeline, an enemy inside the minimum range is not shot, and a blocked square between tower and enemy stops the shot. |
| Where line of sight blocks shots | Make finding targets fast with 300 towers and thousands of enemies, and report the time. | A run with 300 towers and 5,000 enemies prints the target-finding time, and the kills match the slow method's. |

### S4 — Upgrades and economy (add)

**Turn-1 intent:** Bring in money. I start with some gold, kills pay rewards, towers cost gold, and each tower has upgrade steps that cost more and improve it. A build list says what to buy and when.

**Fixtures:** A generated level with 200 starting gold, 4 tower kinds each with 3 upgrade steps, 10 waves, and a build list of 12 timed purchases.

**Hidden checks:** The run prints gold after every purchase and kill, the balance never goes below zero, and final gold equals start plus rewards minus spending.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Refuse purchases I cannot afford at that moment, and add a build-list mode that waits until the gold is there, reporting when each purchase actually happened. | A purchase at a moment of too little gold is refused in strict mode, and in waiting mode the report lists the later time each purchase actually happened. |
| As waiting purchases are reported | Add upgrade paths that branch: a tower takes one of two lines and the other is then closed, all defined in the tower file. | A tower upgraded down one branch is refused an upgrade from the other branch with a message, and its stats match the chosen branch in the tower file. |
| When branches lock | Add selling at part of the money spent, interest paid on unspent gold between waves, and a bonus for calling the next wave early. | Selling returns the stated share of money spent, interest between waves equals the rate times unspent gold, and an early call adds the stated bonus, all shown as separate lines. |
| Provided interest and bonuses add up | Print an economy report for each wave: income by source, spending, gold in hand, and the value of everything built. | The economy report has a row per wave whose income by source minus spending equals the change in gold in hand, plus a built-value column. |
| After the economy report prints | Check a tower file for value mistakes: an upgrade that costs more yet lowers damage per second, or a step that is better in every way than a dearer one. | A tower file with two planted faults (a dearer upgrade with lower damage per second, a step beaten in every way by a cheaper one) lists both by tower and step. |
| Assuming the value check finds its planted mistakes | Add a table of damage per second per gold for every tower and upgrade step against each armour type. | The table has one row per tower and upgrade step and one column per armour type, and three spot-checked cells equal damage per second divided by total cost. |

### S5 — Hardening round (reliability)

**Turn-1 intent:** I am about to pile effects and odd enemies on top of this, so first go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Begin with the files I write by hand: go through every way a level grid, an enemy table, a tower table, a wave file and a build list can be malformed (empty, cut off halfway, ragged rows, a negative number, a huge number, a name used twice, a purchase on a square that is not a build square) and make sure each gives a clear message with file, line and column, never a crash. Tell me what you found.

**Fixtures:** A generated folder scratch/broken/ of at least 60 damaged files, a dozen for each of the five kinds of file, each made from a good file by one named kind of damage.

**Hidden checks:** Every damaged file ends with a message naming the file, line and column and a non-zero exit, none ends in a panic, and the reply lists each fault found with the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged file gets a clear message | Check the simulator against an independent way of working out the same result: for 300 small generated cases with one or two towers on a straight path, work out shots, kills, leaks and final gold by plain arithmetic inside the tests and compare. | The reply states how many of the 300 cases agreed at first, describes each disagreement and which side was wrong, and the final run shows all 300 equal in shots, kills, leaks and gold. |
| With the arithmetic agreeing on every small case | Go after exactness: find every place where a result could depend on rounding or on the order things happen to be stored in, such as two towers picking a target in the same step or two enemies arriving together, and fix each under a stated rule. | A 10-wave level run 20 times, with towers and enemy groups listed in shuffled order in their files, prints the same final lives, gold and per-tower report every time, and the reply lists the stated tie rules. |
| Next, with ties settled by stated rules | Add checks that hold at every time step in test runs: every enemy that entered is on the field, killed or leaked, exactly once; gold equals start plus income minus spending; no tower sits on a square that is not a build square; no enemy is off the path. Run 50 generated levels with the checks on. | The 50 runs finish with zero broken checks, and the reply lists any that fired on the way with the fix and test for each. |
| Should any size make the run fall over | Push the sizes and edges: a level with a path one square long, a 300 by 300 level, a wave of one million enemies, a wave file with no waves, a tower with zero range, a firing rate faster than the time step, a build list of 5,000 purchases. | Each of the seven cases finishes or is refused with a clear message, and the reply gives the time and peak memory for the large ones. |
| Given clean results at every size tried | Work through the awkward moments on purpose: an enemy killed on the step it reaches the base, a tower sold with a shot in the air, a purchase and a reward at the same instant, an upgrade bought while the tower is turning, a re-route that happens while enemies are on the blocked square. | At least ten named cases each have a test with a stated expected result, and the reply says which behaved wrongly before and how each was settled. |
| Before effects go in | Compare the time-step run with a much finer step on 40 generated levels and tell me how far the results drift; where a coarse step changes who wins, find the cause and fix it or state the limit clearly. | The reply gives a table of lives and gold at the normal and the fine step for all 40 levels, the levels with a different outcome are explained one by one, and a test pins the agreed behaviour. |

### S6 — Special effects and unusual enemies (add)

**Turn-1 intent:** Towers need more than damage, and I need the enemies that break my layouts. Add slowing, poison over time, splash damage in a radius, stun and armour breaking, each with a strength and a length of time. Then add flyers that ignore the path and go straight for the base, and splitters that break into smaller enemies when killed.

**Fixtures:** A generated set of 5 effect towers (slow, poison, splash, stun, armour break) with one wave of 40 enemies in a tight group, and a generated level with a winding 60-square path, one wave of 20 flyers and one wave of 10 splitters that each break into 2 smaller enemies.

**Hidden checks:** Single-tower tests show speed cut by the stated share for the stated time, poison total equal to rate times time, splash hitting every enemy within the radius, a stunned enemy not moving and armour lowered; flyer arrival times equal straight-line distance divided by speed, and killing all splitters produces 20 children with 30 enemies counted for that wave.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Define stacking rules: the strongest slow wins, poisons add up to a limit, a stun cannot be chained forever. State the rules and test each one. | Three tests show two slows giving the stronger only, poison stacking stopping at the limit, and a second stun inside the guard time having no effect. |
| With the stacking rules holding | Add aura towers that make nearby towers fire faster or reach farther, and stop two of the same aura from doubling up. | A tower beside an aura tower shows the raised firing rate or range, and beside two of the same aura shows the same figure as with one. |
| After auras apply | Add enemy abilities: a healer that restores those around it, a shield that soaks the first hits, resistance to slowing, and a burst of speed when hurt. | Tests show a healer raising neighbours' health, a shield absorbing the first stated number of hits, a resistant enemy slowed less, and a hurt enemy's speed rising below the stated health. |
| Now that enemy abilities run | Make towers declare whether they can hit ground, air or both, and warn when a level has flyers but the build has nothing that can reach them. | A ground-only tower never shoots a flyer in the timeline, and a build with no air-capable tower on a flyer level prints a warning. |
| When the no-air-defence warning appears | Let splitters split several levels deep, with children placed along the path behind the parent and rewards and lives counted correctly for every piece. | A splitter set to three levels deep with 2 children each yields 15 pieces in total, children appear behind the parent's position, and rewards and lives sum over all pieces. |
| Provided deep splits count correctly | Make splash and chain effects treat air and ground correctly, and make the "first" targeting rule compare a flyer's remaining distance fairly with a walker's. | A ground-only splash leaves flyers in its radius undamaged, a chain skips enemies it cannot hit, and 'first' picks whichever of flyer or walker has less remaining distance. |

### S7 — Tidy-up of the simulation core (refactor)

**Turn-1 intent:** The solver I want next will need to run a level thousands of times, stop at a wave, change the build and carry on. I doubt the code can do that as it has grown: I expect one long step routine where movement, targeting, shots, effects, abilities and gold are tangled together, tied to the command that prints the report. Tidy it. A run should be something the rest of the program calls with a level and a build and gets back a result record; the whole state of a run should be one value that can be copied at a wave boundary and continued later; and each effect and enemy ability should be one entry in a table. No number in any report may change. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated folder scratch/before/ holding the full reports (timeline, tower report, economy report, effect report) of 40 runs made with the code as it stands, covering every tower kind, effect, enemy ability, flyer and splitter on levels of three sizes.

**Hidden checks:** The whole test suite passes, the same 40 runs give byte-identical report files before and after the tidy-up, and a test copies a run's state at the end of wave 5, continues both copies and gets the same final result as a straight run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once all 40 reports match byte for byte | Make the reports come from one stream of events (entered, shot, hit, effect applied, killed, leaked, bought, sold) that the run produces, so that a new report is a new reader of the stream and the rules contain no printing. | The 40 report files stay byte-identical, the reply shows no printing left inside the rules code, and a test rebuilds the tower report for one run from its event stream alone. |
| With reports built from the event stream | Give the four file readers one shared way of reading: one piece that tracks file, line and column and builds the messages, used by the level, enemy, tower and wave readers. | The messages for the 60 damaged files from the hardening round are byte-identical before and after, and the reply gives the count of source lines in the readers before and after. |
| Next, provided the damaged-file messages are unchanged | Store enemies, towers and shots in one consistent way with stable numbers for each, so that a shot can name its target safely after other enemies have died and nothing depends on where an item sits in a list. | The 40 reports stay byte-identical, and a test kills enemies in the middle of a volley and shows every remaining shot landing on or missing its own named target. |
| Should any rule still be written in two places | Look for rules that exist twice, such as damage against armour in the run and in the value table, or path time in the wave table and in the run, and leave each with one home. | The reply lists each doubled rule and where it now lives, and the value tables, wave tables and the 40 reports are identical before and after. |
| After the doubled rules are gone | Arrange the tests to match: helpers that build a small level and a small build in one line, tests grouped by area, and the 40 saved reports kept as a standing check that any later change can be run against. | The same number of tests or more run as before, a single command compares all 40 saved reports and prints 40 matches, and the reply gives the test counts before and after. |
| Before the solver goes in | Write the notes on how the program is organised: the state of a run, the order of work inside one time step, the event stream, the tables of effects and abilities, and a short recipe for adding a new effect. | The notes name every source file with one line on what it owns, and following the recipe in a test adds a made-up effect that shows up in the run and in the effect report. |

### S8 — Automatic solver and difficulty grading (add)

**Turn-1 intent:** This is the big one. Given a level, search for a build list that wins without losing a life, and tell me the cheapest one you can find. Then use the solver to grade the level: how much spare gold the best build has, how many different builds win, and how exact the timing has to be.

**Fixtures:** A generated level of 15 by 12 squares with 10 waves, 400 starting gold, 3 tower kinds and 20 build squares, and four generated levels of 10 waves each built to be easy, medium, hard and unwinnable by scaling enemy health.

**Hidden checks:** The solver prints a build list and its cost, and running that list through the simulator ends with zero lives lost; the grade printout gives spare gold, count of winning builds and timing slack for each of the four levels, in the order easy, medium, hard, with the last marked as not winnable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Start with a simple greedy builder (always buy what adds the most damage where enemies spend the most time) and report how far it gets and where it leaks. | The greedy builder prints its build list, the wave it first leaks on, the number of leaks and the path square where most got through. |
| With the greedy builder reporting its leaks | Add a real search that improves a build by trying changes (move, swap, upgrade, change the timing) and keeps the best, with a time budget and a seed. | With a 30-second budget and seed 4 the search prints a result at least as good as the greedy one, and the same seed gives the same build twice. |
| As soon as the search beats the greedy builder | Add limits I can set: no more than a number of towers, a banned tower kind, a fixed build for the first five waves. Say clearly when no win was found within the budget. | Builds found under a tower cap, a banned kind and a fixed opening all obey those limits, and an impossible limit prints 'no win found within the budget'. |
| Now that limits on the search are respected | Define the grade from measured parts (margin of the cheapest win, share of random sensible builds that win, lives lost by the greedy builder) and print the parts with the grade. | Each grade is printed with its three measured parts, and applying the stated formula to those parts in a test gives the same grade. |
| Given the parts printed with each grade | Give a per-wave difficulty curve, flag spikes where one wave is far harder than those around it, and name the enemy kind that causes it. | A level with one wave's health tripled shows that wave flagged as a spike on the per-wave curve and names the enemy kind behind it. |
| When spikes are flagged | Add a fairness check: a level that can only be won with one exact tower in one exact square is reported as a puzzle, with the proof. | A level built with a single winning square is reported as a puzzle, with the proof listing that every other tested tower and square loses. |

### S9 — Speed pass on solving and grading (optimise)

**Turn-1 intent:** Solving and grading are where the waiting will be, so do a speed pass. Time the search on a 30-wave level with a fixed seed and budget of tries, and time the grading of 20 levels; tell me where the time goes (running waves, finding targets, copying state, the search itself), then make both clearly faster. I want the numbers before and after, and the build found and every grade must be the same.

**Fixtures:** A generated 30-wave level of 25 by 20 squares with 5 tower kinds, and a generated folder of 20 levels of 10 waves each, with the solver's build list and the 20 grade printouts from the code as it stands kept in scratch/ for comparison.

**Hidden checks:** The reply says where the time went, prints simulated waves per second and total time before and after for both jobs with the later figures clearly better, and the build list and all 20 grade printouts are byte-identical to the kept ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the first before and after numbers reported | Stop re-running waves that a change cannot affect: when the search alters a purchase at wave 12, continue from the state kept at the end of wave 11 instead of starting from the first wave. | The search prints how many waves were simulated before and after for the same seed and budget, the later count is lower, and the build found is identical. |
| Once unaffected waves are skipped | Use several processor cores for the search and for grading, with the same answer for the same seed however many cores are used. | Runs on one core and on several print identical build lists and grades for the same seed, and the printed time is lower with several cores. |
| Should finding targets be the largest share of a run | Make finding targets fast with 300 towers and thousands of enemies, so a tower looks only at enemies near it, and keep every targeting rule's choice the same. | A run with 300 towers and 5,000 enemies prints steps per second before and after with the later figure higher, and its per-tower report is byte-identical. |
| After target finding is quick | Measure memory on a wave that splits into 50,000 pieces and on a search that keeps a state per wave, and cut both down without changing results. | Peak memory and peak enemy count are printed before and after for both cases, the later memory figures are lower, and the run results are the same. |
| Given grades that still match the kept ones | Store grading results keyed by the contents of the level and its tower and enemy tables, so unchanged levels are not graded again, and say what makes a stored result out of date. | Grading the 20 levels a second time prints the time saved and 20 reused results, and editing one level's wave file causes exactly that level to be graded again. |
| Before moving on, provided no result has shifted | Add a timing command that runs a fixed set (one long run, one search, five gradings) and prints the time for each, plus a test that fails when any result in that set changes. | The timing command prints three times and a checksum of the results, and the test compares that checksum with a stored value. |

### S10 — Wave editor, level packs and replays (add)

**Turn-1 intent:** Wrap it up with the tools I will use every day. First an editor driven by text commands so I do not hand-type wave files: add, copy, move and remove groups, change counts and timings, and save the result. Then packs: a folder of levels with shared tower and enemy files and an order, with one command to check, grade and summarise the whole pack, and replays of any run.

**Fixtures:** A generated starting wave file of 5 waves with 3 groups each and a script of 20 editor commands, plus a generated pack folder of 5 levels with shared tower and enemy files, an order file and one level with a planted error.

**Hidden checks:** The wave file saved by the editor holds exactly the groups, counts and times a test expects after the 20 commands and loads in the simulator; the pack command prints a check, grade and summary line for four levels and reports the planted error in the fifth by file and line, and a replay of one run prints the same final lives and gold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add undo and redo for every editor command, and a list command that shows a wave as a timeline in text. | After 10 commands, 10 undos return a file equal to the original and 10 redos return the edited one, and the list command prints groups in time order. |
| With undo and redo working | Add a generator that builds a full 40-wave set from a difficulty curve I describe (start, slope, a boss every tenth wave), from a seed. | A 40-wave set generated from seed 3 has total health per wave following the stated start and slope, a boss in waves 10, 20, 30 and 40, and is identical on a second run. |
| Assuming the generated set follows the curve | Add editor checks that warn before saving: a wave with no reward, two groups overlapping at one entry so tightly that enemies stack, a gap of more than a minute. | Saving a wave set with three planted problems prints three warnings (no reward, stacked groups, gap over a minute), each naming the wave. |
| After editor warnings appear | Write a pack report file: each level's grade, the cheapest winning cost, flagged spikes, and whether difficulty rises smoothly across the pack. | The pack report file has a row per level with grade, cheapest winning cost and spikes, and a line saying whether grades rise in pack order. |
| When the pack report is written | Save a run as a replay file with the level fingerprint, the seed and the build list, and play it back to the same final numbers. | A replay file holds the level fingerprint, seed and build list, and playing it back prints final lives, gold and kills equal to the original run. |
| Now that the replay matches | Detect a replay made on a level that has since changed, say what changed, and offer to re-run it on the new version with the differences listed. | After one square of a level is edited, the replay is flagged as made on an older version, the changed square is named, and the re-run lists differences in the results. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
