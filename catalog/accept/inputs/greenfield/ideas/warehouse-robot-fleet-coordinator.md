# warehouse-robot-fleet-coordinator — Warehouse robot fleet coordinator

## Persona

Warehouse automation engineer who tries each feature on realistic floor layouts and task lists and reports what the planner printed.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake C++ executable named fleetplan with one CTest smoke test: `fleetplan selfcheck` loads a built-in open floor of 5 by 5 cells and prints its cell count of 25 and the shortest route between opposite corners, which must be 8 steps. Use only the C++ standard library, with no network access. Generated floors, task lists, event files, replay files and timing data go in scratch/, which is not kept in the repository; the few small floors that tests rely on live in tests/data/.

## Product thinking

I am a warehouse automation engineer and I need a planner I can run at my desk that routes a fleet of floor robots through a grid of aisles without collisions. One robot is easy; fifty robots sharing narrow one-lane aisles is not: they block each other, swap-through moves must be forbidden, batteries run down, aisles get closed mid-shift, and a bad plan can freeze the whole floor in a deadlock. The product needs a floor map and task format, single and multi-robot route planning, task assignment, charging, replanning around blockages, deadlock handling, priorities with deadlines, throughput experiments, and replay files with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Floor map and tasks** (add) | I'm writing a planner in C++ called fleetplan that routes a fleet of warehouse floor robots through a grid of aisles without collisions. To begin, let me describe a warehouse floor in a text file: a grid with shelves, open aisles, pick stations, drop stations and charging spots, plus a list of tasks that each say pick up here and deliver there. Load it, check it, and print a summary. Make a sample floor of about 60 by 40 cells. | The summary prints 60 by 40, counts of each cell kind that add up to 2,400, the 13 stations by name and 50 tasks, and a check line saying the file is valid. | A generated floor file of 60 by 40 cells with 8 shelf blocks, 6 pick stations, 4 drop stations and 3 charging spots, plus a task list of 50 pick-and-deliver tasks. | See S1 | None new |
| 2 | **Single-robot routing** (add) | Route one robot. Given a start cell and a goal cell, find the shortest path through the aisles and print the steps and the total time. | Each route prints its steps and total time; every step moves to a neighbouring open cell, and the step count equals the shortest distance found by a plain breadth-first count. | The 60 by 40 sample floor with 20 generated start and goal cell pairs, including one pair in the same aisle and one pair on opposite corners. | See S2 | None new |
| 3 | **Multi-robot conflict avoidance** (add) | Now many robots at once. Plan routes for 20 robots so no two are ever in the same cell at the same time and no two swap places head-on, and print a check that proves it. | The plan lists a timed route for all 20 robots reaching their goals, and the printed proof line reports 0 same-cell clashes and 0 head-on swaps over every time step. | The 60 by 40 sample floor with 20 robots at generated start cells and 20 distinct goal cells from a seed, several of them forcing routes through the same cross aisle. | See S3 | None new |
| 4 | **Task assignment with priorities and deadlines** (add) | Decide which robot does which task. Given the fleet's positions and the open tasks, hand out the tasks so the total travel is small, and print who got what and why. Later in this session some orders become urgent and get due times, so the hand-out has to respect those as well. | The output lists each task with its robot, the travel distance and the reason, each robot and task appears once, and on the 3 by 3 case the total equals the best of the 6 possible pairings. | A generated snapshot of 12 idle robots at scattered cells and 12 open tasks on the 60 by 40 floor, plus a tiny 3-robot, 3-task case small enough to solve by hand. | See S4 | None new |
| 5 | **Hardening the planner and the hand-out** (reliability) | A planner that is wrong once can freeze a real floor, so before adding batteries and breakdowns go looking for faults yourself in map loading, routing, multi-robot planning and assignment, and fix what you find, each fix with a test that would have caught it. Begin with awkward setups: a floor one cell wide, a floor of a single cell, no stations at all, a robot starting on a shelf, two robots given the same start, a goal equal to the start, more robots than free cells, a task whose pick and drop are the same station, release times out of order or negative. Tell me what you found. | Each of the 40 setups gives a plan that the separate checker passes or a one-line refusal naming the cause, none hangs or ends abnormally, the reply lists every fault found beside the test added for it, and the whole test suite passes. | A generated folder scratch/awkward/ of at least 40 awkward floor, fleet and task setups, each with a one-line note of the expected outcome (a valid plan, or a refusal naming the cause). | See S5 | None new |
| 6 | **Charging and battery limits** (add) | Robots have batteries. Each move and each lift uses charge; a robot must get to a charger before it runs flat, and chargers hold one robot at a time. Run a shift and show the battery level of each robot over time as a table. | The table shows each robot's battery level every 5 minutes, no value is at or below zero, and the charger log never has two robots on one charger at the same time. | A generated two-hour shift on the sample floor with 10 robots starting at 40 to 100 percent charge, 3 chargers and 120 tasks, with set charge costs per move and per lift. | See S6 | None new |
| 7 | **Blockages, replanning and deadlocks** (add) | Things go wrong on the floor. Let me schedule events such as an aisle closed from minute 30 to minute 50 or a spill in one cell, and have the fleet replan around them as they happen. My other worry is the floor freezing, so this session should also get to detecting and breaking deadlocks. | No robot position falls in a closed cell during its closed time in the run record, the clash checker reports 0, and every task is completed or listed as held. | A generated one-hour shift with 15 robots and 80 tasks on the sample floor, with an event file holding an aisle closure from minute 30 to 50 and a spill in one cell from minute 12. | See S7 | None new |
| 8 | **Tidying the code that runs a shift** (refactor) | The code that runs a shift has grown by piling things on: assignment, charging, closures, breakdowns, deadlock breaking and delays each reach into the main loop and into one another's data. Before I ask for replay files, turn this into one shift engine that steps through timed events in a fixed order, with each rule as its own part and every decision passing through one record of what happened. Afterwards, saving a full record of a shift should amount to writing that list out, and adding a rule should touch one part. Nothing the planner prints may change. | The same 30 runs give byte-identical logs and tables after the tidy-up, the whole test suite passes, the notes on how the program is organised are brought up to date, and the reply shows the fixed order in which the engine handles events that fall at the same time. | 30 saved runs in scratch/before/: 10 seeded shifts, each run plain, with an event file, and with a charger failure, with the full printed log and final tables captured before the tidy-up starts. | See S8 | None new |
| 9 | **Replay files, reports and throughput experiments** (add) | Save a full record of a shift to a file: every robot's position at every step, each task's times, and every event. Reopen it and answer questions without running the shift again. With records and reports in place I also want to answer sizing questions by running the same shift with different fleets. | Reopening the file without running the planner prints the same task completion times and event list as the live run, and the record holds a position for all 10 robots at every step. | A generated 30-minute shift with 10 robots, 40 tasks and 2 blockage events, saved as a replay file. | See S9 | None new |
| 10 | **Speed pass on long shifts and large fleets** (optimise) | The experiments now run many long shifts, so it is time for a proper speed pass. Measure before changing anything: an eight-hour shift on a 300 by 200 floor with 100 robots and 20,000 tasks, with the time split between route search, reservation lookups, assignment, deadlock checks and writing the record, plus peak memory. Tell me where it goes, make it faster, and report before and after numbers with the replay file unchanged. | The reply gives the breakdown of where the time went, the run time and peak memory before and after with both lower, and the replay file and shift report are byte-identical to the saved ones. | A generated 300 by 200 floor with 100 robots, 20,000 tasks over eight hours and an event file of 20 closures in scratch/speed/, with the replay file and shift report saved before the pass. | See S10 | None new |

