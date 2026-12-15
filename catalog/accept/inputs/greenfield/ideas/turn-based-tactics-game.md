# turn-based-tactics-game — Turn-based tactics game

## Persona

Game designer who plays scripted test matches on realistic maps and reports what the game printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs for a command named squadline; its first smoke check, `squadline selfcheck`, prints a built-in map of 6 by 4 cells as four lines of text with two soldier marks and the number of cells the first soldier can reach this turn. Use only the Rust standard library, no outside crates and no network access. Weapon, ability and mission definitions that ship with the game go in data/; generated maps, command scripts, saves, replays and simulation output go in scratch/, which is not kept in the repository.

## Product thinking

I am a game designer and I want an original turn-based squad tactics game that plays in the terminal, with tools I can use to build maps and judge balance. Tactics rules are fiddly to get right: movement costs over mixed ground, who can see whom around corners, cover that depends on direction, effects that last several turns, and a computer opponent that must play a sensible game without cheating. The product needs the rules engine, a text display and command input that can also be driven from a script file, a computer opponent, mission objectives, a map editor, a campaign with progression, saving and replays, and a simulator that plays thousands of matches to report on balance.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map, units and movement** (add) | I want to make an original turn-based squad tactics game in Rust called squadline that plays in the terminal. Start the game: a grid map with open ground, rough ground, walls and water, two squads of soldiers, and turns where each soldier can move up to its movement allowance. Print the map as text, and let me give moves as typed commands or from a script file so a match can be replayed exactly. Make a sample 24 by 16 map. | The map prints as 16 lines of 24 characters with 8 soldier marks, running the script twice gives identical final maps, and a move longer than the allowance or into a wall or water is refused. | A generated 24 by 16 map with open ground, a patch of rough ground, 3 wall runs and a strip of water, two squads of 4 soldiers each, and a script file of 20 move commands. | See S1 | None new |
| 2 | **Combat, line of sight and cover** (add) | Add fighting. A soldier can shoot an enemy in range: work out a hit chance from distance and weapon, roll with a seeded random source, and apply damage. Print the forecast before the shot and the result after. Later in this session soldiers should only be able to shoot what they can see, and cover should count. | The forecast line prints a hit chance and damage range, the result line prints hit or miss and the target's health before and after, and the same seed gives the same result on a rerun while a target out of range is refused. | The 24 by 16 sample map with two soldiers placed 6 cells apart in the open, one rifle-type weapon with a set range and damage of 3 to 5, and random seed 42. | See S2 | None new |
| 3 | **Abilities and status effects** (add) | Give soldiers classes with special abilities, such as a medic who heals, a scout who moves far, a heavy who suppresses, and a specialist who sets traps, with cool-down turns between uses. | The log shows the heal raising health by the stated amount, the scout moving beyond the normal allowance, the heavy applying suppression to its target and the trap being placed, and a second use before the cool-down ends is refused with the turns left. | Two squads of 4 soldiers, one of each class (medic, scout, heavy, specialist), on the sample map, with one soldier wounded to half health and a script of 12 commands that uses each ability once. | See S3 | None new |
| 4 | **Reshaping the rules engine** (refactor) | The rules have grown inside the command handler: moving, shooting, abilities and effect ticks each change the match directly and print as they go, and the turn order is spread around. Before the computer opponent, which has to try moves out without really making them, reshape the engine: the whole match state is one plain value that can be copied, every action is a piece of data, and one function applies an action to a state and returns the list of things that happened, which the display then prints. Afterwards it should be easy to try an action on a copy and throw the copy away. What the game prints must not change. | The same 30 scripts give byte-identical logs afterwards, the whole test suite passes, a test applies an action to a copy of a state and shows the original unchanged, and the notes on how the program is organised are brought up to date. | 30 scripted matches in scratch/before/ with fixed seeds, between them covering movement over every ground type, every weapon, cover and flanking, watch shots, grenades, each ability and each lasting effect, with the full printed logs captured before the reshaping starts. | See S4 | None new |
| 5 | **Computer opponent** (add) | I want a computer opponent for the other squad. It should move its soldiers into cover, shoot when the odds are good, and never use information it should not have about hidden soldiers. | Over 20 seeded matches the log shows the computer's soldiers ending most turns on cover cells, shooting only at forecasts above its stated threshold, and never targeting or moving towards a soldier its side has not seen. | The sample map with cover objects added, 4 soldiers per side with the other squad run by the computer, 2 of my soldiers placed out of its sight, and seeds 1 to 20. | See S5 | None new |
| 6 | **Speed pass on the opponent and whole matches** (optimise) | The opponent thinks by trying actions on copies of the match, and soon thousands of whole matches will be played by machine, so do a proper speed pass now. Measure before changing anything, with the thinking-time limit switched off so results repeat: 500 seeded computer-against-computer matches on the sample map, and the time per decision on a 100 by 100 map with 20 soldiers per side. Split the time between copying the state, working out sight, finding paths and scoring options, and tell me where it goes. Then make it faster and report before and after numbers with identical match logs. | The reply gives the breakdown of where the time went, matches per second and average decision time before and after with both improved, and the 500 log checksums are identical to the saved ones. | The sample map with seeds 1 to 500 and a generated 100 by 100 map with 20 soldiers per side in scratch/speed/, with a checksum of every match log saved before the pass. | See S6 | None new |
| 7 | **Mission objectives and map editor** (add) | Matches should be more than wiping out the other side. Add mission kinds: reach an exit zone, hold a point for a number of turns, escort a carrier unit, destroy a target, and survive until a turn limit. Missions need maps, so the second half of this session is an editor for building them. | Each winning script ends with a mission-won line naming the objective and the turn it was met, and each losing script ends with a mission-lost line and its reason. | Five small generated missions on 16 by 12 maps, one per kind (exit zone, hold point for 4 turns, escort a carrier, destroy a target, survive 10 turns), each with a scripted winning line and a scripted losing line. | See S7 | None new |
| 8 | **Hardening the rules, the input and the files** (reliability) | Before a whole campaign depends on this, go looking for faults yourself and fix what you find, each fix with a test that would have caught it. Start with input: every way a typed command or a script line can be wrong (unknown words, missing numbers, cells off the map, a soldier who does not exist or is dead, acting out of turn, commands after the match has ended, an empty script, a line thousands of characters long) and every way a map, line-up, weapon, ability or mission file can be broken. Each must give a clear message, and a refused command must leave the match exactly as it was. Tell me what you found. | Every bad command is refused with a sentence saying why and the state text before and after is identical, every broken file is refused with line and column, nothing ends in a panic, the reply lists each fault found beside the test added for it, and the whole test suite passes. | A generated folder scratch/broken/ with at least 60 bad command lines and at least 30 broken files across the five file kinds, each with a one-line note of the expected message. | See S8 | None new |
| 9 | **Campaign, saving and replays** (add) | Link missions into a campaign. Soldiers who survive carry over, gain experience and ranks, and learn new abilities; the dead stay dead and recruits replace them. A campaign is long, so by the end of this session I must be able to save and load at any point and replay a match exactly. | After mission 2 the roster shows 4 survivors with raised experience and 2 fresh recruits at zero, the 2 dead soldiers are listed as dead and never return, and a soldier passing the rank threshold shows a new rank and ability. | A generated campaign of 5 short missions with a squad of 6 named soldiers and scripted play in which 2 soldiers die in mission 2. | See S9 | None new |
| 10 | **Balance simulation reports** (add) | Tell me whether the game is fair. Play thousands of computer-against-computer matches with seeds and report win rates by side, by squad line-up and by map. | The report prints win rates by side, by line-up and by map with match counts that add up to 2,400, wins plus losses plus draws equal the matches in every row, and a rerun with the same seeds gives the same report. | Three generated maps and 4 squad line-ups, played computer against computer for 2,400 seeded matches (100 per map, line-up pairing and side). | See S10 | None new |

