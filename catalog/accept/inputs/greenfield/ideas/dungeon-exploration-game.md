# dungeon-exploration-game — Dungeon exploration game

## Persona

Player who tries each feature with scripted runs from fixed seeds and reports what the game printed.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake C executable named deepdelve with one CTest smoke test: `deepdelve selfcheck` prints a built-in room of 10 by 4 cells as four lines of text with one hero mark, then the hero's position after two scripted steps to the east. Use only the C standard library, with no network access. Monster, item and spell definitions go in data/ and hand-built test levels in levels/; generated levels, command scripts, saves, replays and timing output go in scratch/, which is not kept in the repository.

## Product thinking

I love games with procedural worlds and I want an original dungeon exploration game for the terminal, where every run has freshly generated levels, items and monsters. Getting it right takes care: generated levels must always be connected and beatable, what the hero can see has to be worked out around walls, monsters need to behave believably, and with this much randomness the game is only fair if runs can be repeated from a seed and measured. The product needs a text map display with keyboard commands that can also come from a script file, a level generator, field of view, combat, items and inventory, magic, monster behaviour, varied levels with bosses, save files with high scores, and seeded replays with balance tests.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map display and movement** (add) | Let's build a dungeon exploration game for the terminal in C called deepdelve, where every run has freshly generated levels, items and monsters. Start the game: a hero on a map of floor and wall cells, drawn as text, moving in eight directions one step per turn. Commands should come from the keyboard or from a script file, and there should be a mode that prints the map and status as plain text after a script so a run can be checked. Make a hand-built test level of 80 by 24. | Plain-text mode prints 24 lines of 80 characters with one hero mark at the cell worked out by hand from the script, a status line with turn count 38, and the two wall bumps use no turn. | A hand-built test level of 80 by 24 cells with 5 rooms joined by corridors and a hero start, plus a script file of 40 movement commands covering all eight directions and two bumps into walls. | See S1 | None new |
| 2 | **Level generation** (add) | Generate levels. From a seed, make a level of rooms joined by corridors, with stairs up and down, and guarantee that every room can be reached. Print the level and a summary of what was made. | Each seed prints a level and a summary of room count, corridor cells and stairs positions, the same seed gives the same level twice, and a flood fill from the up stairs reaches every room and the down stairs. | Levels of 80 by 40 cells generated from seeds 1 to 20, each with 6 to 12 rooms, corridors and one pair of stairs. | See S2 | None new |
| 3 | **Field of view** (add) | The hero should only see what is in line of sight. Work out the visible cells around walls and corners within a sight radius, remember explored cells, and show unseen areas as blank. | The printed map shows the hero's room within radius 8 and leaves the second room blank, cells behind the pillar on a straight line from the hero are blank, and after walking to the second room the first room still shows as explored. | A hand-built 40 by 20 level with two rooms, a connecting corridor and a pillar in the first room, with the hero standing in the first room and a sight radius of 8. | See S3 | None new |
| 4 | **Monsters, combat and behaviour** (add) | Add monsters that take turns after the hero, walk towards it when they see it, and fight when adjacent. Combat uses attack, defence and damage rolls from a seeded random source, with messages saying what happened. Once fighting works, monsters should stop all behaving alike. | The log shows each monster moving one step closer per turn once it has sight, attacking when adjacent, messages for each hit and miss with damage, and the same seed and script give a byte-identical log. | A hand-built 30 by 12 arena level with the hero and 3 monsters at set cells, fixed attack, defence and damage numbers for each, random seed 7 and a script of 25 commands. | See S4 | None new |
| 5 | **Speed pass on levels, sight and monster turns** (optimise) | Big levels full of monsters are where this game will drag, so do a proper speed pass before more goes in. Measure before changing anything, on three jobs: generating 200 by 100 levels for 200 seeds, field of view at sight radius 30 over a 500-step script in an open 200 by 100 cave, and 100 turns with 300 monsters on a 200 by 100 level. Tell me where the time goes in each, then make them faster and report before and after numbers with the levels, visible sets and monster positions unchanged. | The reply gives the breakdown of where the time went in each job, levels per second and time per turn for the other two before and after with all three improved, and the saved level texts, visible-cell counts and monster positions are identical afterwards. | Seeds 1 to 200 for 200 by 100 levels, a generated open cave with a 500-step script, and a generated 200 by 100 level with 300 monsters and a 100-turn script, all in scratch/speed/, with level texts, visible-cell counts per step and final monster positions saved before the pass. | See S5 | None new |
| 6 | **Items, inventory and magic** (add) | Scatter items through the levels: weapons, armour, food, potions and scrolls. Let the hero pick up, drop, wear, wield and use them, with an inventory list and a carrying limit. After items come spells, so the second half of this session is magic. | The inventory list after the script matches a list written by hand, picked-up items are gone from the floor and dropped ones are back on it, the wielded weapon changes the attack figure, and the eleventh pick-up is refused with a message. | A hand-built level with 12 items placed at set cells (2 weapons, 2 armour pieces, 3 food, 3 potions, 2 scrolls), a carrying limit of 10 and a script of 30 commands. | See S6 | None new |
| 7 | **Gathering the game state and shared creature code** (refactor) | The hero, monsters, items, effects and special ground have each grown their own storage and their own turn code. Hero and monsters follow the same rules for attacks, effects and spells but through separate copies of the code, and the state of a run is spread over many file-level variables. Before themed zones and bosses multiply all of this, gather it up: one store for everything that exists on a level, one set of code for anything a creature can do whether it is the hero or a monster, and the whole run held in one structure. Afterwards, giving a monster a new trick should be a data change, and writing the game to a file should mean writing that one structure. What the game prints must not change. | The same 40 runs give byte-identical logs and state dumps afterwards, the whole test suite passes, the reply states which duplicated hero and monster code was merged, and the notes on how the program is organised are brought up to date. | 40 seeded scripted runs of 200 to 500 commands in scratch/before/, between them covering combat, each monster behaviour, every item kind, every spell and every timed effect, with full message logs and final state dumps captured before the tidy-up starts. | See S7 | None new |
| 8 | **Level variety and bosses** (add) | Make the dungeon change as it goes deeper. Group the levels into themed zones, each with its own generator settings, monsters, hazards and items. | The dungeon summary prints each level with its zone name, and every monster and item on a level belongs to that zone's lists while the measured open share per zone matches its generator setting. | A generated dungeon of 12 levels grouped into 4 themed zones of 3 levels each from seed 5, with a zone table setting generator numbers, monster list, hazards and item list per zone. | See S8 | None new |
| 9 | **Hardening the whole game** (reliability) | With this much randomness, faults will hide in rare runs, so go and hunt them yourself and fix what you find, each fix with a test that would have caught it. Start by writing a tester that plays runs with seeded random commands, including nonsense keys and absurdly long script lines, and after every turn checks rules that must always hold: the hero and every monster on a cell they may stand on, never two creatures in one cell, health and mana within their limits, the pack within its carrying limit, the turn counter only growing. It should write out the seed and commands of any failing run so it can be reproduced. Also feed every kind of data file broken in every way. Tell me what you found. | The reply lists every fault the tester found beside its fix and the test added, a final pass over all 2,000 seeds reports zero failures, a bug planted in a test build produces a file of seed and commands that reproduces it when replayed, and each of the 30 broken files is refused with its line. | Seeds 1 to 2,000 for random-command runs of up to 1,000 commands each on generated dungeons, plus a generated folder scratch/broken/ of at least 30 broken level, monster, item, spell and zone files with the expected message for each. | See S9 | None new |
| 10 | **Save files, high scores and seeded replays** (add) | Save the game on quitting and continue later with everything exactly as it was: all visited levels, items, monsters, effects and the state of the random source. Once saving is solid, record whole runs as a seed plus commands, replay them exactly, and use that to measure how fair the game is. | The state dump printed after loading equals the dump printed before quitting line for line, covering all 3 levels, the inventory, monster health, effect counters and the random source's state value. | A seeded scripted run of 300 turns that visits 3 levels, picks up 6 items, leaves 2 monsters wounded and has one active effect on the hero, saved on quitting. | See S10 | None new |

