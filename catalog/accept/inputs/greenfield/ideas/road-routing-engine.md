# road-routing-engine — Road routing engine

## Persona

Logistics developer who tests on realistic generated road networks and reports the measured numbers and any errors that came back.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I build delivery planning tools and I need a routing engine of my own that answers quickly on a large road network. It has to respect one-way streets and banned turns, allow for rush-hour speeds, and plan a tour through many stops. The hard parts are answering in thousandths of a second on a map of hundreds of thousands of junctions, modelling turns without making the map too large, keeping answers exactly right after the speed-up tricks, and producing tours that are good but do not take forever to find. The product needs a map file format with a generator for invented cities, several search methods, restrictions, time-of-day speeds, a preprocessing step, alternative routes, distance tables, a tour planner and scale reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Road graph format** (add) | I need a map to work with. Define a text file format for junctions with coordinates and road pieces with length, speed limit, one-way flag and road class, and write a generator that makes an invented city of a few thousand junctions; then load it and print counts. | Loading the file prints junction, road piece, one-way and per-class counts equal to the counts the generator printed. | A generated invented city of 4,000 junctions and about 10,000 road pieces in 4 road classes, with 300 one-way pieces. | See S1 | None new |
| 2 | **Shortest path** (add) | Find me the best route between two junctions, by distance or by travel time. Print the list of roads taken, total length and total time, and check the answer against a slow but obviously correct method on a small map. | For each pair the printed total length or time equals the slow method's answer on the small map, and the listed roads connect end to end from start to target. | A generated small map of 200 junctions for cross-checking, plus the 4,000-junction city with 100 seeded start and end pairs. | See S2 | None new |
| 3 | **Faster search with heuristics** (add) | The plain search looks at far too much of the map. Use the straight-line distance to the target to guide it, and show the same answers with fewer junctions visited. | Every guided answer has the same total length as the plain search, and the printed average junctions visited is lower for the guided search. | The 4,000-junction city with 2,000 seeded random pairs of junctions. | See S3 | None new |
| 4 | **Turn restrictions** (add) | Real roads have banned turns. Let the map file list no-left-turn, no-U-turn and must-go-straight rules at junctions, and make routes obey them. | A check over 500 seeded routes finds no banned turn in any printed route, and at least 20 routes differ from the rule-free route. | A generated 400-junction map with 30 turn rules: 15 no-left-turn, 10 no-U-turn and 5 must-go-straight. | See S4 | None new |
| 5 | **Time-dependent speeds** (add) | Travel time depends on when you leave. Give each road a speed table by time of day and day type, generate rush-hour patterns for the invented city, and route for a given departure time. | The same pair routed for 03:00 and 08:00 departures prints a longer travel time at 08:00, and each total equals the sum of per-road times at the hour entered. | The 4,000-junction city with a generated speed table of 24 hourly values for weekdays and weekends on every road, slower at 8 and 17 on main roads. | See S5 | None new |
| 6 | **Preprocessing for speed** (add) | I want answers in well under a thousandth of a second. Spend time up front ranking junctions by importance and adding shortcut links, then answer queries using only upward moves from both ends; show answers identical to the plain search. | All 10,000 preprocessed answers equal the plain search totals, and the printed average query time is under one thousandth of a second. | The 4,000-junction city with 10,000 seeded random queries. | See S6 | None new |
| 7 | **Alternative routes** (add) | One route is not enough. Give me up to three sensibly different routes between two points, each not much longer than the best, and print how much each shares with the best one. | For each pair the output lists up to three routes, none longer than the stated limit over the best, with the share of length each has in common with the best. | The 4,000-junction city with 50 seeded pairs at least 3 kilometres apart. | See S7 | None new |
| 8 | **Distance tables** (add) | For planning I need the travel time between every pair in a list of places. Build a table for 200 sources by 200 targets far faster than running 40000 separate routes, and spot-check entries. | The table has 200 rows and 200 columns, 100 spot-checked entries equal single-route answers, and the printed build time is far below 40,000 times one route. | The 4,000-junction city with seeded lists of 200 source places and 200 target places. | See S8 | None new |
| 9 | **Multi-stop tour planning** (add) | Now the real job: one van, a depot and 60 delivery stops. Find a good order to visit them all and come back, using the distance table, and print the order, total time, and how it compares with a simple nearest-next tour. | The printed order visits all 60 stops once and returns to the depot, the total time equals the sum of table entries along it, and it is no worse than the nearest-next tour. | A generated depot and 60 delivery stops scattered over the 4,000-junction city, with a 61 by 61 travel-time table. | See S9 | None new |
| 10 | **Scale tests and reports** (add) | I need proof it holds up. Generate an invented region of about a million junctions, run thousands of random queries with each search method, and write a report of times, memory and correctness. | The report file lists each search method with average query time, memory, and a count of answers that differ from the plain search, which is zero. | A generated region of about 1,000,000 junctions with 5,000 seeded random queries. | See S10 | None new |