## Session plans

### S1 — Floor map and tasks (add)

**Turn-1 intent:** I'm writing a planner in C++ called fleetplan that routes a fleet of warehouse floor robots through a grid of aisles without collisions. To begin, let me describe a warehouse floor in a text file: a grid with shelves, open aisles, pick stations, drop stations and charging spots, plus a list of tasks that each say pick up here and deliver there. Load it, check it, and print a summary. Make a sample floor of about 60 by 40 cells.

**Fixtures:** A generated floor file of 60 by 40 cells with 8 shelf blocks, 6 pick stations, 4 drop stations and 3 charging spots, plus a task list of 50 pick-and-deliver tasks.

**Hidden checks:** The summary prints 60 by 40, counts of each cell kind that add up to 2,400, the 13 stations by name and 50 tasks, and a check line saying the file is valid.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report mistakes in a map file with the row and column: uneven rows, unknown symbols, a station walled in by shelves, a task that names a station that does not exist. | Four broken copies (a short row, a symbol '?', a station ringed by shelves, a task naming station P99) each give a message with the row and column or task line, and a failure exit code. |
| With bad map files explained | Add one-way aisles and cells with a slower speed limit, and print the map back as text with those shown. | A floor with 5 one-way aisles and 30 slow cells loads, and the map printed back is identical to the input file character for character. |
| Now that one-way aisles load | Check that every station can be reached from every other station given the one-way rules, and list the pairs that cannot. | On a floor where one one-way aisle is reversed on purpose the check lists the station pairs that cannot reach each other, and on the sample floor it lists none. |
| Given a reachability report | Make a generator that builds a realistic floor from a few numbers (aisle count, shelf block length, cross aisles, stations per side) and a task list of a chosen size with a seed. | The generator with the same numbers and seed writes identical floor and task files twice, the floor passes the loader's checks, and the task count equals the number asked for. |
| As soon as the generator repeats itself for a seed | Give tasks a release time so they arrive through the shift, and print how many are open in each ten-minute window. | For 200 tasks released over 8 hours the table has 48 ten-minute rows, and the open counts match a recount from the release times in the task file. |
| Should a large floor be slow to load | Load a 300 by 200 floor with 20,000 tasks and report the time and memory. | A generated 300 by 200 floor with 20,000 tasks loads with time and peak memory printed, and the summary counts equal the generator's own totals. |

