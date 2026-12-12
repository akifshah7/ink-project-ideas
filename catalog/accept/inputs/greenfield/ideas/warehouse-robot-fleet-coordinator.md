# warehouse-robot-fleet-coordinator — Warehouse robot fleet coordinator

## Persona

Warehouse automation engineer who tries each feature on realistic floor layouts and task lists and reports what the planner printed.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am a warehouse automation engineer and I need a planner I can run at my desk that routes a fleet of floor robots through a grid of aisles without collisions. One robot is easy; fifty robots sharing narrow one-lane aisles is not: they block each other, swap-through moves must be forbidden, batteries run down, aisles get closed mid-shift, and a bad plan can freeze the whole floor in a deadlock. The product needs a floor map and task format, single and multi-robot route planning, task assignment, charging, replanning around blockages, deadlock handling, priorities with deadlines, throughput experiments, and replay files with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Floor map and tasks** (add) | Let me describe a warehouse floor in a text file: a grid with shelves, open aisles, pick stations, drop stations and charging spots, plus a list of tasks that each say pick up here and deliver there. Load it, check it, and print a summary. Make a sample floor of about 60 by 40 cells. | The summary prints 60 by 40, counts of each cell kind that add up to 2,400, the 13 stations by name and 50 tasks, and a check line saying the file is valid. | A generated floor file of 60 by 40 cells with 8 shelf blocks, 6 pick stations, 4 drop stations and 3 charging spots, plus a task list of 50 pick-and-deliver tasks. | See S1 | None new |
| 2 | **Single-robot routing** (add) | Route one robot. Given a start cell and a goal cell, find the shortest path through the aisles and print the steps and the total time. | Each route prints its steps and total time; every step moves to a neighbouring open cell, and the step count equals the shortest distance found by a plain breadth-first count. | The 60 by 40 sample floor with 20 generated start and goal cell pairs, including one pair in the same aisle and one pair on opposite corners. | See S2 | None new |
| 3 | **Multi-robot conflict avoidance** (add) | Now many robots at once. Plan routes for 20 robots so no two are ever in the same cell at the same time and no two swap places head-on, and print a check that proves it. | The plan lists a timed route for all 20 robots reaching their goals, and the printed proof line reports 0 same-cell clashes and 0 head-on swaps over every time step. | The 60 by 40 sample floor with 20 robots at generated start cells and 20 distinct goal cells from a seed, several of them forcing routes through the same cross aisle. | See S3 | None new |
| 4 | **Task assignment** (add) | Decide which robot does which task. Given the fleet's positions and the open tasks, hand out the tasks so the total travel is small, and print who got what and why. | The output lists each task with its robot, the travel distance and the reason, each robot and task appears once, and on the 3 by 3 case the total equals the best of the 6 possible pairings. | A generated snapshot of 12 idle robots at scattered cells and 12 open tasks on the 60 by 40 floor, plus a tiny 3-robot, 3-task case small enough to solve by hand. | See S4 | None new |
| 5 | **Charging and battery limits** (add) | Robots have batteries. Each move and each lift uses charge; a robot must get to a charger before it runs flat, and chargers hold one robot at a time. Run a shift and show the battery level of each robot over time as a table. | The table shows each robot's battery level every 5 minutes, no value is at or below zero, and the charger log never has two robots on one charger at the same time. | A generated two-hour shift on the sample floor with 10 robots starting at 40 to 100 percent charge, 3 chargers and 120 tasks, with set charge costs per move and per lift. | See S5 | None new |
| 6 | **Blocked aisles and replanning** (add) | Things go wrong on the floor. Let me schedule events such as an aisle closed from minute 30 to minute 50 or a spill in one cell, and have the fleet replan around them as they happen. | No robot position falls in a closed cell during its closed time in the run record, the clash checker reports 0, and every task is completed or listed as held. | A generated one-hour shift with 15 robots and 80 tasks on the sample floor, with an event file holding an aisle closure from minute 30 to 50 and a spill in one cell from minute 12. | See S6 | None new |
| 7 | **Deadlock detection** (add) | I worry about the floor freezing. Detect when a group of robots is each waiting for a cell held by another in a circle, and report the robots and cells in the circle. | For the first snapshot the output lists the 4 robots and 4 cells of the circle in order, and for the queue snapshot it reports no deadlock. | A generated snapshot of 4 robots around a shelf block where each waits for the cell held by the next, plus a second snapshot of 4 robots in a plain queue that is not a circle. | See S7 | None new |
| 8 | **Priorities and deadlines** (add) | Some orders are urgent. Give tasks a priority and a due time, and plan so urgent work is done first and as few tasks as possible are late. | The results show the average finish time of urgent tasks is earlier relative to release than that of normal tasks, and the late count is lower than with the same shift planned in plain arrival order. | A generated two-hour shift with 12 robots and 150 tasks, 30 of them marked urgent, each with a due time from 5 to 40 minutes after release. | See S8 | None new |
| 9 | **Throughput experiments** (add) | I need to answer sizing questions. Run the same eight-hour shift with different fleet sizes and print tasks per hour, average task time, the share of time robots spend idle, moving, waiting and charging. | A five-row table prints tasks per hour, average task time and four time shares per fleet size, the four shares in each row add up to 100 percent, and tasks per hour rises from 5 to 10 robots. | A generated eight-hour shift of 3,000 tasks on the sample floor, run with fleet sizes of 5, 10, 20, 30 and 40 robots from one seed. | See S9 | None new |
| 10 | **Replay files and reports** (add) | Save a full record of a shift to a file: every robot's position at every step, each task's times, and every event. Reopen it and answer questions without running the shift again. | Reopening the file without running the planner prints the same task completion times and event list as the live run, and the record holds a position for all 10 robots at every step. | A generated 30-minute shift with 10 robots, 40 tasks and 2 blockage events, saved as a replay file. | See S10 | None new |

