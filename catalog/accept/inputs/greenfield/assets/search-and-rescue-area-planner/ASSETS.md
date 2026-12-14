# search-and-rescue-area-planner fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded terrain generator producing a 600 by 600 grid of 25-metre cells with hills, two valleys, a river with three bridges, a lake and a network of tracks; a flat open 50 by 50 grid on which travel times can be worked out by hand; and a list of 200 point pairs. |
| 2 | A generated set of 8 person profiles, each with distance-from-last-known-point quartiles and cover preferences; the 600 by 600 terrain; three scripted incidents with last known points and elapsed times; and a flat-grid case where the ring probabilities can be worked out by hand from the quartiles. |
| 3 | A seeded 4,000 by 4,000 terrain of 16,000,000 cells, three incidents on it with different profiles and elapsed times, and stored checksums of the travel-time grid, the starting map and the map after six spread steps taken before any change; timings come from an optimised build. |
| 4 | The 600 by 600 terrain; a generated set of 30 search areas given as lists of boundary points; 9 teams of 4 kinds with speed and sweep-width tables; and a hand-worked case of a 1 square kilometre open area searched by one team for 4 hours. |
| 5 | A scripted incident of 5 operational periods with 38 searches over the 30 areas, 6 clues of different kinds, and a hand-worked three-area case with written probabilities after each of four searches; the generator also saves the map after each period. |
| 6 | A generator of 2,000 random incidents with up to 200 searches, clues and corrections each, including detection chances of exactly 0 and 1, areas with zero probability and searches of every area in one period; a separate particle check that scatters 2,000,000 weighted points and applies the same searches; and 400 damaged files of every kind the program reads. |
| 7 | The scripted incident at the start of period 2 with 9 teams and 30 areas; a small case of 3 teams and 4 areas where every possible assignment can be tried exhaustively; and 50 generated mid-incident states of varying team numbers. |
| 8 | Five saved incidents from earlier sessions (new, after one period, after five periods with clues and corrections, a two-kind responsive incident, and one on the 4,000 by 4,000 terrain), the stored output of 45 commands run on them, stored map checksums per period, and the bench timings from before. |
| 9 | The 600 by 600 terrain with 30 areas and 9 teams; 4 planning methods (the recommendation, nearest-areas-first, highest-share-first, and even spread); 20,000 seeded trial persons per method drawn from the same seeds; and a one-area case where the find rate after n searches has a hand-worked value. |
| 10 | The scripted 5-period incident with 9 teams and 38 searches, the recommended plan for period 6, and a small incident whose expected briefing sheet and summary are written out in full in a test. |