## Session plans

### S1 — Map, units and movement (add)

**Turn-1 intent:** I want to make an original turn-based squad tactics game in Rust called squadline that plays in the terminal. Start the game: a grid map with open ground, rough ground, walls and water, two squads of soldiers, and turns where each soldier can move up to its movement allowance. Print the map as text, and let me give moves as typed commands or from a script file so a match can be replayed exactly. Make a sample 24 by 16 map.

**Fixtures:** A generated 24 by 16 map with open ground, a patch of rough ground, 3 wall runs and a strip of water, two squads of 4 soldiers each, and a script file of 20 move commands.

**Hidden checks:** The map prints as 16 lines of 24 characters with 8 soldier marks, running the script twice gives identical final maps, and a move longer than the allowance or into a wall or water is refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make ground types cost different amounts to cross, and list every cell a chosen soldier can reach this turn with the cost. | The reachable-cell list for one soldier gives each cell with its cost, no cost exceeds the allowance, and a cell behind rough ground costs more than an equally distant cell over open ground. |
| With reachable cells listed correctly | Stop soldiers passing through enemies, let them pass through friends but not stop on them, and explain a refused move in words. | A route through an enemy is refused and a stop on a friend's cell is refused, each with a sentence naming the blocking soldier, while a route passing through a friend is accepted. |
| Now that refused moves are explained | Add height levels with a climbing cost, ladders, and drops that are too high to jump. | On a generated map with 3 height levels, climbing one level adds the stated cost, a ladder cell allows a two-level change, and a drop of 3 levels is refused with its reason. |
| Given height levels that work | Give each soldier action points shared between moving and acting, with a dash option that trades the action for extra movement. | A soldier with 2 action points can move and act or dash for double movement, and after a dash an attack command is refused with the points left shown as 0. |
| As soon as action points work | Load maps and squad line-ups from text files and report mistakes with line and column. | A map file and a line-up file load into the same state as the built-in sample, and three broken files (unknown symbol, uneven row, soldier on a wall) give messages with line and column. |
| Should path finding on a 100 by 100 map be slow | Speed it up and report the time to list reachable cells for 40 soldiers. | On a generated 100 by 100 map the time to list reachable cells for 40 soldiers is printed before and after, and the lists are identical. |

