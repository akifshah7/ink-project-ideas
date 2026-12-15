# road-routing-engine — Road routing engine

## Persona

Logistics developer who tests on real road maps and realistic generated networks and reports the measured numbers and any errors that came back.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project for one C++ executable, waypath, with a CTest smoke test. The smoke check prints the project name and the shortest distance between opposite corners of a built-in square of four junctions. Use only the C++ standard library, with no network access. samples/ already holds the real maps: a road extract of one small city and a benchmark road graph of a US region. Generated cities, converted maps and reports go in scratch/, which is not kept in the repository.

## Product thinking

I build delivery planning tools and I need a routing engine of my own that answers quickly on a large road network. It has to respect one-way streets and banned turns, allow for rush-hour speeds, and plan a tour through many stops. The hard parts are answering in thousandths of a second on a map of hundreds of thousands of junctions, modelling turns without making the map too large, keeping answers exactly right after the speed-up tricks, and producing tours that are good but do not take forever to find. The product needs a map file format with a generator for invented cities, several search methods, restrictions, time-of-day speeds, a preprocessing step, alternative routes, distance tables, a tour planner and scale reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Road graph format** (add) | I need a road routing engine in C++, called waypath, that answers quickly on a large road network, respects one-way streets and banned turns, allows for rush-hour speeds and plans a tour through many stops. First I need a map to work with. Define a text file format for junctions with coordinates and road pieces with length, speed limit, one-way flag and road class, and write a generator that makes an invented city of a few thousand junctions; then load it and print counts. Then write converters that bring the two real maps already in samples/, a small city road extract and a benchmark road graph, into the same format, and print their counts too. | Loading the generated file prints junction, road piece, one-way and per-class counts equal to the counts the generator printed. For the benchmark graph the printed junction and road counts equal the counts stated in the file's own heading line. For the city extract the number of road-tag lines the converter saw equals a plain text search count over the file, and the output says how many of them became road pieces. | A generated invented city of 4,000 junctions and about 10,000 road pieces in 4 road classes, with 300 one-way pieces. samples/city-roads/: a road extract of one small city in its plain text form. samples/dimacs-roads/: the distance graph, travel-time graph and coordinate file of one of the smaller benchmark regions, a few hundred thousand junctions. | See S1 | None new |
| 2 | **Shortest path and guided search** (add) | Find me the best route between two junctions, by distance or by travel time. Print the list of roads taken, total length and total time, and check the answer against a slow but obviously correct method on a small map. Then, because the plain search looks at far too much of the map, use the straight-line distance to the target to guide it, and show the same answers with fewer junctions visited. | For each pair on the small map the printed total length or time equals the slow method's answer, and the listed roads connect end to end from start to target. On the city every guided answer has the same total as the plain search, and the printed average junctions visited is lower for the guided search. | A generated small map of 200 junctions for cross-checking, plus the 4,000-junction city with 2,000 seeded start and end pairs. | See S2 | None new |
| 3 | **Turn restrictions** (add) | Real roads have banned turns. Let the map file list no-left-turn, no-U-turn and must-go-straight rules at junctions, and make routes obey them. Carry over the banned turns recorded in the real city extract in samples/ as well. | A check over 500 seeded routes on the generated map finds no banned turn in any printed route, and at least 20 routes differ from the rule-free route. On the city extract the count of banned-turn records read equals a plain text search count of them in the file, the output says how many could be applied, and 500 seeded routes break none of those. | A generated 400-junction map with 30 turn rules: 15 no-left-turn, 10 no-U-turn and 5 must-go-straight. samples/city-roads/: the real city extract, whose own one-way streets and banned-turn records the converter now carries through. | See S3 | None new |
| 4 | **Hardening round on maps and searches** (reliability) | Before I go further, go looking for faults yourself in map loading and in the searches, and fix what you find, each with a test that would have caught it. Real maps are messier than my invented city: the two in samples/ can hold doubled roads, roads from a junction back to itself, zero lengths, pieces cut off from the rest, and records that point at things outside the extract. Go through every such case, and every way a map file can be malformed or cut short, and make sure each gives a clear message or a stated handling, never a crash or a quietly wrong route. Tell me what you found. | Every damaged file gives a message naming the line or offset with no crash; the output counts each kind of oddity found in the real maps and states how it is handled; converting each real map, saving it and loading it again gives the same content checksum; and each fault found is listed next to its new test. | samples/city-roads/ and samples/dimacs-roads/: the real maps with whatever oddities they hold. Plus a generated folder in scratch/ of at least 40 damaged map files, text and binary, each broken in one named way with the message expected. | See S4 | None new |
| 5 | **Time-dependent speeds** (add) | Travel time depends on when you leave. Give each road a speed table by time of day and day type, generate rush-hour patterns for the invented city, and route for a given departure time. | The same pair routed for 03:00 and 08:00 departures prints a longer travel time at 08:00, and each total equals the sum of per-road times at the hour entered. | The 4,000-junction city with a generated speed table of 24 hourly values for weekdays and weekends on every road, slower at 8 and 17 on main roads. | See S5 | None new |
| 6 | **Tidy-up of the searches and the cost of a move** (refactor) | There are now four search methods, and each has its own copy of the loop and its own idea of what a move costs: length or time, the profile's speeds and bans, turn costs and rules, and the hour of day. Adding the speed tables meant touching every one. Next I want a preprocessing step, which needs one clear answer to what any move costs. Tidy it so the cost of a move lives in one place and the searches share one core, each adding only what makes it different. Nothing may change in the answers: save the routes and totals for a fixed set of queries first, then show the whole test suite passes and the same queries print identical output. Bring the notes on how the program is organised up to date. | The whole test suite passes, the printed routes and totals for the 3,000 queries are byte-identical before and after, and the output shows one routine that every search asks for the cost of a move. | A fixed set of 3,000 seeded queries across the generated city, the 400-junction turn-rule map and the speed tables, run with every search method, profile and departure time on offer, with the printed routes and totals saved in scratch/ before the tidy-up starts. | See S6 | None new |
| 7 | **Preprocessing for speed** (add) | I want answers in well under a thousandth of a second. Spend time up front ranking junctions by importance and adding shortcut links, then answer queries using only upward moves from both ends; show answers identical to the plain search. Try it on the benchmark graph in samples/ as well as on the invented city. | On both maps all 10,000 preprocessed answers equal the plain search totals, and the printed average query time is under one thousandth of a second. | The 4,000-junction city with 10,000 seeded random queries. samples/dimacs-roads/: the benchmark distance graph with 10,000 seeded random queries of its own. | See S7 | None new |
| 8 | **Scale measurements and speed pass** (optimise) | I need proof it holds up at size, and I want the slow spots found by measuring, not guessing. Generate an invented region of about a million junctions, and use the benchmark graph in samples/ too. Run 5,000 random queries with each search method on both, and write a report of query times, preprocessing time, memory and a count of answers that differ from the plain search. Then say where the time and memory go, improve the worst, and report before and after with every answer unchanged. | The report file lists each search method on each map with average query time, memory, and a count of answers that differ from the plain search, which is zero. The output shows before and after figures for the parts that were improved, with all 10,000 answers identical. | samples/dimacs-roads/: the benchmark distance and travel-time graphs with 5,000 seeded queries. Plus a generated region of about 1,000,000 junctions in scratch/ with 5,000 seeded random queries. | See S8 | None new |
| 9 | **Alternative routes** (add) | One route is not enough. Give me up to three sensibly different routes between two points, each not much longer than the best, and print how much each shares with the best one. | For each pair the output lists up to three routes, none longer than the stated limit over the best, with the share of length each has in common with the best. | The 4,000-junction city with 50 seeded pairs at least 3 kilometres apart. | See S9 | None new |
| 10 | **Distance tables and tour planning** (add) | For planning I need the travel time between every pair in a list of places. Build a table for 200 sources by 200 targets far faster than running 40000 separate routes, and spot-check entries. Then the real job: one van, a depot and 60 delivery stops. Find a good order to visit them all and come back, using the table, and print the order, total time, and how it compares with a simple nearest-next tour. | The table has 200 rows and 200 columns, 100 spot-checked entries equal single-route answers, and the printed build time is far below 40,000 times one route. The printed tour visits all 60 stops once and returns to the depot, its total time equals the sum of table entries along it, and it is no worse than the nearest-next tour. | The 4,000-junction city with seeded lists of 200 source places and 200 target places. Plus a generated depot and 60 delivery stops scattered over the same city, with a 61 by 61 travel-time table. | See S10 | None new |