## Session plans

### S1 — Map display and movement (add)

**Turn-1 intent:** Let's build a dungeon exploration game for the terminal in C called deepdelve, where every run has freshly generated levels, items and monsters. Start the game: a hero on a map of floor and wall cells, drawn as text, moving in eight directions one step per turn. Commands should come from the keyboard or from a script file, and there should be a mode that prints the map and status as plain text after a script so a run can be checked. Make a hand-built test level of 80 by 24.

**Fixtures:** A hand-built test level of 80 by 24 cells with 5 rooms joined by corridors and a hero start, plus a script file of 40 movement commands covering all eight directions and two bumps into walls.

**Hidden checks:** Plain-text mode prints 24 lines of 80 characters with one hero mark at the cell worked out by hand from the script, a status line with turn count 38, and the two wall bumps use no turn.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add doors that open and close, stairs down and up, and a message line that says why a move was refused. | A script that opens a door, walks through, closes it and takes the stairs down and up prints the right map each time, and a bump into a closed door or wall prints a message saying why. |
| With refused moves explained | Stop diagonal moves from squeezing between two wall corners, and cover it with tests. | Tests show a diagonal step between two wall corners is refused and a diagonal step past a single corner is allowed, with the hero's position printed for both. |
| Now that the corner rule holds | Make the level larger than the screen, with the view following the hero and the edges handled properly. | On a 200 by 80 level with an 80 by 24 view, the printed view offset keeps the hero inside the window after 100 scripted steps, and at each map edge the offset stops at 0 or at the largest valid value. |
| Given a view that follows the hero | Add a travel command that walks to a chosen cell or to the nearest unexplored area by the shortest route, stopping when something new appears. | A travel command to a cell 30 steps away takes exactly the shortest-path number of turns, the explore command ends with a count of 0 reachable unexplored cells, and travel stops early with a message when a planted door comes into view. |
| As soon as travel works | Load test levels from text files and report a bad file with line and column: no hero start, unknown symbol, uneven rows. | A level file loads to the same state as the built-in one, and three broken files (no hero start, symbol '?', a short row) give messages with line and column. |
| In case the plain-text output can differ from the screen state | Make both come from the same data and add a test that compares them. | A test builds the screen cell array and the plain-text output from the same state after each of 200 scripted turns and finds 0 differing cells. |