### S2 — Combat, line of sight and cover (add)

**Turn-1 intent:** Add fighting. A soldier can shoot an enemy in range: work out a hit chance from distance and weapon, roll with a seeded random source, and apply damage. Print the forecast before the shot and the result after. Later in this session soldiers should only be able to shoot what they can see, and cover should count.

**Fixtures:** The 24 by 16 sample map with two soldiers placed 6 cells apart in the open, one rifle-type weapon with a set range and damage of 3 to 5, and random seed 42.

**Hidden checks:** The forecast line prints a hit chance and damage range, the result line prints hit or miss and the target's health before and after, and the same seed gives the same result on a rerun while a target out of range is refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add weapon kinds with different range curves, damage ranges, ammunition and reloading, defined in a data file. | A data file of 5 weapon kinds loads, the forecast for each differs at 3 and at 12 cells as its range curve says, firing lowers the ammunition count, and an empty weapon refuses to fire until reloaded. |
| With weapons loading from the file | Add armour that reduces damage, critical hits, and a grazing hit, and show over 10,000 seeded test shots that the hit and damage shares match the forecast. | A table from 10,000 seeded test shots shows the hit, graze and critical shares each within 1.5 percentage points of the forecast, and average damage after armour within 2 percent of the expected value. |
| Now that the shares match the forecast | Soldiers should only shoot what they can see. Work out which cells each soldier sees, with walls blocking the view, and hide enemies that nobody on my side can see. Use a generated 24 by 16 map with an L-shaped wall, a walled room with one doorway and 4 soldiers per side, two of the enemy soldiers placed behind walls. | The visible-cell list for a soldier contains no cell behind a wall on the straight line from it, and the printed map for my side shows only the 2 enemy soldiers in view while the 2 behind walls are absent. |
| Given enemies behind walls hidden from the map | Add cover: low walls give half cover and high walls full cover, counted only when the cover lies between shooter and target, lowering the hit chance. | A target behind a low wall shows a lower forecast than in the open and lower still behind a high wall, and the same target shot from the side where no wall lies between gets no reduction. |
| When directional cover works | Make flanking matter: a shot from the side or behind ignores the cover and gets a bonus, and the forecast says so. | A shot from behind the target prints a forecast line containing the word flanked with the bonus amount, and the hit chance is higher than the frontal shot at the same distance. |
| Next, with flanking reported | Add close combat, and a watch stance where a soldier shoots the first enemy that moves in its view during the enemy turn. | A close-combat attack works only on an adjacent enemy, and a soldier on watch fires exactly once at the first enemy that moves within its view during the enemy turn, shown in the log. |