## Session plans

### S1 — Road graph format (add)

**Turn-1 intent:** I need a road routing engine in C++, called waypath, that answers quickly on a large road network, respects one-way streets and banned turns, allows for rush-hour speeds and plans a tour through many stops. First I need a map to work with. Define a text file format for junctions with coordinates and road pieces with length, speed limit, one-way flag and road class, and write a generator that makes an invented city of a few thousand junctions; then load it and print counts. Then write converters that bring the two real maps already in samples/, a small city road extract and a benchmark road graph, into the same format, and print their counts too.

**Fixtures:** A generated invented city of 4,000 junctions and about 10,000 road pieces in 4 road classes, with 300 one-way pieces. samples/city-roads/: a road extract of one small city in its plain text form. samples/dimacs-roads/: the distance graph, travel-time graph and coordinate file of one of the smaller benchmark regions, a few hundred thousand junctions.

**Hidden checks:** Loading the generated file prints junction, road piece, one-way and per-class counts equal to the counts the generator printed. For the benchmark graph the printed junction and road counts equal the counts stated in the file's own heading line. For the city extract the number of road-tag lines the converter saw equals a plain text search count over the file, and the output says how many of them became road pieces.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check the map on load: road pieces that point at missing junctions, zero or negative lengths, repeated ids, each reported with its line. | A map with 3 planted faults, a missing junction, a zero length and a repeated id, reports each with its line number. |
| Unless the generated city already has more to it than a plain grid | Add main roads, a ring road, a river with few bridges and some dead ends, and print the mix of road classes. | The printed road class mix shows main roads, a ring road and dead ends, and the count of river crossings is a small number such as 5. |
| With the map checks in place | Find parts of the map that cannot be reached from the main part, in either direction, and report their sizes. | A map with 2 planted cut-off pockets of 12 and 30 junctions reports both sizes and whether each is cut off going in, out or both. |
| Now that unreachable parts are reported | Add a compact binary form of the map that loads much faster, and prove it holds the same content. | The map read from the binary form prints the same counts and the same content checksum as the text form, and the two load times show the binary one faster. |
| Should a map of 500000 junctions take more than a few seconds or too much memory to load | Make storage tighter and print the load time and memory used. | For a generated 500,000-junction map the output prints load time and memory before and after, with both figures lower after. |
| As soon as large maps load | Add a lookup that finds the nearest road to any coordinate, and time 10000 lookups. | The output prints the time for 10,000 lookups, and 200 of them match a slow check over every road in a test. |

