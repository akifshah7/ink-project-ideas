# tower-defence-simulator — Tower defence simulator

## Persona

Level designer who tries each change on a realistic level and reports what happened.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I design levels for an original tower defence game and I need a simulator that plays a level without anyone at the controls and tells me whether it is fair. The difficulty is that everything interacts: enemy speed against tower range, slowing and splash effects stacking, money arriving just in time or one wave too late, and flying or splitting enemies that break a layout built for walkers. I need maps and paths, waves, towers with targeting rules, upgrades and an economy, a wave editor driven by text commands, a solver that searches for a winning build, a difficulty grade for each level, and level packs with replays. Runs must be exact and repeatable so two results can be compared number for number.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map and paths** (add) | I draw my levels as text grids. Read a level file with ground, blocked squares, places where towers may be built, entry points and the base, and work out the path enemies will walk. | For each level the command prints the path as a list of squares from entry to base and its length, and a test confirms each step is to a neighbouring open square. | Three generated level grids of 20 by 15 squares, each with one entry, one base, about 40 blocked squares and 25 build squares. | See S1 | None new |
| 2 | **Enemies and waves** (add) | Now the enemies. Define enemy kinds in a data file with health, speed, armour and reward, and waves as groups that start at set times, then run the clock and report who reaches the base. | With no towers the run reports all 120 enemies reaching the base, each with an arrival time equal to its start time plus path length divided by speed. | A generated enemy file of 5 kinds with health 20 to 400 and speed 1 to 4, and a wave file of 6 waves totalling 120 enemies. | See S2 | None new |
| 3 | **Towers and targeting** (add) | Add towers. Each kind has range, damage, firing rate and cost from a data file; I place them from a build list and they shoot enemies in range. | The run prints kills and leaks that sum to 30, and a test with one tower and one enemy confirms the shot count equals time in range times firing rate. | A generated tower file of 4 kinds with range 2 to 6 and cost 50 to 300, a build list of 8 placements, and one wave of 30 enemies. | See S3 | None new |
| 4 | **Upgrades and economy** (add) | Bring in money. I start with some gold, kills pay rewards, towers cost gold, and each tower has upgrade steps that cost more and improve it. A build list says what to buy and when. | The run prints gold after every purchase and kill, the balance never goes below zero, and final gold equals start plus rewards minus spending. | A generated level with 200 starting gold, 4 tower kinds each with 3 upgrade steps, 10 waves, and a build list of 12 timed purchases. | See S4 | None new |
| 5 | **Special effects** (add) | Towers need more than damage. Add slowing, poison over time, splash damage in a radius, stun, and armour breaking, each with a strength and a length of time. | Single-tower tests show a slowed enemy's speed cut by the stated share for the stated time, poison total equal to rate times time, splash hitting every enemy within the radius, a stunned enemy not moving, and armour lowered. | A generated set of 5 effect towers (slow, poison, splash, stun, armour break) and one wave of 40 enemies in a tight group. | See S5 | None new |
| 6 | **Wave editor** (add) | I need to edit waves without hand-typing files. Give me an editor driven by text commands: add, copy, move and remove groups, change counts and timings, and save the result as a wave file. | The saved wave file loads in the simulator without error and holds exactly the groups, counts and times a test expects after the 20 commands. | A generated starting wave file of 5 waves with 3 groups each, and a script of 20 editor commands that add, copy, move, remove and retime groups. | See S6 | None new |
| 7 | **Flying and splitting enemies** (add) | Two enemy kinds that break my layouts: flyers that ignore the path and go straight for the base, and splitters that break into smaller enemies when killed. | Flyer arrival times equal straight-line distance divided by speed, and killing all splitters produces 20 children, with 30 enemies counted for that wave. | A generated level with a winding 60-square path, one wave of 20 flyers and one wave of 10 splitters that each break into 2 smaller enemies. | See S7 | None new |
| 8 | **Automatic solver for a level** (add) | This is the big one. Given a level, search for a build list that wins without losing a life, and tell me the cheapest one you can find. | The solver prints a build list and its cost, and running that list through the simulator ends with zero lives lost. | A generated level of 15 by 12 squares with 10 waves, 400 starting gold, 3 tower kinds and 20 build squares. | See S8 | None new |
| 9 | **Difficulty grading** (add) | Use the solver to grade levels. For each level tell me how hard it is: how much spare gold the best build has, how many different builds win, and how exact the timing has to be. | The grade printout gives spare gold, count of winning builds and timing slack for each level, and the grades come out in the order easy, medium, hard, with the last marked as not winnable. | Four generated levels of 10 waves each, built to be easy, medium, hard and unwinnable by scaling enemy health. | See S9 | None new |
| 10 | **Level packs and replays** (add) | Wrap it up as packs. A pack is a folder of levels with shared tower and enemy files and an order; I want one command to check, grade and summarise a whole pack, and replays of any run. | The pack command prints a check, grade and summary line for four levels and reports the planted error in the fifth by file and line, and a replay of one run prints the same final lives and gold. | A generated pack folder of 5 levels with shared tower and enemy files, an order file and one level with a planted error. | See S10 | None new |