### S3 — Abilities and status effects (add)

**Turn-1 intent:** Give soldiers classes with special abilities, such as a medic who heals, a scout who moves far, a heavy who suppresses, and a specialist who sets traps, with cool-down turns between uses.

**Fixtures:** Two squads of 4 soldiers, one of each class (medic, scout, heavy, specialist), on the sample map, with one soldier wounded to half health and a script of 12 commands that uses each ability once.

**Hidden checks:** The log shows the heal raising health by the stated amount, the scout moving beyond the normal allowance, the heavy applying suppression to its target and the trap being placed, and a second use before the cool-down ends is refused with the turns left.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add lasting effects with a turn count: burning, poisoned, stunned, suppressed, shielded, each with clear rules for when it ticks and when it ends. | Each of the five effects shows a turn counter in the status output that falls by one at the stated moment, burning and poison deal their damage on each tick, and each effect is gone when its count reaches zero. |
| With effects ticking and ending correctly | Define what happens when effects meet: which ones stack, which refresh, which cancel each other, and print the table. | The printed table covers every pair of effects with stack, refresh or cancel, and tests applying each pair confirm the result shown in the table. |
| Now that the stacking table holds in tests | Add grenades that damage an area, can destroy walls, and can hurt friends, with a forecast listing everyone who would be hit. | The grenade forecast lists every soldier in the blast area including a friend, the result damages exactly those listed, and a wall cell in the area becomes open ground on the printed map. |
| Provided area damage hits exactly those forecast | Define abilities and effects in a data file so I can add a new one without touching the rules engine, and reject a broken definition with a reason. | A new ability added only in the data file is usable in a scripted match with no code change, and three broken definitions (unknown effect, negative cool-down, missing range) are refused with a reason each. |
| As soon as data-defined abilities load | Add hidden traps and a stealth state that breaks when the soldier attacks or is seen up close. | An enemy stepping on a hidden trap takes its damage and the trap then shows on both sides' maps, and a stealthed soldier is absent from the enemy map until it attacks or an enemy comes within 2 cells. |
| Where several effects fall due at the start of one turn | Fix the order, write it down, and add tests for a soldier who is burning, poisoned and being healed together. | The turn-start order is printed as a numbered list, and tests for a soldier who is burning, poisoned and being healed give the exact health expected from that order. |

### S4 — Reshaping the rules engine (refactor)

**Turn-1 intent:** The rules have grown inside the command handler: moving, shooting, abilities and effect ticks each change the match directly and print as they go, and the turn order is spread around. Before the computer opponent, which has to try moves out without really making them, reshape the engine: the whole match state is one plain value that can be copied, every action is a piece of data, and one function applies an action to a state and returns the list of things that happened, which the display then prints. Afterwards it should be easy to try an action on a copy and throw the copy away. What the game prints must not change.

**Fixtures:** 30 scripted matches in scratch/before/ with fixed seeds, between them covering movement over every ground type, every weapon, cover and flanking, watch shots, grenades, each ability and each lasting effect, with the full printed logs captured before the reshaping starts.