### S2 — Level generation (add)

**Turn-1 intent:** Generate levels. From a seed, make a level of rooms joined by corridors, with stairs up and down, and guarantee that every room can be reached. Print the level and a summary of what was made.

**Fixtures:** Levels of 80 by 40 cells generated from seeds 1 to 20, each with 6 to 12 rooms, corridors and one pair of stairs.

**Hidden checks:** Each seed prints a level and a summary of room count, corridor cells and stairs positions, the same seed gives the same level twice, and a flood fill from the up stairs reaches every room and the down stairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Write a checker that proves the stairs are connected and counts unreachable floor cells, and run it over 1,000 seeds. | The checker run over seeds 1 to 1,000 prints 1,000 passed, 0 failed and 0 unreachable floor cells in total. |
| With all 1,000 levels passing | Add a second generator that makes natural-looking caves by growing and smoothing random noise, joined up afterwards so nothing is cut off. | Cave levels for 200 seeds pass the same checker, and the printed open share lies in the stated band such as 35 to 55 percent. |
| When caves come out connected | Add a third that builds a maze section, and let one level mix room, cave and maze regions. | A mixed level prints a region table giving the cell count for room, cave and maze parts, all three are above zero, and 200 mixed seeds pass the checker. |
| Provided mixed levels pass the checker | Add loops, dead ends, secret doors and locked doors whose key is always placed on the reachable side. | Over 500 seeds the checker reports every key reachable from the up stairs without passing its own locked door, and prints counts of loops, dead ends and secret doors per level. |
| Now that keys are always reachable | Report level statistics over many seeds: open share, room count, longest shortest-path between stairs, number of dead ends. | A table over 1,000 seeds prints the average, lowest and highest of open share, room count, stairs path length and dead ends, and the same seeds give the same table. |
| Should generating a 200 by 100 level be slow | Speed it up and report levels per second. | Levels per second for 200 by 100 levels is printed before and after, and the level text for seeds 1 to 50 is unchanged. |

