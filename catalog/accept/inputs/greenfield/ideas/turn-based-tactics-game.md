# turn-based-tactics-game — Turn-based tactics game

## Persona

Game designer who plays scripted test matches on realistic maps and reports what the game printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a game designer and I want an original turn-based squad tactics game that plays in the terminal, with tools I can use to build maps and judge balance. Tactics rules are fiddly to get right: movement costs over mixed ground, who can see whom around corners, cover that depends on direction, effects that last several turns, and a computer opponent that must play a sensible game without cheating. The product needs the rules engine, a text display and command input that can also be driven from a script file, a computer opponent, mission objectives, a map editor, a campaign with progression, saving and replays, and a simulator that plays thousands of matches to report on balance.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map, units and movement** (add) | Start the game: a grid map with open ground, rough ground, walls and water, two squads of soldiers, and turns where each soldier can move up to its movement allowance. Print the map as text, and let me give moves as typed commands or from a script file so a match can be replayed exactly. Make a sample 24 by 16 map. | The map prints as 16 lines of 24 characters with 8 soldier marks, running the script twice gives identical final maps, and a move longer than the allowance or into a wall or water is refused. | A generated 24 by 16 map with open ground, a patch of rough ground, 3 wall runs and a strip of water, two squads of 4 soldiers each, and a script file of 20 move commands. | See S1 | None new |
| 2 | **Combat rules** (add) | Add fighting. A soldier can shoot an enemy in range: work out a hit chance from distance and weapon, roll with a seeded random source, and apply damage. Print the forecast before the shot and the result after. | The forecast line prints a hit chance and damage range, the result line prints hit or miss and the target's health before and after, and the same seed gives the same result on a rerun while a target out of range is refused. | The 24 by 16 sample map with two soldiers placed 6 cells apart in the open, one rifle-type weapon with a set range and damage of 3 to 5, and random seed 42. | See S2 | None new |
| 3 | **Line of sight and cover** (add) | Soldiers should only shoot what they can see. Work out which cells each soldier sees, with walls blocking the view, and hide enemies that nobody on my side can see. | The visible-cell list for a soldier contains no cell behind a wall on the straight line from it, and the printed map for my side shows only the 2 enemy soldiers in view while the 2 behind walls are absent. | A generated 24 by 16 map with an L-shaped wall, a walled room with one doorway and 4 soldiers per side, two of the enemy soldiers placed behind walls. | See S3 | None new |
| 4 | **Abilities and status effects** (add) | Give soldiers classes with special abilities, such as a medic who heals, a scout who moves far, a heavy who suppresses, and a specialist who sets traps, with cool-down turns between uses. | The log shows the heal raising health by the stated amount, the scout moving beyond the normal allowance, the heavy applying suppression to its target and the trap being placed, and a second use before the cool-down ends is refused with the turns left. | Two squads of 4 soldiers, one of each class (medic, scout, heavy, specialist), on the sample map, with one soldier wounded to half health and a script of 12 commands that uses each ability once. | See S4 | None new |
| 5 | **Computer opponent** (add) | I want a computer opponent for the other squad. It should move its soldiers into cover, shoot when the odds are good, and never use information it should not have about hidden soldiers. | Over 20 seeded matches the log shows the computer's soldiers ending most turns on cover cells, shooting only at forecasts above its stated threshold, and never targeting or moving towards a soldier its side has not seen. | The sample map with cover objects added, 4 soldiers per side with the other squad run by the computer, 2 of my soldiers placed out of its sight, and seeds 1 to 20. | See S5 | None new |
| 6 | **Mission objectives** (add) | Matches should be more than wiping out the other side. Add mission kinds: reach an exit zone, hold a point for a number of turns, escort a carrier unit, destroy a target, and survive until a turn limit. | Each winning script ends with a mission-won line naming the objective and the turn it was met, and each losing script ends with a mission-lost line and its reason. | Five small generated missions on 16 by 12 maps, one per kind (exit zone, hold point for 4 turns, escort a carrier, destroy a target, survive 10 turns), each with a scripted winning line and a scripted losing line. | See S6 | None new |
| 7 | **Map editor** (add) | I need to build maps without hand-typing grids. Add an editor driven by typed commands or a script: set cells, fill rectangles, draw lines of wall, place units and zones, and save the map. | The saved map file loads in the game, and its cells, units and zones match the expected map text written out by hand for the script. | An editor script of 30 commands that builds a 32 by 20 map from empty: 4 filled rectangles, 6 wall lines, 12 single cells, 8 placed units and 2 zones, followed by a save. | See S7 | None new |
| 8 | **Campaign and progression** (add) | Link missions into a campaign. Soldiers who survive carry over, gain experience and ranks, and learn new abilities; the dead stay dead and recruits replace them. | After mission 2 the roster shows 4 survivors with raised experience and 2 fresh recruits at zero, the 2 dead soldiers are listed as dead and never return, and a soldier passing the rank threshold shows a new rank and ability. | A generated campaign of 5 short missions with a squad of 6 named soldiers and scripted play in which 2 soldiers die in mission 2. | See S8 | None new |
| 9 | **Save, load and replays** (add) | Save a match or a campaign at any point and load it later with nothing lost, including the state of the random source, so play continues exactly as it would have. | Loading the match save and printing the state gives text identical to the state printed just before saving, including every soldier's health, effects, ammunition and the random source's state value. | A seeded 20-turn scripted match on the sample map, saved after turn 8, plus a campaign save taken between missions 2 and 3. | See S9 | None new |
| 10 | **Balance simulation reports** (add) | Tell me whether the game is fair. Play thousands of computer-against-computer matches with seeds and report win rates by side, by squad line-up and by map. | The report prints win rates by side, by line-up and by map with match counts that add up to 2,400, wins plus losses plus draws equal the matches in every row, and a rerun with the same seeds gives the same report. | Three generated maps and 4 squad line-ups, played computer against computer for 2,400 seeded matches (100 per map, line-up pairing and side). | See S10 | None new |

