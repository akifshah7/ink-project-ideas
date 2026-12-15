# traffic-microsimulation — Traffic microsimulation

## Persona

Transport planner who tests each feature on a realistic invented network and reports the travel times and queues that came out.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C++ executable called `trafficsim` with one CTest smoke test; the smoke check builds a two-junction, one-section road in memory and prints its junction count, section count and total lane length. Use only the C++ standard library, no outside packages and no network. Generated towns, trip tables, logs and timing files go in scratch/, which is not kept in the repository, and the few small hand-written networks the tests need live in tests/data/.

## Product thinking

I am a transport planner and I need a simulator on my own machine that moves individual vehicles through an invented town's road network. The hard parts are that drivers react to the car ahead with a delay, queues spill back through junctions and block each other, lane changes and signals interact, and results swing from run to run unless randomness is handled with care. The product needs a network file layout, driving and lane-change behaviour, signals and priority rules, demand and route choice, incidents, buses, signal timing search, scenario comparison and calibration against counts.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Road network format** (add) | The plan is to build trafficsim, a traffic microsimulation in C++ that moves individual vehicles through an invented town's road network. To start, give me a text file layout for a road network: junctions, road sections with lanes, lengths and speed limits, and which turns are allowed. Make up a town of a few hundred sections and load it. | Loading the file prints counts of 120 junctions and 340 sections with total lane length, and writing the loaded network back out gives the same file. | A generated town network file with 120 junctions and 340 road sections, each with 1 to 3 lanes, a length, a speed limit and a list of allowed turns. | See S1 | None new |
| 2 | **Driving and lane changes** (add) | Put vehicles on a single long road and make each driver adjust speed to the vehicle ahead, with safe gaps, comfortable braking and a reaction delay. Then, on roads with several lanes, let drivers change lane to go faster or to reach their turn, without cutting anyone up. | After 300 simulated seconds on the single road every gap printed is positive and all followers have settled to the leader's speed within a small tolerance. On the three-lane road the run log shows a non-zero count of lane changes, no vehicle pair ever overlaps in the same lane, and average speed is higher than the same run with lane changes switched off. | A generated straight road of 10 km with 50 vehicles placed at 40 m spacing behind a leader driving at a steady 20 metres per second. Plus a generated three-lane road of 5 km carrying 600 seeded vehicles with wished speeds between 20 and 35 metres per second. | See S2 | None new |
| 3 | **Signals and priority rules** (add) | Add traffic lights with fixed stage plans, and give-way and stop rules at junctions without lights. | The event log shows no vehicle crossing a stop line on red, and no minor-road vehicle entering while a major-road vehicle is within the set gap. | A generated four-arm junction with a two-stage light plan of 60 seconds, and a second junction with give-way signs on the minor road, each fed 800 vehicles an hour. | See S3 | None new |
| 4 | **One simulation loop for the whole network** (refactor) | The single road, the ring, the lane-change road and the junction tests have each grown their own stepping loop, their own vehicle record and their own log lines. Before I feed a whole town with trips, tidy that into one simulation loop that runs any network from the network file, with driving, lane changes, signals and priority rules as parts it calls in a fixed order. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date. | The same 40 saved samples give byte-identical logs and summaries before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one loop and the order in which it calls each part. | A set of 40 seeded sample runs covering every feature so far (straight road, braking line, ring, three-lane road, lane drop, signalled junction, give-way junction, roundabout, corridor), with their logs and summaries saved to scratch/ before the tidy-up. | See S4 | None new |
| 5 | **Demand and routing** (add) | Feed the network with trips: a table of how many vehicles go from each zone to each zone per hour, changing through the day, and let each driver pick a route. | The count of vehicles released per zone pair per hour equals the table entry, and every vehicle's logged route ends at its destination zone. | A generated trip table of 8 zones by 8 zones for each of 24 hours, totalling about 12,000 trips, on the 340-section town. | See S5 | None new |
| 6 | **Speed and memory on a full day** (optimise) | A full day on the big town is now the heavy job. Measure first: run 100,000 trips over 24 hours on the 5,000-section grid town, tell me how long it takes, how much memory it peaks at and where the time goes, then make it faster. Report the numbers before and after, and show the results have not changed. | The reply gives a breakdown of where the time went, run time and peak memory before and after, and a comparison showing the summary and the per-vehicle trip file are byte-identical to the ones saved before the change. | The generated 5,000-section grid town with a seeded 40-zone trip table of 100,000 trips over 24 hours, with the summary and the per-vehicle trip file saved to scratch/ before any change. | See S6 | None new |
| 7 | **Incidents, closures and buses** (add) | Let me block a lane or shut a road for part of the day and see how far the trouble spreads. Then add buses that follow fixed lines and timetables, stop to pick people up, and get caught in the same traffic, incidents included. | Compared with a run with no incidents on the same seed, travel time on the affected sections rises during the incident hours and the output lists every section whose mean speed fell by more than a set share. The log shows every bus visiting all 12 stops in order, and bus travel times are longer in the peak hours than at night. | A generated incident file that blocks one lane of a two-lane main road from 08:00 to 08:45 and shuts a side road from 12:00 to 14:00, on the town with a 12,000-trip day. Plus a generated bus line of 12 stops along the main road with a bus every 10 minutes from 06:00 to 22:00, running in the same traffic. | See S7 | None new |
| 8 | **Hardening files, long runs and repeatability** (reliability) | There is a lot in here now, and I am about to lean on it to search signal timings and compare options. Go looking for faults yourself across everything so far: every input file, long and crowded runs, runs that are stopped partway, and results that should agree with a simple independent calculation. Fix what you find, each fix with a test that would have caught it, and tell me what you found. | The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, and no run ends with a crash or with vehicles unaccounted for. | Generated copies of every kind of input file (network, signal plans, trip table, incidents, bus lines and timetable), each damaged on purpose in many ways and kept in scratch/. Plus a set of tiny networks whose answers can be worked out by hand, and one overloaded town with three times the normal demand. | See S8 | None new |
| 9 | **Signal timing optimisation** (add) | Find better signal timings for me: green splits, cycle lengths and offsets that cut total delay. | The tool prints total delay under the starting plans and under its proposed plans on the same seeds, and the proposed figure is lower. | A generated corridor of five signalled junctions with fixed 90-second plans and measured arrivals of 400 to 1,200 vehicles an hour on each arm. | See S9 | None new |
| 10 | **Scenario comparison and calibration** (add) | I want to compare options fairly: today's network against a new link, a closed road or a new signal plan, using the same demand and the same random seeds. And before anyone trusts those comparisons, the driver behaviour should be tuned so the simulation matches counts and travel times measured on the street; make up a believable survey for the invented town to tune against. | The comparison table has one row per option with mean travel time and delay on the same seeds, and the base row equals a plain run of the base network. | A generated base town with a 12,000-trip day and three option files: a new link between two junctions, one closed road, and a new signal plan. Plus a generated survey for the town: hourly counts at 30 count points and travel times on 8 timed sections, produced from a hidden set of driver settings plus small random noise, and a second set of 15 held-back count points. | See S10 | None new |

