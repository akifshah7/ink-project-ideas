# hex-strategy-game — Hex strategy game

## Persona

Strategy player who tries each feature on a realistic map and reports what happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C++ executable with one CTest smoke test. The program is called hexrealm, and its smoke check builds a 6 by 4 hex map from seed 1 and prints it as rows of terrain letters, which the test compares with the expected text. Use only the C++ standard library, with no network access. Unit, building and technology tables live in data/, scenario files in scenarios/, and generated maps, command files, saves and replays go in scratch/, which is not kept in the repository.

## Product thinking

I play a lot of strategy games and I want my own original empire game on a hex map that runs in a terminal. The hard parts are the ones players never see: hex distances and paths over mixed terrain, an economy where food, production and research pull against each other, opponents that plan instead of wandering, and each side seeing only what its units can see. I need map generation, units and cities, a technology tree, combat, diplomacy, computer opponents, fog of war, scenarios with victory rules, and save files with replays that give the same game every time. Everything must be driven by typed commands or command files and print text I can read.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Hex map generation** (add) | I want my own hex strategy game in C++ called hexrealm, an original empire game on a hex map that runs in a terminal and is driven by typed commands. To start, make me a hex map from a seed number: land and sea, hills, forest, desert, rivers, and a text printout I can read. The same seed must give the same map every time. | Running seed 1 twice prints the same text map character for character, seeds 2 and 3 print different maps, and every terrain kind appears at least once. | Three generated maps of 40 by 25 hexes from seeds 1, 2 and 3, each with land, sea, hills, forest, desert and rivers. | See S1 | None new |
| 2 | **Units and movement** (add) | Put units on the map. Give me settlers, scouts, soldiers and boats with movement points, terrain costs, and a move command that finds the cheapest path and tells me how many turns it takes. | Each move order prints the path as a list of hexes, its total cost and the number of turns, and the unit's position afterwards is the path's last hex. | A generated 30 by 20 map with 12 units (3 each of settlers, scouts, soldiers and boats) and a list of 20 move orders. | See S2 | None new |
| 3 | **Speed pass on the large map** (optimise) | Everything later sits on the map and on pathfinding, so do a speed pass before cities go in. On a 200 by 120 map with 500 units, time map generation and time one round of 500 move orders, tell me where the time goes, then make both clearly faster. Give me the numbers before and after, and the map text and every path must come out the same. | The reply says where the time went for generation and for pathing, prints the time for each before and after with the later figures clearly lower, and the map text and all 500 path printouts are byte-identical to the kept ones. | A generated 200 by 120 map from seed 9 with 500 units spread over six sides and a list of 500 move orders, with the map text and the path printouts from the code as it stands kept in scratch/ for comparison. | See S3 | None new |
| 4 | **Cities, production and research** (add) | Let settlers found cities. A city works the hexes around it for food, production, gold and research, grows when food builds up, and builds units or buildings from a queue. Add research alongside: technologies live in a data file with costs and what each needs first, and my cities' research points pay for one at a time. | The per-turn printout shows each city's food, production, gold and research, population rising when stored food reaches the stated amount, queued items finished on the turn the production sums predict, and each technology completing on the turn its cost divided by the research points predicts, never before what it needs. | A generated 20 by 15 map with two settlers and a 40-turn script that founds two cities and queues a scout and a granary, plus a generated technology file of 15 entries in 4 depth levels with costs from 20 to 200. | See S4 | None new |
| 5 | **Combat** (add) | Units should fight. Give each unit strength and health, let terrain and fortifying help the defender, and print the working of each fight so I can follow it. | Each fight prints base strengths, the terrain and fortify bonuses, the damage on each side and health afterwards, and the numbers follow the stated formula in tests. | A generated set of 12 fights between soldiers of strength 4 to 10 on plains, hills and forest, half with the defender fortified. | See S5 | None new |
| 6 | **Hardening round** (reliability) | Before other sides join the game, go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Start with everything the game reads: go through every way a map file, a unit, building or technology table and a command file can be malformed (empty, cut off halfway, a row too long, a number where a name should be, the same name twice, a command with too few words) and make sure each one gives a clear message with the file and line, never a crash and never a half-loaded game. Tell me what you found. | Every damaged file ends with a message naming the file and line and a non-zero exit, the game state after a refused command file equals the state before it, and the reply lists each fault found with the test added for it. | A generated folder scratch/broken/ of at least 60 damaged files, about fifteen for each kind of file the game reads, each made from a good file by one named kind of damage. | See S6 | None new |
| 7 | **Diplomacy** (add) | Add other sides to talk to. I want to meet them, make peace or war, and trade gold, resources and technologies in deals that both sides have to accept. | The printout shows sides marked as met only after contact, war and peace states changing on the right turns, and an accepted deal moving gold, a resource and a technology between both sides. | A generated game with 4 sides on a 40 by 25 map and a script of 15 diplomacy commands covering meetings, war, peace and trades. | See S7 | None new |
| 8 | **Tidy-up of orders and turn handling** (refactor) | Next I want computer sides and fog of war, and both will be hard if the game stays as it has grown: I expect typed commands are carried out right where they are read, printing is mixed in with the rules, and every report reaches straight into the whole game. Tidy that up. Every action, whether typed, read from a command file or decided by the game, should become one small order record that goes through a single place that checks it and applies it; the whole game should sit in one structure; and everything printed for a side should come through one view of what that side may know. Nothing I can observe may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the same 40 command files give byte-identical printouts and checksums before and after the tidy-up, and a test applies a list of order records directly, without the command reader, and reaches the same checksum as the typed game. | A generated folder scratch/before/ holding the full printouts and per-turn checksums of 40 command-file games made with the code as it stands, covering movement, cities, research, combat and diplomacy on maps of three sizes. | See S8 | None new |
| 9 | **Computer opponents and fog of war** (add) | Now make the other sides play, and make every side play blind. Each side should only know what it has seen: unexplored hexes hidden, explored ones shown as last seen, live detail only where a unit or city can currently see. Each computer side should settle new cities, improve land, research, build an army sized to the neighbours it knows about, and defend itself. | Each side's text map marks hexes as hidden, seen before or in view, and the counts change correctly after a scout moves three hexes; by turn 60 every computer side has founded at least two cities, researched technologies and built soldiers, and the per-side totals are the same on a second run with seed 5. | A generated 30 by 20 map with two sides, each with 3 units and one city placed far apart, for the sight checks, and a generated 50 by 30 map with 4 computer sides and no player, run for 60 turns from seed 5. | See S9 | None new |
| 10 | **Scenarios, victory, saves and replays** (add) | Give the game an ending and a memory. I want several ways to win (conquest, score at a turn limit, a science project, holding most of the land) and scenario files that set up a map, sides and special rules. A save must hold the whole game and reopen exactly, and a replay file of the orders must reproduce the same game turn by turn from the same seed. | Each of the four runs ends on the expected turn and prints the winning side and the rule that was met; each reopened save gives a state checksum equal to the live game's, and running each replay file from the seed gives the same checksum at every turn. | Four generated scenario setups on a 30 by 20 map, each arranged so one victory rule (conquest, score at turn 50, science project, land share) is met within 50 turns, with the orders of each written to a replay file and a save made at turn 40. | See S10 | None new |