## Session plans

### S1 — Floor map and tasks (add)

**Turn-1 intent:** Let me describe a warehouse floor in a text file: a grid with shelves, open aisles, pick stations, drop stations and charging spots, plus a list of tasks that each say pick up here and deliver there. Load it, check it, and print a summary. Make a sample floor of about 60 by 40 cells.

**Fixtures:** A generated floor file of 60 by 40 cells with 8 shelf blocks, 6 pick stations, 4 drop stations and 3 charging spots, plus a task list of 50 pick-and-deliver tasks.

**Hidden checks:** The summary prints 60 by 40, counts of each cell kind that add up to 2,400, the 13 stations by name and 50 tasks, and a check line saying the file is valid.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes in a map file with the row and column: uneven rows, unknown symbols, a station walled in by shelves, a task that names a station that does not exist. | Four broken copies (a short row, a symbol '?', a station ringed by shelves, a task naming station P99) each give a message with the row and column or task line, and a failure exit code. |
| If bad input is explained | Add one-way aisles and cells with a slower speed limit, and print the map back as text with those shown. | A floor with 5 one-way aisles and 30 slow cells loads, and the map printed back is identical to the input file character for character. |
| Once one-way aisles load | Check that every station can be reached from every other station given the one-way rules, and list the pairs that cannot. | On a floor where one one-way aisle is reversed on purpose the check lists the station pairs that cannot reach each other, and on the sample floor it lists none. |
| If reachability is reported | Make a generator that builds a realistic floor from a few numbers (aisle count, shelf block length, cross aisles, stations per side) and a task list of a chosen size with a seed. | The generator with the same numbers and seed writes identical floor and task files twice, the floor passes the loader's checks, and the task count equals the number asked for. |
| Once the generator works | Give tasks a release time so they arrive through the shift, and print how many are open in each ten-minute window. | For 200 tasks released over 8 hours the table has 48 ten-minute rows, and the open counts match a recount from the release times in the task file. |
| If a large floor is slow to load | Load a 300 by 200 floor with 20,000 tasks and report the time and memory. | A generated 300 by 200 floor with 20,000 tasks loads with time and peak memory printed, and the summary counts equal the generator's own totals. |

### S2 — Single-robot routing (add)

**Turn-1 intent:** Route one robot. Given a start cell and a goal cell, find the shortest path through the aisles and print the steps and the total time.

**Fixtures:** The 60 by 40 sample floor with 20 generated start and goal cell pairs, including one pair in the same aisle and one pair on opposite corners.