### S3 — Field of view (add)

**Turn-1 intent:** The hero should only see what is in line of sight. Work out the visible cells around walls and corners within a sight radius, remember explored cells, and show unseen areas as blank.

**Fixtures:** A hand-built 40 by 20 level with two rooms, a connecting corridor and a pillar in the first room, with the hero standing in the first room and a sight radius of 8.

**Hidden checks:** The printed map shows the hero's room within radius 8 and leaves the second room blank, cells behind the pillar on a straight line from the hero are blank, and after walking to the second room the first room still shows as explored.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Test it on tricky shapes with expected results written out: pillars, doorways, diagonal gaps, long corridors and room corners. | Five small test maps (pillars, doorway, diagonal gap, long corridor, room corner) each come with an expected visible-cell map written out, and all five match cell for cell. |
| With the tricky shapes matching | Make sight symmetric, so if the hero sees a monster's cell the monster sees the hero's, and check it over thousands of random positions. | A test over 5,000 random pairs of open cells on 20 generated levels finds 0 pairs where one sees the other but not the reverse. |
| Now that sight is symmetric | Add light: dark rooms, lit rooms, a torch with a radius that burns down, and light sources placed in the level. | In a dark room only cells within the torch radius are seen, the torch radius printed in the status falls as its fuel counts down, and cells near a placed lamp are seen from across the room. |
| Assuming light changes what is seen | Show remembered cells differently from currently visible ones, and show remembered items but not remembered monsters. | After leaving a room the plain-text output marks its cells as remembered with a different symbol set, a dropped item still shows there, and the monster that was there does not. |
| Following the remembered-cell display | Add things that change sight: closed doors and tall grass block it, glass walls allow sight but not movement. | The hero cannot see past a closed door or through tall grass more than one cell deep, can see a monster through a glass wall, and a move into the glass is refused. |
| Where a huge open cave makes field of view slow | Speed it up and report the time per turn at sight radius 30. | In a generated open cave of 200 by 100 the time per turn at sight radius 30 is printed before and after, and the visible sets are equal for 500 positions. |

### S4 — Monsters, combat and behaviour (add)

**Turn-1 intent:** Add monsters that take turns after the hero, walk towards it when they see it, and fight when adjacent. Combat uses attack, defence and damage rolls from a seeded random source, with messages saying what happened. Once fighting works, monsters should stop all behaving alike.

**Fixtures:** A hand-built 30 by 12 arena level with the hero and 3 monsters at set cells, fixed attack, defence and damage numbers for each, random seed 7 and a script of 25 commands.

**Hidden checks:** The log shows each monster moving one step closer per turn once it has sight, attacking when adjacent, messages for each hit and miss with damage, and the same seed and script give a byte-identical log.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Define monster kinds in a data file with health, attack, defence, speed, sight and a rarity per depth, and reject a broken entry with its line. | A data file of 15 monster kinds loads, monsters generated at depth 1 include only kinds allowed there, and a file with a missing health value on line 9 is refused naming line 9. |
| With monsters loading from the file | Add a speed system so fast monsters act more often than slow ones, with a clear turn order that is the same every time for the same seed. | Over 100 turns a speed-20 monster acts twice as often as a speed-10 one in the printed turn order, and the order list is identical across two runs with the same seed. |
| Now that turn order is stable | Add ranged attacks for hero and monsters that need a clear line, and can hit something standing in the way. | A ranged attack along a clear line hits or misses its target, the same attack with a second monster in the line can hit that monster instead, and one with a wall in the line is refused. |
| Whenever a scripted fight ends with the hero dead | Print a proper end summary: cause of death, depth reached, turns taken, monsters defeated. | A scripted fatal fight ends with a summary that names the killing monster, the depth, the turn count and the number of monsters defeated, all matching the log. |
| Next, with ranged attacks and the end summary in place | Monsters all charge straight at the hero. Give them different behaviours: some hunt, some keep their distance and shoot, some flee when hurt, some sleep until disturbed, some guard a spot. Use a hand-built 50 by 20 level with one monster of each of the five behaviours at set cells and a 60-turn hero script. | The log shows the hunter closing in, the archer holding 3 to 5 cells away and shooting, the coward moving away once under a third of its health, the sleeper still until the hero comes within 2 cells, and the guard never more than 4 cells from its post. |
| Given five behaviours that differ in the log | Have monsters track the hero by the last place they saw it, and by noise and scent that fade over turns, instead of always knowing where it is. | After the hero breaks line of sight the hunter walks to the last seen cell rather than the hero's true cell, and printed noise and scent values at a cell fall each turn to zero. |