## Session plans

### S1 — Road graph format (add)

**Turn-1 intent:** I need a map to work with. Define a text file format for junctions with coordinates and road pieces with length, speed limit, one-way flag and road class, and write a generator that makes an invented city of a few thousand junctions; then load it and print counts.

**Fixtures:** A generated invented city of 4,000 junctions and about 10,000 road pieces in 4 road classes, with 300 one-way pieces.

**Hidden checks:** Loading the file prints junction, road piece, one-way and per-class counts equal to the counts the generator printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the map on load: road pieces that point at missing junctions, zero or negative lengths, repeated ids, each reported with its line. | A map with 3 planted faults, a missing junction, a zero length and a repeated id, reports each with its line number. |
| If the generated city looks like a plain grid | Add main roads, a ring road, a river with few bridges and some dead ends, and print the mix of road classes. | The printed road class mix shows main roads, a ring road and dead ends, and the count of river crossings is a small number such as 5. |
| Once the map checks are in place | Find parts of the map that cannot be reached from the main part, in either direction, and report their sizes. | A map with 2 planted cut-off pockets of 12 and 30 junctions reports both sizes and whether each is cut off going in, out or both. |
| Once unreachable parts are reported | Add a compact binary form of the map that loads much faster, and prove it holds the same content. | The map read from the binary form prints the same counts and the same content checksum as the text form, and the two load times show the binary one faster. |
| If a map of 500000 junctions takes more than a few seconds or too much memory to load | Make storage tighter and print the load time and memory used. | For a generated 500,000-junction map the output prints load time and memory before and after, with both figures lower after. |
| Once large maps load | Add a lookup that finds the nearest road to any coordinate, and time 10000 lookups. | The output prints the time for 10,000 lookups, and 200 of them match a slow check over every road in a test. |

### S2 — Shortest path (add)

**Turn-1 intent:** Find me the best route between two junctions, by distance or by travel time. Print the list of roads taken, total length and total time, and check the answer against a slow but obviously correct method on a small map.

**Fixtures:** A generated small map of 200 junctions for cross-checking, plus the 4,000-junction city with 100 seeded start and end pairs.

**Hidden checks:** For each pair the printed total length or time equals the slow method's answer on the small map, and the listed roads connect end to end from start to target.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Say clearly when no route exists, and name the unreachable part the target sits in. | A target placed in a cut-off pocket gives a clear no-route message that names the pocket. |
| If one-way streets are driven the wrong way | Fix it and add a check with a one-way loop. | A check on a one-way loop of 6 junctions returns the long way round, 5 pieces, instead of the 1 piece against the arrow. |
| Once missing routes are explained | Let a route start and end partway along a road, from the nearest-road lookup, with the part lengths counted correctly. | A route between two mid-road points has a total equal to the two part lengths plus the whole pieces between, checked by hand on a 5-road map. |
| Once mid-road starts work | Print turn-by-turn directions in text: road name, distance, and left, right or straight worked out from the angles. | For a hand-built route with a left, a right and a straight the printed directions name the roads, distances and those three turns in order. |
| If 1000 random routes on the large map take more than a few seconds | Speed up the search and print the average time and junctions visited. | The output prints the average time and junctions visited for 1000 random routes before and after, with totals unchanged. |
| Once the search is quicker | Add routing profiles such as van, heavy truck and bicycle, with their own speeds and banned road classes. | On a map with a truck-banned bridge the truck route avoids it and is longer than the van route, and the bicycle route uses no road of its banned class. |

### S3 — Faster search with heuristics (add)

**Turn-1 intent:** The plain search looks at far too much of the map. Use the straight-line distance to the target to guide it, and show the same answers with fewer junctions visited.

**Fixtures:** The 4,000-junction city with 2,000 seeded random pairs of junctions.