## Session plans

### S1 — Road network format (add)

**Turn-1 intent:** The plan is to build trafficsim, a traffic microsimulation in C++ that moves individual vehicles through an invented town's road network. To start, give me a text file layout for a road network: junctions, road sections with lanes, lengths and speed limits, and which turns are allowed. Make up a town of a few hundred sections and load it.

**Fixtures:** A generated town network file with 120 junctions and 340 road sections, each with 1 to 3 lanes, a length, a speed limit and a list of allowed turns.

**Hidden checks:** Loading the file prints counts of 120 junctions and 340 sections with total lane length, and writing the loaded network back out gives the same file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check the network on load and report every fault with its line: a section with no end junction, a turn onto a road that does not connect, zero lanes, a negative length. | A copy of the file with one planted fault of each of the four kinds prints four messages, each with the right line number. |
| With each planted fault reported on its own line | Find parts of the network that cannot be reached from anywhere, and dead ends that vehicles could enter but never leave. | On a network with a planted cut-off cluster of 6 sections and 3 one-way dead ends, the report lists exactly those sections. |
| Now that cut-off sections and dead ends are found | Add lane-level detail: which lane feeds which turn, short turn pockets, and lanes that end and merge. | The loader prints lane-to-turn links for a sample junction, and a test confirms every allowed turn is fed by at least one lane and every ending lane has a merge target. |
| Given lane links that load and pass their test | Generate a grid town and a ring-and-spokes town of any size from a few numbers, up to 5,000 sections. | The grid and ring-and-spokes generators each produce a 5,000-section network whose printed section count matches and which passes the load checks with no faults. |
| As soon as the 5,000-section towns generate without faults | Find the quickest path between any two junctions at free speed and report time and distance for 1,000 random pairs. | A file of 1,000 random pairs is written with time and distance for each, and ten spot-checked pairs match a brute-force search. |
| Should the path search take more than a moment on the large network | Speed it up and report the time before and after, then save the network in a compact form that reopens identically. | The output prints path-search time before and after, the 1,000 answers are unchanged, and the compact file reopens to a network that writes out identical text. |