## Session plans

### S1 — Map and paths (add)

**Turn-1 intent:** I draw my levels as text grids. Read a level file with ground, blocked squares, places where towers may be built, entry points and the base, and work out the path enemies will walk.

**Fixtures:** Three generated level grids of 20 by 15 squares, each with one entry, one base, about 40 blocked squares and 25 build squares.

**Hidden checks:** For each level the command prints the path as a list of squares from entry to base and its length, and a test confirms each step is to a neighbouring open square.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report level file mistakes with line and column: no entry, no base, a row of the wrong length, an unknown symbol, or an entry that cannot reach the base. | Five faulty level files (no entry, no base, short row, unknown symbol, walled-in entry) each give a message with the line and column of the fault. |
| If the path is found | Support several entries and several bases, send each enemy to its nearest base by walking distance, and print each path length. | A level with three entries and two bases prints one path per entry with its length, and each ends at the base with the smaller walking distance. |
| Once several paths print | Add terrain that changes walking speed (mud, road) and choose the quickest path instead of the shortest, showing both when they differ. | On a level with mud and road the output prints both the shortest and the quickest path with their travel times, and the quickest has the lower time. |
| If quickest and shortest differ correctly | Let towers block ground on open-field levels: re-route enemies when a tower is placed and refuse a placement that would seal off the base. | Placing a tower on the path prints a new longer path, and a placement that would seal the base is refused with the path left unchanged. |
| Once blocking placements are refused | Add fixed waypoint paths as a second level style, where the file lists the route and enemies follow it smoothly between points at exact distances. | A waypoint level's enemy position printed at set times lies on the listed route, and the distance travelled equals speed times time within a small tolerance. |
| If a 200 by 200 level takes long to path | Speed it up and report the time before and after. | Pathing a 200 by 200 level prints times before and after, with the later one lower and the same path length. |

### S2 — Enemies and waves (add)

**Turn-1 intent:** Now the enemies. Define enemy kinds in a data file with health, speed, armour and reward, and waves as groups that start at set times, then run the clock and report who reaches the base.

**Fixtures:** A generated enemy file of 5 kinds with health 20 to 400 and speed 1 to 4, and a wave file of 6 waves totalling 120 enemies.

**Hidden checks:** With no towers the run reports all 120 enemies reaching the base, each with an arrival time equal to its start time plus path length divided by speed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run in fixed small time steps so the result is exactly the same every time, and print a timeline of entries, positions at chosen times and arrivals. | Two runs print identical timelines, with every entry, the positions at times 10, 20 and 30, and every arrival. |
| If the timeline is repeatable | Add wave details: gaps between enemies, mixed groups, a delay before a group, different entries, and a wave that starts early when the field is empty. | A wave file using gaps, a mixed group, a delayed group, a second entry and an early-start rule produces entry times in the timeline that match hand-worked values in a test. |
| Once mixed waves run | Add base lives, a different life cost per enemy kind, and defeat when lives run out, with the time and the enemy that ended it. | With 20 base lives and per-kind life costs the run ends in defeat, printing the time and the enemy kind that took the last life. |
| If defeat is reported | Check wave files on load: unknown enemy kind, negative gap, a group sent to an entry that does not exist, each with its line. | A wave file with an unknown kind, a negative gap and a missing entry reports all three with their line numbers. |
| Once wave mistakes are reported | Add scaling: each later wave can multiply health and count by a rule in the file, and a command prints a table of total health and reward per wave for 50 waves. | The 50-wave table prints total health and reward per wave, and rows 1, 10 and 50 match the scaling rule worked by hand. |
| If 20,000 enemies on the field run slowly | Speed the run up, with results unchanged, and report steps per second before and after. | A 20,000-enemy run prints steps per second before and after, the later figure higher, with identical arrival counts and times. |

