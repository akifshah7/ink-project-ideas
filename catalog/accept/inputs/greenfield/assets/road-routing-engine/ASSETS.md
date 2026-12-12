# road-routing-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated invented city of 4,000 junctions and about 10,000 road pieces in 4 road classes, with 300 one-way pieces. samples/city-roads/: a road extract of one small city in its plain text form. samples/dimacs-roads/: the distance graph, travel-time graph and coordinate file of one of the smaller benchmark regions, a few hundred thousand junctions. |
| 2 | A generated small map of 200 junctions for cross-checking, plus the 4,000-junction city with 2,000 seeded start and end pairs. |
| 3 | A generated 400-junction map with 30 turn rules: 15 no-left-turn, 10 no-U-turn and 5 must-go-straight. samples/city-roads/: the real city extract, whose own one-way streets and banned-turn records the converter now carries through. |
| 4 | samples/city-roads/ and samples/dimacs-roads/: the real maps with whatever oddities they hold. Plus a generated folder in scratch/ of at least 40 damaged map files, text and binary, each broken in one named way with the message expected. |
| 5 | The 4,000-junction city with a generated speed table of 24 hourly values for weekdays and weekends on every road, slower at 8 and 17 on main roads. |
| 6 | A fixed set of 3,000 seeded queries across the generated city, the 400-junction turn-rule map and the speed tables, run with every search method, profile and departure time on offer, with the printed routes and totals saved in scratch/ before the tidy-up starts. |
| 7 | The 4,000-junction city with 10,000 seeded random queries. samples/dimacs-roads/: the benchmark distance graph with 10,000 seeded random queries of its own. |
| 8 | samples/dimacs-roads/: the benchmark distance and travel-time graphs with 5,000 seeded queries. Plus a generated region of about 1,000,000 junctions in scratch/ with 5,000 seeded random queries. |
| 9 | The 4,000-junction city with 50 seeded pairs at least 3 kilometres apart. |
| 10 | The 4,000-junction city with seeded lists of 200 source places and 200 target places. Plus a generated depot and 60 delivery stops scattered over the same city, with a 61 by 61 travel-time table. |
