# dungeon-exploration-game — Dungeon exploration game

## Persona

Player who tries each feature with scripted runs from fixed seeds and reports what the game printed.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I love games with procedural worlds and I want an original dungeon exploration game for the terminal, where every run has freshly generated levels, items and monsters. Getting it right takes care: generated levels must always be connected and beatable, what the hero can see has to be worked out around walls, monsters need to behave believably, and with this much randomness the game is only fair if runs can be repeated from a seed and measured. The product needs a text map display with keyboard commands that can also come from a script file, a level generator, field of view, combat, items and inventory, magic, monster behaviour, varied levels with bosses, save files with high scores, and seeded replays with balance tests.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map display and movement** (add) | Start the game: a hero on a map of floor and wall cells, drawn as text, moving in eight directions one step per turn. Commands should come from the keyboard or from a script file, and there should be a mode that prints the map and status as plain text after a script so a run can be checked. Make a hand-built test level of 80 by 24. | Plain-text mode prints 24 lines of 80 characters with one hero mark at the cell worked out by hand from the script, a status line with turn count 38, and the two wall bumps use no turn. | A hand-built test level of 80 by 24 cells with 5 rooms joined by corridors and a hero start, plus a script file of 40 movement commands covering all eight directions and two bumps into walls. | See S1 | None new |
| 2 | **Level generation** (add) | Generate levels. From a seed, make a level of rooms joined by corridors, with stairs up and down, and guarantee that every room can be reached. Print the level and a summary of what was made. | Each seed prints a level and a summary of room count, corridor cells and stairs positions, the same seed gives the same level twice, and a flood fill from the up stairs reaches every room and the down stairs. | Levels of 80 by 40 cells generated from seeds 1 to 20, each with 6 to 12 rooms, corridors and one pair of stairs. | See S2 | None new |
| 3 | **Field of view** (add) | The hero should only see what is in line of sight. Work out the visible cells around walls and corners within a sight radius, remember explored cells, and show unseen areas as blank. | The printed map shows the hero's room within radius 8 and leaves the second room blank, cells behind the pillar on a straight line from the hero are blank, and after walking to the second room the first room still shows as explored. | A hand-built 40 by 20 level with two rooms, a connecting corridor and a pillar in the first room, with the hero standing in the first room and a sight radius of 8. | See S3 | None new |
| 4 | **Monsters and combat** (add) | Add monsters that take turns after the hero, walk towards it when they see it, and fight when adjacent. Combat uses attack, defence and damage rolls from a seeded random source, with messages saying what happened. | The log shows each monster moving one step closer per turn once it has sight, attacking when adjacent, messages for each hit and miss with damage, and the same seed and script give a byte-identical log. | A hand-built 30 by 12 arena level with the hero and 3 monsters at set cells, fixed attack, defence and damage numbers for each, random seed 7 and a script of 25 commands. | See S4 | None new |
| 5 | **Items and inventory** (add) | Scatter items through the levels: weapons, armour, food, potions and scrolls. Let the hero pick up, drop, wear, wield and use them, with an inventory list and a carrying limit. | The inventory list after the script matches a list written by hand, picked-up items are gone from the floor and dropped ones are back on it, the wielded weapon changes the attack figure, and the eleventh pick-up is refused with a message. | A hand-built level with 12 items placed at set cells (2 weapons, 2 armour pieces, 3 food, 3 potions, 2 scrolls), a carrying limit of 10 and a script of 30 commands. | See S5 | None new |
| 6 | **Magic and effects** (add) | Add magic. The hero can cast spells that use a mana pool, such as a bolt that flies in a line, a blast over an area, a blink to a seen cell, and a heal, each from a data file. | A script casts all four: the bolt hits the first monster in its line, the blast hits exactly the monsters within its radius, the blink moves the hero to the chosen seen cell, the heal raises health, mana falls by each cost, and a cast without enough mana is refused. | A hand-built 40 by 15 level with the hero at 20 mana, 4 monsters in a corridor and a room, and a data file defining 4 spells with cost, range and power. | See S6 | None new |
| 7 | **Monster behaviour** (add) | Monsters all charge straight at the hero. Give them different behaviours: some hunt, some keep their distance and shoot, some flee when hurt, some sleep until disturbed, some guard a spot. | The log shows the hunter closing in, the archer holding 3 to 5 cells away and shooting, the coward moving away once under a third of its health, the sleeper still until the hero comes within 2 cells, and the guard never more than 4 cells from its post. | A hand-built 50 by 20 level with one monster of each of five behaviours (hunter, archer, coward, sleeper, guard) at set cells and a 60-turn hero script. | See S7 | None new |
| 8 | **Level variety and bosses** (add) | Make the dungeon change as it goes deeper. Group the levels into themed zones, each with its own generator settings, monsters, hazards and items. | The dungeon summary prints each level with its zone name, and every monster and item on a level belongs to that zone's lists while the measured open share per zone matches its generator setting. | A generated dungeon of 12 levels grouped into 4 themed zones of 3 levels each from seed 5, with a zone table setting generator numbers, monster list, hazards and item list per zone. | See S8 | None new |
| 9 | **Save files and high scores** (add) | Save the game on quitting and continue later with everything exactly as it was: all visited levels, items, monsters, effects and the state of the random source. | The state dump printed after loading equals the dump printed before quitting line for line, covering all 3 levels, the inventory, monster health, effect counters and the random source's state value. | A seeded scripted run of 300 turns that visits 3 levels, picks up 6 items, leaves 2 monsters wounded and has one active effect on the hero, saved on quitting. | See S9 | None new |
| 10 | **Seeded replays and balance tests** (add) | Record a run as its seed plus the list of commands, and replay it to reach exactly the same end. Then use that to test the game automatically. | Replaying the file prints a final state dump byte-identical to the stored one, and three repeats give the same check value. | A recorded run from seed 11 with 500 commands, stored as a replay file together with the final state dump from the original play. | See S10 | None new |