### S3 — Towers and targeting (add)

**Turn-1 intent:** Add towers. Each kind has range, damage, firing rate and cost from a data file; I place them from a build list and they shoot enemies in range.

**Fixtures:** A generated tower file of 4 kinds with range 2 to 6 and cost 50 to 300, a build list of 8 placements, and one wave of 30 enemies.

**Hidden checks:** The run prints kills and leaks that sum to 30, and a test with one tower and one enemy confirms the shot count equals time in range times firing rate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add targeting rules I can set per tower: first along the path, last, strongest, weakest, nearest. Show on one test wave that each rule picks a different enemy. | On one test wave with a fixed moment in time, the five targeting rules print five different chosen enemy numbers. |
| If the rules pick differently | Add shots that take time to fly: a shot can miss a fast enemy or land on one that is already dead, and wasted shots are counted. | With shot flight time on, the run reports a count of missed and wasted shots above zero for a fast enemy kind, and total damage dealt drops accordingly. |
| Once flying shots are counted | Add armour and damage types (piercing, blast, fire) with a table of how each type does against each armour, read from a file. | A damage table file of 3 types by 3 armours loads, and single-shot tests show damage equal to base damage times the table entry. |
| If the damage table applies | Add a per-tower report after a run: shots, hits, damage dealt, kills, time spent idle and damage wasted on overkill. | The tower report has a row per tower, and the sums of kills and damage across towers equal the run's totals, with overkill shown separately. |
| Once the tower report prints | Add turning time and a minimum range for some towers, and blocked squares that stop line of sight for towers that need it. | A slow-turning tower fires later than an instant one in the timeline, an enemy inside the minimum range is not shot, and a blocked square between tower and enemy stops the shot. |
| If line of sight blocks shots | Make finding targets fast with 300 towers and thousands of enemies, and report the time. | A run with 300 towers and 5,000 enemies prints the target-finding time, and the kills match the slow method's. |

### S4 — Upgrades and economy (add)

**Turn-1 intent:** Bring in money. I start with some gold, kills pay rewards, towers cost gold, and each tower has upgrade steps that cost more and improve it. A build list says what to buy and when.

**Fixtures:** A generated level with 200 starting gold, 4 tower kinds each with 3 upgrade steps, 10 waves, and a build list of 12 timed purchases.

**Hidden checks:** The run prints gold after every purchase and kill, the balance never goes below zero, and final gold equals start plus rewards minus spending.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Refuse purchases I cannot afford at that moment, and add a build-list mode that waits until the gold is there, reporting when each purchase actually happened. | A purchase at a moment of too little gold is refused in strict mode, and in waiting mode the report lists the later time each purchase actually happened. |
| If waiting purchases are reported | Add upgrade paths that branch: a tower takes one of two lines and the other is then closed, all defined in the tower file. | A tower upgraded down one branch is refused an upgrade from the other branch with a message, and its stats match the chosen branch in the tower file. |
| Once branches lock | Add selling at part of the money spent, interest paid on unspent gold between waves, and a bonus for calling the next wave early. | Selling returns the stated share of money spent, interest between waves equals the rate times unspent gold, and an early call adds the stated bonus, all shown as separate lines. |
| If interest and bonuses add up | Print an economy report for each wave: income by source, spending, gold in hand, and the value of everything built. | The economy report has a row per wave whose income by source minus spending equals the change in gold in hand, plus a built-value column. |
| Once the economy report prints | Check a tower file for value mistakes: an upgrade that costs more yet lowers damage per second, or a step that is better in every way than a dearer one. | A tower file with two planted faults (a dearer upgrade with lower damage per second, a step beaten in every way by a cheaper one) lists both by tower and step. |
| If the value check finds its planted mistakes | Add a table of damage per second per gold for every tower and upgrade step against each armour type. | The table has one row per tower and upgrade step and one column per armour type, and three spot-checked cells equal damage per second divided by total cost. |

