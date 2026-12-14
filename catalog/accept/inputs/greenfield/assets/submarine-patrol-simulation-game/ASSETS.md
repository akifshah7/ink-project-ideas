# submarine-patrol-simulation-game fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated sea of 200 by 200 squares of 500 metres each from seed 7, with a coastline, a shelf, a deep basin and 12 shoals; an order script of 300 turns that changes course 20 times, speed 15 times and depth 10 times; and a hand-worked case of 10 turns on a flat sea whose positions are worked out on paper to the metre. |
| 2 | A generated sea from seed 11 with a layer at 70 metres, three vessels on straight known tracks (a slow freighter, a fast escort and a fishing boat), 200 turns of own-boat orders crossing the layer twice, and a hand-worked table of expected loudness for six pairs of range and speed. |
| 3 | A generated set of 60 tracking problems from seeds 1 to 60: each has one target on a steady course and speed, 40 turns of bearings with the stated error, and an own-boat track with one course change at turn 20; the true course, speed and range of every target are kept by the generator. |
| 4 | The saved order logs and full turn reports of 40 patrols from seeds 1 to 40 of 200 turns each, recorded before the reorganisation, covering groundings, layer crossings, pings, scope looks, merged contacts and plot solutions. |
| 5 | Three generated encounters from seeds 21 to 23: a lone freighter, a convoy of 8 merchants with 2 escorts on a zigzag plan, and a hunting group of 3 escorts searching a datum; plus 500 seeded short encounters for counting how often a boat at a given speed and depth is detected. |
| 6 | A generated set of 200 firing set-ups with known true target tracks and solution errors from none to large, a 24-hour submerged endurance script, and a damage script of 30 hits of varying strength on a fresh boat. |
| 7 | A batch of 2,000 patrols from seeds 1 to 2,000 on 200 by 200 seas, each 600 turns with a convoy of 8 merchants and 2 escorts and the cautious scripted captain, plus a checksum of every patrol log taken before any speed work. |
| 8 | A generated set of 300 damaged save and batch result files (cut off at every tenth byte position, with swapped fields, wrong versions and impossible values), 5,000 generated random order lines, saves interrupted at 50 different points of the write, and 200 patrols replayed from their order logs. |
| 9 | Six generated mission types (sink tonnage in an area, shadow a convoy and report it, lay mines off a port, land an agent on a coast, rescue a crew, slip through a guarded strait) from seeds 31 to 36, and a 10-patrol campaign played by each scripted captain from 100 seeds. |
| 10 | A generated library of 1,000 patrols across the six mission types and five difficulty grades, each played 30 times by each of the three scripted captains, and a set of 50 deliberately hopeless set-ups such as a strait too shallow to pass unseen. |