## Session plans

### S1 — Map display and movement (add)

**Turn-1 intent:** Start the game: a hero on a map of floor and wall cells, drawn as text, moving in eight directions one step per turn. Commands should come from the keyboard or from a script file, and there should be a mode that prints the map and status as plain text after a script so a run can be checked. Make a hand-built test level of 80 by 24.

**Fixtures:** A hand-built test level of 80 by 24 cells with 5 rooms joined by corridors and a hero start, plus a script file of 40 movement commands covering all eight directions and two bumps into walls.

**Hidden checks:** Plain-text mode prints 24 lines of 80 characters with one hero mark at the cell worked out by hand from the script, a status line with turn count 38, and the two wall bumps use no turn.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add doors that open and close, stairs down and up, and a message line that says why a move was refused. | A script that opens a door, walks through, closes it and takes the stairs down and up prints the right map each time, and a bump into a closed door or wall prints a message saying why. |
| If refused moves are explained | Stop diagonal moves from squeezing between two wall corners, and cover it with tests. | Tests show a diagonal step between two wall corners is refused and a diagonal step past a single corner is allowed, with the hero's position printed for both. |
| Once the corner rule holds | Make the level larger than the screen, with the view following the hero and the edges handled properly. | On a 200 by 80 level with an 80 by 24 view, the printed view offset keeps the hero inside the window after 100 scripted steps, and at each map edge the offset stops at 0 or at the largest valid value. |
| If scrolling works | Add a travel command that walks to a chosen cell or to the nearest unexplored area by the shortest route, stopping when something new appears. | A travel command to a cell 30 steps away takes exactly the shortest-path number of turns, the explore command ends with a count of 0 reachable unexplored cells, and travel stops early with a message when a planted door comes into view. |
| Once travel works | Load test levels from text files and report a bad file with line and column: no hero start, unknown symbol, uneven rows. | A level file loads to the same state as the built-in one, and three broken files (no hero start, symbol '?', a short row) give messages with line and column. |
| If the plain-text output differs from the screen state | Make both come from the same data and add a test that compares them. | A test builds the screen cell array and the plain-text output from the same state after each of 200 scripted turns and finds 0 differing cells. |

### S2 — Level generation (add)

**Turn-1 intent:** Generate levels. From a seed, make a level of rooms joined by corridors, with stairs up and down, and guarantee that every room can be reached. Print the level and a summary of what was made.

**Fixtures:** Levels of 80 by 40 cells generated from seeds 1 to 20, each with 6 to 12 rooms, corridors and one pair of stairs.