**Hidden checks:** Every guided answer has the same total length as the plain search, and the printed average junctions visited is lower for the guided search.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Search from both ends at once and meet in the middle, and compare junctions visited. | The two-ended search gives the same totals on all 2,000 pairs, and the printed junctions visited are compared for all three methods. |
| If any guided answer is longer than the plain answer | Find out why the guide overestimates, fix it, and add a check over 5000 random pairs. | A check over 5000 random pairs reports zero guided answers longer than the plain answer. |
| Once the two-ended search is correct | Choose a handful of landmark junctions, store distances to them, and use those as a much better guide. | With 8 landmarks the totals still match the plain search on every pair, and the printed junctions visited fall below the straight-line guide's figure. |
| Once landmarks work | Try different numbers and placements of landmarks and print a table of setup time, memory and query time. | The table has a row for each landmark count and placement tried, with setup time, memory and query time. |
| If the guide is weak for travel-time routing | Explain why, base it on the fastest speed on the map, and show the numbers. | The output states the fastest speed on the map, and travel-time answers match the plain search on all pairs with fewer junctions visited. |
| Once time routing is guided well | Add an option that accepts a slightly longer route for a much faster search, with the worst-case extra stated and measured. | With an allowed extra of 10 percent the largest measured extra over 2,000 pairs is printed and is at most 10 percent. |

### S4 — Turn restrictions (add)

**Turn-1 intent:** Real roads have banned turns. Let the map file list no-left-turn, no-U-turn and must-go-straight rules at junctions, and make routes obey them.

**Fixtures:** A generated 400-junction map with 30 turn rules: 15 no-left-turn, 10 no-U-turn and 5 must-go-straight.

**Hidden checks:** A check over 500 seeded routes finds no banned turn in any printed route, and at least 20 routes differ from the rule-free route.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a time cost for turns: more for left turns across traffic and for U-turns, less for going straight. | On a 4-junction test map the route with one left turn costs the stated extra seconds over the straight route, and the totals include the turn costs. |
| If a route breaks a rule because the search treats a junction as visited once | Search on road pieces instead of junctions so the direction of arrival matters, and add a check that needs a loop round the block. | A check where the only legal way is round the block returns a route that passes one junction twice and breaks no rule. |
| Once turn costs apply | Handle rules that cover a chain of several roads, such as no through traffic along a set of streets. | With a no-through rule on a chain of 3 streets, through routes avoid the full chain while a route ending on the middle street still uses it. |
| Once chained rules work | Add barriers and gates that block some profiles and not others. | A gate closed to trucks and open to bicycles changes only the truck route in a test. |
| If turn-aware search is several times slower or uses much more memory | Tighten it up and report both versions' time and memory. | The output prints time and memory for both versions of the turn-aware search, with matching route totals on 500 pairs. |
| Once turn-aware search is efficient | Report for any route which restrictions shaped it, by comparing with the route that ignores them. | For a route forced round a no-left-turn the output names that rule and prints the extra time against the route that ignores rules. |

### S5 — Time-dependent speeds (add)

**Turn-1 intent:** Travel time depends on when you leave. Give each road a speed table by time of day and day type, generate rush-hour patterns for the invented city, and route for a given departure time.

**Fixtures:** The 4,000-junction city with a generated speed table of 24 hourly values for weekdays and weekends on every road, slower at 8 and 17 on main roads.

**Hidden checks:** The same pair routed for 03:00 and 08:00 departures prints a longer travel time at 08:00, and each total equals the sum of per-road times at the hour entered.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle a road whose speed changes while the vehicle is partway along it, so leaving later never means arriving earlier. | A route on one long road that spans a speed change has a travel time equal to the hand-worked two-part sum. |
| If leaving later can arrive earlier | Find the cause, fix it, and add a check across all roads and times. | A check across all roads and 96 departure times reports zero cases where leaving later arrives earlier. |
| Once the no-overtaking check passes | Route for a required arrival time by searching backwards, and print the latest departure. | The printed latest departure, when routed forwards, arrives at or just before the required time, and leaving 1 minute later arrives after it. |
| Once arrive-by works | Print a table of the best travel time for departures every 15 minutes across a day between two points. | The table has 96 rows, one per 15 minutes, and its largest values fall in the generated rush hours. |
| If the guided search gives wrong answers with changing speeds | Base the guide on the best speed at any time and show the cost in junctions visited. | The guided search matches the plain search on 500 pairs at 4 departure times, and the output prints junctions visited for both guides. |
| Once the guided search is right again | Add timed closures: a road shut between given hours, a bridge shut at weekends, with routes that wait or go round, whichever is quicker. | For a road shut from 10:00 to 11:00 the route at 10:50 waits and the route at 10:05 goes round, each matching the quicker of the two hand-worked options. |