### S2 — Single-robot routing (add)

**Turn-1 intent:** Route one robot. Given a start cell and a goal cell, find the shortest path through the aisles and print the steps and the total time.

**Fixtures:** The 60 by 40 sample floor with 20 generated start and goal cell pairs, including one pair in the same aisle and one pair on opposite corners.

**Hidden checks:** Each route prints its steps and total time; every step moves to a neighbouring open cell, and the step count equals the shortest distance found by a plain breadth-first count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make turning cost time, so a path with fewer turns can beat a slightly shorter zig-zag, and show an example where the choice changes. | For one chosen pair the output shows both candidate routes with step count, turn count and total time, and the chosen route has fewer turns and a lower total time despite more steps. |
| With turns counted | Respect one-way aisles and slow cells in the route, and report clearly when no route exists and which rule cut it off. | No printed route enters a one-way aisle against its direction, slow cells add their extra time to the total, and a walled-off goal gives a no-route message naming the one-way rule or closure that cut it off. |
| When no-route cases are explained | Route a whole task: go from the current place to the pick station, wait for loading, go to the drop station, wait for unloading, with the time for each leg. | A full task route prints four legs and two waits with their times, and the total equals the sum of the six parts. |
| Provided the full task route adds up | Let a robot wait in place and add time as a dimension, so it can plan around a cell that is reserved by something else during given time windows. | With a cell reserved from second 10 to second 20 on the shortest route, the planned route either waits or goes around, and no step occupies that cell during the window. |
| Now that timed reservations are respected | Precompute distances from every station so repeated queries are instant, and show the results match the direct search. | For 500 random station-to-cell queries the precomputed distance equals the direct search every time, and the printed lookup time is far smaller than the search time. |
| In case routing on the large floor is slow | Speed up the search and report routes per second for 10,000 random start and goal pairs. | The benchmark prints routes per second for 10,000 seeded pairs on the 300 by 200 floor before and after, and total route cost summed over all pairs is equal in both. |