**Hidden checks:** Each seed prints a level and a summary of room count, corridor cells and stairs positions, the same seed gives the same level twice, and a flood fill from the up stairs reaches every room and the down stairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write a checker that proves the stairs are connected and counts unreachable floor cells, and run it over 1,000 seeds. | The checker run over seeds 1 to 1,000 prints 1,000 passed, 0 failed and 0 unreachable floor cells in total. |
| If all 1,000 levels pass | Add a second generator that makes natural-looking caves by growing and smoothing random noise, joined up afterwards so nothing is cut off. | Cave levels for 200 seeds pass the same checker, and the printed open share lies in the stated band such as 35 to 55 percent. |
| Once caves are connected | Add a third that builds a maze section, and let one level mix room, cave and maze regions. | A mixed level prints a region table giving the cell count for room, cave and maze parts, all three are above zero, and 200 mixed seeds pass the checker. |
| If mixed levels pass the checker | Add loops, dead ends, secret doors and locked doors whose key is always placed on the reachable side. | Over 500 seeds the checker reports every key reachable from the up stairs without passing its own locked door, and prints counts of loops, dead ends and secret doors per level. |
| Once keys are always reachable | Report level statistics over many seeds: open share, room count, longest shortest-path between stairs, number of dead ends. | A table over 1,000 seeds prints the average, lowest and highest of open share, room count, stairs path length and dead ends, and the same seeds give the same table. |
| If generating a 200 by 100 level is slow | Speed it up and report levels per second. | Levels per second for 200 by 100 levels is printed before and after, and the level text for seeds 1 to 50 is unchanged. |

### S3 — Field of view (add)

**Turn-1 intent:** The hero should only see what is in line of sight. Work out the visible cells around walls and corners within a sight radius, remember explored cells, and show unseen areas as blank.

**Fixtures:** A hand-built 40 by 20 level with two rooms, a connecting corridor and a pillar in the first room, with the hero standing in the first room and a sight radius of 8.

**Hidden checks:** The printed map shows the hero's room within radius 8 and leaves the second room blank, cells behind the pillar on a straight line from the hero are blank, and after walking to the second room the first room still shows as explored.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Test it on tricky shapes with expected results written out: pillars, doorways, diagonal gaps, long corridors and room corners. | Five small test maps (pillars, doorway, diagonal gap, long corridor, room corner) each come with an expected visible-cell map written out, and all five match cell for cell. |
| If the tricky shapes match | Make sight symmetric, so if the hero sees a monster's cell the monster sees the hero's, and check it over thousands of random positions. | A test over 5,000 random pairs of open cells on 20 generated levels finds 0 pairs where one sees the other but not the reverse. |
| Once sight is symmetric | Add light: dark rooms, lit rooms, a torch with a radius that burns down, and light sources placed in the level. | In a dark room only cells within the torch radius are seen, the torch radius printed in the status falls as its fuel counts down, and cells near a placed lamp are seen from across the room. |
| If light changes what is seen | Show remembered cells differently from currently visible ones, and show remembered items but not remembered monsters. | After leaving a room the plain-text output marks its cells as remembered with a different symbol set, a dropped item still shows there, and the monster that was there does not. |
| Once memory is shown correctly | Add things that change sight: closed doors and tall grass block it, glass walls allow sight but not movement. | The hero cannot see past a closed door or through tall grass more than one cell deep, can see a monster through a glass wall, and a move into the glass is refused. |
| If field of view is slow in a huge open cave | Speed it up and report the time per turn at sight radius 30. | In a generated open cave of 200 by 100 the time per turn at sight radius 30 is printed before and after, and the visible sets are equal for 500 positions. |

### S4 — Monsters and combat (add)

**Turn-1 intent:** Add monsters that take turns after the hero, walk towards it when they see it, and fight when adjacent. Combat uses attack, defence and damage rolls from a seeded random source, with messages saying what happened.

**Fixtures:** A hand-built 30 by 12 arena level with the hero and 3 monsters at set cells, fixed attack, defence and damage numbers for each, random seed 7 and a script of 25 commands.

**Hidden checks:** The log shows each monster moving one step closer per turn once it has sight, attacking when adjacent, messages for each hit and miss with damage, and the same seed and script give a byte-identical log.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define monster kinds in a data file with health, attack, defence, speed, sight and a rarity per depth, and reject a broken entry with its line. | A data file of 15 monster kinds loads, monsters generated at depth 1 include only kinds allowed there, and a file with a missing health value on line 9 is refused naming line 9. |
| If monsters load from the file | Add a speed system so fast monsters act more often than slow ones, with a clear turn order that is the same every time for the same seed. | Over 100 turns a speed-20 monster acts twice as often as a speed-10 one in the printed turn order, and the order list is identical across two runs with the same seed. |
| Once turn order is stable | Add ranged attacks for hero and monsters that need a clear line, and can hit something standing in the way. | A ranged attack along a clear line hits or misses its target, the same attack with a second monster in the line can hit that monster instead, and one with a wall in the line is refused. |
| If ranged attacks work | Add experience and levels for the hero, with health and skill growing by rules I can read in the data file. | Defeating monsters raises experience by the data file's values, and at the listed threshold the hero's level, health and skill change to the numbers the file's rules give. |
| Once levelling works | Check the combat numbers with 10,000 seeded test fights per match-up and print the hit rate and average damage beside the expected values. | A table from 10,000 seeded fights per match-up prints hit rate and average damage beside the expected values, each within 1.5 percentage points or 2 percent. |
| If the hero dies | Print a proper end summary: cause of death, depth reached, turns taken, monsters defeated. | A scripted fatal fight ends with a summary that names the killing monster, the depth, the turn count and the number of monsters defeated, all matching the log. |