### S5 — Speed pass on levels, sight and monster turns (optimise)

**Turn-1 intent:** Big levels full of monsters are where this game will drag, so do a proper speed pass before more goes in. Measure before changing anything, on three jobs: generating 200 by 100 levels for 200 seeds, field of view at sight radius 30 over a 500-step script in an open 200 by 100 cave, and 100 turns with 300 monsters on a 200 by 100 level. Tell me where the time goes in each, then make them faster and report before and after numbers with the levels, visible sets and monster positions unchanged.

**Fixtures:** Seeds 1 to 200 for 200 by 100 levels, a generated open cave with a 500-step script, and a generated 200 by 100 level with 300 monsters and a 100-turn script, all in scratch/speed/, with level texts, visible-cell counts per step and final monster positions saved before the pass.

**Hidden checks:** The reply gives the breakdown of where the time went in each job, levels per second and time per turn for the other two before and after with all three improved, and the saved level texts, visible-cell counts and monster positions are identical afterwards.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Every hunting monster works out its own route to the hero. Work out one map of distances from the hero per turn and let them all read it, and count route searches per turn before and after. | Route searches per turn with 300 monsters drop from one per hunting monster to one in total, the time per turn before and after is printed, and monster positions after 100 turns are identical. |
| With routes shared | Field of view is worked out again on turns where nothing that matters changed. Recalculate only when the hero moved, a door changed or the light changed, and count the calculations over the 500-step script with 100 waiting turns added. | The count of field-of-view calculations is printed before and after, the 100 waiting turns cause none afterwards, and the visible-cell counts per step are unchanged. |
| Next, for monsters far from the hero | Monsters check whether they can see the hero every turn however far away they are. Skip the line check when the distance alone rules it out, and count line checks per turn. | Line checks per turn on the 300-monster level are printed before and after with the second at least five times lower, and the message log of the 100 turns is byte-identical. |
| Should writing the map out be a large share of a turn | Measure plain-text output for 1,000 turns on its own, then build each frame in one buffer and write it once. | The time to print 1,000 turns is printed before and after with the second lower, and the 1,000 printed frames are byte-identical. |
| Given faster turns | Look at memory per level, since a deep dungeon keeps every visited level. Report bytes per 200 by 100 level before and after packing the cell data more tightly. | Bytes per level are printed before and after with the second at most half the first, and the level texts for seeds 1 to 200 are unchanged. |
| Before moving on, provided every saved result still matches | Add a timing command that runs smaller fixed versions of the three jobs and prints each time with a checksum of the result, so a later slowdown or changed result is noticed. | The timing command prints three lines of job, time and checksum, the checksums equal those in a saved file, and a test fails when a checksum differs. |

### S6 — Items, inventory and magic (add)

**Turn-1 intent:** Scatter items through the levels: weapons, armour, food, potions and scrolls. Let the hero pick up, drop, wear, wield and use them, with an inventory list and a carrying limit. After items come spells, so the second half of this session is magic.

**Fixtures:** A hand-built level with 12 items placed at set cells (2 weapons, 2 armour pieces, 3 food, 3 potions, 2 scrolls), a carrying limit of 10 and a script of 30 commands.

