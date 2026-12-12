# hex-strategy-game — Hex strategy game

## Persona

Strategy player who tries each feature on a realistic map and reports what happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I play a lot of strategy games and I want my own original empire game on a hex map that runs in a terminal. The hard parts are the ones players never see: hex distances and paths over mixed terrain, an economy where food, production and research pull against each other, opponents that plan instead of wandering, and each side seeing only what its units can see. I need map generation, units and cities, a technology tree, combat, diplomacy, computer opponents, fog of war, scenarios with victory rules, and save files with replays that give the same game every time. Everything must be driven by typed commands or command files and print text I can read.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Hex map generation** (add) | Make me a hex map from a seed number: land and sea, hills, forest, desert, rivers, and a text printout I can read. The same seed must give the same map every time. | Running seed 1 twice prints the same text map character for character, seeds 2 and 3 print different maps, and every terrain kind appears at least once. | Three generated maps of 40 by 25 hexes from seeds 1, 2 and 3, each with land, sea, hills, forest, desert and rivers. | See S1 | None new |
| 2 | **Units and movement** (add) | Put units on the map. Give me settlers, scouts, soldiers and boats with movement points, terrain costs, and a move command that finds the cheapest path and tells me how many turns it takes. | Each move order prints the path as a list of hexes, its total cost and the number of turns, and the unit's position afterwards is the path's last hex. | A generated 30 by 20 map with 12 units (3 each of settlers, scouts, soldiers and boats) and a list of 20 move orders. | See S2 | None new |
| 3 | **Cities and production** (add) | Let settlers found cities. A city works the hexes around it for food, production and gold, grows when food builds up, and builds units or buildings from a queue. | The per-turn printout shows each city's food, production and gold, population rising when stored food reaches the stated amount, and the queued items finished on the turn the production sums predict. | A generated 20 by 15 map with two settlers and a 40-turn script that founds two cities and queues a scout and a granary. | See S3 | None new |
| 4 | **Technology tree** (add) | Add research. Technologies live in a data file with costs and what each needs first, and my cities' research points pay for one at a time. | The turn printout shows research points building up on one technology at a time, each completing on the turn the cost divided by points predicts, and a technology cannot be chosen before what it needs. | A generated technology file of 15 entries in 4 depth levels with costs from 20 to 200, and two cities producing 12 research points a turn. | See S4 | None new |
| 5 | **Combat** (add) | Units should fight. Give each unit strength and health, let terrain and fortifying help the defender, and print the working of each fight so I can follow it. | Each fight prints base strengths, the terrain and fortify bonuses, the damage on each side and health afterwards, and the numbers follow the stated formula in tests. | A generated set of 12 fights between soldiers of strength 4 to 10 on plains, hills and forest, half with the defender fortified. | See S5 | None new |
| 6 | **Diplomacy** (add) | Add other sides to talk to. I want to meet them, make peace or war, and trade gold, resources and technologies in deals that both sides have to accept. | The printout shows sides marked as met only after contact, war and peace states changing on the right turns, and an accepted deal moving gold, a resource and a technology between both sides. | A generated game with 4 sides on a 40 by 25 map and a script of 15 diplomacy commands covering meetings, war, peace and trades. | See S6 | None new |
| 7 | **Computer opponents** (add) | Now make the other sides play. Each computer side should settle new cities, improve land, research, build an army sized to its neighbours, and defend itself. | By turn 60 every side has founded at least two cities, researched technologies and built soldiers, and the per-side totals printed are the same on a second run with seed 5. | A generated 50 by 30 map with 4 computer sides and no player, run for 60 turns from seed 5. | See S7 | None new |
| 8 | **Fog of war** (add) | Each side should only know what it has seen. Hide unexplored hexes, show explored ones as last seen, and show live detail only where a unit or city can currently see. | Each side's text map marks hexes as hidden, seen before or in view, and the counts of each change correctly after a scout moves three hexes. | A generated 30 by 20 map with two sides, each with 3 units and one city placed far apart. | See S8 | None new |
| 9 | **Victory conditions and scenarios** (add) | Give the game an ending. I want several ways to win (conquest, score at a turn limit, a science project, holding most of the land) and scenario files that set up a map, sides and special rules. | Each of the four runs ends on the expected turn and prints the winning side and the rule that was met. | Four generated scenario setups on a 30 by 20 map, each arranged so one victory rule (conquest, score at turn 50, science project, land share) is met within 50 turns. | See S9 | None new |
| 10 | **Save files and replays** (add) | Finish with saving. A save must hold the whole game, reopen exactly, and a replay file of the orders must reproduce the same game turn by turn from the same seed. | The reopened save gives a state checksum equal to the live game's, and running the replay file from the seed gives the same checksum at every turn. | A generated 40-turn game with 3 sides on a 30 by 20 map, with its orders written to a replay file and a save made at turn 40. | See S10 | None new |

