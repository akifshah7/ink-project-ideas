# container-terminal-berth-and-yard-planner fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated terminal with a 1,200 m quay in 3 depth segments, 6 cranes and 16 yard blocks, and a seeded week of 40 ship calls with 24,000 box records in total, every file under 4 MB in scratch/. |
| 2 | The generated week of 40 calls on the 1,200 m quay, plus a small set of 12 calls on a 600 m quay that can be checked by hand. |
| 3 | The 40-call week with moves listed per ship bay (14 to 22 bays a ship, 24,000 moves in all), 6 cranes at 30 moves an hour, and a hand-checkable case of 2 ships and 3 cranes. |
| 4 | 300 seeded weeks of 10 to 60 calls generated in memory, and 80 damaged input files in scratch/ totalling under 2 MB, each damaged in one named way. |
| 5 | The terminal's 16 blocks of 40 bays, 6 rows and 5 tiers (19,200 slots), the starting snapshot of 9,000 boxes, and the week's 24,000 arrivals and departures in time order. |
| 6 | A week of 120 calls and 80,000 boxes generated in memory and never written out, plus the saved plan files of 10 seeded 40-call weeks to compare against. |
| 7 | 500 seeded bays of 6 stacks and 5 tiers holding 20 to 24 boxes each with a full fetch order, and 200 small bays of 4 stacks and 4 tiers with 10 boxes for exhaustive search. |
| 8 | Generated stowage plans for the 40 calls, with ships of 14 to 22 bays, up to 13 rows across, 6 tiers below deck and 8 above, covering the week's 24,000 moves, plus a hand-built ship of 3 bays, 4 rows and 3 tiers. |
| 9 | Forty saved outputs written to scratch/ before the work starts: berth plans, crane timelines, yard job lists and load sequences for 10 seeded weeks, about 12 MB in all. |
| 10 | The 40-call week with a seeded list of changes (12 ships late by 1 to 18 hours, 2 early, 1 cancelled), and 50 more such weeks generated in memory for statistics. |