### S2 — Driving and lane changes (add)

**Turn-1 intent:** Put vehicles on a single long road and make each driver adjust speed to the vehicle ahead, with safe gaps, comfortable braking and a reaction delay. Then, on roads with several lanes, let drivers change lane to go faster or to reach their turn, without cutting anyone up.

**Fixtures:** A generated straight road of 10 km with 50 vehicles placed at 40 m spacing behind a leader driving at a steady 20 metres per second. Plus a generated three-lane road of 5 km carrying 600 seeded vehicles with wished speeds between 20 and 35 metres per second.

**Hidden checks:** After 300 simulated seconds on the single road every gap printed is positive and all followers have settled to the leader's speed within a small tolerance. On the three-lane road the run log shows a non-zero count of lane changes, no vehicle pair ever overlaps in the same lane, and average speed is higher than the same run with lane changes switched off.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a clean opening run on both roads | Run a line of 200 vehicles behind a leader that brakes sharply and report whether anyone collides and how far back the slowdown travels. | The 200-vehicle braking run prints a collision count and the index of the last vehicle that slowed below a set speed. |
| In case the braking run shows a collision or a negative gap | Find the cause and make the behaviour crash-free for any time step up to one second. | A sweep of time steps from 0.1 to 1.0 second prints the smallest gap seen at each, all of them positive. |
| When the line stays crash-free at every time step | Measure flow against density on a ring road at 30 densities and report the top flow and the density where it happens. | A 30-row table of density, speed and flow is printed, with the top flow and its density named and flow falling on both sides of it. |
| With a sensible flow curve printed | Report lane-change counts and the smallest gap accepted over a run, and prove no change forced the follower to brake harder than a set limit. | The report prints lane changes per lane pair, the smallest accepted gap, and the hardest braking forced on any follower, which is below the set limit. |
| Provided no follower was forced to brake past the limit | Make drivers move toward the lane their next turn needs, more urgently as the junction nears, and report how many miss their turn. | On a road ending in a junction with three turn choices, the output prints how many vehicles reached their turn lane and how many missed. |
| Next, with drivers reaching their turn lanes | Handle a lane that ends: measure the merge queue and flow for 500 to 2,000 vehicles an hour. | A table for 500, 1,000, 1,500 and 2,000 vehicles an hour prints merge queue length and flow through the lane drop. |

### S3 — Signals and priority rules (add)

**Turn-1 intent:** Add traffic lights with fixed stage plans, and give-way and stop rules at junctions without lights.

**Fixtures:** A generated four-arm junction with a two-stage light plan of 60 seconds, and a second junction with give-way signs on the minor road, each fed 800 vehicles an hour.