### S3 — Multi-robot conflict avoidance (add)

**Turn-1 intent:** Now many robots at once. Plan routes for 20 robots so no two are ever in the same cell at the same time and no two swap places head-on, and print a check that proves it.

**Fixtures:** The 60 by 40 sample floor with 20 robots at generated start cells and 20 distinct goal cells from a seed, several of them forcing routes through the same cross aisle.

**Hidden checks:** The plan lists a timed route for all 20 robots reaching their goals, and the printed proof line reports 0 same-cell clashes and 0 head-on swaps over every time step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Write a separate checker that takes any set of timed routes and lists every clash with time, cell and the two robots, and run it on the plan. | The separate checker reports 0 clashes on the plan, and on a copy edited so two robots share a cell at second 15 it lists that time, cell and both robot names. |
| With the separate checker finding no clashes | Compare two methods: planning robots one after another in order with reservations, and a method that finds clashes and resolves them by adding rules to the pair involved. Print total time and planning effort for both. | A two-row table prints total time and planning effort (nodes expanded or seconds) for each method, and both plans pass the checker. |
| Having seen both methods run | Show a narrow one-lane aisle where two robots meet head-on, and how each method resolves it. | On a generated 1 by 12 aisle with a side pocket and two robots facing each other, each method's plan shows one robot waiting or stepping aside, both reach their goals, and the checker reports 0 clashes. |
| Assuming the corridor case is solved | Handle robots that have finished: they must not sit on their goal cell blocking others, so send them to a parking spot. | After finishing, every robot's last position is a parking cell rather than its goal, and a second wave of tasks to the same goal cells plans without a no-route failure. |
| Now that finished robots park out of the way | Plan in rolling time windows so the plan is extended as the shift goes on instead of all at once, and show there are still no clashes at the window joins. | A shift planned in 60-second windows passes the checker over the whole run, with the output listing each window join and 0 clashes at each. |
| Should 100 robots take long to plan | Speed it up and report planning time for 25, 50 and 100 robots on the sample floor. | A table prints planning time for 25, 50 and 100 robots before and after the speed-up, and all three plans pass the checker. |

### S4 — Task assignment with priorities and deadlines (add)

**Turn-1 intent:** Decide which robot does which task. Given the fleet's positions and the open tasks, hand out the tasks so the total travel is small, and print who got what and why. Later in this session some orders become urgent and get due times, so the hand-out has to respect those as well.

**Fixtures:** A generated snapshot of 12 idle robots at scattered cells and 12 open tasks on the 60 by 40 floor, plus a tiny 3-robot, 3-task case small enough to solve by hand.

**Hidden checks:** The output lists each task with its robot, the travel distance and the reason, each robot and task appears once, and on the 3 by 3 case the total equals the best of the 6 possible pairings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Compare giving each task to the nearest free robot with solving the best overall pairing of robots to tasks, and print the travel totals for both. | Both totals are printed for a case built so nearest-first is worse, and the best-pairing total is lower and equal to a brute-force answer on an 8 by 8 case. |
| With the best pairing beating nearest-first on some case | Let each robot hold a short queue of upcoming tasks, ordered to cut empty travel between a drop and the next pick. | With 40 tasks each robot's queue is printed in order, and total empty travel is lower than the same tasks in arrival order. |
| Now that task queues work | Handle tasks arriving during the shift: reassign queued tasks that have not started when a better robot becomes free, and report each change. | When 10 tasks arrive mid-shift the log lists each reassignment with task, old robot, new robot and saving, and no task that had already started is moved. |
| Next, with reassignment in place | Some orders are urgent. Give tasks a priority and a due time, and plan so urgent work is done first and as few tasks as possible are late. Use a generated two-hour shift with 12 robots and 150 tasks, 30 of them marked urgent, each with a due time from 5 to 40 minutes after release. | The results show the average finish time of urgent tasks is earlier relative to release than that of normal tasks, and the late count is lower than with the same shift planned in plain arrival order. |
| Given fewer late tasks than plain arrival order | Report for each late task how late it was and what held it up: waiting for a robot, travel, a queue at a station, or charging. | Each late task is listed with minutes late and a cause from the four kinds, and the time parts shown for it add up to its total time. |
| When lateness is explained | Let an urgent task take over a robot that is on its way to pick up a normal task, but never one that is already loaded. | The log shows at least one takeover with the robot, dropped task and urgent task, the dropped task is completed later, and no takeover involves a robot whose state was loaded. |