## Session plans

### S1 — Map, units and movement (add)

**Turn-1 intent:** Start the game: a grid map with open ground, rough ground, walls and water, two squads of soldiers, and turns where each soldier can move up to its movement allowance. Print the map as text, and let me give moves as typed commands or from a script file so a match can be replayed exactly. Make a sample 24 by 16 map.

**Fixtures:** A generated 24 by 16 map with open ground, a patch of rough ground, 3 wall runs and a strip of water, two squads of 4 soldiers each, and a script file of 20 move commands.

**Hidden checks:** The map prints as 16 lines of 24 characters with 8 soldier marks, running the script twice gives identical final maps, and a move longer than the allowance or into a wall or water is refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make ground types cost different amounts to cross, and list every cell a chosen soldier can reach this turn with the cost. | The reachable-cell list for one soldier gives each cell with its cost, no cost exceeds the allowance, and a cell behind rough ground costs more than an equally distant cell over open ground. |
| If reachable cells are right | Stop soldiers passing through enemies, let them pass through friends but not stop on them, and explain a refused move in words. | A route through an enemy is refused and a stop on a friend's cell is refused, each with a sentence naming the blocking soldier, while a route passing through a friend is accepted. |
| Once refused moves are explained | Add height levels with a climbing cost, ladders, and drops that are too high to jump. | On a generated map with 3 height levels, climbing one level adds the stated cost, a ladder cell allows a two-level change, and a drop of 3 levels is refused with its reason. |
| If height works | Give each soldier action points shared between moving and acting, with a dash option that trades the action for extra movement. | A soldier with 2 action points can move and act or dash for double movement, and after a dash an attack command is refused with the points left shown as 0. |
| Once action points work | Load maps and squad line-ups from text files and report mistakes with line and column. | A map file and a line-up file load into the same state as the built-in sample, and three broken files (unknown symbol, uneven row, soldier on a wall) give messages with line and column. |
| If path finding on a 100 by 100 map is slow | Speed it up and report the time to list reachable cells for 40 soldiers. | On a generated 100 by 100 map the time to list reachable cells for 40 soldiers is printed before and after, and the lists are identical. |