**Hidden checks:** The event log shows no vehicle crossing a stop line on red, and no minor-road vehicle entering while a major-road vehicle is within the set gap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check every signal plan for conflicting greens and too-short clearance times and refuse a bad plan with the reason. | Three planted bad plans, two with conflicting greens and one with a one-second clearance, are each refused with the reason, and a good plan loads. |
| Once bad plans are refused with their reasons | Make turning vehicles at lights wait for gaps in oncoming traffic, and report turn delay. | The report prints mean delay for turning vehicles, and the log shows no turn made across an oncoming vehicle closer than the set gap. |
| Assuming turning vehicles now wait for a gap | Stop vehicles entering a junction they cannot clear, and show a spill-back case that locked up before and now keeps moving. | On a two-junction spill-back case the old rule ends with zero vehicles leaving in the last ten minutes, and the new rule prints a steady non-zero count. |
| Now that the spill-back case keeps moving | Add roundabouts with give-way on entry and measure capacity of each arm against circulating flow. | For a four-arm roundabout the output prints entry capacity for each arm at five circulating flows, falling as circulating flow rises. |
| With roundabout capacities printed for every arm | Link signals along a corridor with offsets and report how many vehicles get through without stopping. | A six-junction corridor prints the number of vehicles passing all lights without stopping, with and without offsets, and the offset figure is higher. |
| Having seen what offsets do for the corridor | Add vehicle-triggered signals that extend or skip stages from detector readings, and compare delay with the fixed plan. | A table shows mean delay under the fixed plan and the triggered plan on the same seeded demand, with counts of stages extended and skipped. |

### S4 — One simulation loop for the whole network (refactor)

**Turn-1 intent:** The single road, the ring, the lane-change road and the junction tests have each grown their own stepping loop, their own vehicle record and their own log lines. Before I feed a whole town with trips, tidy that into one simulation loop that runs any network from the network file, with driving, lane changes, signals and priority rules as parts it calls in a fixed order. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date.

**Fixtures:** A set of 40 seeded sample runs covering every feature so far (straight road, braking line, ring, three-lane road, lane drop, signalled junction, give-way junction, roundabout, corridor), with their logs and summaries saved to scratch/ before the tidy-up.

**Hidden checks:** The same 40 saved samples give byte-identical logs and summaries before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one loop and the order in which it calls each part.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Now that one loop runs every sample | Random numbers are drawn in several places in whatever order the code happens to run. Give each purpose (starting positions, wished speeds, lane-change choices, arrivals) its own seeded stream so adding a feature later cannot shift someone else's numbers, while today's outputs stay the same. | The reply names each random stream and what uses it, and the 40 samples are still byte-identical. |
| With random numbers sorted into named streams | Settings are spread around as numbers inside the code. Move every driver, vehicle and junction setting into one settings record read from one file, with the present values as defaults. | A command prints every setting with its default and its unit, running with no settings file gives the same 40 outputs, and a test changes one setting through the file. |
| Where logging is still done by hand in each part | Give the log and the summary tables one writer, so every part reports events the same way and a new measure needs one line, not a new file-writing routine. | The reply lists the logging code removed from each part, and the 40 saved logs still match byte for byte. |
| Seeing how large the main source file has become | Split the code by subject (network, vehicles, driving, lane changes, junction control, logging, commands) with a short note at the top of each part saying what belongs there. | The reply lists each part with its line count and purpose, no part is over the stated size, and the samples and tests are unchanged. |
| Once the parts are split | The junction rules for lights, give-way, stop and roundabout are four near-copies. Put the shared question, may this vehicle enter now, behind one common shape so a new rule is one small addition. | The four junction rules share one entry-decision routine named in the reply, and the junction samples and tests are unchanged. |
| Before demand goes in | Tidy the tests too: shared helpers for building a small road, a ring and a junction, clear names, and no copies of the same check. | The test list prints with the count before and after, every removed test is named beside the one that covers it, and the suite passes. |

### S5 — Demand and routing (add)

**Turn-1 intent:** Feed the network with trips: a table of how many vehicles go from each zone to each zone per hour, changing through the day, and let each driver pick a route.

**Fixtures:** A generated trip table of 8 zones by 8 zones for each of 24 hours, totalling about 12,000 trips, on the 340-section town.