### S5 — Hardening the planner and the hand-out (reliability)

**Turn-1 intent:** A planner that is wrong once can freeze a real floor, so before adding batteries and breakdowns go looking for faults yourself in map loading, routing, multi-robot planning and assignment, and fix what you find, each fix with a test that would have caught it. Begin with awkward setups: a floor one cell wide, a floor of a single cell, no stations at all, a robot starting on a shelf, two robots given the same start, a goal equal to the start, more robots than free cells, a task whose pick and drop are the same station, release times out of order or negative. Tell me what you found.

**Fixtures:** A generated folder scratch/awkward/ of at least 40 awkward floor, fleet and task setups, each with a one-line note of the expected outcome (a valid plan, or a refusal naming the cause).

**Hidden checks:** Each of the 40 setups gives a plan that the separate checker passes or a one-line refusal naming the cause, none hangs or ends abnormally, the reply lists every fault found beside the test added for it, and the whole test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the awkward-setup round is reported | Compare the multi-robot planner against an independent way of getting the answer: on tiny floors, try every joint move of two or three robots by brute force to find the true shortest total time. Keep the brute-force solver in the tests only. | On 300 seeded floors of up to 4 by 4 cells with 2 or 3 robots, the clash-resolving method's total time equals the brute-force best every time, the one-after-another method is never better than it, and the solver agrees with the planner on which cases have no plan. |
| With the planner matching brute force on tiny floors | The checker is what I trust, so test the checker. Plant every kind of fault you can think of into otherwise good plans (same cell, head-on swap, a step through a shelf, a jump of two cells, a move against a one-way aisle, a move before the task was released, a robot that vanishes at a window join) and make sure each is caught. Add any rule the checker was missing. | A table of at least 10 planted fault kinds shows each one reported with time, cell and robot, the reply names any rule that had to be added, and a clean plan still reports nothing. |
| Next, at a size well beyond the sample floor | Run a 300 by 200 floor with 200 robots and 20,000 tasks from start to finish. It must complete, pass the checker, and keep memory under a bound you state beforehand. | The large run prints its time and peak memory under the stated bound, the checker reports 0 clashes, and completed plus open tasks equals 20,000. |
| Should any plan be able to run without end | Give every planning call an effort limit so a crowded floor produces a clear no-plan answer instead of a hang, then run 1,000 seeded small floors packed with robots. | Over 1,000 seeded crowded floors every case ends within the stated limit with either a plan that passes the checker or a no-plan message, and the three counts (planned, no plan, limit reached) are printed and add up to 1,000. |
| Given plans that pass on every seed | Make sure the same input always gives the same plan: nothing may depend on the order things come out of an unordered container or on leftover state between runs. | Planning the same 50 seeded cases five times each, in one process and in fresh processes, gives byte-identical plan files; any cause of differences found is listed with its fix. |
| Before batteries arrive, provided the fault list has stopped growing | Check the task bookkeeping under churn: with tasks arriving mid-shift, reassignment and urgent takeovers all active, no task may be lost, done twice, or held by two robots at once. Write a seeded tester for it. | Across 500 seeded shifts the tester reports that every task ends as exactly one of done or open, no task has two finish times, started tasks never change robot, and the totals equal the task file counts; a shorter run is in the test suite. |

### S6 — Charging and battery limits (add)