## Session plans

### S1 — Hex map generation (add)

**Turn-1 intent:** Make me a hex map from a seed number: land and sea, hills, forest, desert, rivers, and a text printout I can read. The same seed must give the same map every time.

**Fixtures:** Three generated maps of 40 by 25 hexes from seeds 1, 2 and 3, each with land, sea, hills, forest, desert and rivers.

**Hidden checks:** Running seed 1 twice prints the same text map character for character, seeds 2 and 3 print different maps, and every terrain kind appears at least once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add size and land-share settings, generate an 80 by 50 map, and report the counts of each terrain and the number of separate land masses. | An 80 by 50 map with a 40 percent land setting prints terrain counts that sum to 4,000, a land share within a few points of 40 percent, and a land-mass count that a flood-fill test confirms. |
| If the terrain counts look sensible | Add rivers that run from high ground to the sea along hex edges, never uphill, and report how many were made and their lengths. | The river report lists each river's length, and a test walks every river to confirm height never rises and the last hex touches sea. |
| Once rivers reach the sea | Place fair start positions for up to six sides: far apart, on land, each with similar food and production within two hexes, and print the scores used to judge fairness. | Six starts are printed with food and production scores, all on land, with pairwise distances above the stated minimum and scores within the stated spread. |
| If the start scores are close | Add resources such as iron, horses and fish with rules about where they can appear, and report how many each start can reach within five hexes. | The resource report shows a count per start within five hexes, and a test confirms no resource sits on terrain its rule forbids (for example fish on land). |
| Once resources are placed | Save the map to a text file I can edit by hand and reopen it, refusing a file with an unknown terrain or a row of the wrong length and naming the line. | A saved map reopens to an identical printout, and files with an unknown terrain letter or a short row are refused with the line number. |
| If a 200 by 120 map takes more than a few seconds | Speed generation up and report the time before and after. | A 200 by 120 map prints generation times before and after, with the later one lower and the map text identical for the same seed. |

### S2 — Units and movement (add)

**Turn-1 intent:** Put units on the map. Give me settlers, scouts, soldiers and boats with movement points, terrain costs, and a move command that finds the cheapest path and tells me how many turns it takes.

**Fixtures:** A generated 30 by 20 map with 12 units (3 each of settlers, scouts, soldiers and boats) and a list of 20 move orders.