### S2 — Combat rules (add)

**Turn-1 intent:** Add fighting. A soldier can shoot an enemy in range: work out a hit chance from distance and weapon, roll with a seeded random source, and apply damage. Print the forecast before the shot and the result after.

**Fixtures:** The 24 by 16 sample map with two soldiers placed 6 cells apart in the open, one rifle-type weapon with a set range and damage of 3 to 5, and random seed 42.

**Hidden checks:** The forecast line prints a hit chance and damage range, the result line prints hit or miss and the target's health before and after, and the same seed gives the same result on a rerun while a target out of range is refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add weapon kinds with different range curves, damage ranges, ammunition and reloading, defined in a data file. | A data file of 5 weapon kinds loads, the forecast for each differs at 3 and at 12 cells as its range curve says, firing lowers the ammunition count, and an empty weapon refuses to fire until reloaded. |
| If weapons load from the file | Add armour that reduces damage, critical hits, and a grazing hit, and show over 10,000 seeded test shots that the hit and damage shares match the forecast. | A table from 10,000 seeded test shots shows the hit, graze and critical shares each within 1.5 percentage points of the forecast, and average damage after armour within 2 percent of the expected value. |
| Once the shares match the forecast | Add close combat, and a watch stance where a soldier shoots the first enemy that moves in its view during the enemy turn. | A close-combat attack works only on an adjacent enemy, and a soldier on watch fires exactly once at the first enemy that moves within its view during the enemy turn, shown in the log. |
| If watch shots trigger correctly | Add grenades that damage an area, can destroy walls, and can hurt friends, with a forecast listing everyone who would be hit. | The grenade forecast lists every soldier in the blast area including a friend, the result damages exactly those listed, and a wall cell in the area becomes open ground on the printed map. |
| Once area damage works | Handle soldiers going down: wounded and bleeding for a few turns before dying, able to be stabilised by a squad mate. | A soldier reduced to zero health is shown as bleeding with a turn counter that falls each turn, dies at zero if left, and stays alive with the counter stopped when a squad mate stabilises them. |
| If the same seed gives a different match on a second run | Find where the randomness leaks and make matches repeat exactly. | Two full runs of a 30-turn scripted match with the same seed produce byte-identical logs, and the output names the fixed source of the earlier difference. |

### S3 — Line of sight and cover (add)

**Turn-1 intent:** Soldiers should only shoot what they can see. Work out which cells each soldier sees, with walls blocking the view, and hide enemies that nobody on my side can see.

**Fixtures:** A generated 24 by 16 map with an L-shaped wall, a walled room with one doorway and 4 soldiers per side, two of the enemy soldiers placed behind walls.

