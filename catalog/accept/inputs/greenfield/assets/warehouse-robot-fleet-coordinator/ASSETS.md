# warehouse-robot-fleet-coordinator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated floor file of 60 by 40 cells with 8 shelf blocks, 6 pick stations, 4 drop stations and 3 charging spots, plus a task list of 50 pick-and-deliver tasks. |
| 2 | The 60 by 40 sample floor with 20 generated start and goal cell pairs, including one pair in the same aisle and one pair on opposite corners. |
| 3 | The 60 by 40 sample floor with 20 robots at generated start cells and 20 distinct goal cells from a seed, several of them forcing routes through the same cross aisle. |
| 4 | A generated snapshot of 12 idle robots at scattered cells and 12 open tasks on the 60 by 40 floor, plus a tiny 3-robot, 3-task case small enough to solve by hand. |
| 5 | A generated folder scratch/awkward/ of at least 40 awkward floor, fleet and task setups, each with a one-line note of the expected outcome (a valid plan, or a refusal naming the cause). |
| 6 | A generated two-hour shift on the sample floor with 10 robots starting at 40 to 100 percent charge, 3 chargers and 120 tasks, with set charge costs per move and per lift. |
| 7 | A generated one-hour shift with 15 robots and 80 tasks on the sample floor, with an event file holding an aisle closure from minute 30 to 50 and a spill in one cell from minute 12. |
| 8 | 30 saved runs in scratch/before/: 10 seeded shifts, each run plain, with an event file, and with a charger failure, with the full printed log and final tables captured before the tidy-up starts. |
| 9 | A generated 30-minute shift with 10 robots, 40 tasks and 2 blockage events, saved as a replay file. |
| 10 | A generated 300 by 200 floor with 100 robots, 20,000 tasks over eight hours and an event file of 20 closures in scratch/speed/, with the replay file and shift report saved before the pass. |