### S2 — Shortest path and guided search (add)

**Turn-1 intent:** Find me the best route between two junctions, by distance or by travel time. Print the list of roads taken, total length and total time, and check the answer against a slow but obviously correct method on a small map. Then, because the plain search looks at far too much of the map, use the straight-line distance to the target to guide it, and show the same answers with fewer junctions visited.

**Fixtures:** A generated small map of 200 junctions for cross-checking, plus the 4,000-junction city with 2,000 seeded start and end pairs.

**Hidden checks:** For each pair on the small map the printed total length or time equals the slow method's answer, and the listed roads connect end to end from start to target. On the city every guided answer has the same total as the plain search, and the printed average junctions visited is lower for the guided search.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Say clearly when no route exists, and name the unreachable part the target sits in. | A target placed in a cut-off pocket gives a clear no-route message that names the pocket. |
| With missing routes explained | Let a route start and end partway along a road, from the nearest-road lookup, with the part lengths counted correctly. | A route between two mid-road points has a total equal to the two part lengths plus the whole pieces between, checked by hand on a 5-road map. |
| Now that mid-road starts work | Print turn-by-turn directions in text: road name, distance, and left, right or straight worked out from the angles. | For a hand-built route with a left, a right and a straight the printed directions name the roads, distances and those three turns in order. |
| Next, to cut the searching further | Search from both ends at once and meet in the middle, and compare junctions visited. | The two-ended search gives the same totals on all 2,000 pairs, and the printed junctions visited are compared for all three methods. |
| Provided the two-ended search is correct | Choose a handful of landmark junctions, store distances to them, and use those as a much better guide. | With 8 landmarks the totals still match the plain search on every pair, and the printed junctions visited fall below the straight-line guide's figure. |
| Following the landmark work | Add routing profiles such as van, heavy truck and bicycle, with their own speeds and banned road classes. | On a map with a truck-banned bridge the truck route avoids it and is longer than the van route, and the bicycle route uses no road of its banned class. |