## Session plans

### S1 — Hex map generation (add)

**Turn-1 intent:** I want my own hex strategy game in C++ called hexrealm, an original empire game on a hex map that runs in a terminal and is driven by typed commands. To start, make me a hex map from a seed number: land and sea, hills, forest, desert, rivers, and a text printout I can read. The same seed must give the same map every time.

**Fixtures:** Three generated maps of 40 by 25 hexes from seeds 1, 2 and 3, each with land, sea, hills, forest, desert and rivers.

**Hidden checks:** Running seed 1 twice prints the same text map character for character, seeds 2 and 3 print different maps, and every terrain kind appears at least once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add size and land-share settings, generate an 80 by 50 map, and report the counts of each terrain and the number of separate land masses. | An 80 by 50 map with a 40 percent land setting prints terrain counts that sum to 4,000, a land share within a few points of 40 percent, and a land-mass count that a flood-fill test confirms. |
| With terrain counts that look sensible | Add rivers that run from high ground to the sea along hex edges, never uphill, and report how many were made and their lengths. | The river report lists each river's length, and a test walks every river to confirm height never rises and the last hex touches sea. |
| Now that rivers reach the sea | Place fair start positions for up to six sides: far apart, on land, each with similar food and production within two hexes, and print the scores used to judge fairness. | Six starts are printed with food and production scores, all on land, with pairwise distances above the stated minimum and scores within the stated spread. |
| Given start scores that are close | Add resources such as iron, horses and fish with rules about where they can appear, and report how many each start can reach within five hexes. | The resource report shows a count per start within five hexes, and a test confirms no resource sits on terrain its rule forbids (for example fish on land). |
| As soon as resources are placed | Save the map to a text file I can edit by hand and reopen it, refusing a file with an unknown terrain or a row of the wrong length and naming the line. | A saved map reopens to an identical printout, and files with an unknown terrain letter or a short row are refused with the line number. |
| Should a 200 by 120 map take more than a few seconds | Speed generation up and report the time before and after. | A 200 by 120 map prints generation times before and after, with the later one lower and the map text identical for the same seed. |