### S5 — Special effects (add)

**Turn-1 intent:** Towers need more than damage. Add slowing, poison over time, splash damage in a radius, stun, and armour breaking, each with a strength and a length of time.

**Fixtures:** A generated set of 5 effect towers (slow, poison, splash, stun, armour break) and one wave of 40 enemies in a tight group.

**Hidden checks:** Single-tower tests show a slowed enemy's speed cut by the stated share for the stated time, poison total equal to rate times time, splash hitting every enemy within the radius, a stunned enemy not moving, and armour lowered.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define stacking rules: the strongest slow wins, poisons add up to a limit, a stun cannot be chained forever. State the rules and test each one. | Three tests show two slows giving the stronger only, poison stacking stopping at the limit, and a second stun inside the guard time having no effect. |
| If the stacking rules hold | Add aura towers that make nearby towers fire faster or reach farther, and stop two of the same aura from doubling up. | A tower beside an aura tower shows the raised firing rate or range, and beside two of the same aura shows the same figure as with one. |
| Once auras apply | Add enemy abilities: a healer that restores those around it, a shield that soaks the first hits, resistance to slowing, and a burst of speed when hurt. | Tests show a healer raising neighbours' health, a shield absorbing the first stated number of hits, a resistant enemy slowed less, and a hurt enemy's speed rising below the stated health. |
| If enemy abilities run | Add chain lightning that jumps to the nearest enemy not yet hit, losing strength per jump, and beams that grow stronger the longer they stay on one target. | A chain shot's damage list falls by the stated share per jump with no enemy hit twice, and a beam's damage per step rises while it stays on one target and resets on a switch. |
| Once chains and beams work | Print an effect report: for each effect, total time applied, damage it caused, and how much path time slowing added. | The effect report lists time applied and damage per effect, and the added path time from slowing equals the difference in arrival times with slows off. |
| If the effect report prints | Keep results exactly repeatable with every effect running together on a 60-wave level, and prove it by comparing two runs. | Two runs of the 60-wave level with every effect active write result files that compare as identical byte for byte. |

### S6 — Wave editor (add)

**Turn-1 intent:** I need to edit waves without hand-typing files. Give me an editor driven by text commands: add, copy, move and remove groups, change counts and timings, and save the result as a wave file.

**Fixtures:** A generated starting wave file of 5 waves with 3 groups each, and a script of 20 editor commands that add, copy, move, remove and retime groups.

**Hidden checks:** The saved wave file loads in the simulator without error and holds exactly the groups, counts and times a test expects after the 20 commands.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add undo and redo for every editor command, and a list command that shows a wave as a timeline in text. | After 10 commands, 10 undos return a file equal to the original and 10 redos return the edited one, and the list command prints groups in time order. |
| If undo works | Add templates such as "rush", "tank line" and "mixed swarm" with settings, and a command that scales a whole wave to a target total health. | Each of the three templates fills a wave with its stated mix, and the scale command leaves the wave's total health within one enemy of the target. |
| Once templates fill a wave | Add a generator that builds a full 40-wave set from a difficulty curve I describe (start, slope, a boss every tenth wave), from a seed. | A 40-wave set generated from seed 3 has total health per wave following the stated start and slope, a boss in waves 10, 20, 30 and 40, and is identical on a second run. |
| If the generated set follows the curve | Add editor checks that warn before saving: a wave with no reward, two groups overlapping at one entry so tightly that enemies stack, a gap of more than a minute. | Saving a wave set with three planted problems prints three warnings (no reward, stacked groups, gap over a minute), each naming the wave. |
| Once warnings appear | Add a preview: run the wave being edited against a saved build and print lives lost and the tightest moment without leaving the editor. | The preview command prints lives lost and the time of the tightest moment, equal to the figures from a full simulator run of the same wave and build. |
| If the preview runs | Let an editor session be saved as a script of commands and run again on another level, with a clear message at the first command that fails. | A saved script replays on a second level to the same wave file, and on a level missing an entry it stops with a message naming the first failing command. |