**Hidden checks:** The visible-cell list for a soldier contains no cell behind a wall on the straight line from it, and the printed map for my side shows only the 2 enemy soldiers in view while the 2 behind walls are absent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the view of a chosen soldier as a text map, and check that sight is mutual: if one sees the other, the other sees back. | The view of a chosen soldier prints as a text map with seen and unseen marks, and a test over every pair of open cells on the map finds 0 pairs where sight is one-way. |
| If sight is mutual in the tests | Add cover: low walls give half cover and high walls full cover, counted only when the cover lies between shooter and target, lowering the hit chance. | A target behind a low wall shows a lower forecast than in the open and lower still behind a high wall, and the same target shot from the side where no wall lies between gets no reduction. |
| Once directional cover works | Make flanking matter: a shot from the side or behind ignores the cover and gets a bonus, and the forecast says so. | A shot from behind the target prints a forecast line containing the word flanked with the bonus amount, and the hit chance is higher than the frontal shot at the same distance. |
| If flanking is reported | Let height extend view range and give a bonus when shooting downwards, and let smoke block sight for a few turns. | A soldier on height level 2 sees cells beyond the ground-level range and gets a stated bonus shooting down, and a smoke cell blocks sight through it for 3 turns and no longer on turn 4. |
| Once smoke blocks sight | Remember the last seen position of an enemy that moved out of view and show it as a marker that ages. | After an enemy steps out of view the map shows a marker at its last seen cell with an age that grows by 1 each turn and disappears at the stated age or when the enemy is seen again. |
| If view calculation for both squads each move is slow | Update only what changed and report the time per move on a large map. | On a generated 100 by 100 map with 20 soldiers per side the time per move is printed before and after, and the visible sets equal a full recalculation after each of 200 scripted moves. |

### S4 — Abilities and status effects (add)

**Turn-1 intent:** Give soldiers classes with special abilities, such as a medic who heals, a scout who moves far, a heavy who suppresses, and a specialist who sets traps, with cool-down turns between uses.

**Fixtures:** Two squads of 4 soldiers, one of each class (medic, scout, heavy, specialist), on the sample map, with one soldier wounded to half health and a script of 12 commands that uses each ability once.

**Hidden checks:** The log shows the heal raising health by the stated amount, the scout moving beyond the normal allowance, the heavy applying suppression to its target and the trap being placed, and a second use before the cool-down ends is refused with the turns left.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add lasting effects with a turn count: burning, poisoned, stunned, suppressed, shielded, each with clear rules for when it ticks and when it ends. | Each of the five effects shows a turn counter in the status output that falls by one at the stated moment, burning and poison deal their damage on each tick, and each effect is gone when its count reaches zero. |
| If effects tick and end correctly | Define what happens when effects meet: which ones stack, which refresh, which cancel each other, and print the table. | The printed table covers every pair of effects with stack, refresh or cancel, and tests applying each pair confirm the result shown in the table. |
| Once the stacking table holds in tests | Add ground effects that stay on the map, such as fire that spreads across grass and is stopped by water, lasting several turns. | A fire started on a grass patch next to water covers more grass cells each turn in the printed maps, never enters a water cell, and every fire cell is out after its stated number of turns. |
| If fire spreads by the rules | Define abilities and effects in a data file so I can add a new one without touching the rules engine, and reject a broken definition with a reason. | A new ability added only in the data file is usable in a scripted match with no code change, and three broken definitions (unknown effect, negative cool-down, missing range) are refused with a reason each. |
| Once data-defined abilities load | Add hidden traps and a stealth state that breaks when the soldier attacks or is seen up close. | An enemy stepping on a hidden trap takes its damage and the trap then shows on both sides' maps, and a stealthed soldier is absent from the enemy map until it attacks or an enemy comes within 2 cells. |
| If the order of effects at turn start gives odd results | Fix the order, write it down, and add tests for a soldier who is burning, poisoned and being healed together. | The turn-start order is printed as a numbered list, and tests for a soldier who is burning, poisoned and being healed give the exact health expected from that order. |

### S5 — Computer opponent (add)

**Turn-1 intent:** I want a computer opponent for the other squad. It should move its soldiers into cover, shoot when the odds are good, and never use information it should not have about hidden soldiers.

**Fixtures:** The sample map with cover objects added, 4 soldiers per side with the other squad run by the computer, 2 of my soldiers placed out of its sight, and seeds 1 to 20.