### S2 — Units and movement (add)

**Turn-1 intent:** Put units on the map. Give me settlers, scouts, soldiers and boats with movement points, terrain costs, and a move command that finds the cheapest path and tells me how many turns it takes.

**Fixtures:** A generated 30 by 20 map with 12 units (3 each of settlers, scouts, soldiers and boats) and a list of 20 move orders.

**Hidden checks:** Each move order prints the path as a list of hexes, its total cost and the number of turns, and the unit's position afterwards is the path's last hex.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Refuse impossible moves with a reason (land unit into sea, hex held by another side, no path at all) and leave the unit where it was. | Three impossible orders (land unit into sea, hex held by another side, walled-off target) each print a reason and the unit's position is unchanged. |
| Provided the path costs are right | Add river crossing costs, roads that make movement cheaper, and a test that the cheapest path really is the cheapest by checking every route on a small map. | On a generated 6 by 6 map a test lists every route between two hexes and confirms the command's path cost equals the lowest, with river and road costs applied. |
| When roads change paths | Add multi-turn orders: a unit keeps going toward its target each turn and re-plans when something blocks the way. | A unit given a 4-turn order prints one position per turn toward the target and a different path after a blocking unit is placed on turn 2. |
| Assuming multi-turn orders finish | Let boats carry land units, with loading and landing rules and a refusal when the boat is full. | A boat loads two land units and lands them on another shore, and loading a third into a boat of size two is refused with a message. |
| With boats carrying units | Add zones of control: moving next to an enemy unit ends movement, and paths must take that into account. | A path next to an enemy unit stops at the adjacent hex that turn, and the planned route with the enemy present costs more turns than without it. |
| For 500 units on the large map that take long to path | Speed pathfinding up, with results unchanged, and report the time before and after. | Pathing 500 units on the 200 by 120 map prints times before and after, with the later one lower and all 500 path costs identical. |

### S3 — Speed pass on the large map (optimise)

**Turn-1 intent:** Everything later sits on the map and on pathfinding, so do a speed pass before cities go in. On a 200 by 120 map with 500 units, time map generation and time one round of 500 move orders, tell me where the time goes, then make both clearly faster. Give me the numbers before and after, and the map text and every path must come out the same.

**Fixtures:** A generated 200 by 120 map from seed 9 with 500 units spread over six sides and a list of 500 move orders, with the map text and the path printouts from the code as it stands kept in scratch/ for comparison.

**Hidden checks:** The reply says where the time went for generation and for pathing, prints the time for each before and after with the later figures clearly lower, and the map text and all 500 path printouts are byte-identical to the kept ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the first before and after numbers reported | Look at multi-turn orders next: when one unit is blocked, do not plan every other unit's route again. Time 50 turns of 500 units marching and cut the re-planning down. | The 50-turn march prints its time and the number of routes planned before and after, both lower afterwards, and every unit's position at turn 50 is the same. |
| Once re-planning is cut down | Measure how much memory the large map and its units take, say what each hex and each unit costs, and shrink the storage without changing what is saved to the map file. | Peak memory for the 200 by 120 map with 500 units is printed before and after with the later figure lower, and the saved map file is byte-identical. |
| Should distance and neighbour sums show up in the measurements | Make the basic hex sums cheap: neighbours, distance, the ring and the area around a hex, with the edge of the map handled once and not checked in every loop. | A test compares the fast neighbour, distance, ring and area results with the plain versions for every hex of a 40 by 25 map, and the timing for one million distance sums is printed before and after. |
| After the hex sums are cheap | Speed up the questions that cover many hexes at once, such as everywhere a unit can reach this turn and the fairness scores for start positions, by working outward once from the source. | The reachable set for 100 units and the start scores for six sides equal the earlier results exactly, and the time for each is printed before and after. |
| Given the same paths at every step so far | Handle zones of control and boats in pathfinding without slowing the plain case: measure paths with and without enemies nearby and close the gap. | The time for 500 paths with 200 enemy units on the map is printed before and after with the later one lower, and all paths equal those from the slow way. |
| Before cities go in, provided nothing has changed in the output | Add a timing command that runs the fixed large-map set and prints the time for generation, for 500 paths and for a 50-turn march, plus a test that fails when the map text or any path changes. | The timing command prints three times and a checksum of the map and paths, and the test compares that checksum with a stored value. |