### S7 — Flying and splitting enemies (add)

**Turn-1 intent:** Two enemy kinds that break my layouts: flyers that ignore the path and go straight for the base, and splitters that break into smaller enemies when killed.

**Fixtures:** A generated level with a winding 60-square path, one wave of 20 flyers and one wave of 10 splitters that each break into 2 smaller enemies.

**Hidden checks:** Flyer arrival times equal straight-line distance divided by speed, and killing all splitters produces 20 children, with 30 enemies counted for that wave.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make towers declare whether they can hit ground, air or both, and warn when a level has flyers but the build has nothing that can reach them. | A ground-only tower never shoots a flyer in the timeline, and a build with no air-capable tower on a flyer level prints a warning. |
| If the warning appears | Let splitters split several levels deep, with children placed along the path behind the parent and rewards and lives counted correctly for every piece. | A splitter set to three levels deep with 2 children each yields 15 pieces in total, children appear behind the parent's position, and rewards and lives sum over all pieces. |
| Once deep splits count correctly | Add burrowers that cannot be targeted for stretches of the path, and carriers that drop passengers when they die or at set points. | No shots are logged at a burrower during its hidden stretches, and a carrier releases its stated number of passengers at death and at the set points. |
| If carriers drop passengers | Make splash and chain effects treat air and ground correctly, and make the "first" targeting rule compare a flyer's remaining distance fairly with a walker's. | A ground-only splash leaves flyers in its radius undamaged, a chain skips enemies it cannot hit, and 'first' picks whichever of flyer or walker has less remaining distance. |
| Once flyers and walkers are ranked fairly | Add flight routes with their own waypoints and no-fly squares, and flyers that land and walk the rest of the way. | A flyer on a flight route passes its waypoints in order, never enters a no-fly square, and after its landing point its positions follow the ground path. |
| If a wave that splits into 50,000 pieces slows the run | Keep it fast and report the peak number of enemies and the time. | A wave that splits into 50,000 pieces prints the peak enemy count and run time, with kill and leak totals equal to the slow method's. |

### S8 — Automatic solver for a level (add)

**Turn-1 intent:** This is the big one. Given a level, search for a build list that wins without losing a life, and tell me the cheapest one you can find.

**Fixtures:** A generated level of 15 by 12 squares with 10 waves, 400 starting gold, 3 tower kinds and 20 build squares.

**Hidden checks:** The solver prints a build list and its cost, and running that list through the simulator ends with zero lives lost.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Start with a simple greedy builder (always buy what adds the most damage where enemies spend the most time) and report how far it gets and where it leaks. | The greedy builder prints its build list, the wave it first leaks on, the number of leaks and the path square where most got through. |
| If the greedy builder reports its leaks | Add a real search that improves a build by trying changes (move, swap, upgrade, change the timing) and keeps the best, with a time budget and a seed. | With a 30-second budget and seed 4 the search prints a result at least as good as the greedy one, and the same seed gives the same build twice. |
| Once the search beats the greedy builder | Report several different winning builds, not small variations of one, and say how they differ in tower mix. | The report lists at least three winning builds with a tower-mix count each, and each pair differs by more than the stated number of towers. |
| If different builds are found | Add limits I can set: no more than a number of towers, a banned tower kind, a fixed build for the first five waves. Say clearly when no win was found within the budget. | Builds found under a tower cap, a banned kind and a fixed opening all obey those limits, and an impossible limit prints 'no win found within the budget'. |
| If the search takes more than a few minutes on a 30-wave level | Speed it up by re-running only the waves that a change affects, and by using several processor cores with the same answer for the same seed. | The 30-wave search prints times before and after, and runs on one and several cores with the same seed give the same build list. |
| Once the search is quicker | Add the opposite search: find the weakest wave set, by total health, that beats a given build, to show where the build is thin. | The opposite search prints a wave set and its total health, the given build loses to it in the simulator, and it wins against the same set at 90 percent health. |