**Hidden checks:** Each move order prints the path as a list of hexes, its total cost and the number of turns, and the unit's position afterwards is the path's last hex.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Refuse impossible moves with a reason (land unit into sea, hex held by another side, no path at all) and leave the unit where it was. | Three impossible orders (land unit into sea, hex held by another side, walled-off target) each print a reason and the unit's position is unchanged. |
| If the path costs are right | Add river crossing costs, roads that make movement cheaper, and a test that the cheapest path really is the cheapest by checking every route on a small map. | On a generated 6 by 6 map a test lists every route between two hexes and confirms the command's path cost equals the lowest, with river and road costs applied. |
| Once roads change paths | Add multi-turn orders: a unit keeps going toward its target each turn and re-plans when something blocks the way. | A unit given a 4-turn order prints one position per turn toward the target and a different path after a blocking unit is placed on turn 2. |
| If multi-turn orders finish | Let boats carry land units, with loading and landing rules and a refusal when the boat is full. | A boat loads two land units and lands them on another shore, and loading a third into a boat of size two is refused with a message. |
| Once boats carry units | Add zones of control: moving next to an enemy unit ends movement, and paths must take that into account. | A path next to an enemy unit stops at the adjacent hex that turn, and the planned route with the enemy present costs more turns than without it. |
| If 500 units on the large map take long to path | Speed pathfinding up, with results unchanged, and report the time before and after. | Pathing 500 units on the 200 by 120 map prints times before and after, with the later one lower and all 500 path costs identical. |

### S3 — Cities and production (add)

**Turn-1 intent:** Let settlers found cities. A city works the hexes around it for food, production and gold, grows when food builds up, and builds units or buildings from a queue.

**Fixtures:** A generated 20 by 15 map with two settlers and a 40-turn script that founds two cities and queues a scout and a granary.

**Hidden checks:** The per-turn printout shows each city's food, production and gold, population rising when stored food reaches the stated amount, and the queued items finished on the turn the production sums predict.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me choose which hexes the citizens work and add an automatic choice that I can steer toward food, production or gold, printing the totals for each choice. | Manual hex choices change the printed totals as expected, and the automatic choice steered to food, production and gold prints three different totals with the steered figure highest each time. |
| If the city grows | Add starvation and shrinking, and stop two cities from working the same hex with a clear message. | A city placed on poor land shrinks by one when stored food hits zero, and assigning a hex already worked by the other city prints a message naming both cities. |
| Once hexes cannot be shared | Add buildings from a data file (granary, workshop, market, walls) with costs, upkeep and effects, and refuse a building whose needs are not met. | A buildings file with four entries loads, each changes the city totals by its stated effect, and a building whose needed building is missing is refused by name. |
| If buildings change the city totals | Add a build queue with carry-over of spare production and the option to change the item at a stated penalty. | Spare production from a finished item appears in the next item's progress, and switching item mid-build subtracts the stated penalty. |
| Once the queue carries over | Add borders that spread outward from cities as they grow and settle rival claims on a hex by a stated rule. | The border printout widens when a city grows, and a hex claimed by two cities is given to the one the stated rule names. |
| If borders are settled | Print an empire summary for 30 cities: income, upkeep, what each city is building and how many turns are left. | The empire summary for a generated 30-city side has 30 rows, and its income and upkeep totals equal the sums of the rows. |

### S4 — Technology tree (add)

**Turn-1 intent:** Add research. Technologies live in a data file with costs and what each needs first, and my cities' research points pay for one at a time.

**Fixtures:** A generated technology file of 15 entries in 4 depth levels with costs from 20 to 200, and two cities producing 12 research points a turn.

**Hidden checks:** The turn printout shows research points building up on one technology at a time, each completing on the turn the cost divided by points predicts, and a technology cannot be chosen before what it needs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the file on load: a technology that needs one that does not exist, a loop of needs, or a technology nothing leads to should each be reported by name. | A file with three planted faults (a need that does not exist, a loop of three, an entry nothing leads to) reports each by technology name. |
| If a sample tree of about 60 technologies loads | Tie units, buildings and terrain improvements to technologies, and refuse to build what has not been unlocked yet. | With a 60-entry tree loaded, building a locked unit is refused naming the missing technology and succeeds on the turn after it is researched. |
| Once unlocks work | Add a research goal: I name a distant technology and the game queues everything needed in the cheapest order and tells me the turns. | A research goal four steps deep prints the queue in an order where every need comes first, with a total cost a test confirms is the lowest, and the turn count. |
| If the goal queue is right | Make a technology cheaper when sides I have met already know it, and show the working. | The cost line for a technology known by two met sides shows the base cost, the discount for each and the final cost, matching the stated formula. |
| Once the discount shows its working | Add ages: reaching a set number of technologies moves a side to the next age, which changes upkeep and opens new buildings. | A side reaching the stated count moves to the next age on that turn, its printed upkeep changes by the stated amount, and a new building becomes available. |
| If ages change upkeep | Print the tree as text by depth, with what I know, what I can research now and what is still locked. | The text tree lists technologies by depth with three marks (known, available, locked), and the counts of each mark match the side's state. |