### S5 — Items and inventory (add)

**Turn-1 intent:** Scatter items through the levels: weapons, armour, food, potions and scrolls. Let the hero pick up, drop, wear, wield and use them, with an inventory list and a carrying limit.

**Fixtures:** A hand-built level with 12 items placed at set cells (2 weapons, 2 armour pieces, 3 food, 3 potions, 2 scrolls), a carrying limit of 10 and a script of 30 commands.

**Hidden checks:** The inventory list after the script matches a list written by hand, picked-up items are gone from the floor and dropped ones are back on it, the wielded weapon changes the attack figure, and the eleventh pick-up is refused with a message.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define items in a data file and place them by depth and rarity, and print the spread of items over 1,000 generated levels. | The spread table over 1,000 generated levels lists counts per item kind by depth, rare items appear less often than common ones, and no item appears above its minimum depth. |
| If the item spread is sensible | Make potions and scrolls unknown until first use, with scrambled names that are different in every run but stay fixed within a run. | Potion and scroll names differ between seeds 1 and 2 but stay the same all through one run, and after the first use every item of that kind shows its true name. |
| Once unknown items work | Stack identical items, add weight, and add hunger so food matters over a long run. | Picking up 5 identical arrows shows one inventory line with a count of 5, total weight equals the sum of item weights, and the hunger counter falls each turn and rises by the stated amount on eating. |
| If hunger works | Add blessed, ordinary and cursed states, where a cursed worn item cannot be taken off until the curse is lifted. | Taking off a cursed helmet is refused with a message, it comes off after the curse is lifted, and a blessed potion heals more than an ordinary one by the stated amount. |
| Once curses work | Add a shop room with prices, buying and selling, and a shopkeeper who reacts if the hero leaves without paying. | Buying lowers gold by the listed price and selling raises it by the listed share, and stepping out of the shop with an unpaid item turns the shopkeeper hostile in the log. |
| If the inventory misbehaves at the carrying limit | Fix each edge case: picking up a stack that only partly fits, swapping a wielded item when full, dropping while cursed. | Tests cover a stack of 8 picked up with room for 3 (3 taken, 5 left on the floor), swapping a wielded item with a full pack, and dropping a cursed worn item, each with the stated result. |

### S6 — Magic and effects (add)

**Turn-1 intent:** Add magic. The hero can cast spells that use a mana pool, such as a bolt that flies in a line, a blast over an area, a blink to a seen cell, and a heal, each from a data file.

**Fixtures:** A hand-built 40 by 15 level with the hero at 20 mana, 4 monsters in a corridor and a room, and a data file defining 4 spells with cost, range and power.

**Hidden checks:** A script casts all four: the bolt hits the first monster in its line, the blast hits exactly the monsters within its radius, the blink moves the hero to the chosen seen cell, the heal raises health, mana falls by each cost, and a cast without enough mana is refused.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add timed effects on hero and monsters: poison, haste, slow, confusion, blindness, invisibility, each with rules for when they tick and end. | Each of the six effects shows a turn counter in the status line that falls every turn, poison deals its damage per tick, and each effect is gone at zero. |
| If effects tick and end correctly | Make effects change the other systems properly: blindness empties the field of view, confusion randomises movement, haste changes turn order. | While blind the visible-cell count is 0 or 1, while confused the hero's actual steps differ from the commanded ones in a seeded share of moves, and while hasted the hero acts twice per monster turn in the order list. |
| Once effects reach the other systems | Add elements and resistances, with ground that reacts: fire burns grass and doors, cold freezes water into a floor, lightning travels through water. | A fire bolt across grass leaves burning cells that turn to ash and burns a wooden door open, a cold spell turns 5 water cells to walkable ice, and lightning cast into a pool hurts every monster standing in connected water. |
| If the ground reacts by the rules | Add wands with charges and scrolls for mapping the level, teleporting, removing curses and identifying items. | A wand with 3 charges works 3 times and then reports empty, and the four scrolls reveal the map, move the hero, lift a curse and name an unknown item as shown in the output. |
| Once those work | Let monsters cast spells too, and summon helpers, under the same rules as the hero. | A monster caster's mana falls by the same costs as the hero's, its bolt needs a clear line, and a summon adds 2 monsters to the level's monster count. |
| If two effects of the same kind are applied together | Decide whether they stack, extend or replace, print the rule table, and add tests. | The printed rule table says stack, extend or replace for each effect kind, and tests applying the same effect twice give the turn counts the table states. |