**Hidden checks:** The same 30 scripts give byte-identical logs afterwards, the whole test suite passes, a test applies an action to a copy of a state and shows the original unchanged, and the notes on how the program is organised are brought up to date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 30 saved logs match | Whether a command is allowed is decided in many scattered checks. Add one function that lists every legal action for a soldier, and have the command handler refuse exactly what is not on that list. | Replaying the 30 scripts, every accepted command is on the legal list for its state and every refused one is not, the refusal sentences are unchanged, and the logs still match. |
| With one list of legal actions | The forecast and the actual shot each work out the hit chance with their own copy of the sums. Make them share one calculation so they can never drift apart. | The 10,000-shot table is identical to before, a test confirms forecast and resolution call the same calculation for 500 random situations, and the logs match. |
| Now that forecast and result share their sums | The random source is reached from several places. Make it part of the match state, so that a copied state carries its own copy and the same action on two copies gives the same outcome. | A test applies the same shot to two copies of one state and gets identical events, no random source exists outside the state as shown by a listing in the reply, and the 30 logs are byte-identical. |
| Where the display decides what a side may see | Hiding unseen enemies is done separately in the map print, the status list and the forecast. Build one view of the match for a given side and make everything that shows or lists things use it. | The printed maps and lists in the 30 logs are unchanged, a test checks that the view for one side never contains a soldier that side cannot see across 200 random states, and the notes name the view as the only thing the display may read. |
| Given an engine that returns events | Map, line-up, weapon and ability files are each read by their own code with their own error wording. Put them on one reader that reports line and column the same way. | The broken sample files from earlier sessions give the same messages as before, all four file kinds now report line and column, and the logs match. |
| Before the opponent work starts, provided nothing printed has changed | Split the code into a rules library with no printing in it and a thin terminal program on top, break up the files that have grown too long, and rewrite the notes on how the program is organised. | The rules library builds and its tests pass without the terminal program, no source file is longer than 600 lines, the 30 logs match, and the notes list each part with a one-line purpose. |

### S5 — Computer opponent (add)

**Turn-1 intent:** I want a computer opponent for the other squad. It should move its soldiers into cover, shoot when the odds are good, and never use information it should not have about hidden soldiers.

**Fixtures:** The sample map with cover objects added, 4 soldiers per side with the other squad run by the computer, 2 of my soldiers placed out of its sight, and seeds 1 to 20.

**Hidden checks:** Over 20 seeded matches the log shows the computer's soldiers ending most turns on cover cells, shooting only at forecasts above its stated threshold, and never targeting or moving towards a soldier its side has not seen.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print the opponent's reasoning for each action on request: the options it weighed and the score of each. | With the reasoning option on, each action prints at least 3 options with scores, and the action taken is the one with the highest score. |
| With the reasoning printed on request | Make it use abilities sensibly: heal the wounded, throw a grenade at a cluster, set a watch stance when no good shot exists. | In scripted set-ups the computer heals a squad mate below half health, throws a grenade at 3 soldiers standing within one blast, and sets watch when its best shot forecast is under the threshold. |
| Now that abilities are used sensibly | Coordinate the squad: focus fire on one target, flank a soldier in cover, and avoid bunching up where one grenade hits several. | Across 50 seeded matches the log counts show most of the computer's shots in a turn aimed at one target, at least some flanking shots, and fewer turns ending with 3 of its soldiers within one blast area than before. |
| Having seen squad play in the log counts | Add difficulty levels that differ in how far ahead it looks and how many mistakes it makes on purpose, not in hidden bonuses. | The three levels differ in the printed look-ahead depth and planned mistake rate, and a check of the combat log shows hit chances and damage identical to the player's for the same situations. |
| Assuming the levels differ in look-ahead and mistakes only | Play 500 seeded matches of each level against the others and print the win table. | The win table from 500 seeded matches per pairing shows each higher level winning more than half against each lower one, with the same table on a rerun. |
| In case the opponent takes too long to choose | Limit its thinking time per turn and report average and worst decision times. | With a limit of 200 ms the output prints average and worst decision times over 100 turns, and the worst is at or under the limit. |

### S6 — Speed pass on the opponent and whole matches (optimise)

**Turn-1 intent:** The opponent thinks by trying actions on copies of the match, and soon thousands of whole matches will be played by machine, so do a proper speed pass now. Measure before changing anything, with the thinking-time limit switched off so results repeat: 500 seeded computer-against-computer matches on the sample map, and the time per decision on a 100 by 100 map with 20 soldiers per side. Split the time between copying the state, working out sight, finding paths and scoring options, and tell me where it goes. Then make it faster and report before and after numbers with identical match logs.