**Hidden checks:** Over 20 seeded matches the log shows the computer's soldiers ending most turns on cover cells, shooting only at forecasts above its stated threshold, and never targeting or moving towards a soldier its side has not seen.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the opponent's reasoning for each action on request: the options it weighed and the score of each. | With the reasoning option on, each action prints at least 3 options with scores, and the action taken is the one with the highest score. |
| If the reasoning prints | Make it use abilities sensibly: heal the wounded, throw a grenade at a cluster, set a watch stance when no good shot exists. | In scripted set-ups the computer heals a squad mate below half health, throws a grenade at 3 soldiers standing within one blast, and sets watch when its best shot forecast is under the threshold. |
| Once abilities are used | Coordinate the squad: focus fire on one target, flank a soldier in cover, and avoid bunching up where one grenade hits several. | Across 50 seeded matches the log counts show most of the computer's shots in a turn aimed at one target, at least some flanking shots, and fewer turns ending with 3 of its soldiers within one blast area than before. |
| If squad play is visible in the log | Add difficulty levels that differ in how far ahead it looks and how many mistakes it makes on purpose, not in hidden bonuses. | The three levels differ in the printed look-ahead depth and planned mistake rate, and a check of the combat log shows hit chances and damage identical to the player's for the same situations. |
| Once levels differ in results | Play 500 seeded matches of each level against the others and print the win table. | The win table from 500 seeded matches per pairing shows each higher level winning more than half against each lower one, with the same table on a rerun. |
| If the opponent takes too long to choose | Limit its thinking time per turn and report average and worst decision times. | With a limit of 200 ms the output prints average and worst decision times over 100 turns, and the worst is at or under the limit. |

### S6 — Mission objectives (add)

**Turn-1 intent:** Matches should be more than wiping out the other side. Add mission kinds: reach an exit zone, hold a point for a number of turns, escort a carrier unit, destroy a target, and survive until a turn limit.

**Fixtures:** Five small generated missions on 16 by 12 maps, one per kind (exit zone, hold point for 4 turns, escort a carrier, destroy a target, survive 10 turns), each with a scripted winning line and a scripted losing line.

**Hidden checks:** Each winning script ends with a mission-won line naming the objective and the turn it was met, and each losing script ends with a mission-lost line and its reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define a mission in a file with its map, squads, objectives, turn limit and optional side goals, and report a file that can never be won, such as an exit zone no one can reach. | A mission file with map, squads, objectives, turn limit and one side goal loads and plays, and a file whose exit zone is walled off is refused with a message naming the zone that cannot be reached. |
| If unwinnable missions are caught | Add reinforcements and timed events that fire on a turn number or when a zone is entered. | Reinforcements set for turn 5 appear on the map printed at turn 5 and not at turn 4, and a zone-entry event fires on the turn a soldier first steps in, once only. |
| Once events fire correctly | Make the computer opponent play for the objective, defending the point or hunting the carrier, instead of only chasing kills. | Over 20 seeded matches the computer keeps at least 2 soldiers within 3 cells of the hold point in most turns, and in escort missions most of its shots are aimed at the carrier. |
| If the opponent plays the objective | Add neutral units and civilians that move by themselves and count against the score if harmed. | Neutral units move by themselves each turn in the log, and a grenade that hurts a civilian lowers the printed score by the stated penalty. |
| Once neutral units work | Print a mission result with the objectives met, turns taken, losses and a star rating by rules in the mission file. | The result block lists each objective as met or not, turns taken, losses and a star rating, and the stars match the rules in the mission file for three scripted outcomes. |
| If two objectives complete in the same turn | Decide the order clearly, such as a win and a loss in the same turn, and cover it with tests. | Tests for a win and a loss arising in the same turn, and for two objectives met in the same turn, give the outcome that the printed order rule states. |

### S7 — Map editor (add)

**Turn-1 intent:** I need to build maps without hand-typing grids. Add an editor driven by typed commands or a script: set cells, fill rectangles, draw lines of wall, place units and zones, and save the map.

**Fixtures:** An editor script of 30 commands that builds a 32 by 20 map from empty: 4 filled rectangles, 6 wall lines, 12 single cells, 8 placed units and 2 zones, followed by a save.