### S4 — Cities, production and research (add)

**Turn-1 intent:** Let settlers found cities. A city works the hexes around it for food, production, gold and research, grows when food builds up, and builds units or buildings from a queue. Add research alongside: technologies live in a data file with costs and what each needs first, and my cities' research points pay for one at a time.

**Fixtures:** A generated 20 by 15 map with two settlers and a 40-turn script that founds two cities and queues a scout and a granary, plus a generated technology file of 15 entries in 4 depth levels with costs from 20 to 200.

**Hidden checks:** The per-turn printout shows each city's food, production, gold and research, population rising when stored food reaches the stated amount, queued items finished on the turn the production sums predict, and each technology completing on the turn its cost divided by the research points predicts, never before what it needs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Let me choose which hexes the citizens work and add an automatic choice that I can steer toward food, production or gold, printing the totals for each choice. | Manual hex choices change the printed totals as expected, and the automatic choice steered to food, production and gold prints three different totals with the steered figure highest each time. |
| With the city growing | Add starvation and shrinking, and stop two cities from working the same hex with a clear message. | A city placed on poor land shrinks by one when stored food hits zero, and assigning a hex already worked by the other city prints a message naming both cities. |
| After hexes can no longer be shared | Add buildings from a data file (granary, workshop, market, walls) with costs, upkeep and effects, and refuse a building whose needs are not met. | A buildings file with four entries loads, each changes the city totals by its stated effect, and a building whose needed building is missing is refused by name. |
| Now that buildings change the city totals | Check the file on load: a technology that needs one that does not exist, a loop of needs, or a technology nothing leads to should each be reported by name. | A file with three planted faults (a need that does not exist, a loop of three, an entry nothing leads to) reports each by technology name. |
| Provided a sample tree of about 60 technologies loads | Tie units, buildings and terrain improvements to technologies, and refuse to build what has not been unlocked yet. | With a 60-entry tree loaded, building a locked unit is refused naming the missing technology and succeeds on the turn after it is researched. |
| Given unlocks that work | Add a research goal: I name a distant technology and the game queues everything needed in the cheapest order and tells me the turns. | A research goal four steps deep prints the queue in an order where every need comes first, with a total cost a test confirms is the lowest, and the turn count. |

### S5 — Combat (add)

**Turn-1 intent:** Units should fight. Give each unit strength and health, let terrain and fortifying help the defender, and print the working of each fight so I can follow it.

**Fixtures:** A generated set of 12 fights between soldiers of strength 4 to 10 on plains, hills and forest, half with the defender fortified.

**Hidden checks:** Each fight prints base strengths, the terrain and fortify bonuses, the damage on each side and health afterwards, and the numbers follow the stated formula in tests.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Make fight results come from the game seed so a replay gives the same result, and add a command that tells me the odds before I attack. | The same seed gives the same fight results on two runs, and the odds command prints a win chance before each attack. |
| Where the odds match 10,000 trial fights | Add ranged units that shoot from two hexes away without being hit back, blocked by hills and forest in between. | A ranged unit hits a target two hexes away and takes no damage, and the same shot with a hill or forest hex in between is refused. |
| With ranged attacks working | Add support and flanking bonuses from friendly units next to the fight, experience from fighting, and promotions chosen from a list. | The fight working shows separate lines for support and flanking, a unit gains experience after a fight, and a chosen promotion changes its printed strength. |
| After promotions apply | Add city attack and defence: walls, a garrison bonus, capture when the city's health runs out, and what happens to buildings and people on capture. | A city with walls and a garrison shows both bonuses in the working, and when its health reaches zero the owner changes and the printout lists buildings lost and people remaining. |
| When cities can be captured | Add healing rates by place (own land, neutral, enemy), retreat when a fight goes badly, and units that die when stranded at sea. | A hurt unit heals different amounts per turn on own, neutral and enemy land, a losing unit retreats one hex, and a land unit left at sea without a boat is removed. |
| Now that healing and retreat work | Add sea fights and shore bombardment, and refuse a landing onto a defended hex unless the unit has the right ability. | A sea fight and a shore bombardment each print their working, and a landing onto a defended hex is refused unless the unit has the named ability. |