**Hidden checks:** Each route prints its steps and total time; every step moves to a neighbouring open cell, and the step count equals the shortest distance found by a plain breadth-first count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make turning cost time, so a path with fewer turns can beat a slightly shorter zig-zag, and show an example where the choice changes. | For one chosen pair the output shows both candidate routes with step count, turn count and total time, and the chosen route has fewer turns and a lower total time despite more steps. |
| If turns are counted | Respect one-way aisles and slow cells in the route, and report clearly when no route exists and which rule cut it off. | No printed route enters a one-way aisle against its direction, slow cells add their extra time to the total, and a walled-off goal gives a no-route message naming the one-way rule or closure that cut it off. |
| Once no-route cases are explained | Route a whole task: go from the current place to the pick station, wait for loading, go to the drop station, wait for unloading, with the time for each leg. | A full task route prints four legs and two waits with their times, and the total equals the sum of the six parts. |
| If the full task route works | Let a robot wait in place and add time as a dimension, so it can plan around a cell that is reserved by something else during given time windows. | With a cell reserved from second 10 to second 20 on the shortest route, the planned route either waits or goes around, and no step occupies that cell during the window. |
| Once timed reservations are respected | Precompute distances from every station so repeated queries are instant, and show the results match the direct search. | For 500 random station-to-cell queries the precomputed distance equals the direct search every time, and the printed lookup time is far smaller than the search time. |
| If routing on the large floor is slow | Speed up the search and report routes per second for 10,000 random start and goal pairs. | The benchmark prints routes per second for 10,000 seeded pairs on the 300 by 200 floor before and after, and total route cost summed over all pairs is equal in both. |

### S3 — Multi-robot conflict avoidance (add)

**Turn-1 intent:** Now many robots at once. Plan routes for 20 robots so no two are ever in the same cell at the same time and no two swap places head-on, and print a check that proves it.

**Fixtures:** The 60 by 40 sample floor with 20 robots at generated start cells and 20 distinct goal cells from a seed, several of them forcing routes through the same cross aisle.

**Hidden checks:** The plan lists a timed route for all 20 robots reaching their goals, and the printed proof line reports 0 same-cell clashes and 0 head-on swaps over every time step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write a separate checker that takes any set of timed routes and lists every clash with time, cell and the two robots, and run it on the plan. | The separate checker reports 0 clashes on the plan, and on a copy edited so two robots share a cell at second 15 it lists that time, cell and both robot names. |
| If the checker finds no clashes | Compare two methods: planning robots one after another in order with reservations, and a method that finds clashes and resolves them by adding rules to the pair involved. Print total time and planning effort for both. | A two-row table prints total time and planning effort (nodes expanded or seconds) for each method, and both plans pass the checker. |
| Once both methods run | Show a narrow one-lane aisle where two robots meet head-on, and how each method resolves it. | On a generated 1 by 12 aisle with a side pocket and two robots facing each other, each method's plan shows one robot waiting or stepping aside, both reach their goals, and the checker reports 0 clashes. |
| If the corridor case is solved | Handle robots that have finished: they must not sit on their goal cell blocking others, so send them to a parking spot. | After finishing, every robot's last position is a parking cell rather than its goal, and a second wave of tasks to the same goal cells plans without a no-route failure. |
| Once parking works | Plan in rolling time windows so the plan is extended as the shift goes on instead of all at once, and show there are still no clashes at the window joins. | A shift planned in 60-second windows passes the checker over the whole run, with the output listing each window join and 0 clashes at each. |
| If 100 robots are slow to plan | Speed it up and report planning time for 25, 50 and 100 robots on the sample floor. | A table prints planning time for 25, 50 and 100 robots before and after the speed-up, and all three plans pass the checker. |

### S4 — Task assignment (add)

**Turn-1 intent:** Decide which robot does which task. Given the fleet's positions and the open tasks, hand out the tasks so the total travel is small, and print who got what and why.

**Fixtures:** A generated snapshot of 12 idle robots at scattered cells and 12 open tasks on the 60 by 40 floor, plus a tiny 3-robot, 3-task case small enough to solve by hand.