**Hidden checks:** The saved map file loads in the game, and its cells, units and zones match the expected map text written out by hand for the script.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add undo and redo for every edit, and copy, paste, mirror and rotate for a region. | After 30 edits, 30 undos return the map text to empty and 30 redos return it to the final map exactly, and a region copied, rotated four times and pasted equals the original region. |
| If undo and redo are exact | Check a map before saving: both squads have enough start cells, every objective is reachable, no unit starts inside a wall, and list each problem with its cell. | A map with 4 planted problems (too few start cells for one squad, an objective walled off, a unit in a wall, a zone off the map) lists all 4 with their cells and refuses to save. |
| Once map checks work | Generate a random map from a seed and a few numbers (size, wall density, water share, cover density) that always passes the checks. | Generated maps for 200 seeds all pass the checks, the same seed gives the same map, and the measured wall, water and cover shares are within 3 percentage points of the numbers asked for. |
| If generated maps pass the checks | Report map fairness: for each side, the distance to the objectives, the amount of cover near the start, and the first turn the squads can see each other. | The fairness report prints three figures for each side, and on a map built lopsided on purpose the side nearer the objective shows the smaller distance. |
| Once the fairness report prints | Make a mirrored map generator for fair two-sided matches and confirm the fairness numbers are equal. | For 50 mirrored maps the fairness figures of the two sides are equal in every report, and the map text equals its own mirror image. |
| If the editor is slow on a 200 by 200 map | Speed up large fills and the checks and report the time. | On a 200 by 200 map the time for a full-map fill and for the checks is printed before and after, and the resulting map and problem list are the same. |

### S8 — Campaign and progression (add)

**Turn-1 intent:** Link missions into a campaign. Soldiers who survive carry over, gain experience and ranks, and learn new abilities; the dead stay dead and recruits replace them.

**Fixtures:** A generated campaign of 5 short missions with a squad of 6 named soldiers and scripted play in which 2 soldiers die in mission 2.

**Hidden checks:** After mission 2 the roster shows 4 survivors with raised experience and 2 fresh recruits at zero, the 2 dead soldiers are listed as dead and never return, and a soldier passing the rank threshold shows a new rank and ability.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add equipment and a supply budget between missions: buy weapons and armour, repair damage, and heal wounded soldiers over a number of missions. | The supply ledger after each mission shows the opening sum plus income minus purchases, repairs and healing equal to the closing sum, a purchase beyond the budget is refused, and a wounded soldier is unavailable for the stated number of missions. |
| If the budget adds up | Let the campaign branch: the next mission depends on whether the last was won, lost or won with a side goal. | Three scripted outcomes of mission 2 (won, lost, won with side goal) lead to three different next missions by name. |
| Once branching works | Define a campaign in a file and check it: every branch leads somewhere, no mission is unreachable, and the budget cannot go below zero on any path. | A campaign file loads and plays, and three broken files (a branch to a missing mission, a mission no path reaches, a path where the budget drops below zero) are each reported with the mission named. |
| If campaign files are checked | Add an ability tree per class with choices that exclude each other, and print a soldier's full record sheet. | The record sheet prints rank, experience, missions, kills, wounds and chosen abilities, and picking one ability makes its excluded partner refuse with a reason. |
| Once record sheets print | Scale enemy strength to the squad's rank within limits, and report the expected win chance of each mission from 200 simulated plays. | For each mission the output prints enemy strength at squad ranks 1, 3 and 5, staying within the stated limits, and a win chance from 200 simulated plays that repeats for the same seed. |
| If a weakened squad makes the campaign unwinnable | Detect that state and offer a recovery rule, and state the rule in the output. | A campaign state with 1 wounded soldier and no supply is reported as unwinnable, the recovery rule is printed in words, and after it applies the next mission can be started. |

### S9 — Save, load and replays (add)