### S9 — Difficulty grading (add)

**Turn-1 intent:** Use the solver to grade levels. For each level tell me how hard it is: how much spare gold the best build has, how many different builds win, and how exact the timing has to be.

**Fixtures:** Four generated levels of 10 waves each, built to be easy, medium, hard and unwinnable by scaling enemy health.

**Hidden checks:** The grade printout gives spare gold, count of winning builds and timing slack for each level, and the grades come out in the order easy, medium, hard, with the last marked as not winnable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define the grade from measured parts (margin of the cheapest win, share of random sensible builds that win, lives lost by the greedy builder) and print the parts with the grade. | Each grade is printed with its three measured parts, and applying the stated formula to those parts in a test gives the same grade. |
| If the parts are printed | Give a per-wave difficulty curve, flag spikes where one wave is far harder than those around it, and name the enemy kind that causes it. | A level with one wave's health tripled shows that wave flagged as a spike on the per-wave curve and names the enemy kind behind it. |
| Once spikes are flagged | Add a fairness check: a level that can only be won with one exact tower in one exact square is reported as a puzzle, with the proof. | A level built with a single winning square is reported as a puzzle, with the proof listing that every other tested tower and square loses. |
| If puzzle levels are detected | Add tuning help: name a target grade and get suggested changes to wave health or starting gold that reach it, checked by running again. | The tuning command prints a suggested change to wave health or starting gold, and the re-run grade printed after applying it is within the stated margin of the target. |
| Once tuning reaches the target | Grade for three skill levels by limiting the solver (no selling, late reactions, no branch upgrades) and show the three grades side by side. | Three grades are printed side by side for the limited solvers, and the most limited one is never easier than the least limited. |
| If grading 20 levels takes too long | Store results keyed by the level contents so unchanged levels are not graded again, and report the time saved. | Grading 20 levels a second time with one level edited re-grades only that one and prints the time saved. |

### S10 — Level packs and replays (add)

**Turn-1 intent:** Wrap it up as packs. A pack is a folder of levels with shared tower and enemy files and an order; I want one command to check, grade and summarise a whole pack, and replays of any run.

**Fixtures:** A generated pack folder of 5 levels with shared tower and enemy files, an order file and one level with a planted error.

**Hidden checks:** The pack command prints a check, grade and summary line for four levels and reports the planted error in the fifth by file and line, and a replay of one run prints the same final lives and gold.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write a pack report file: each level's grade, the cheapest winning cost, flagged spikes, and whether difficulty rises smoothly across the pack. | The pack report file has a row per level with grade, cheapest winning cost and spikes, and a line saying whether grades rise in pack order. |
| If the pack report is written | Save a run as a replay file with the level fingerprint, the seed and the build list, and play it back to the same final numbers. | A replay file holds the level fingerprint, seed and build list, and playing it back prints final lives, gold and kills equal to the original run. |
| Once the replay matches | Detect a replay made on a level that has since changed, say what changed, and offer to re-run it on the new version with the differences listed. | After one square of a level is edited, the replay is flagged as made on an older version, the changed square is named, and the re-run lists differences in the results. |
| If changed levels are detected | Add unlock rules to a pack (towers that become available at certain levels, stars carried over) and check that every level can be won with what is unlocked by then. | With unlock rules in place the checker confirms each level is winnable with the towers unlocked by then, and flags a level that needs a tower unlocked later. |
| Once unlock rules are checked | Compare two versions of a pack and list levels whose grade moved by more than a set amount after a tower or enemy file was edited. | After one tower's damage is edited, the comparison of two pack versions lists exactly the levels whose grade moved by more than the set amount. |
| If the version comparison prints | Build an original sample pack of 12 levels with rising grades using the generator and solver, and include the full pack report. | The sample pack folder has 12 level files, grades in the report are in rising order, and the full report file is included. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