**Turn-1 intent:** Robots have batteries. Each move and each lift uses charge; a robot must get to a charger before it runs flat, and chargers hold one robot at a time. Run a shift and show the battery level of each robot over time as a table.

**Fixtures:** A generated two-hour shift on the sample floor with 10 robots starting at 40 to 100 percent charge, 3 chargers and 120 tasks, with set charge costs per move and per lift.

**Hidden checks:** The table shows each robot's battery level every 5 minutes, no value is at or below zero, and the charger log never has two robots on one charger at the same time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Never give a robot a task it cannot finish and still reach a charger afterwards, and report each task refused for that reason. | With 5 very long tasks added, the output lists each refused assignment with robot, task and the charge shortfall, and those tasks later go to a robot with enough charge or stay open. |
| With no robot running flat | Queue robots fairly when all chargers are busy, with waiting cells that do not block the aisle. | With 10 robots and 1 charger the queue log serves robots in arrival order, the waiting cells listed are not aisle cells, and the clash checker reports 0. |
| Now that charger queues work | Compare charging rules: charge only when low, top up whenever idle, or charge at planned quiet times, and print tasks completed under each. | A three-row table prints tasks completed and the lowest battery level seen under each of the three rules for the same seeded shift. |
| Where the three rules give different results | Make charging slower near full, and let a robot leave early with a partial charge when work is piling up. | The charge log shows a slower rate above 80 percent than below it, and with a backlog of 50 tasks at least one robot leaves a charger below 100 percent with the reason logged. |
| As soon as partial charging works | Handle a charger breaking down mid-shift and show the fleet coping with one less. | With charger 2 failing at minute 40, no robot is sent to it afterwards, no robot runs flat, and the completed task count is printed beside the no-failure run. |
| Whenever a seeded run still strands a robot | Explain the chain of decisions that led there from the log and close the gap in the rule. | For a seeded run where a robot strands, the output prints the ordered decisions leading to it, and after the rule change a rerun of that seed plus 200 other seeds reports 0 stranded robots. |

### S7 — Blockages, replanning and deadlocks (add)

**Turn-1 intent:** Things go wrong on the floor. Let me schedule events such as an aisle closed from minute 30 to minute 50 or a spill in one cell, and have the fleet replan around them as they happen. My other worry is the floor freezing, so this session should also get to detecting and breaking deadlocks.

**Fixtures:** A generated one-hour shift with 15 robots and 80 tasks on the sample floor, with an event file holding an aisle closure from minute 30 to 50 and a spill in one cell from minute 12.

**Hidden checks:** No robot position falls in a closed cell during its closed time in the run record, the clash checker reports 0, and every task is completed or listed as held.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Only replan robots whose routes actually pass through the blocked cells, and report how many were touched and how much time each lost. | The event report gives the number of robots replanned and the time lost by each, and the routes of all other robots are byte-identical to the run without the event. |
| With only the affected robots changing | Handle a robot that is already inside the aisle when it closes: back it out or hold it, without causing a clash. | A robot placed mid-aisle when it closes is logged as backed out or held, it never moves deeper into the closed cells, and the checker reports 0 clashes. |
| Now that the trapped robot case works | Handle a robot that breaks down and becomes an obstacle itself, with its task handed to another robot. | When robot 7 breaks down at minute 20 its cell is treated as blocked from then on, its task shows up in another robot's log, and that task is completed. |
| Next, with breakdowns handled | I worry about the floor freezing. Detect when a group of robots is each waiting for a cell held by another in a circle, and report the robots and cells in the circle. Use a generated snapshot of 4 robots around a shelf block where each waits for the cell held by the next, plus a second snapshot of 4 robots in a plain queue that is not a circle. | For the first snapshot the output lists the 4 robots and 4 cells of the circle in order, and for the queue snapshot it reports no deadlock. |
| Given a circle reported with its robots and cells | Break a detected deadlock by choosing one robot to back off, picking the one that costs the least, and show the floor moving again. | After the break, the log names the robot chosen with its back-off cost beside the others' costs (it is the lowest), and all robots in each of the three scenes reach their goals. |
| When a detected deadlock gets broken at the lowest cost | Prevent deadlocks ahead of time in one-lane aisles by reserving the whole aisle in one direction at a time. | With aisle reservation on, the reservation log never shows two directions granted for one aisle at overlapping times, and the one-lane scene finishes with no deadlock detected. |