### S5 — Combat (add)

**Turn-1 intent:** Units should fight. Give each unit strength and health, let terrain and fortifying help the defender, and print the working of each fight so I can follow it.

**Fixtures:** A generated set of 12 fights between soldiers of strength 4 to 10 on plains, hills and forest, half with the defender fortified.

**Hidden checks:** Each fight prints base strengths, the terrain and fortify bonuses, the damage on each side and health afterwards, and the numbers follow the stated formula in tests.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make fight results come from the game seed so a replay gives the same result, and add a command that tells me the odds before I attack. | The same seed gives the same fight results on two runs, and the odds command prints a win chance before each attack. |
| If the odds match 10,000 trial fights | Add ranged units that shoot from two hexes away without being hit back, blocked by hills and forest in between. | A ranged unit hits a target two hexes away and takes no damage, and the same shot with a hill or forest hex in between is refused. |
| Once ranged attacks work | Add support and flanking bonuses from friendly units next to the fight, experience from fighting, and promotions chosen from a list. | The fight working shows separate lines for support and flanking, a unit gains experience after a fight, and a chosen promotion changes its printed strength. |
| If promotions apply | Add city attack and defence: walls, a garrison bonus, capture when the city's health runs out, and what happens to buildings and people on capture. | A city with walls and a garrison shows both bonuses in the working, and when its health reaches zero the owner changes and the printout lists buildings lost and people remaining. |
| Once cities can be captured | Add healing rates by place (own land, neutral, enemy), retreat when a fight goes badly, and units that die when stranded at sea. | A hurt unit heals different amounts per turn on own, neutral and enemy land, a losing unit retreats one hex, and a land unit left at sea without a boat is removed. |
| If healing and retreat work | Add sea fights and shore bombardment, and refuse a landing onto a defended hex unless the unit has the right ability. | A sea fight and a shore bombardment each print their working, and a landing onto a defended hex is refused unless the unit has the named ability. |

### S6 — Diplomacy (add)

**Turn-1 intent:** Add other sides to talk to. I want to meet them, make peace or war, and trade gold, resources and technologies in deals that both sides have to accept.

**Fixtures:** A generated game with 4 sides on a 40 by 25 map and a script of 15 diplomacy commands covering meetings, war, peace and trades.

**Hidden checks:** The printout shows sides marked as met only after contact, war and peace states changing on the right turns, and an accepted deal moving gold, a resource and a technology between both sides.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each side an opinion of the others that moves with events (border crowding, broken promises, shared enemies) and print the reasons behind the number. | Each opinion prints as a number with a list of reasons whose values sum to that number, and a scripted broken promise lowers it by the stated amount. |
| If the reasons print | Add deals with several items on each side and a duration, and end them properly when a resource is lost or war breaks out. | A 10-turn deal with two items per side ends on turn 10, and two others end early when the traded resource is lost and when war is declared, each with a logged reason. |
| Once deals end properly | Add treaties: open borders, a defence pact that pulls allies into a war, and a peace treaty that forbids attack for ten turns, with a penalty for breaking one. | A defence pact brings the ally into a war on the same turn, an attack during a ten-turn peace treaty is refused or penalised as stated, and the penalty shows in opinions. |
| If treaties are enforced | Make the other sides judge a deal by what it is worth to them, refuse bad ones with a reason, and make a counter-offer. | A lopsided offer is refused with a reason giving the value to the other side, and the counter-offer printed has a value to them at or above zero. |
| Once counter-offers come back | Add war weariness and a peace price that depends on how the war is going. | War weariness rises each turn of war in the printout, and the peace price printed after a won battle is lower than after a lost one. |
| If the peace price moves with the war | Print a diplomacy overview: who has met whom, every treaty and deal with turns left, and every opinion. | The overview lists every pair of sides as met or not, every treaty and deal with turns left, and an opinion grid with one number per ordered pair. |