### S6 — Hardening round (reliability)

**Turn-1 intent:** Before other sides join the game, go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Start with everything the game reads: go through every way a map file, a unit, building or technology table and a command file can be malformed (empty, cut off halfway, a row too long, a number where a name should be, the same name twice, a command with too few words) and make sure each one gives a clear message with the file and line, never a crash and never a half-loaded game. Tell me what you found.

**Fixtures:** A generated folder scratch/broken/ of at least 60 damaged files, about fifteen for each kind of file the game reads, each made from a good file by one named kind of damage.

**Hidden checks:** Every damaged file ends with a message naming the file and line and a non-zero exit, the game state after a refused command file equals the state before it, and the reply lists each fault found with the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged file gets a clear message | Check pathfinding against an independent way of getting the same answer: on 500 small random maps with roads, rivers, boats and enemy units, compare the cheapest path cost with a plain search that tries every route. | The reply states how many of the 500 maps agreed at first, describes each disagreement and its cause, and the final run shows all 500 costs equal. |
| With path costs agreeing on every small map | Check the sums the same way: work out city food, production, gold, upkeep, growth turns and research finish turns by a second, simple calculation inside the tests over 300 turns of a 30-city game, and compare the fight odds with 100,000 trial fights for 50 match-ups. | Every city total over the 300 turns equals the second calculation, each of the 50 odds figures is within a stated margin of the trial share, and the reply lists any difference found with its fix. |
| Next, with the sums confirmed | Push the sizes and the edges: a 1 by 1 map, a map that is all sea, a 400 by 300 map, 5,000 units, a city with no workable hex, a technology file of 2,000 entries, a move order across the whole map. | Each of the seven cases finishes or is refused with a clear message, and the reply gives the time and peak memory for the large ones. |
| Should any total ever fail to add up | Add checks that run after every turn in test games: no two units of different sides in one hex, no unit on terrain it cannot enter, no hex worked by two cities, stores never negative, every unit and city owned by a side that exists. Run 20 scripted games of 200 turns with the checks on. | The 20 games finish with zero broken checks, and the reply lists any that fired on the way with the fix and test for each. |
| Given clean runs with the checks on | Go through the awkward corners on purpose: a boat sunk while carrying units, a city captured in the middle of building, a settler founding on a resource, a unit promoted and killed in the same fight, a road under a river crossing, a retreat with nowhere to go. | At least ten named corner cases each have a test with a stated expected result, and the reply says which behaved wrongly before and how each was settled. |
| Before diplomacy goes in | Make sure the same seed and the same command file always give the same game: run a 150-turn scripted game five times and with the commands split across several files, and track down anything that differs, such as an order that depends on where things sit in memory. | All five runs print the same per-turn checksum for every turn, and the reply names each cause of difference that was found and removed. |

### S7 — Diplomacy (add)

**Turn-1 intent:** Add other sides to talk to. I want to meet them, make peace or war, and trade gold, resources and technologies in deals that both sides have to accept.

**Fixtures:** A generated game with 4 sides on a 40 by 25 map and a script of 15 diplomacy commands covering meetings, war, peace and trades.