### S8 — Tidying the code that runs a shift (refactor)

**Turn-1 intent:** The code that runs a shift has grown by piling things on: assignment, charging, closures, breakdowns, deadlock breaking and delays each reach into the main loop and into one another's data. Before I ask for replay files, turn this into one shift engine that steps through timed events in a fixed order, with each rule as its own part and every decision passing through one record of what happened. Afterwards, saving a full record of a shift should amount to writing that list out, and adding a rule should touch one part. Nothing the planner prints may change.

**Fixtures:** 30 saved runs in scratch/before/: 10 seeded shifts, each run plain, with an event file, and with a charger failure, with the full printed log and final tables captured before the tidy-up starts.

**Hidden checks:** The same 30 runs give byte-identical logs and tables after the tidy-up, the whole test suite passes, the notes on how the program is organised are brought up to date, and the reply shows the fixed order in which the engine handles events that fall at the same time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 30 saved runs match | Timed reservations are kept separately by the single-robot planner, the multi-robot planner, the aisle reservations and the charger queues. Give them one reservation component with one way to ask who holds a cell when. | The reply names the places that kept reservations before and the one that does now, the clash checker reports 0 on all 30 runs, and their outputs are still byte-identical. |
| With one reservation component | Charging rules, assignment methods and planning methods are switched by flags scattered through the code. Make each a named choice registered in one place and picked from the settings. | A list command prints every named choice by kind, an unknown name is refused with the valid names shown, and the saved runs are unchanged. |
| Now that rules are chosen by name | Log lines are put together in dozens of places. Have every part report what happened as one kind of event record, and word the log lines from those records in one place. | All 30 saved logs are byte-identical, a test shows that every kind of event record has a log wording, and the notes say where a new kind of event is added. |
| Where seconds, steps and minutes are mixed | Times are plain numbers that mean seconds in some places, steps in others and minutes in the files. Introduce one time type with conversions in one place, without changing any printed value. | The saved runs are unchanged, the conversions have their own tests including rounding at window joins, and a listing in the reply shows no bare time arithmetic left outside that one place. |
| Given an engine with separate parts | The tests each build their floors and fleets by hand. Give them shared builders for the common scenes (corridor with pocket, four-way crossing, ring around a block, small station floor) so scene tests become short. | The test count is the same or higher and all pass, the four scene builders are used by at least 20 tests between them, and the reply gives the number of test lines before and after. |
| Before replay files, provided nothing observable changed | Split the source files that have grown too long and rewrite the notes on how the program is organised: each part, what it owns, and which parts it may call. | No source file is longer than 600 lines, the build and suite pass, the 30 saved runs match, and the notes list each part with a one-line purpose. |

### S9 — Replay files, reports and throughput experiments (add)

**Turn-1 intent:** Save a full record of a shift to a file: every robot's position at every step, each task's times, and every event. Reopen it and answer questions without running the shift again. With records and reports in place I also want to answer sizing questions by running the same shift with different fleets.

**Fixtures:** A generated 30-minute shift with 10 robots, 40 tasks and 2 blockage events, saved as a replay file.