### S3 — Turn restrictions (add)

**Turn-1 intent:** Real roads have banned turns. Let the map file list no-left-turn, no-U-turn and must-go-straight rules at junctions, and make routes obey them. Carry over the banned turns recorded in the real city extract in samples/ as well.

**Fixtures:** A generated 400-junction map with 30 turn rules: 15 no-left-turn, 10 no-U-turn and 5 must-go-straight. samples/city-roads/: the real city extract, whose own one-way streets and banned-turn records the converter now carries through.

**Hidden checks:** A check over 500 seeded routes on the generated map finds no banned turn in any printed route, and at least 20 routes differ from the rule-free route. On the city extract the count of banned-turn records read equals a plain text search count of them in the file, the output says how many could be applied, and 500 seeded routes break none of those.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Add a time cost for turns: more for left turns across traffic and for U-turns, less for going straight. | On a 4-junction test map the route with one left turn costs the stated extra seconds over the straight route, and the totals include the turn costs. |
| Where a route breaks a rule because the search treats a junction as visited once | Search on road pieces instead of junctions so the direction of arrival matters, and add a check that needs a loop round the block. | A check where the only legal way is round the block returns a route that passes one junction twice and breaks no rule. |
| With turn costs applied | Handle rules that cover a chain of several roads, such as no through traffic along a set of streets. | With a no-through rule on a chain of 3 streets, through routes avoid the full chain while a route ending on the middle street still uses it. |
| As soon as chained rules work | Add barriers and gates that block some profiles and not others. | A gate closed to trucks and open to bicycles changes only the truck route in a test. |
| Should the turn-aware search be several times slower or use much more memory | Tighten it up and report both versions' time and memory. | The output prints time and memory for both versions of the turn-aware search, with matching route totals on 500 pairs. |
| Having made the turn-aware search efficient | Report for any route which restrictions shaped it, by comparing with the route that ignores them. | For a route forced round a no-left-turn the output names that rule and prints the extra time against the route that ignores rules. |

### S4 — Hardening round on maps and searches (reliability)

**Turn-1 intent:** Before I go further, go looking for faults yourself in map loading and in the searches, and fix what you find, each with a test that would have caught it. Real maps are messier than my invented city: the two in samples/ can hold doubled roads, roads from a junction back to itself, zero lengths, pieces cut off from the rest, and records that point at things outside the extract. Go through every such case, and every way a map file can be malformed or cut short, and make sure each gives a clear message or a stated handling, never a crash or a quietly wrong route. Tell me what you found.

**Fixtures:** samples/city-roads/ and samples/dimacs-roads/: the real maps with whatever oddities they hold. Plus a generated folder in scratch/ of at least 40 damaged map files, text and binary, each broken in one named way with the message expected.

**Hidden checks:** Every damaged file gives a message naming the line or offset with no crash; the output counts each kind of oddity found in the real maps and states how it is handled; converting each real map, saving it and loading it again gives the same content checksum; and each fault found is listed next to its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After loading holds up | Check every search method against the slow, obviously correct one on far more cases than before: the real city map and a couple of hundred small random maps with ties, one-way loops and dead ends. No guided answer may be longer than the plain one and no one-way street may be driven against its arrow. | A check over 5,000 seeded pairs on the real city map and on 200 small random maps reports zero answers that differ from the slow method for the plain, guided, two-ended and landmark searches, and a one-way loop of 6 junctions returns the long way round, 5 pieces. |
| Next, for the turn rules | Build small random maps with random turn rules and compare the turn-aware search with a method that simply lists every legal way through, including cases where the only legal way is round the block. | On 300 seeded maps of up to 12 junctions the turn-aware totals equal the list-everything method's on every pair, and no printed route contains a banned turn. |
| Whenever a binary map save could be cut off halfway | Make sure a half-written map never replaces a good one and a cut-short one is never loaded as if whole: write under a temporary name, swap it in when complete, and check lengths and a checksum on load. | A test stops the save at 5 points and the old file still loads each time, and 20 binary maps cut short at different places are each refused with a message naming the offset. |
| With saves made safe | Try the awkward requests: start equal to target, coordinates far off the map, junction ids that do not exist, a start inside a cut-off pocket, and a profile banned from every road near the start. | A test of 30 awkward requests gets a clear message or a correct zero-length route for each one, with no crash. |
| Where totals from two methods could differ in their last digits | Look at how lengths and times are added up. If two methods can reach totals that differ by a hair and so pick different routes or fail a comparison, settle on whole-number units or another stated rule so equal routes always compare equal. | Route totals from all methods are exactly equal, not merely close, on 5,000 seeded pairs, and the output states the unit rule adopted. |
| Having covered files, searches and requests | Keep these comparisons as a standing check: one command that runs a chosen number of random queries on any map with every method and prints the first pair where one differs from the plain search. | The standing check over 20,000 random queries on the benchmark graph in samples/ reports zero differences, and a planted wrong road weight makes it print the first differing pair. |