**Hidden checks:** The count of vehicles released per zone pair per hour equals the table entry, and every vehicle's logged route ends at its destination zone.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given released counts that equal the table | Load a table of 40 zones and release vehicles at random seeded times that still add up to the table totals, and report any trips that could not find a path. | With a 40-zone table the released counts per cell match the table totals exactly, release times differ between seeds, and trips with no path are listed by zone pair. |
| Whenever trips are left unreleased or stuck at a full entry road | Hold vehicles in a waiting list when the entry road is full and report the waiting time separately from travel time. | The summary prints waiting time and travel time as separate columns, and no section ever holds more vehicles than its length allows. |
| With waiting time and travel time counted apart | Spread drivers across several good routes rather than all on the quickest, with a tunable spread. | A route-share table for five zone pairs shows more than one route in use, and raising the spread setting moves the shares closer to even. |
| As soon as more than one route is in use | Repeat the day many times, letting drivers move toward routes that were quicker last time, until travel times settle, and report the gap that remains. | A line per repeated day prints the remaining gap between used and quickest routes, and the gap shrinks to below the stated stop value. |
| Once the repeated day settles below the stop value | Let a share of drivers change route mid-trip from current conditions and compare with the settled result. | Total travel time with a 30 percent share of mid-trip switchers prints beside the settled result, with the count of route changes made. |
| Then, with mid-trip switching compared against the settled result | Run a full day of 100,000 trips on the large network and report run time and memory. | The full-day run prints 100,000 trips finished, the run time in seconds and the peak memory in megabytes. |

### S6 — Speed and memory on a full day (optimise)

**Turn-1 intent:** A full day on the big town is now the heavy job. Measure first: run 100,000 trips over 24 hours on the 5,000-section grid town, tell me how long it takes, how much memory it peaks at and where the time goes, then make it faster. Report the numbers before and after, and show the results have not changed.

**Fixtures:** The generated 5,000-section grid town with a seeded 40-zone trip table of 100,000 trips over 24 hours, with the summary and the per-vehicle trip file saved to scratch/ before any change.

**Hidden checks:** The reply gives a breakdown of where the time went, run time and peak memory before and after, and a comparison showing the summary and the per-vehicle trip file are byte-identical to the ones saved before the change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | The search for the vehicle ahead and the vehicles alongside is done far too often. Keep each lane's vehicles in order so a driver finds its neighbours directly, and report how many look-ups a step costs before and after. | Neighbour look-ups per step and steps per second print before and after, and the full-day outputs are unchanged. |
| Should route finding show up as the next slow spot | Stop working out the same routes again and again: reuse routes between the same zone pairs within a time slice, and report how many searches were saved. | The count of route searches and the total routing time print before and after, and every vehicle's logged route is the same as before. |
| Now that stepping and routing are quick | Cut the memory: report bytes per vehicle and per section, shrink the vehicle record, and let finished vehicles go once their trip is written out. | Peak memory and bytes per vehicle print before and after, the after peak is under the stated limit, and the trip file is byte-identical. |
| With memory down | Writing the event log is slowing the run. Buffer it and give a setting for how much detail is logged, with the summary unaffected by that setting. | Run time prints with full, reduced and no event logging, and the summary file is byte-identical across the three. |
| Where several processor cores sit idle | Use several cores for a single run by stepping separate parts of the town side by side, with the result the same whatever the core count. | Run times print for one, two and four cores, and the summary and trip file from each are byte-identical to the one-core run. |
| Before leaving speed work | Add a timing command that runs a fixed set of standard workloads (ring, corridor, small town day, large town hour) and writes the times to a file, so a later slowdown is noticed at once. | The timing command prints one row per workload, writes them to a file, and a second run prints the percent change against that file for each row. |

### S7 — Incidents, closures and buses (add)

**Turn-1 intent:** Let me block a lane or shut a road for part of the day and see how far the trouble spreads. Then add buses that follow fixed lines and timetables, stop to pick people up, and get caught in the same traffic, incidents included.

**Fixtures:** A generated incident file that blocks one lane of a two-lane main road from 08:00 to 08:45 and shuts a side road from 12:00 to 14:00, on the town with a 12,000-trip day. Plus a generated bus line of 12 stops along the main road with a bus every 10 minutes from 06:00 to 22:00, running in the same traffic.