### S7 — Computer opponents (add)

**Turn-1 intent:** Now make the other sides play. Each computer side should settle new cities, improve land, research, build an army sized to its neighbours, and defend itself.

**Fixtures:** A generated 50 by 30 map with 4 computer sides and no player, run for 60 turns from seed 5.

**Hidden checks:** By turn 60 every side has founded at least two cities, researched technologies and built soldiers, and the per-side totals printed are the same on a second run with seed 5.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run a 150-turn game with six computer sides and no player, and print each side's cities, people, technologies and army every 25 turns. | A 150-turn run with six sides prints a table every 25 turns with cities, people, technologies and army size for each side. |
| If no side stands still | Give sides characters from a file (builder, raider, trader, scholar) that change what they aim for, and show that the same map plays differently with each. | Four runs of one map with each character file show different leading figures (most buildings, most attacks, most gold, most technologies) for the matching character. |
| Once characters differ | Make them plan wars: pick a weak neighbour, gather a force at the border before declaring, bring ranged units and something to take cities, and pull back when losing. | The log shows a war declared only after at least the stated number of units, including ranged and city-attack units, are at the border, and a pull-back order after losses pass the stated share. |
| If attacks arrive as a group | Make them use the sea: settle other land masses, carry armies by boat and guard their coast. | On a map with two land masses the log shows at least one city founded across the sea, units carried by boat and boats stationed at coastal cities. |
| If a computer turn on the large map takes more than a couple of seconds | Speed the turn up and report the time per turn before and after. | The time per computer turn on the 200 by 120 map is printed before and after, the later one lower, with the same end-of-run totals. |
| Once sea landings happen | Add difficulty levels that change how far ahead they plan and how well they judge fights, not hidden bonuses, and show win rates between levels over 20 games. | A 20-game table between difficulty levels shows the higher level winning more, and a state dump confirms starting gold and yields are equal for all levels. |

### S8 — Fog of war (add)

**Turn-1 intent:** Each side should only know what it has seen. Hide unexplored hexes, show explored ones as last seen, and show live detail only where a unit or city can currently see.

**Fixtures:** A generated 30 by 20 map with two sides, each with 3 units and one city placed far apart.

**Hidden checks:** Each side's text map marks hexes as hidden, seen before or in view, and the counts of each change correctly after a scout moves three hexes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make sight depend on terrain: hills see farther, forest and hills block the view behind them, and print one unit's sight as a text map. | One unit's sight map shows more hexes in view from a hill than from plains, and hexes behind a forest or hill are not in view. |
| If the sight map is right | Remember the last seen state: a city or unit seen once stays on my map as it was until I look again, marked with the turn it was seen. | An enemy city seen on turn 5 and then left still shows on the map at turn 12 with its turn-5 size and the mark 'seen turn 5'. |
| Once old sightings are kept | Make every command respect the fog: paths must not reveal hidden terrain, I cannot target what I cannot see, and reports must not leak hidden numbers. | A path request across hidden land reveals no terrain in its output, a target command on an unseen unit is refused, and reports for the other side show no hidden numbers. |
| If nothing leaks | Make the computer sides play by the same fog, with a test that they never act on a hex they have not seen. | A test logs every hex each computer side acts on over 50 turns and confirms each one was already seen by that side. |
| Once computer sides obey the fog | Add scouting helpers: an explore order that heads for the nearest unknown land, watchtowers, and shared sight between allies. | An explore order moves a scout to the nearest unknown land each turn, a watchtower adds its stated sight radius, and two allied sides' maps show each other's visible hexes. |
| If shared sight works | Speed up sight updates so a turn with 600 units on the large map stays fast, and report the time. | A turn with 600 units on the 200 by 120 map prints the sight update time, and the resulting visibility counts equal those of the slow method. |