### S5 — Time-dependent speeds (add)

**Turn-1 intent:** Travel time depends on when you leave. Give each road a speed table by time of day and day type, generate rush-hour patterns for the invented city, and route for a given departure time.

**Fixtures:** The 4,000-junction city with a generated speed table of 24 hourly values for weekdays and weekends on every road, slower at 8 and 17 on main roads.

**Hidden checks:** The same pair routed for 03:00 and 08:00 departures prints a longer travel time at 08:00, and each total equals the sum of per-road times at the hour entered.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Handle a road whose speed changes while the vehicle is partway along it, so leaving later never means arriving earlier. | A route on one long road that spans a speed change has a travel time equal to the hand-worked two-part sum. |
| In case leaving later can arrive earlier | Find the cause, fix it, and add a check across all roads and times. | A check across all roads and 96 departure times reports zero cases where leaving later arrives earlier. |
| Now that the no-overtaking check passes | Route for a required arrival time by searching backwards, and print the latest departure. | The printed latest departure, when routed forwards, arrives at or just before the required time, and leaving 1 minute later arrives after it. |
| With arrive-by working | Print a table of the best travel time for departures every 15 minutes across a day between two points. | The table has 96 rows, one per 15 minutes, and its largest values fall in the generated rush hours. |
| Whenever the guided search gives wrong answers with changing speeds | Base the guide on the best speed at any time and show the cost in junctions visited. | The guided search matches the plain search on 500 pairs at 4 departure times, and the output prints junctions visited for both guides. |
| Next, with the guided search right again | Add timed closures: a road shut between given hours, a bridge shut at weekends, with routes that wait or go round, whichever is quicker. | For a road shut from 10:00 to 11:00 the route at 10:50 waits and the route at 10:05 goes round, each matching the quicker of the two hand-worked options. |

### S6 — Tidy-up of the searches and the cost of a move (refactor)

**Turn-1 intent:** There are now four search methods, and each has its own copy of the loop and its own idea of what a move costs: length or time, the profile's speeds and bans, turn costs and rules, and the hour of day. Adding the speed tables meant touching every one. Next I want a preprocessing step, which needs one clear answer to what any move costs. Tidy it so the cost of a move lives in one place and the searches share one core, each adding only what makes it different. Nothing may change in the answers: save the routes and totals for a fixed set of queries first, then show the whole test suite passes and the same queries print identical output. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set of 3,000 seeded queries across the generated city, the 400-junction turn-rule map and the speed tables, run with every search method, profile and departure time on offer, with the printed routes and totals saved in scratch/ before the tidy-up starts.