**Hidden checks:** Compared with a run with no incidents on the same seed, travel time on the affected sections rises during the incident hours and the output lists every section whose mean speed fell by more than a set share. The log shows every bus visiting all 12 stops in order, and bus travel times are longer in the peak hours than at night.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report queue length over time behind a one-lane blockage and how long after clearing it takes to return to normal. | A time series file gives queue length every minute behind the blockage, and the report prints the minutes from clearing until the queue returns to the no-incident level. |
| When the queue behind the blockage is charted minute by minute | Add diversion advice that a set share of drivers obey and report the effect on the diversion route. | With 40 percent obeying the advice, the flow on the diversion route prints higher than without advice and close to the expected diverted count. |
| Assuming the diverted flow comes out near the expected count | Find and report true gridlock, where a ring of queues blocks itself, naming the sections in the loop. | On a planted four-section loop that locks itself, the report prints the word gridlock and names the four sections in loop order. |
| With gridlock named section by section | Read lines, stops and a timetable from a file and report lateness at every stop over a day. | A file of three lines and their timetable loads, and the report prints mean and worst lateness for every stop over the day. |
| Following a lateness report for every stop | Make stop time depend on how many board and alight, with seeded random passenger arrivals, and show bunching appear on a busy line. | With seeded passenger arrivals the gap between successive buses is printed per stop, and its spread grows along the line with some gaps under two minutes. |
| As bunching shows up along the busy line | Add bus lanes and stops that block or do not block the traffic lane, and compare car and bus travel times. | A four-row table compares car and bus travel times for blocking stops, non-blocking stops, and with and without a bus lane. |

### S8 — Hardening files, long runs and repeatability (reliability)

**Turn-1 intent:** There is a lot in here now, and I am about to lean on it to search signal timings and compare options. Go looking for faults yourself across everything so far: every input file, long and crowded runs, runs that are stopped partway, and results that should agree with a simple independent calculation. Fix what you find, each fix with a test that would have caught it, and tell me what you found.

**Fixtures:** Generated copies of every kind of input file (network, signal plans, trip table, incidents, bus lines and timetable), each damaged on purpose in many ways and kept in scratch/. Plus a set of tiny networks whose answers can be worked out by hand, and one overloaded town with three times the normal demand.

**Hidden checks:** The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, and no run ends with a crash or with vehicles unaccounted for.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Having heard the first list of faults | Go through every way each input file can be malformed: cut off halfway, a missing column, text where a number belongs, a name that is used twice, times out of order, an empty file. Make sure each one gives a clear message with the line, not a crash. | A table lists each kind of damage tried on each of the five kinds of file with the message it now gives, every case exits with a non-zero code, and each has a test. |
| With broken files answered clearly | Add a vehicle count that must always balance: released equals arrived plus still on the road plus still waiting, checked every simulated minute, and hunt down any run where a vehicle vanishes or appears twice. | The balance check runs on every sample and on the overloaded town with zero breaks reported, and a test with a planted lost vehicle makes it fail with the vehicle named. |
| Whenever a long run might be stopped partway | Add a save point so a long run can be stopped and continued, and make it and the saving of results safe against being interrupted: cut the write at many points and show that either the old file is whole or the new one is, and that a run saved mid-day and continued ends the same as one never stopped. | A test cuts the write at 200 points and each time the file loads as old, loads as new or is refused by name, and a run paused at noon and continued gives a byte-identical summary to an unbroken run. |
| Now that stopping and saving are safe | Check results against independent sums on networks small enough to work by hand: free-flow travel time on a single road, the saturation flow through one green, the queue behind a fixed bottleneck, bus running time with no traffic. | A table prints the simulated and hand-worked value for each case with the gap between them, all inside the stated tolerance, and each case is a test. |
| For demand far beyond what the roads can carry | Push an overloaded town with three times the demand and with all entry roads full, and make sure nothing overlaps, nobody crosses on red, waiting lists grow without limit problems, and the run still ends with a full account. | The overloaded run prints zero overlaps, zero red-light crossings, the peak waiting-list length and a balanced vehicle count at the end. |
| Should the same seed ever give two different answers | Prove repeatability: run every sample twice with the same seed, once more with a different core count and once with the input files listed in a different order, and fix any source of difference. | A table shows each sample's outputs byte-identical across the four runs, with any cause of difference found on the way named and covered by a test. |