**Fixtures:** The sample map with seeds 1 to 500 and a generated 100 by 100 map with 20 soldiers per side in scratch/speed/, with a checksum of every match log saved before the pass.

**Hidden checks:** The reply gives the breakdown of where the time went, matches per second and average decision time before and after with both improved, and the 500 log checksums are identical to the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Look at what a copy of the match costs. The map itself never changes during a look-ahead, so copies should share it instead of duplicating it. Report the bytes copied per decision before and after. | Bytes copied per decision are printed before and after with the second at least five times lower on the 100 by 100 map, and the 500 log checksums are unchanged. |
| With cheap copies | During look-ahead the same soldier's reachable cells are worked out again and again for the same position. Keep them for the length of one decision and count the path searches before and after. | The number of path searches per decision is printed before and after with the second at least three times lower, and the chosen actions in all 500 matches are identical. |
| Next, for sight during look-ahead | When a tried action moves nobody, the visible sets cannot have changed. Reuse them, and when one soldier moves, update only what that move can affect. | The count of full sight calculations per decision drops, the time before and after is printed, and a check build that compares every reused set with a full recalculation over 50 matches finds no difference. |
| Should scoring options dominate what is left | Stop examining an option as soon as it cannot beat the best found so far, and count the positions examined per decision before and after. | Positions examined per decision are printed before and after with the second lower, and the action taken is the same in every decision of the 500 matches. |
| Given faster single matches | Check memory over a long batch: 5,000 matches in one process should not grow, and logs should be written out as they are produced rather than held. | Peak memory after 500 and after 5,000 matches is printed and differs by less than 5 percent, and the first 500 log checksums are unchanged. |
| Before moving on, provided every checksum still matches | Add a timing command that plays a fixed set of 50 seeded matches and prints matches per second, average and worst decision time and a combined checksum, so a later slowdown or changed result is noticed. | The timing command prints the three figures and a checksum equal to the one in a saved file, and a test fails when the checksum differs. |

### S7 — Mission objectives and map editor (add)

**Turn-1 intent:** Matches should be more than wiping out the other side. Add mission kinds: reach an exit zone, hold a point for a number of turns, escort a carrier unit, destroy a target, and survive until a turn limit. Missions need maps, so the second half of this session is an editor for building them.

**Fixtures:** Five small generated missions on 16 by 12 maps, one per kind (exit zone, hold point for 4 turns, escort a carrier, destroy a target, survive 10 turns), each with a scripted winning line and a scripted losing line.

**Hidden checks:** Each winning script ends with a mission-won line naming the objective and the turn it was met, and each losing script ends with a mission-lost line and its reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Define a mission in a file with its map, squads, objectives, turn limit and optional side goals, and report a file that can never be won, such as an exit zone no one can reach. | A mission file with map, squads, objectives, turn limit and one side goal loads and plays, and a file whose exit zone is walled off is refused with a message naming the zone that cannot be reached. |
| With unwinnable missions caught | Add reinforcements and timed events that fire on a turn number or when a zone is entered. | Reinforcements set for turn 5 appear on the map printed at turn 5 and not at turn 4, and a zone-entry event fires on the turn a soldier first steps in, once only. |
| Now that events fire correctly | Make the computer opponent play for the objective, defending the point or hunting the carrier, instead of only chasing kills. | Over 20 seeded matches the computer keeps at least 2 soldiers within 3 cells of the hold point in most turns, and in escort missions most of its shots are aimed at the carrier. |
| Next, with the opponent playing for the objective | I need to build maps without hand-typing grids. Add an editor driven by typed commands or a script: set cells, fill rectangles, draw lines of wall, place units and zones, and save the map. Use an editor script of 30 commands that builds a 32 by 20 map from empty: 4 filled rectangles, 6 wall lines, 12 single cells, 8 placed units and 2 zones, followed by a save. | The saved map file loads in the game, and its cells, units and zones match the expected map text written out by hand for the script. |
| Given an editor script that builds the expected map | Check a map before saving: both squads have enough start cells, every objective is reachable, no unit starts inside a wall, and list each problem with its cell. | A map with 4 planted problems (too few start cells for one squad, an objective walled off, a unit in a wall, a zone off the map) lists all 4 with their cells and refuses to save. |
| When map checks work | Generate a random map from a seed and a few numbers (size, wall density, water share, cover density) that always passes the checks. | Generated maps for 200 seeds all pass the checks, the same seed gives the same map, and the measured wall, water and cover shares are within 3 percentage points of the numbers asked for. |