**Hidden checks:** The inventory list after the script matches a list written by hand, picked-up items are gone from the floor and dropped ones are back on it, the wielded weapon changes the attack figure, and the eleventh pick-up is refused with a message.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Define items in a data file and place them by depth and rarity, and print the spread of items over 1,000 generated levels. | The spread table over 1,000 generated levels lists counts per item kind by depth, rare items appear less often than common ones, and no item appears above its minimum depth. |
| With a sensible item spread | Make potions and scrolls unknown until first use, with scrambled names that are different in every run but stay fixed within a run. | Potion and scroll names differ between seeds 1 and 2 but stay the same all through one run, and after the first use every item of that kind shows its true name. |
| Now that unknown items work | Stack identical items, add weight, and add hunger so food matters over a long run. | Picking up 5 identical arrows shows one inventory line with a count of 5, total weight equals the sum of item weights, and the hunger counter falls each turn and rises by the stated amount on eating. |
| Next, with stacks, weight and hunger in place | Add magic. The hero can cast spells that use a mana pool, such as a bolt that flies in a line, a blast over an area, a blink to a seen cell, and a heal, each from a data file. Use a hand-built 40 by 15 level with the hero at 20 mana, 4 monsters in a corridor and a room, and a data file defining the 4 spells with cost, range and power. | A script casts all four: the bolt hits the first monster in its line, the blast hits exactly the monsters within its radius, the blink moves the hero to the chosen seen cell, the heal raises health, mana falls by each cost, and a cast without enough mana is refused. |
| Given all four spells working from the data file | Add timed effects on hero and monsters: poison, haste, slow, confusion, blindness, invisibility, each with rules for when they tick and end. | Each of the six effects shows a turn counter in the status line that falls every turn, poison deals its damage per tick, and each effect is gone at zero. |
| When effects tick and end correctly | Make effects change the other systems properly: blindness empties the field of view, confusion randomises movement, haste changes turn order. | While blind the visible-cell count is 0 or 1, while confused the hero's actual steps differ from the commanded ones in a seeded share of moves, and while hasted the hero acts twice per monster turn in the order list. |

### S7 — Gathering the game state and shared creature code (refactor)

**Turn-1 intent:** The hero, monsters, items, effects and special ground have each grown their own storage and their own turn code. Hero and monsters follow the same rules for attacks, effects and spells but through separate copies of the code, and the state of a run is spread over many file-level variables. Before themed zones and bosses multiply all of this, gather it up: one store for everything that exists on a level, one set of code for anything a creature can do whether it is the hero or a monster, and the whole run held in one structure. Afterwards, giving a monster a new trick should be a data change, and writing the game to a file should mean writing that one structure. What the game prints must not change.

**Fixtures:** 40 seeded scripted runs of 200 to 500 commands in scratch/before/, between them covering combat, each monster behaviour, every item kind, every spell and every timed effect, with full message logs and final state dumps captured before the tidy-up starts.

**Hidden checks:** The same 40 runs give byte-identical logs and state dumps afterwards, the whole test suite passes, the reply states which duplicated hero and monster code was merged, and the notes on how the program is organised are brought up to date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match | Speed, effect counters, hunger and torch fuel each keep their own count of turns. Put everything that happens over time on one timeline with a fixed order for things falling due together. | The 40 logs are byte-identical, the fixed order is printed in the reply and written in the notes, and a test with a hasted, poisoned, hungry hero carrying a torch shows each counter changing at the expected turn. |
| With one timeline | Messages are printed straight from wherever something happens. Collect them in one message list with one piece of code that words them, so tests and the display read the same list. | All 40 message logs are unchanged, tests read messages from the list instead of captured output, and the notes say where a new message is added. |
| Now that messages come from one list | The monster, item and spell files are each read by their own copy of the parsing code. Use one reader that reports a broken entry by line in the same words for all three. | The broken sample files from earlier sessions give the same messages as before, a broken spell file now names its line too, and the 40 runs match. |
| Where several parts walk the level cell by cell | The connection checker, the cave joiner, travel and explore each have their own flood search, and the three generators each carve rooms and corridors their own way. Share one search and one set of carving helpers. | The level text for seeds 1 to 200 of each generator is unchanged, travel takes the same number of turns in the saved runs, and the reply names the copies that were removed. |
| Given the whole run in one structure | The random source is a file-level variable reached from everywhere. Move it into the run structure and pass it along, without changing the order in which numbers are drawn. | The 40 logs and all generated levels are byte-identical, a test runs two different seeded games turn about in one process and gets the same logs as running each alone, and no file-level changeable state remains, as shown by a listing in the reply. |
| Before the themed zones, provided nothing printed has changed | Split the source files that have grown too long, turn on the compiler's stricter warnings and clear them, and rewrite the notes on how the program is organised: each part, what it owns, what it may call. | The build prints no warnings with the stricter setting, no source file is longer than 700 lines, the suite passes, the 40 runs match, and the notes list each part with a one-line purpose. |