**Hidden checks:** The whole test suite passes, the printed routes and totals for the 3,000 queries are byte-identical before and after, and the output shows one routine that every search asks for the cost of a move.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical output after the first pass | Tidy how a map gets built: the text loader, the binary loader, the two converters and the generator each put the map together in their own way. Give them one shared builder so the checks on load run the same for all. | The output shows one map builder used by all five, the content checksum of every sample map is the same as before, and the 3,000 queries print identical output. |
| With one cost routine in place | The waiting list of junctions and the record of what has been visited are copied into each search. Share them, and show the junctions-visited counts have not moved. | The printed junctions visited for every method over the 3,000 queries are identical before and after, and the test suite passes. |
| Where route printing is tangled up with searching | Make a search hand back a plain result, the pieces taken and the totals, and move directions and printing into their own part, so that later features can use routes without going through text. | The printed routes, directions and totals for the 3,000 queries are byte-identical, and the tests now check results directly without reading printed text. |
| Now that the searches share a core | The command options have grown by copying. Read the common ones, map, profile, departure time and method, in one place. The printed help must not change. | The printed help text and the output of every command over the saved queries are identical before and after. |
| Before moving on, provided the answers still match | Hunt for code that is no longer used and helpers that do the same job twice, remove them, and tell me how many lines went and from where. | The output lists the removed routines with line counts, the test suite passes, and the 3,000 queries print identical output. |
| Following the clean-up | Do the same for the tests: many build the same small maps and repeat the same comparisons. Move that into shared helpers without dropping any test, and print the test count before and after. | The printed test count after is no lower than before, every test passes, and the output names the shared helpers that replaced the repeated code. |

### S7 — Preprocessing for speed (add)

**Turn-1 intent:** I want answers in well under a thousandth of a second. Spend time up front ranking junctions by importance and adding shortcut links, then answer queries using only upward moves from both ends; show answers identical to the plain search. Try it on the benchmark graph in samples/ as well as on the invented city.

**Fixtures:** The 4,000-junction city with 10,000 seeded random queries. samples/dimacs-roads/: the benchmark distance graph with 10,000 seeded random queries of its own.

**Hidden checks:** On both maps all 10,000 preprocessed answers equal the plain search totals, and the printed average query time is under one thousandth of a second.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Unpack shortcuts back into the real list of roads so the route can be printed. | Every unpacked route uses only real road pieces that connect end to end, and its summed length equals the query answer. |
| Should preprocessing the large map take many minutes | Improve the ordering and the test for whether a shortcut is needed, and print time and shortcut counts. | The output prints preprocessing time and shortcut count before and after for the large map, with both lower after. |
| With shortcuts unpacking correctly | Save the preprocessed data to a file that reopens quickly, with a guard that refuses it if the map has changed. | The saved file reopens and answers the same, and after changing one road length in the map the file is refused with a clear message. |
| As soon as preprocessed data reopens | Make preprocessing work with turn restrictions and turn costs. | On the 400-junction map with turn rules, preprocessed answers match the turn-aware plain search on 2,000 pairs. |
| In case any of 100000 random queries differs from the plain search | Print the first differing pair, fix the cause, and keep that comparison as a standing check. | The standing check over 100,000 random queries reports zero differences, and a planted wrong shortcut makes it print the first differing pair. |
| Now that all queries agree | Allow new road weights, such as after a traffic update, to be applied without redoing the ordering, and time the update. | After slowing 500 roads the update time is printed and is far below the full preprocessing time, and answers match a plain search on the new weights. |

### S8 — Scale measurements and speed pass (optimise)

**Turn-1 intent:** I need proof it holds up at size, and I want the slow spots found by measuring, not guessing. Generate an invented region of about a million junctions, and use the benchmark graph in samples/ too. Run 5,000 random queries with each search method on both, and write a report of query times, preprocessing time, memory and a count of answers that differ from the plain search. Then say where the time and memory go, improve the worst, and report before and after with every answer unchanged.

**Fixtures:** samples/dimacs-roads/: the benchmark distance and travel-time graphs with 5,000 seeded queries. Plus a generated region of about 1,000,000 junctions in scratch/ with 5,000 seeded random queries.

**Hidden checks:** The report file lists each search method on each map with average query time, memory, and a count of answers that differ from the plain search, which is zero. The output shows before and after figures for the parts that were improved, with all 10,000 answers identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first round of gains | Break the report down by route length, short, medium and long, and show the spread, not just the average. | The report has short, medium and long rows for each method with the middle value, the 95th percent value and the largest time. |
| Should memory use be too high on the big map | Find the largest structures and shrink them, and report before and after. | The output lists the largest structures with their sizes before and after, and total memory is lower after. |
| Next, for the searches that do no preprocessing | Speed up the search and print the average time and junctions visited. | The output prints the average time and junctions visited for 1000 random routes before and after, with totals unchanged. |
| With single queries quick | Run queries on several processor cores at once and show how throughput grows. | The output prints queries per second on 1, 2, 4 and 8 cores, rising with core count, and all answers match the single-core run. |
| For the time-of-day search | Measure building the table of best travel times for departures every 15 minutes across a day on the large map, say where the time goes, and speed it up. | The output prints the time to build the 96-row table before and after on the million-junction region, the time after is lower, and the two tables are identical. |
| Provided the answers still match | Add a fixed set of saved queries with stored answers, and a command that reports any change in result or any slowdown beyond a set margin. | The saved-query command reports no changes on a clean run, and flags a planted wrong weight and a planted slowdown beyond the margin. |