### S9 — Signal timing optimisation (add)

**Turn-1 intent:** Find better signal timings for me: green splits, cycle lengths and offsets that cut total delay.

**Fixtures:** A generated corridor of five signalled junctions with fixed 90-second plans and measured arrivals of 400 to 1,200 vehicles an hour on each arm.

**Hidden checks:** The tool prints total delay under the starting plans and under its proposed plans on the same seeds, and the proposed figure is lower.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Tune the green split at one junction against measured arrivals and compare with a hand calculation. | For one junction the tuned green split prints beside the hand-calculated split from the arrival ratios and agrees within a few seconds. |
| Given a tuned split that agrees with the hand calculation | Tune the offsets along a ten-junction corridor for both directions and report the stops saved. | The ten-junction run prints stops in each direction before and after tuning the offsets, with the total saved. |
| With the ten-junction corridor tuned in both directions | Search timings for a whole district of 40 signals with a seeded random search and report delay after each round. | The district search prints one line of total delay per round for 40 signals, never rising from round to round, and the same seed repeats the same lines. |
| Should a round of the district search take too long | Evaluate candidates on several processor cores and make the result identical for the same seed. | The best plan file from the several-core run is byte-identical to the one-core file for the same seed. |
| Once the same seed gives the same plan on any number of cores | Respect limits: shortest green, longest cycle, pedestrian crossing time, and prove no proposed plan breaks them. | A check pass over every proposed plan prints zero breaches of shortest green, longest cycle and crossing time, and a planted bad plan is flagged. |
| Provided no proposed plan breaks a limit | Test the winning plan on ten days of different seeded demand to check it was not just lucky. | A ten-row table shows delay under the old and the winning plan for each seeded day, with the number of days on which the winner is better. |

### S10 — Scenario comparison and calibration (add)

**Turn-1 intent:** I want to compare options fairly: today's network against a new link, a closed road or a new signal plan, using the same demand and the same random seeds. And before anyone trusts those comparisons, the driver behaviour should be tuned so the simulation matches counts and travel times measured on the street; make up a believable survey for the invented town to tune against.

**Fixtures:** A generated base town with a 12,000-trip day and three option files: a new link between two junctions, one closed road, and a new signal plan. Plus a generated survey for the town: hourly counts at 30 count points and travel times on 8 timed sections, produced from a hidden set of driver settings plus small random noise, and a second set of 15 held-back count points.

**Hidden checks:** The comparison table has one row per option with mean travel time and delay on the same seeds, and the base row equals a plain run of the base network.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Keep each scenario as a small file of changes on top of a base network and reject changes that do not apply. | Each option is a change file of a few lines that applies cleanly, and a change naming a missing section is rejected with its line. |
| With change files applying cleanly | Run each scenario over 20 seeds and report mean travel time, delay, queue length and stops, with a range. | The 20-seed table prints mean and lowest-to-highest range of travel time, delay, queue length and stops for each scenario. |
| When each scenario has its mean and range over 20 seeds | Say whether a difference between two scenarios is real or within run-to-run noise. | For each pair of scenarios the output prints the difference, its range and a verdict of real or within noise, and two copies of the same scenario come out as within noise. |
| Now that real differences are told apart from noise | Tune the driver behaviour so the simulation matches the survey: add the 30 count points and 8 timed sections to the network, score the fit, and search the driver settings automatically to improve it. | The simulation writes counts and times in the same layout as the survey file, calibration prints a fit score before and after starting from default settings, the after score is better, and the tuned settings move toward the hidden ones. |
| Assuming the fit improved on the tuning set | Check the tuned model against a second set of counts it was not tuned on. | A fit score against a second generated set of 15 held-back count points is printed beside the tuning-set score. |
| Finally, once the held-back score is in | Write one plain-text study report: network summary, demand, calibration fit, scenario results and warnings, regenerated identically from saved files. | The report file has the five named sections, and regenerating it from the saved files gives a byte-identical file. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