**Hidden checks:** The output lists each task with its robot, the travel distance and the reason, each robot and task appears once, and on the 3 by 3 case the total equals the best of the 6 possible pairings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare giving each task to the nearest free robot with solving the best overall pairing of robots to tasks, and print the travel totals for both. | Both totals are printed for a case built so nearest-first is worse, and the best-pairing total is lower and equal to a brute-force answer on an 8 by 8 case. |
| If the best pairing beats nearest-first on some case | Let each robot hold a short queue of upcoming tasks, ordered to cut empty travel between a drop and the next pick. | With 40 tasks each robot's queue is printed in order, and total empty travel is lower than the same tasks in arrival order. |
| Once task queues work | Handle tasks arriving during the shift: reassign queued tasks that have not started when a better robot becomes free, and report each change. | When 10 tasks arrive mid-shift the log lists each reassignment with task, old robot, new robot and saving, and no task that had already started is moved. |
| If reassignment helps | Add robot kinds with different load limits and task weights, so a heavy task only goes to a robot that can carry it, and report tasks nobody can do. | With 3 robot kinds and 5 tasks too heavy for the fleet, no assigned task exceeds its robot's limit and exactly those 5 are listed as impossible. |
| Once robot kinds work | Let a robot carry two small loads at once when the stations line up, and show the saved distance. | For two small tasks sharing a pick row and a drop row, the output shows one robot carrying both with the combined distance beside the two-trip distance, and the combined figure is smaller. |
| If assigning 5,000 tasks to 100 robots is slow | Make it faster and report the time. | Assigning 5,000 tasks to 100 robots prints the time before and after, and total travel is within 1 percent of the slower method. |

### S5 — Charging and battery limits (add)

**Turn-1 intent:** Robots have batteries. Each move and each lift uses charge; a robot must get to a charger before it runs flat, and chargers hold one robot at a time. Run a shift and show the battery level of each robot over time as a table.

**Fixtures:** A generated two-hour shift on the sample floor with 10 robots starting at 40 to 100 percent charge, 3 chargers and 120 tasks, with set charge costs per move and per lift.

**Hidden checks:** The table shows each robot's battery level every 5 minutes, no value is at or below zero, and the charger log never has two robots on one charger at the same time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Never give a robot a task it cannot finish and still reach a charger afterwards, and report each task refused for that reason. | With 5 very long tasks added, the output lists each refused assignment with robot, task and the charge shortfall, and those tasks later go to a robot with enough charge or stay open. |
| If no robot runs flat | Queue robots fairly when all chargers are busy, with waiting cells that do not block the aisle. | With 10 robots and 1 charger the queue log serves robots in arrival order, the waiting cells listed are not aisle cells, and the clash checker reports 0. |
| Once charger queues work | Compare charging rules: charge only when low, top up whenever idle, or charge at planned quiet times, and print tasks completed under each. | A three-row table prints tasks completed and the lowest battery level seen under each of the three rules for the same seeded shift. |
| If the rules give different results | Make charging slower near full, and let a robot leave early with a partial charge when work is piling up. | The charge log shows a slower rate above 80 percent than below it, and with a backlog of 50 tasks at least one robot leaves a charger below 100 percent with the reason logged. |
| Once partial charging works | Handle a charger breaking down mid-shift and show the fleet coping with one less. | With charger 2 failing at minute 40, no robot is sent to it afterwards, no robot runs flat, and the completed task count is printed beside the no-failure run. |
| If a robot still strands itself in some run | Explain the chain of decisions that led there from the log and close the gap in the rule. | For a seeded run where a robot strands, the output prints the ordered decisions leading to it, and after the rule change a rerun of that seed plus 200 other seeds reports 0 stranded robots. |

### S6 — Blocked aisles and replanning (add)

**Turn-1 intent:** Things go wrong on the floor. Let me schedule events such as an aisle closed from minute 30 to minute 50 or a spill in one cell, and have the fleet replan around them as they happen.

**Fixtures:** A generated one-hour shift with 15 robots and 80 tasks on the sample floor, with an event file holding an aisle closure from minute 30 to 50 and a spill in one cell from minute 12.

**Hidden checks:** No robot position falls in a closed cell during its closed time in the run record, the clash checker reports 0, and every task is completed or listed as held.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Only replan robots whose routes actually pass through the blocked cells, and report how many were touched and how much time each lost. | The event report gives the number of robots replanned and the time lost by each, and the routes of all other robots are byte-identical to the run without the event. |
| If only affected robots change | Handle a robot that is already inside the aisle when it closes: back it out or hold it, without causing a clash. | A robot placed mid-aisle when it closes is logged as backed out or held, it never moves deeper into the closed cells, and the checker reports 0 clashes. |
| Once the trapped robot case works | Handle a robot that breaks down and becomes an obstacle itself, with its task handed to another robot. | When robot 7 breaks down at minute 20 its cell is treated as blocked from then on, its task shows up in another robot's log, and that task is completed. |
| If the broken robot case works | When a closure cuts a station off completely, hold its tasks, say so, and release them when the aisle reopens. | With a closure cutting off pick station 3, its tasks are listed as held with the reason, none is assigned during the closure, and all are released and completed after minute 50. |
| Once cut-off stations are handled | Add random small delays to robot moves with a seed, and keep the plan safe when a robot runs a few seconds late. | With seeded delays of up to 5 seconds per move across 100 seeds, the checker reports 0 clashes in every run and identical results for a repeated seed. |
| If replanning stalls the run when many events hit at once | Limit the replanning effort per event and report the worst reaction time. | With 20 events landing in the same minute the run finishes, and the output prints the effort limit and a worst reaction time below it. |