### S6 — Preprocessing for speed (add)

**Turn-1 intent:** I want answers in well under a thousandth of a second. Spend time up front ranking junctions by importance and adding shortcut links, then answer queries using only upward moves from both ends; show answers identical to the plain search.

**Fixtures:** The 4,000-junction city with 10,000 seeded random queries.

**Hidden checks:** All 10,000 preprocessed answers equal the plain search totals, and the printed average query time is under one thousandth of a second.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Unpack shortcuts back into the real list of roads so the route can be printed. | Every unpacked route uses only real road pieces that connect end to end, and its summed length equals the query answer. |
| If preprocessing the large map takes many minutes | Improve the ordering and the test for whether a shortcut is needed, and print time and shortcut counts. | The output prints preprocessing time and shortcut count before and after for the large map, with both lower after. |
| Once shortcuts unpack correctly | Save the preprocessed data to a file that reopens quickly, with a guard that refuses it if the map has changed. | The saved file reopens and answers the same, and after changing one road length in the map the file is refused with a clear message. |
| Once preprocessed data reopens | Make preprocessing work with turn restrictions and turn costs. | On the 400-junction map with turn rules, preprocessed answers match the turn-aware plain search on 2,000 pairs. |
| If any of 100000 random queries differs from the plain search | Print the first differing pair, fix the cause, and keep that comparison as a standing check. | The standing check over 100,000 random queries reports zero differences, and a planted wrong shortcut makes it print the first differing pair. |
| Once all queries agree | Allow new road weights, such as after a traffic update, to be applied without redoing the ordering, and time the update. | After slowing 500 roads the update time is printed and is far below the full preprocessing time, and answers match a plain search on the new weights. |

### S7 — Alternative routes (add)

**Turn-1 intent:** One route is not enough. Give me up to three sensibly different routes between two points, each not much longer than the best, and print how much each shares with the best one.

**Fixtures:** The 4,000-junction city with 50 seeded pairs at least 3 kilometres apart.

**Hidden checks:** For each pair the output lists up to three routes, none longer than the stated limit over the best, with the share of length each has in common with the best.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Drop alternatives that take pointless detours, such as leaving a main road and rejoining it straight away. | On a test map with a side loop that leaves and rejoins a main road, that loop route is absent from the alternatives. |
| If the alternatives are almost the same as the best route | Add a limit on shared length and explain the rule used. | With a shared-length limit of 60 percent every printed alternative shares at most 60 percent with the best, and the rule is stated in the output. |
| Once detours are filtered | Add a way to ask for the best route that avoids a given road, an area drawn as a polygon, or a road class such as toll roads. | Routes asked to avoid a named road, a 4-corner polygon and the toll class use none of them, checked by scanning the printed road lists. |
| Once avoid requests work | Add routes through one or more in-between points in a fixed order, with a stop time at each. | A route through 3 in-between points visits them in order, and its total time equals the leg times plus the 3 stop times. |
| If finding alternatives is more than ten times slower than one route | Speed it up using the two-ended search data and print times. | The output prints the time for one route and for three alternatives, with the ratio under ten. |
| Once alternatives are quick | Give the true second-best and third-best routes with no repeated junctions on a small map, checked against a slow exhaustive method. | On a 12-junction map the second-best and third-best route lengths equal those from the slow exhaustive method, with no junction repeated. |

### S8 — Distance tables (add)

**Turn-1 intent:** For planning I need the travel time between every pair in a list of places. Build a table for 200 sources by 200 targets far faster than running 40000 separate routes, and spot-check entries.

**Fixtures:** The 4,000-junction city with seeded lists of 200 source places and 200 target places.

