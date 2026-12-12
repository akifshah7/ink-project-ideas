# warehouse-robot-fleet-coordinator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated floor file of 60 by 40 cells with 8 shelf blocks, 6 pick stations, 4 drop stations and 3 charging spots, plus a task list of 50 pick-and-deliver tasks. |
| 2 | The 60 by 40 sample floor with 20 generated start and goal cell pairs, including one pair in the same aisle and one pair on opposite corners. |
| 3 | The 60 by 40 sample floor with 20 robots at generated start cells and 20 distinct goal cells from a seed, several of them forcing routes through the same cross aisle. |
| 4 | A generated snapshot of 12 idle robots at scattered cells and 12 open tasks on the 60 by 40 floor, plus a tiny 3-robot, 3-task case small enough to solve by hand. |
| 5 | A generated two-hour shift on the sample floor with 10 robots starting at 40 to 100 percent charge, 3 chargers and 120 tasks, with set charge costs per move and per lift. |
| 6 | A generated one-hour shift with 15 robots and 80 tasks on the sample floor, with an event file holding an aisle closure from minute 30 to 50 and a spill in one cell from minute 12. |
| 7 | A generated snapshot of 4 robots around a shelf block where each waits for the cell held by the next, plus a second snapshot of 4 robots in a plain queue that is not a circle. |
| 8 | A generated two-hour shift with 12 robots and 150 tasks, 30 of them marked urgent, each with a due time from 5 to 40 minutes after release. |
| 9 | A generated eight-hour shift of 3,000 tasks on the sample floor, run with fleet sizes of 5, 10, 20, 30 and 40 robots from one seed. |
| 10 | A generated 30-minute shift with 10 robots, 40 tasks and 2 blockage events, saved as a replay file. |