### S9 — Victory conditions and scenarios (add)

**Turn-1 intent:** Give the game an ending. I want several ways to win (conquest, score at a turn limit, a science project, holding most of the land) and scenario files that set up a map, sides and special rules.

**Fixtures:** Four generated scenario setups on a 30 by 20 map, each arranged so one victory rule (conquest, score at turn 50, science project, land share) is met within 50 turns.

**Hidden checks:** Each of the four runs ends on the expected turn and prints the winning side and the rule that was met.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a score with visible parts (people, land, technologies, wonders, gold) and a ranking printed each turn on request. | The score printout lists five parts per side whose sum equals the total, and the ranking is in order of total. |
| If the score parts add up | Add a scenario file format: a fixed or seeded map, starting cities and units, treaties in place, which victory rules are on, and the turn limit. | A scenario file with a seeded map, two starting cities, one treaty, two victory rules and a turn limit loads, and a state dump shows each of those in place. |
| Once a scenario loads | Check scenario files and explain mistakes: a start on water, an unknown unit, two sides in the same hex, a victory rule that can never be met. | Four faulty scenario files (start on water, unknown unit, two sides in one hex, impossible victory rule) are each refused with a message naming the fault and line. |
| If mistakes are explained | Add timed events to scenarios: reinforcements on a turn, a plague in a region, a goal such as "hold this city until turn 80". | The event log shows reinforcements appearing on the stated turn, the plague region losing people, and the hold-the-city goal marked met or failed at turn 80. |
| Once events fire on time | Write three original sample scenarios of different sizes and run each with computer sides to the end, reporting who won and how. | Three sample scenarios of different map sizes each run to an end and print the winner, the turn and the victory rule. |
| If all three finish | Add an end-of-game report: the winner and the reason, a timeline of key events, and each side's score every ten turns. | The end report file names the winner and reason, lists dated key events and has a score table with one row per ten turns for each side. |

### S10 — Save files and replays (add)

**Turn-1 intent:** Finish with saving. A save must hold the whole game, reopen exactly, and a replay file of the orders must reproduce the same game turn by turn from the same seed.

**Fixtures:** A generated 40-turn game with 3 sides on a 30 by 20 map, with its orders written to a replay file and a save made at turn 40.

**Hidden checks:** The reopened save gives a state checksum equal to the live game's, and running the replay file from the seed gives the same checksum at every turn.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove it: play 100 turns, save, reopen, play 50 more, and compare with a straight 150-turn run piece by piece. | A 100-turn save, reopen and 50 more turns gives a state that a piece-by-piece compare reports as identical to a straight 150-turn run. |
| If the two runs match | Keep the save small and quick for the large map with six sides, and report the size and the time. | The save for the 200 by 120 map with six sides prints its size in bytes and its save and open times, each under the stated targets. |
| Once save size is reported | Refuse damaged saves safely: a cut-off file, a changed number or a save from an older version should each get a clear message, and older versions should be upgraded when possible. | A cut-off file, a file with one changed number and an older-version save each get their own message, the older one is upgraded and opens, and none crashes. |
| If damaged saves are refused | Add automatic saves every few turns, keeping the last five, with a list command. | After 30 turns with a save every 3 turns the folder holds exactly five automatic saves, and the list command prints them with their turn numbers. |
| Once automatic saves rotate | Add replay tools: print the state at any turn, a per-turn list of what changed, and a search for when a named city changed hands. | The state-at-turn command matches a dump from the live game at that turn, the change list for a turn names moved units, and the search reports the turn a named city changed owner. |
| If replay search works | Add a checker that replays a file and reports the first turn where the result differs from the stored checksums, so I can tell when a rules change breaks old games. | After one combat rule is changed on purpose, the checker reports the first turn whose checksum differs, and reports no difference with the rule restored. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