### S8 — Level variety and bosses (add)

**Turn-1 intent:** Make the dungeon change as it goes deeper. Group the levels into themed zones, each with its own generator settings, monsters, hazards and items.

**Fixtures:** A generated dungeon of 12 levels grouped into 4 themed zones of 3 levels each from seed 5, with a zone table setting generator numbers, monster list, hazards and item list per zone.

**Hidden checks:** The dungeon summary prints each level with its zone name, and every monster and item on a level belongs to that zone's lists while the measured open share per zone matches its generator setting.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add hand-designed special rooms that are stamped into generated levels: a treasure vault, a monster den, a flooded hall, read from text files and rotated or mirrored to fit. | Three special rooms read from text files appear in generated levels, the log gives each one's position and rotation, and 500 levels with stamped rooms pass the connection checker. |
| With special rooms fitting without breaking connection | Add hazards: pits that drop to the next level, traps that can be found and disarmed, lava, deep water that needs a swim check. | A pit moves the hero to the next depth, a hidden trap becomes visible after a search and can be disarmed, lava deals its stated damage, and deep water applies a seeded swim check shown in the log. |
| Now that hazards work | Add a boss at the end of each zone with phases that change its behaviour as its health falls, and a level shape built for the fight. | Each zone's last level has a boss, and in a scripted fight the log shows a phase change line at each health threshold from the data file followed by the new behaviour. |
| Assuming boss phases trigger at their thresholds | Add side branches off the main dungeon, each optional with its own reward, shown on a dungeon overview. | The dungeon overview prints the main line and 2 side branches with their entry depths, each branch ends at a level holding its reward item, and the main stairs still connect when the branches are skipped. |
| As soon as branches show on the overview | Add a final goal: bring an object back up from the deepest level, with the dungeon reacting on the way out. | Picking up the goal object on the deepest level sets a flag in the status, levels revisited on the way up contain new monsters, and reaching the top with the object prints a win line. |
| Should the danger table show a bad jump between zones | Report the expected danger of each depth from the monster table and even out the worst jump. | A table prints the expected danger for each of the 12 depths before and after, and the largest jump between neighbouring depths is smaller afterwards. |

### S9 — Hardening the whole game (reliability)

**Turn-1 intent:** With this much randomness, faults will hide in rare runs, so go and hunt them yourself and fix what you find, each fix with a test that would have caught it. Start by writing a tester that plays runs with seeded random commands, including nonsense keys and absurdly long script lines, and after every turn checks rules that must always hold: the hero and every monster on a cell they may stand on, never two creatures in one cell, health and mana within their limits, the pack within its carrying limit, the turn counter only growing. It should write out the seed and commands of any failing run so it can be reproduced. Also feed every kind of data file broken in every way. Tell me what you found.

**Fixtures:** Seeds 1 to 2,000 for random-command runs of up to 1,000 commands each on generated dungeons, plus a generated folder scratch/broken/ of at least 30 broken level, monster, item, spell and zone files with the expected message for each.