**Hidden checks:** The printout shows sides marked as met only after contact, war and peace states changing on the right turns, and an accepted deal moving gold, a resource and a technology between both sides.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Give each side an opinion of the others that moves with events (border crowding, broken promises, shared enemies) and print the reasons behind the number. | Each opinion prints as a number with a list of reasons whose values sum to that number, and a scripted broken promise lowers it by the stated amount. |
| With the reasons printed | Add deals with several items on each side and a duration, and end them properly when a resource is lost or war breaks out. | A 10-turn deal with two items per side ends on turn 10, and two others end early when the traded resource is lost and when war is declared, each with a logged reason. |
| As soon as deals end properly | Add treaties: open borders, a defence pact that pulls allies into a war, and a peace treaty that forbids attack for ten turns, with a penalty for breaking one. | A defence pact brings the ally into a war on the same turn, an attack during a ten-turn peace treaty is refused or penalised as stated, and the penalty shows in opinions. |
| Provided treaties are enforced | Make the other sides judge a deal by what it is worth to them, refuse bad ones with a reason, and make a counter-offer. | A lopsided offer is refused with a reason giving the value to the other side, and the counter-offer printed has a value to them at or above zero. |
| When counter-offers come back | Add war weariness and a peace price that depends on how the war is going. | War weariness rises each turn of war in the printout, and the peace price printed after a won battle is lower than after a lost one. |
| Assuming the peace price moves with the war | Print a diplomacy overview: who has met whom, every treaty and deal with turns left, and every opinion. | The overview lists every pair of sides as met or not, every treaty and deal with turns left, and an opinion grid with one number per ordered pair. |

### S8 — Tidy-up of orders and turn handling (refactor)

**Turn-1 intent:** Next I want computer sides and fog of war, and both will be hard if the game stays as it has grown: I expect typed commands are carried out right where they are read, printing is mixed in with the rules, and every report reaches straight into the whole game. Tidy that up. Every action, whether typed, read from a command file or decided by the game, should become one small order record that goes through a single place that checks it and applies it; the whole game should sit in one structure; and everything printed for a side should come through one view of what that side may know. Nothing I can observe may change. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated folder scratch/before/ holding the full printouts and per-turn checksums of 40 command-file games made with the code as it stands, covering movement, cities, research, combat and diplomacy on maps of three sizes.

**Hidden checks:** The whole test suite passes, the same 40 command files give byte-identical printouts and checksums before and after the tidy-up, and a test applies a list of order records directly, without the command reader, and reaches the same checksum as the typed game.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once all 40 printouts match byte for byte | Move every rule number out of the code into one place: terrain costs, fight bonuses, growth amounts, upkeep, treaty lengths. The data files and one table of constants should be the only homes for them. | The reply lists the numbers moved, the 40 printouts stay byte-identical, and a test changes one constant in the table and sees the matching change in a fight printout. |
| With the rule numbers in one place | Give the game one source of chance: every dice roll for fights, map generation and anything else should draw from named streams kept in the game structure, so that adding a roll in one area cannot shift the results in another. | The per-turn checksums of the 40 games are unchanged, and a test adds extra draws on the map stream and shows the fight results of a fixed game staying the same. |
| Next, provided the checksums still hold | Split the big source files by area (map, units, cities, research, combat, diplomacy, commands, printing) so that no area includes another's inner details, and say which way the dependencies point. | The reply shows the list of files with the areas each one includes, no rules file includes the printing or command files, and the build and all tests pass. |
| Should any rule still live in two places | Look for rules written twice, such as move cost in pathfinding and in the move itself, or fight strength in the odds command and in the fight, and leave each with one home. | The reply lists each doubled rule found and where it now lives, and the odds, paths and fights of the 40 games are identical before and after. |
| After the doubled rules are gone | Sort out the tests to follow the new shape: shared helpers for making a small map and a small game, tests grouped by area, and each test able to run alone. | The same number of test cases or more run as before, each test passes when run alone by name, and the reply gives the counts before and after. |
| Before the computer sides go in | Write the notes on how the program is organised: the game structure, the path an order takes from text to applied change, what a side's view holds, and a short recipe for adding a new kind of order. | The notes name every source file with one line on what it owns, and following the recipe in a test adds a made-up order that is checked, applied and printed like the others. |

### S9 — Computer opponents and fog of war (add)

**Turn-1 intent:** Now make the other sides play, and make every side play blind. Each side should only know what it has seen: unexplored hexes hidden, explored ones shown as last seen, live detail only where a unit or city can currently see. Each computer side should settle new cities, improve land, research, build an army sized to the neighbours it knows about, and defend itself.