**Hidden checks:** The table has 200 rows and 200 columns, 100 spot-checked entries equal single-route answers, and the printed build time is far below 40,000 times one route.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Scale to 2000 by 2000 and print the time and memory. | The output prints time and memory for a 2000 by 2000 table, and 200 spot-checked entries match single routes. |
| If some pairs cannot be reached | Mark them clearly in the table and summarise which places are cut off. | With 3 places put in a cut-off pocket their entries carry a clear no-route mark, and the summary names those 3 places. |
| Once large tables build | Save the table to a compact file that reopens, and export a text version with place names. | The compact file reopens to an identical table, and the text export has a header of place names and 200 data rows. |
| Once tables reopen | Answer nearest-depot questions: for 5000 customers and 12 depots, which depot is closest by travel time. | For 5000 generated customers and 12 depots, the depot chosen for 100 sampled customers matches a check against all 12 single routes. |
| If the table ignores time of day | Build tables for several departure times and report the pairs that change most. | The output lists the 10 pairs whose time changes most between a 03:00 and an 08:00 table, and those pairs cross generated rush-hour roads. |
| Once time-of-day tables exist | Compute the area reachable from a point within 10, 20 and 30 minutes, as a list of junctions and an outline polygon. | The junction list for 10 minutes is contained in the 20-minute list and that in the 30-minute list, and each outline polygon contains every listed junction in a test. |

### S9 — Multi-stop tour planning (add)

**Turn-1 intent:** Now the real job: one van, a depot and 60 delivery stops. Find a good order to visit them all and come back, using the distance table, and print the order, total time, and how it compares with a simple nearest-next tour.

**Fixtures:** A generated depot and 60 delivery stops scattered over the 4,000-junction city, with a 61 by 61 travel-time table.

**Hidden checks:** The printed order visits all 60 stops once and returns to the depot, the total time equals the sum of table entries along it, and it is no worse than the nearest-next tour.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Improve the tour by reversing stretches and moving stops, and print the gain from each kind of move. | The output prints the gain from reversing stretches and from moving stops, and the improved tour is still a valid visit of all 60. |
| If the improvement gets stuck far from a known good answer on a small test | Add a way to shake the tour and try again, with a seed number for repeat runs. | On a 10-stop test with a known best answer the shaken search reaches within 2 percent of it, and the same seed gives the same tour twice. |
| Once tours improve steadily | Add delivery time windows and time spent at each stop, and report any stop that cannot be met. | Every stop's printed arrival falls inside its window after adding time spent at stops, and a stop with an impossible window is reported by name. |
| Once time windows are respected | Split 400 stops across several vans with load limits and a shift length, and print a plan for each van. | The plan lists each van's stops, load and shift time with none over its limit, and all 400 stops appear exactly once. |
| If 1000 stops take more than a minute | Limit the moves tried to nearby stops and print the time and tour quality. | The output prints the time and tour total for 1000 stops with and without the nearby-stops limit, with the limited run under a minute. |
| Once large tours are quick | Add pick-up before drop-off pairs and a lunch break, and write the final plan with full road directions to a file. | In the plan file every pick-up comes before its drop-off, one lunch break appears, and the road directions join up from stop to stop. |

### S10 — Scale tests and reports (add)

**Turn-1 intent:** I need proof it holds up. Generate an invented region of about a million junctions, run thousands of random queries with each search method, and write a report of times, memory and correctness.

**Fixtures:** A generated region of about 1,000,000 junctions with 5,000 seeded random queries.

**Hidden checks:** The report file lists each search method with average query time, memory, and a count of answers that differ from the plain search, which is zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Break the report down by route length, short, medium and long, and show the spread, not just the average. | The report has short, medium and long rows for each method with the middle value, the 95th percent value and the largest time. |
| If memory use is too high on the big map | Find the largest structures and shrink them, and report before and after. | The output lists the largest structures with their sizes before and after, and total memory is lower after. |
| Once the breakdown is in place | Add a fixed set of saved queries with stored answers, and a command that reports any change in result or any slowdown beyond a set margin. | The saved-query command reports no changes on a clean run, and flags a planted wrong weight and a planted slowdown beyond the margin. |
| Once saved queries are checked | Run queries on several processor cores at once and show how throughput grows. | The output prints queries per second on 1, 2, 4 and 8 cores, rising with core count, and all answers match the single-core run. |
| If the generator makes unrealistic networks at this size | Add towns joined by highways with sparse countryside between, and print network statistics. | The printed statistics show a number of towns, the share of highway length, and average roads per junction lower in the countryside than in towns. |
| Once the large network is realistic | Write one final report covering every feature: restrictions, time of day, tables and tours, each with a pass or fail and its timing. | The final report has one row per feature with pass or fail and a time, covering restrictions, time of day, tables and tours. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