**Hidden checks:** Reopening the file without running the planner prints the same task completion times and event list as the live run, and the record holds a position for all 10 robots at every step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| As soon as the saved file reopens | Let me ask where every robot was at a given time, printed as a text map of the floor, and print the story of one robot or one task from start to finish. | A query for minute 12 prints a 60 by 40 text map with exactly 10 robot marks at the recorded cells, and the story of robot 3 and of task 17 list their steps in time order. |
| With queries answered from the file alone | Refuse a damaged or cut-off replay file with a clear message, and recover the part before the damage if I ask. | A replay cut off at 60 percent and one with a flipped byte are refused with a message giving the damage position, and with the recover option the steps before the damage are read and their count printed. |
| Now that damaged files are handled | Write a shift report as text: totals, late tasks with causes, battery events, blockages, deadlocks and the busiest cells. | The report file has the six named sections, and its totals for tasks, late tasks and blockages equal counts taken from the replay file. |
| Next, with shift reports written | I need to answer sizing questions. Run the same eight-hour shift with different fleet sizes and print tasks per hour, average task time, the share of time robots spend idle, moving, waiting and charging. Use a generated eight-hour shift of 3,000 tasks on the sample floor with fleet sizes of 5, 10, 20, 30 and 40 robots from one seed. | A five-row table prints tasks per hour, average task time and four time shares per fleet size, the four shares in each row add up to 100 percent, and tasks per hour rises from 5 to 10 robots. |
| Given the five-row sizing table | Find the fleet size where adding robots stops helping because of congestion, and say which cells are the bottleneck. | The output names the fleet size after which tasks per hour gains less than 2 percent, and lists bottleneck cells that are among the highest wait totals in the run record. |
| When the bottleneck is named | Describe a whole experiment in a settings file (maps, fleet sizes, rules, seeds) and write a results table file for a spreadsheet. | One settings file with 2 maps, 3 fleet sizes, 2 rules and 5 seeds produces a table file with a header and 60 data rows that parses cleanly. |

### S10 — Speed pass on long shifts and large fleets (optimise)

**Turn-1 intent:** The experiments now run many long shifts, so it is time for a proper speed pass. Measure before changing anything: an eight-hour shift on a 300 by 200 floor with 100 robots and 20,000 tasks, with the time split between route search, reservation lookups, assignment, deadlock checks and writing the record, plus peak memory. Tell me where it goes, make it faster, and report before and after numbers with the replay file unchanged.

**Fixtures:** A generated 300 by 200 floor with 100 robots, 20,000 tasks over eight hours and an event file of 20 closures in scratch/speed/, with the replay file and shift report saved before the pass.

**Hidden checks:** The reply gives the breakdown of where the time went, the run time and peak memory before and after with both lower, and the replay file and shift report are byte-identical to the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Look at how reservations are stored and looked up, since every search step asks about them. Report lookups per second and the memory they take before and after a better layout. | Reservation lookups per second and reservation memory are printed before and after with both improved, and the replay file is byte-identical. |
| With reservation lookups cheaper | The deadlock detector runs far more often than anything changes. Run it only when a robot starts waiting, and count detector runs before and after. | The count of detector runs for the shift drops by at least ten times, the list of detected deadlocks with times and robots is identical, and the time saved is printed. |
| Next, for the experiment sets | Runs on the same map repeat the same distance work. Share the precomputed distance tables between runs on one map and time the 60-setting experiment before and after. | The 60-setting experiment prints total time before and after with the second lower, the number of distance tables built drops to one per map, and the table file is byte-identical. |
| Should the full record still be held in memory until the end | Write the replay record out as the shift goes instead of keeping it all, and report peak memory for the eight-hour, 100-robot run before and after. | Peak memory is printed before and after with the second at least three times lower, and the replay file is byte-identical to the one written the old way. |
| Given a faster 100-robot shift | Print how planning time grows for 25, 50, 100 and 200 robots on the same floor, and fix whatever grows much faster than the fleet does. | The table shows four rows of fleet size, planning time and time per robot, the reply names what was growing too fast, and after the fix the 200-robot time per robot is within three times the 25-robot figure with all plans passing the checker. |
| Before closing, provided every output still matches | Add a timing command that runs a fixed seeded shift and prints the time of each part with a checksum of the replay, so a later slowdown or a changed result gets noticed. | The timing command prints one line per part and a replay checksum equal to the one in a saved file, and a test fails when the checksum differs. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