**Fixtures:** A generated 30 by 20 map with two sides, each with 3 units and one city placed far apart, for the sight checks, and a generated 50 by 30 map with 4 computer sides and no player, run for 60 turns from seed 5.

**Hidden checks:** Each side's text map marks hexes as hidden, seen before or in view, and the counts change correctly after a scout moves three hexes; by turn 60 every computer side has founded at least two cities, researched technologies and built soldiers, and the per-side totals are the same on a second run with seed 5.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make sight depend on terrain: hills see farther, forest and hills block the view behind them, and print one unit's sight as a text map. | One unit's sight map shows more hexes in view from a hill than from plains, and hexes behind a forest or hill are not in view. |
| With the sight map right | Make every command respect the fog: paths must not reveal hidden terrain, I cannot target what I cannot see, and reports must not leak hidden numbers. | A path request across hidden land reveals no terrain in its output, a target command on an unseen unit is refused, and reports for the other side show no hidden numbers. |
| Provided nothing leaks through the fog | Make the computer sides play by the same fog, with a test that they never act on a hex they have not seen. | A test logs every hex each computer side acts on over 50 turns and confirms each one was already seen by that side. |
| Now that computer sides obey the fog | Run a 150-turn game with six computer sides and no player, and print each side's cities, people, technologies and army every 25 turns. | A 150-turn run with six sides prints a table every 25 turns with cities, people, technologies and army size for each side. |
| Unless a side stands still in the long game | Give sides characters from a file (builder, raider, trader, scholar) that change what they aim for, and show that the same map plays differently with each. | Four runs of one map with each character file show different leading figures (most buildings, most attacks, most gold, most technologies) for the matching character. |
| Given characters that play differently | Make them plan wars: pick a weak neighbour, gather a force at the border before declaring, bring ranged units and something to take cities, and pull back when losing. | The log shows a war declared only after at least the stated number of units, including ranged and city-attack units, are at the border, and a pull-back order after losses pass the stated share. |

### S10 — Scenarios, victory, saves and replays (add)

**Turn-1 intent:** Give the game an ending and a memory. I want several ways to win (conquest, score at a turn limit, a science project, holding most of the land) and scenario files that set up a map, sides and special rules. A save must hold the whole game and reopen exactly, and a replay file of the orders must reproduce the same game turn by turn from the same seed.

**Fixtures:** Four generated scenario setups on a 30 by 20 map, each arranged so one victory rule (conquest, score at turn 50, science project, land share) is met within 50 turns, with the orders of each written to a replay file and a save made at turn 40.

**Hidden checks:** Each of the four runs ends on the expected turn and prints the winning side and the rule that was met; each reopened save gives a state checksum equal to the live game's, and running each replay file from the seed gives the same checksum at every turn.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add a scenario file format: a fixed or seeded map, starting cities and units, treaties in place, which victory rules are on, and the turn limit. | A scenario file with a seeded map, two starting cities, one treaty, two victory rules and a turn limit loads, and a state dump shows each of those in place. |
| When a scenario file loads | Check scenario files and explain mistakes: a start on water, an unknown unit, two sides in the same hex, a victory rule that can never be met. | Four faulty scenario files (start on water, unknown unit, two sides in one hex, impossible victory rule) are each refused with a message naming the fault and line. |
| With mistakes in scenario files explained | Write three original sample scenarios of different sizes and run each with computer sides to the end, reporting who won and how. | Three sample scenarios of different map sizes each run to an end and print the winner, the turn and the victory rule. |
| After all three sample scenarios finish | Prove it: play 100 turns, save, reopen, play 50 more, and compare with a straight 150-turn run piece by piece. | A 100-turn save, reopen and 50 more turns gives a state that a piece-by-piece compare reports as identical to a straight 150-turn run. |
| Assuming the two long runs match | Refuse damaged saves safely: a cut-off file, a changed number or a save from an older version should each get a clear message, and older versions should be upgraded when possible. | A cut-off file, a file with one changed number and an older-version save each get their own message, the older one is upgraded and opens, and none crashes. |
| Now that damaged saves are refused | Add replay tools: print the state at any turn, a per-turn list of what changed, and a search for when a named city changed hands. | The state-at-turn command matches a dump from the live game at that turn, the change list for a turn names moved units, and the search reports the turn a named city changed owner. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