### S8 — Hardening the rules, the input and the files (reliability)

**Turn-1 intent:** Before a whole campaign depends on this, go looking for faults yourself and fix what you find, each fix with a test that would have caught it. Start with input: every way a typed command or a script line can be wrong (unknown words, missing numbers, cells off the map, a soldier who does not exist or is dead, acting out of turn, commands after the match has ended, an empty script, a line thousands of characters long) and every way a map, line-up, weapon, ability or mission file can be broken. Each must give a clear message, and a refused command must leave the match exactly as it was. Tell me what you found.

**Fixtures:** A generated folder scratch/broken/ with at least 60 bad command lines and at least 30 broken files across the five file kinds, each with a one-line note of the expected message.

**Hidden checks:** Every bad command is refused with a sentence saying why and the state text before and after is identical, every broken file is refused with line and column, nothing ends in a panic, the reply lists each fault found beside the test added for it, and the whole test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the bad-input round is reported | Write a seeded random player that fires thousands of random commands, legal and illegal, at random matches and checks rules that must always hold: health between zero and the maximum, never two soldiers in one cell, nobody inside a wall or in water, ammunition, action points and effect counters never below zero, the dead never act. | A fixed-seed run of 2,000 random matches prints the commands sent and rules checked with zero failures, a rule deliberately broken in a test build is caught with its seed and command number, and a shorter run is part of the test suite. |
| With the random player finding nothing more | Check the core sums against an independent way of working them out: sight against a slow walk along the straight line between every pair of cells, reachable cells against a plain flood search with costs, and hit chances against a table written out by hand. | On 20 generated maps the fast and slow sight answers agree for every pair of open cells, reachable-cell lists and costs agree for 400 soldier positions, and 30 hand-written hit chances match; any disagreement found is listed with its fix. |
| Next, for the opponent's honesty | Test that the computer opponent cannot be using hidden information: take a position, move the soldiers it cannot see to other unseen cells, and its decision must be exactly the same. | Across 200 seeded positions, each with 5 rearrangements of the unseen soldiers, the opponent's chosen action and printed scores are identical every time, and the test is part of the suite. |
| Should any match be able to go on for ever | Make sure every match ends. Add a clear draw rule for stalemates and a turn limit, then let the computer play itself on thousands of seeds, including maps where the squads cannot reach each other. | All 2,000 seeded computer matches end in a win, a loss or a draw within the turn limit, the three counts are printed and add up to 2,000, and a map with the squads walled apart ends in a draw with the rule named. |
| Given clean results at normal sizes | Push the size: a 200 by 200 map with 60 soldiers per side, played by the computer for 300 turns. It must finish, stay within a memory bound you state beforehand, and keep every rule the random player checks. | The large match completes with time per turn and peak memory printed under the stated bound, and the rule checker reports zero failures over all 300 turns. |
| Before the campaign, provided the fault list has stopped growing | Harden saved maps and missions: every map the generator makes must save, load and save again to the same bytes, a save that is interrupted must leave the earlier file intact, and a cut-off file must be refused. | Maps for 500 seeds each give byte-identical files after a save, load and save, map files cut off at ten different lengths are all refused with a clear message, and a forced failure half-way through a save leaves the earlier file unchanged. |

### S9 — Campaign, saving and replays (add)

**Turn-1 intent:** Link missions into a campaign. Soldiers who survive carry over, gain experience and ranks, and learn new abilities; the dead stay dead and recruits replace them. A campaign is long, so by the end of this session I must be able to save and load at any point and replay a match exactly.