### S7 — Deadlock detection (add)

**Turn-1 intent:** I worry about the floor freezing. Detect when a group of robots is each waiting for a cell held by another in a circle, and report the robots and cells in the circle.

**Fixtures:** A generated snapshot of 4 robots around a shelf block where each waits for the cell held by the next, plus a second snapshot of 4 robots in a plain queue that is not a circle.

**Hidden checks:** For the first snapshot the output lists the 4 robots and 4 cells of the circle in order, and for the queue snapshot it reports no deadlock.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build three sample situations that deadlock under a naive rule: a four-way crossing, a one-lane aisle with a side pocket, and a ring around a shelf block. Show each being detected. | Three generated scenes (four-way crossing, one-lane aisle with side pocket, ring around a shelf block) each run under the naive rule and each prints a detection with the time step and the robots involved. |
| If all three are detected | Break a detected deadlock by choosing one robot to back off, picking the one that costs the least, and show the floor moving again. | After the break, the log names the robot chosen with its back-off cost beside the others' costs (it is the lowest), and all robots in each of the three scenes reach their goals. |
| Once deadlocks are broken | Tell a true deadlock apart from a slow queue that will clear by itself, and from robots that keep moving but never make progress. | Three labelled scenes print three different verdicts: true deadlock, slow queue that clears within the stated steps, and no-progress motion where positions change but distance to goal does not fall. |
| If the three cases are told apart | Prevent deadlocks ahead of time in one-lane aisles by reserving the whole aisle in one direction at a time. | With aisle reservation on, the reservation log never shows two directions granted for one aisle at overlapping times, and the one-lane scene finishes with no deadlock detected. |
| Once aisle reservation works | Run a stress test of 500 random seeded shifts with 60 robots and report how many had a deadlock, a stall, or a clash. | The stress run prints counts of deadlocks, stalls and clashes over 500 seeded shifts with 60 robots, and repeating it gives the same three numbers. |
| If the stress test finds a failure | Shrink the failing shift to the smallest floor and robot count that still fails, and fix the cause. | From a failing seed the output prints a reduced case with its floor size and robot count that still fails before the fix, and after the fix that case and the original seed both pass. |

### S8 — Priorities and deadlines (add)

**Turn-1 intent:** Some orders are urgent. Give tasks a priority and a due time, and plan so urgent work is done first and as few tasks as possible are late.

**Fixtures:** A generated two-hour shift with 12 robots and 150 tasks, 30 of them marked urgent, each with a due time from 5 to 40 minutes after release.

**Hidden checks:** The results show the average finish time of urgent tasks is earlier relative to release than that of normal tasks, and the late count is lower than with the same shift planned in plain arrival order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report for each late task how late it was and what held it up: waiting for a robot, travel, a queue at a station, or charging. | Each late task is listed with minutes late and a cause from the four kinds, and the time parts shown for it add up to its total time. |
| If lateness is explained | Let an urgent task take over a robot that is on its way to pick up a normal task, but never one that is already loaded. | The log shows at least one takeover with the robot, dropped task and urgent task, the dropped task is completed later, and no takeover involves a robot whose state was loaded. |
| Once takeover works | Stop low-priority tasks from waiting forever by raising their priority as they age, and show the longest wait before and after. | The longest wait of a low-priority task is printed before and after ageing, the second is smaller, and no task is left unfinished at shift end. |
| If no task starves | Give a high-priority robot the right of way at crossings and show its travel time against a normal robot on the same route. | Two robots sent along the same route through 3 busy crossings print their travel times, and the high-priority one has less waiting time. |
| Once right of way works | Before the shift, predict which tasks cannot make their due time whatever happens, and list them up front. | With 10 tasks whose due time is shorter than the bare travel time, exactly those 10 are listed before the shift starts and all 10 finish late in the run. |
| If the prediction is wrong for some task | Explain the difference between the predicted and the actual finish time and tighten the estimate. | For a task whose prediction was wrong the output prints predicted and actual finish with the gap split by cause, and after tightening the largest prediction error over the shift is smaller. |