**Hidden checks:** The reply lists every fault the tester found beside its fix and the test added, a final pass over all 2,000 seeds reports zero failures, a bug planted in a test build produces a file of seed and commands that reproduces it when replayed, and each of the 30 broken files is refused with its line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the random-command round is reported | Turn to the generators. Run every generator and the zone dungeon over 100,000 seeds and at extreme settings: tiny levels, huge ones, a room count that cannot fit, special rooms larger than the level. Each must give a level that passes the checker or refuse the settings, and none may loop without end. | The run prints 100,000 seeds checked with zero failures and zero unreachable cells, at least 12 extreme settings each give a passing level or a refusal naming the setting, and every generation finishes within a stated attempt limit. |
| With the generators holding up | Prove every dungeon can be finished: write a walker with no monsters in play that goes down the stairs level by level, fetches each key before its door, reaches each boss level and the goal object, and comes back up. | For 1,000 dungeon seeds the walker prints 1,000 finished and 0 stuck, and a dungeon with a key deliberately placed behind its own door in a test build is reported stuck with the level and door named. |
| Next, for answers worked out a second way | Check field of view against a slow walk along the straight line to every cell, travel routes against a plain breadth-first count, and the combat averages against values worked out exactly from the formulas rather than by sampling. | On 50 generated levels the fast and slow visible sets agree from 2,000 positions under the stated rule, 500 travel routes match the breadth-first length, and the exact hit rates and average damage agree with the 10,000-fight table within its margins; any disagreement found is listed with its fix. |
| Should the compiler's own checks be available on this machine | Build with the compiler's checking options for memory errors and undefined behaviour, run the whole suite and 200 of the random-command runs under them, and fix everything they report. | The reply states which checking options were used, lists each report with its fix, and the suite and the 200 runs finish with zero reports under the checking build. |
| Given clean short runs | Look for slow trouble in very long play: let a simple wandering script run for 100,000 turns in one dungeon and watch for counters that overflow, memory that grows and a message history without a limit. | The 100,000-turn run completes, peak memory after 10,000 and after 100,000 turns differs by less than 5 percent, the turn counter equals 100,000 exactly, and the rules checker reports zero failures throughout. |
| Before save files, provided the fault list has stopped growing | Harden the input side: script files with the other kind of line ends, no final line end, nothing in them, or bytes that are not text, and input that simply ends in the middle of a run. Each should end cleanly with a message and a normal exit code. | A table of at least 10 awkward input cases shows each ending with a message and a normal exit code and none leaving the terminal in a changed mode, as reported by the mode query run after each case. |

### S10 — Save files, high scores and seeded replays (add)

**Turn-1 intent:** Save the game on quitting and continue later with everything exactly as it was: all visited levels, items, monsters, effects and the state of the random source. Once saving is solid, record whole runs as a seed plus commands, replay them exactly, and use that to measure how fair the game is.

**Fixtures:** A seeded scripted run of 300 turns that visits 3 levels, picks up 6 items, leaves 2 monsters wounded and has one active effect on the hero, saved on quitting.

**Hidden checks:** The state dump printed after loading equals the dump printed before quitting line for line, covering all 3 levels, the inventory, monster health, effect counters and the random source's state value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| As soon as the saved file reopens | Prove it: play a scripted seeded run straight through, and again with a save and load in the middle, and show the end states are identical. | The end-state dump of the straight 600-turn run and of the run saved and loaded at turn 300 are byte-identical. |
| With the straight run and the saved run ending the same | Delete the save when the hero dies, as these games do, and write the run into a high score table with name, score, depth and cause of death. | After a scripted death the save file no longer exists, and the score table gains one line with the name, score, depth and cause of death shown in the end summary. |
| Now that the score table updates | Refuse a damaged, cut-off or hand-edited save with a clear message, using a check value in the file, and never crash on it. | A save cut off at half length, one with a flipped byte and one with the gold value edited by hand are each refused with a message about the check value, and the program exits with a normal error code. |
| Next, with damaged saves refused safely | Record a run as its seed plus the list of commands, and replay it to reach exactly the same end. Then use that to test the game automatically. Use a recorded run from seed 11 with 500 commands, stored as a replay file together with the final state dump from the original play. | Replaying the file prints a final state dump byte-identical to the stored one, and three repeats give the same check value. |
| Given a replay that reaches the same end three times | Write an automatic player that explores, fights, uses items when hurt and takes the stairs, so runs can happen without me. | The automatic player completes 50 seeded runs without input, each ending in death or a win, and the log shows it using stairs, fighting and drinking a potion when under half health. |
| When the automatic player finishes runs by itself | Play 2,000 seeded runs and report how deep they get, what kills the hero, and the survival share at each depth. | The report over 2,000 seeded runs prints a depth histogram whose counts add up to 2,000, a cause-of-death table, and a survival share per depth that never rises with depth. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