**Fixtures:** A generated campaign of 5 short missions with a squad of 6 named soldiers and scripted play in which 2 soldiers die in mission 2.

**Hidden checks:** After mission 2 the roster shows 4 survivors with raised experience and 2 fresh recruits at zero, the 2 dead soldiers are listed as dead and never return, and a soldier passing the rank threshold shows a new rank and ability.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add equipment and a supply budget between missions: buy weapons and armour, repair damage, and heal wounded soldiers over a number of missions. | The supply ledger after each mission shows the opening sum plus income minus purchases, repairs and healing equal to the closing sum, a purchase beyond the budget is refused, and a wounded soldier is unavailable for the stated number of missions. |
| With the supply budget adding up | Let the campaign branch: the next mission depends on whether the last was won, lost or won with a side goal. | Three scripted outcomes of mission 2 (won, lost, won with side goal) lead to three different next missions by name. |
| Now that the campaign branches | Save a match or a campaign at any point and load it later with nothing lost, including the state of the random source, so play continues exactly as it would have. Use a seeded 20-turn scripted match on the sample map, saved after turn 8, plus a campaign save taken between missions 2 and 3. | Loading the match save and printing the state gives text identical to the state printed just before saving, including every soldier's health, effects, ammunition and the random source's state value. |
| As soon as the saved file reopens | Prove it: play a seeded match straight through, and again with a save and load in the middle, and show the final states are identical. | The final state text of the straight run and of the run with a save and load at turn 8 are byte-identical, and the output prints a matching check value for both. |
| Given a straight run and a saved run that end the same | Record a replay as the list of commands and the seed, and replay it to rebuild any turn on request, printing the map at that turn. | A replay file holds the seed and 20 turns of commands, asking for turn 13 prints the same map as the live match showed at turn 13, and the final state matches. |
| When replays rebuild any turn | Refuse a damaged or cut-off save file with a clear message, and keep the previous save untouched when writing fails half-way. | A save cut off at half length and one with a changed byte are refused with a clear message, and a save interrupted by a forced write failure leaves the earlier save file byte-identical to before. |

### S10 — Balance simulation reports (add)

**Turn-1 intent:** Tell me whether the game is fair. Play thousands of computer-against-computer matches with seeds and report win rates by side, by squad line-up and by map.

**Fixtures:** Three generated maps and 4 squad line-ups, played computer against computer for 2,400 seeded matches (100 per map, line-up pairing and side).

**Hidden checks:** The report prints win rates by side, by line-up and by map with match counts that add up to 2,400, wins plus losses plus draws equal the matches in every row, and a rerun with the same seeds gives the same report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report per class and per weapon: how often picked, damage dealt, survival rate, and win rate when present, with the sample size beside each figure. | The per-class and per-weapon tables show pick count, damage dealt, survival rate and win rate when present, each with its sample size, and total damage equals the sum over the match logs. |
| With the per-class and per-weapon tables printing | Flag anything that looks too strong or too weak using a margin that accounts for the sample size, not just the raw percentage. | With one weapon's damage doubled in a test data file that weapon is flagged as too strong, and a class seen in only 12 matches with a 75 percent win rate is not flagged, with the margin printed. |
| Now that flags account for sample size | Let me change one number in a data file, such as a weapon's damage, and print the before and after tables from the same seeds. | After changing one weapon's damage from 4 to 5 the before and after tables print side by side from the same seeds, and only rows touched by that weapon change by more than the noise margin. |
| Assuming the before-and-after comparison works | Search for a fair value automatically: adjust a chosen number until the win rate comes within a target band, and print the steps. | The search prints each step with the value tried and the win rate, and stops with the win rate inside the 48 to 52 percent band or with a line saying no value in range reaches it. |
| Following a search that lands in the band | Report match length, turns to first contact, and how often the side that moves first wins, per map. | Per map the report prints average match length, average turns to first contact and the first-mover win share, with the sample size beside each. |
| Should 5,000 matches take too long | Use several processor cores with identical results to a single-core run and report matches per second. | The 5,000-match run on 1 core and on 4 cores writes byte-identical reports, and matches per second is printed for both with the 4-core figure higher. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