### S9 — Throughput experiments (add)

**Turn-1 intent:** I need to answer sizing questions. Run the same eight-hour shift with different fleet sizes and print tasks per hour, average task time, the share of time robots spend idle, moving, waiting and charging.

**Fixtures:** A generated eight-hour shift of 3,000 tasks on the sample floor, run with fleet sizes of 5, 10, 20, 30 and 40 robots from one seed.

**Hidden checks:** A five-row table prints tasks per hour, average task time and four time shares per fleet size, the four shares in each row add up to 100 percent, and tasks per hour rises from 5 to 10 robots.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find the fleet size where adding robots stops helping because of congestion, and say which cells are the bottleneck. | The output names the fleet size after which tasks per hour gains less than 2 percent, and lists bottleneck cells that are among the highest wait totals in the run record. |
| If the bottleneck is named | Print a congestion table of the twenty busiest cells and the twenty longest waits, with the times they happened. | The congestion table has 20 busiest cells sorted by visits and 20 longest waits sorted by length, each with coordinates and times that can be found in the run record. |
| Once the congestion table prints | Compare floor layouts: the same tasks on two maps that differ by one cross aisle or a one-way rule, with the results side by side. | Two maps differing by one cross aisle are run on the same tasks and a side-by-side table prints the same measures for each with the difference per row. |
| If layouts can be compared | Repeat each setting over 20 seeds and report the average with a range, so I do not trust one lucky run. | Each setting prints average, lowest and highest over 20 seeds, the average lies between the two, and repeating the run gives the same numbers. |
| Once ranges are reported | Describe a whole experiment in a settings file (maps, fleet sizes, rules, seeds) and write a results table file for a spreadsheet. | One settings file with 2 maps, 3 fleet sizes, 2 rules and 5 seeds produces a table file with a header and 60 data rows that parses cleanly. |
| If the experiment set is slow | Run the settings on several processor cores and report the total time, with identical results to a single-core run. | The 60-setting run on 1 core and on 4 cores writes byte-identical table files, and both total times are printed with the 4-core time shorter. |

### S10 — Replay files and reports (add)

**Turn-1 intent:** Save a full record of a shift to a file: every robot's position at every step, each task's times, and every event. Reopen it and answer questions without running the shift again.

**Fixtures:** A generated 30-minute shift with 10 robots, 40 tasks and 2 blockage events, saved as a replay file.

**Hidden checks:** Reopening the file without running the planner prints the same task completion times and event list as the live run, and the record holds a position for all 10 robots at every step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the saved file reopens | Let me ask where every robot was at a given time, printed as a text map of the floor, and print the story of one robot or one task from start to finish. | A query for minute 12 prints a 60 by 40 text map with exactly 10 robot marks at the recorded cells, and the story of robot 3 and of task 17 list their steps in time order. |
| If queries work | Run the clash checker and the deadlock detector on a replay file, including one that was edited by hand to contain a clash. | The checker and detector report nothing on the clean replay, and on a copy edited to put robots 2 and 5 in one cell at step 400 they report that step, cell and pair. |
| Once the planted clash is found | Refuse a damaged or cut-off replay file with a clear message, and recover the part before the damage if I ask. | A replay cut off at 60 percent and one with a flipped byte are refused with a message giving the damage position, and with the recover option the steps before the damage are read and their count printed. |
| If damaged files are handled | Resume a shift from any point of a replay with different rules, to test what would have happened. | Resuming from minute 15 with the same rules reproduces the original ending exactly, and with a different charging rule gives a different but clash-free ending. |
| Once resume works | Write a shift report as text: totals, late tasks with causes, battery events, blockages, deadlocks and the busiest cells. | The report file has the six named sections, and its totals for tasks, late tasks and blockages equal counts taken from the replay file. |
| If the replay file for 100 robots over eight hours is huge | Store it compactly, report the size before and after, and keep queries fast. | A generated eight-hour, 100-robot replay prints size before and after compact storage with the second much smaller, and a position query returns the same answer from both files with its time printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