### S7 — Monster behaviour (add)

**Turn-1 intent:** Monsters all charge straight at the hero. Give them different behaviours: some hunt, some keep their distance and shoot, some flee when hurt, some sleep until disturbed, some guard a spot.

**Fixtures:** A hand-built 50 by 20 level with one monster of each of five behaviours (hunter, archer, coward, sleeper, guard) at set cells and a 60-turn hero script.

**Hidden checks:** The log shows the hunter closing in, the archer holding 3 to 5 cells away and shooting, the coward moving away once under a third of its health, the sleeper still until the hero comes within 2 cells, and the guard never more than 4 cells from its post.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Have monsters track the hero by the last place they saw it, and by noise and scent that fade over turns, instead of always knowing where it is. | After the hero breaks line of sight the hunter walks to the last seen cell rather than the hero's true cell, and printed noise and scent values at a cell fall each turn to zero. |
| If tracking by trace works | Add pack behaviour: wolves surround instead of queueing in a corridor, and a leader that others follow. | With 4 wolves and the hero in a corridor mouth, within 10 turns the wolves stand on at least 3 different sides of the hero, and followers stay within 3 cells of the leader while travelling. |
| Once packs surround | Let clever monsters open doors, pick up and use items, and avoid dangerous ground, while dumb ones do not. | A clever monster opens a closed door, picks up and drinks a healing potion when hurt and walks around a lava cell, while a dumb monster in the same set-up does none of these. |
| If the clever and dumb kinds differ in the log | Add a stealth system: sleeping monsters, a noise level from the hero's actions and armour, and a wake-up roll. | The noise level printed for a step in heavy armour is higher than barefoot, and over 1,000 seeded approaches the share of sleepers that wake matches the wake-up roll within 3 percentage points. |
| Once stealth works | Make monsters of different kinds fight each other where the data file says they are enemies. | Two kinds marked as enemies in the data file attack each other when adjacent with no hero in sight, and kinds not marked never do. |
| If 300 monsters on a level make turns slow | Share the route calculations between monsters and report the time per turn. | With 300 monsters on a 200 by 100 level the time per turn is printed before and after sharing route calculations, and monster positions after 50 turns are identical. |

### S8 — Level variety and bosses (add)

**Turn-1 intent:** Make the dungeon change as it goes deeper. Group the levels into themed zones, each with its own generator settings, monsters, hazards and items.

**Fixtures:** A generated dungeon of 12 levels grouped into 4 themed zones of 3 levels each from seed 5, with a zone table setting generator numbers, monster list, hazards and item list per zone.

**Hidden checks:** The dungeon summary prints each level with its zone name, and every monster and item on a level belongs to that zone's lists while the measured open share per zone matches its generator setting.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add hand-designed special rooms that are stamped into generated levels: a treasure vault, a monster den, a flooded hall, read from text files and rotated or mirrored to fit. | Three special rooms read from text files appear in generated levels, the log gives each one's position and rotation, and 500 levels with stamped rooms pass the connection checker. |
| If special rooms fit without breaking connection | Add hazards: pits that drop to the next level, traps that can be found and disarmed, lava, deep water that needs a swim check. | A pit moves the hero to the next depth, a hidden trap becomes visible after a search and can be disarmed, lava deals its stated damage, and deep water applies a seeded swim check shown in the log. |
| Once hazards work | Add a boss at the end of each zone with phases that change its behaviour as its health falls, and a level shape built for the fight. | Each zone's last level has a boss, and in a scripted fight the log shows a phase change line at each health threshold from the data file followed by the new behaviour. |
| If boss phases trigger correctly | Add side branches off the main dungeon, each optional with its own reward, shown on a dungeon overview. | The dungeon overview prints the main line and 2 side branches with their entry depths, each branch ends at a level holding its reward item, and the main stairs still connect when the branches are skipped. |
| Once branches work | Add a final goal: bring an object back up from the deepest level, with the dungeon reacting on the way out. | Picking up the goal object on the deepest level sets a flag in the status, levels revisited on the way up contain new monsters, and reaching the top with the object prints a win line. |
| If difficulty jumps badly between zones | Report the expected danger of each depth from the monster table and even out the worst jump. | A table prints the expected danger for each of the 12 depths before and after, and the largest jump between neighbouring depths is smaller afterwards. |