### S9 — Alternative routes (add)

**Turn-1 intent:** One route is not enough. Give me up to three sensibly different routes between two points, each not much longer than the best, and print how much each shares with the best one.

**Fixtures:** The 4,000-junction city with 50 seeded pairs at least 3 kilometres apart.

**Hidden checks:** For each pair the output lists up to three routes, none longer than the stated limit over the best, with the share of length each has in common with the best.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Drop alternatives that take pointless detours, such as leaving a main road and rejoining it straight away. | On a test map with a side loop that leaves and rejoins a main road, that loop route is absent from the alternatives. |
| Where the alternatives are almost the same as the best route | Add a limit on shared length and explain the rule used. | With a shared-length limit of 60 percent every printed alternative shares at most 60 percent with the best, and the rule is stated in the output. |
| With detours filtered out | Add a way to ask for the best route that avoids a given road, an area drawn as a polygon, or a road class such as toll roads. | Routes asked to avoid a named road, a 4-corner polygon and the toll class use none of them, checked by scanning the printed road lists. |
| Now that avoid requests work | Add routes through one or more in-between points in a fixed order, with a stop time at each. | A route through 3 in-between points visits them in order, and its total time equals the leg times plus the 3 stop times. |
| Whenever finding alternatives is more than ten times slower than one route | Speed it up using the two-ended search data and print times. | The output prints the time for one route and for three alternatives, with the ratio under ten. |
| Having made alternatives quick | Give the true second-best and third-best routes with no repeated junctions on a small map, checked against a slow exhaustive method. | On a 12-junction map the second-best and third-best route lengths equal those from the slow exhaustive method, with no junction repeated. |

### S10 — Distance tables and tour planning (add)

**Turn-1 intent:** For planning I need the travel time between every pair in a list of places. Build a table for 200 sources by 200 targets far faster than running 40000 separate routes, and spot-check entries. Then the real job: one van, a depot and 60 delivery stops. Find a good order to visit them all and come back, using the table, and print the order, total time, and how it compares with a simple nearest-next tour.

**Fixtures:** The 4,000-junction city with seeded lists of 200 source places and 200 target places. Plus a generated depot and 60 delivery stops scattered over the same city, with a 61 by 61 travel-time table.

**Hidden checks:** The table has 200 rows and 200 columns, 100 spot-checked entries equal single-route answers, and the printed build time is far below 40,000 times one route. The printed tour visits all 60 stops once and returns to the depot, its total time equals the sum of table entries along it, and it is no worse than the nearest-next tour.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Scale to 2000 by 2000 and print the time and memory. | The output prints time and memory for a 2000 by 2000 table, and 200 spot-checked entries match single routes. |
| When some pairs cannot be reached | Mark them clearly in the table and summarise which places are cut off. | With 3 places put in a cut-off pocket their entries carry a clear no-route mark, and the summary names those 3 places. |
| Turning to the tour, with large tables building | Improve the tour by reversing stretches and moving stops, and print the gain from each kind of move. | The output prints the gain from reversing stretches and from moving stops, and the improved tour is still a valid visit of all 60. |
| In case the improvement gets stuck far from a known good answer on a small test | Add a way to shake the tour and try again, with a seed number for repeat runs. | On a 10-stop test with a known best answer the shaken search reaches within 2 percent of it, and the same seed gives the same tour twice. |
| As soon as tours improve steadily | Add delivery time windows and time spent at each stop, and report any stop that cannot be met. | Every stop's printed arrival falls inside its window after adding time spent at stops, and a stop with an impossible window is reported by name. |
| With time windows respected | Split 400 stops across several vans with load limits and a shift length, and print a plan for each van. | The plan lists each van's stops, load and shift time with none over its limit, and all 400 stops appear exactly once. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