**Turn-1 intent:** Save a match or a campaign at any point and load it later with nothing lost, including the state of the random source, so play continues exactly as it would have.

**Fixtures:** A seeded 20-turn scripted match on the sample map, saved after turn 8, plus a campaign save taken between missions 2 and 3.

**Hidden checks:** Loading the match save and printing the state gives text identical to the state printed just before saving, including every soldier's health, effects, ammunition and the random source's state value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the saved file reopens | Prove it: play a seeded match straight through, and again with a save and load in the middle, and show the final states are identical. | The final state text of the straight run and of the run with a save and load at turn 8 are byte-identical, and the output prints a matching check value for both. |
| If the two runs match | Record a replay as the list of commands and the seed, and replay it to rebuild any turn on request, printing the map at that turn. | A replay file holds the seed and 20 turns of commands, asking for turn 13 prints the same map as the live match showed at turn 13, and the final state matches. |
| Once replays rebuild any turn | Refuse a damaged or cut-off save file with a clear message, and keep the previous save untouched when writing fails half-way. | A save cut off at half length and one with a changed byte are refused with a clear message, and a save interrupted by a forced write failure leaves the earlier save file byte-identical to before. |
| If damaged saves are handled | Open saves written by an older version of the format by converting them, with a version number in the file. | A generated save in format version 1 opens in the current game with the same state as its version 2 twin, and the file's version number is printed on load. |
| Once old saves convert | Check a replay against the rules: a replay edited by hand to include an illegal move must be rejected with the turn and the reason. | A replay edited so a soldier moves 9 cells on turn 6 is rejected with turn 6 and the reason, while the unedited replay passes. |
| If a long campaign's replay is large | Store it compactly and report the size and the time to jump to the last turn. | For a generated 40-mission campaign replay the size is printed before and after compact storage, and the time to jump to the last turn is printed with the final state unchanged. |

### S10 — Balance simulation reports (add)

**Turn-1 intent:** Tell me whether the game is fair. Play thousands of computer-against-computer matches with seeds and report win rates by side, by squad line-up and by map.

**Fixtures:** Three generated maps and 4 squad line-ups, played computer against computer for 2,400 seeded matches (100 per map, line-up pairing and side).

**Hidden checks:** The report prints win rates by side, by line-up and by map with match counts that add up to 2,400, wins plus losses plus draws equal the matches in every row, and a rerun with the same seeds gives the same report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report per class and per weapon: how often picked, damage dealt, survival rate, and win rate when present, with the sample size beside each figure. | The per-class and per-weapon tables show pick count, damage dealt, survival rate and win rate when present, each with its sample size, and total damage equals the sum over the match logs. |
| If the tables print | Flag anything that looks too strong or too weak using a margin that accounts for the sample size, not just the raw percentage. | With one weapon's damage doubled in a test data file that weapon is flagged as too strong, and a class seen in only 12 matches with a 75 percent win rate is not flagged, with the margin printed. |
| Once flags account for sample size | Let me change one number in a data file, such as a weapon's damage, and print the before and after tables from the same seeds. | After changing one weapon's damage from 4 to 5 the before and after tables print side by side from the same seeds, and only rows touched by that weapon change by more than the noise margin. |
| If the comparison works | Search for a fair value automatically: adjust a chosen number until the win rate comes within a target band, and print the steps. | The search prints each step with the value tried and the win rate, and stops with the win rate inside the 48 to 52 percent band or with a line saying no value in range reaches it. |
| Once the search converges | Report match length, turns to first contact, and how often the side that moves first wins, per map. | Per map the report prints average match length, average turns to first contact and the first-mover win share, with the sample size beside each. |
| If 5,000 matches are slow | Use several processor cores with identical results to a single-core run and report matches per second. | The 5,000-match run on 1 core and on 4 cores writes byte-identical reports, and matches per second is printed for both with the 4-core figure higher. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