### S9 — Save files and high scores (add)

**Turn-1 intent:** Save the game on quitting and continue later with everything exactly as it was: all visited levels, items, monsters, effects and the state of the random source.

**Fixtures:** A seeded scripted run of 300 turns that visits 3 levels, picks up 6 items, leaves 2 monsters wounded and has one active effect on the hero, saved on quitting.

**Hidden checks:** The state dump printed after loading equals the dump printed before quitting line for line, covering all 3 levels, the inventory, monster health, effect counters and the random source's state value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the saved file reopens | Prove it: play a scripted seeded run straight through, and again with a save and load in the middle, and show the end states are identical. | The end-state dump of the straight 600-turn run and of the run saved and loaded at turn 300 are byte-identical. |
| If the two runs match | Delete the save when the hero dies, as these games do, and write the run into a high score table with name, score, depth and cause of death. | After a scripted death the save file no longer exists, and the score table gains one line with the name, score, depth and cause of death shown in the end summary. |
| Once the score table updates | Refuse a damaged, cut-off or hand-edited save with a clear message, using a check value in the file, and never crash on it. | A save cut off at half length, one with a flipped byte and one with the gold value edited by hand are each refused with a message about the check value, and the program exits with a normal error code. |
| If damaged saves are refused safely | Write saves safely so a failure half-way through writing leaves the previous save intact. | With a write failure forced half-way through, the previous save file is byte-identical to before and still loads. |
| Once safe writing works | Print a full run record at the end: the hero sheet, inventory, the message history of the last turns and the map of the final level. | The run record file holds the hero sheet, the inventory, the last 20 messages and the 24-line map of the final level, all matching the final state dump. |
| If the save file for a 30-level dungeon is large | Store it compactly and report the size and load time before and after. | For a generated 30-level run the save size and load time are printed before and after compact storage, and the loaded state dump is unchanged. |

### S10 — Seeded replays and balance tests (add)

**Turn-1 intent:** Record a run as its seed plus the list of commands, and replay it to reach exactly the same end. Then use that to test the game automatically.

**Fixtures:** A recorded run from seed 11 with 500 commands, stored as a replay file together with the final state dump from the original play.

**Hidden checks:** Replaying the file prints a final state dump byte-identical to the stored one, and three repeats give the same check value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect a replay that goes out of step, by storing a check value of the game state every 100 turns, and report the first turn where it differs. | The replay file holds 5 check values for 500 turns, and a copy with command 250 changed is reported as out of step with the first differing checkpoint turn of 300. |
| If out-of-step replays are caught | Write an automatic player that explores, fights, uses items when hurt and takes the stairs, so runs can happen without me. | The automatic player completes 50 seeded runs without input, each ending in death or a win, and the log shows it using stairs, fighting and drinking a potion when under half health. |
| Once the automatic player finishes runs | Play 2,000 seeded runs and report how deep they get, what kills the hero, and the survival share at each depth. | The report over 2,000 seeded runs prints a depth histogram whose counts add up to 2,000, a cause-of-death table, and a survival share per depth that never rises with depth. |
| If the survival table prints | Report per monster and per item: how often met, damage dealt or prevented, and how often the cause of death or the difference between a win and a loss. | Per-monster and per-item tables print times met, damage dealt or prevented and death counts, and the death counts add up to the number of runs that ended in death. |
| Once those tables print | Let me change a number in a data file and print the before and after tables from the same seeds. | After changing one monster's attack from 4 to 6 in the data file, before and after tables print from the same seeds and that monster's death count goes up. |
| If any run crashes or hangs | Add a random-input test that plays 500 runs with random commands, catches any failure, and saves the seed and commands to reproduce it. | The random-input test plays 500 runs with seeded random commands, prints the number of failures, and for a planted bug writes a file with the seed and commands that reproduces the failure when replayed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
