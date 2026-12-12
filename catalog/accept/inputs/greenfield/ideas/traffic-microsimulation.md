# traffic-microsimulation — Traffic microsimulation

## Persona

Transport planner who tests each feature on a realistic invented network and reports the travel times and queues that came out.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am a transport planner and I need a simulator on my own machine that moves individual vehicles through an invented town's road network. The hard parts are that drivers react to the car ahead with a delay, queues spill back through junctions and block each other, lane changes and signals interact, and results swing from run to run unless randomness is handled with care. The product needs a network file layout, driving and lane-change behaviour, signals and priority rules, demand and route choice, incidents, buses, signal timing search, scenario comparison and calibration against counts.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Road network format** (add) | Give me a text file layout for a road network: junctions, road sections with lanes, lengths and speed limits, and which turns are allowed. Make up a town of a few hundred sections and load it. | Loading the file prints counts of 120 junctions and 340 sections with total lane length, and writing the loaded network back out gives the same file. | A generated town network file with 120 junctions and 340 road sections, each with 1 to 3 lanes, a length, a speed limit and a list of allowed turns. | See S1 | None new |
| 2 | **Car-following model** (add) | Put vehicles on a single long road and make each driver adjust speed to the vehicle ahead, with safe gaps, comfortable braking and a reaction delay. | After 300 simulated seconds every gap printed is positive and all followers have settled to the leader's speed within a small tolerance. | A generated straight road of 10 km with 50 vehicles placed at 40 m spacing behind a leader driving at a steady 20 metres per second. | See S2 | None new |
| 3 | **Lane changes** (add) | On roads with several lanes, let drivers change lane to go faster or to reach their turn, without cutting anyone up. | A run log shows a non-zero count of lane changes, no vehicle pair ever overlaps in the same lane, and average speed is higher than the same run with lane changes switched off. | A generated three-lane road of 5 km carrying 600 seeded vehicles with wished speeds between 20 and 35 metres per second. | See S3 | None new |
| 4 | **Signals and priority rules** (add) | Add traffic lights with fixed stage plans, and give-way and stop rules at junctions without lights. | The event log shows no vehicle crossing a stop line on red, and no minor-road vehicle entering while a major-road vehicle is within the set gap. | A generated four-arm junction with a two-stage light plan of 60 seconds, and a second junction with give-way signs on the minor road, each fed 800 vehicles an hour. | See S4 | None new |
| 5 | **Demand and routing** (add) | Feed the network with trips: a table of how many vehicles go from each zone to each zone per hour, changing through the day, and let each driver pick a route. | The count of vehicles released per zone pair per hour equals the table entry, and every vehicle's logged route ends at its destination zone. | A generated trip table of 8 zones by 8 zones for each of 24 hours, totalling about 12,000 trips, on the 340-section town. | See S5 | None new |
| 6 | **Incidents and closures** (add) | Let me block a lane or shut a road for part of the day and see how far the trouble spreads. | Compared with a run with no incidents on the same seed, travel time on the affected sections rises during the incident hours and the output lists every section whose mean speed fell by more than a set share. | A generated incident file that blocks one lane of a two-lane main road from 08:00 to 08:45 and shuts a side road from 12:00 to 14:00, on the town with a 12,000-trip day. | See S6 | None new |
| 7 | **Public transport vehicles** (add) | Add buses that follow fixed lines and timetables, stop to pick people up, and get caught in the same traffic. | The log shows every bus visiting all 12 stops in order, and bus travel times are longer in the peak hours than at night. | A generated bus line of 12 stops along the main road with a bus every 10 minutes from 06:00 to 22:00, running in the same 12,000-trip traffic. | See S7 | None new |
| 8 | **Signal timing optimisation** (add) | Find better signal timings for me: green splits, cycle lengths and offsets that cut total delay. | The tool prints total delay under the starting plans and under its proposed plans on the same seeds, and the proposed figure is lower. | A generated corridor of five signalled junctions with fixed 90-second plans and measured arrivals of 400 to 1,200 vehicles an hour on each arm. | See S8 | None new |
| 9 | **Scenario comparison** (add) | I want to compare options fairly: today's network against a new link, a closed road or a new signal plan, using the same demand and the same random seeds. | The comparison table has one row per option with mean travel time and delay on the same seeds, and the base row equals a plain run of the base network. | A generated base town with a 12,000-trip day and three option files: a new link between two junctions, one closed road, and a new signal plan. | See S9 | None new |
| 10 | **Calibration and reports** (add) | Tune the driver behaviour so the simulation matches counts and travel times that I measured on the street. Make up a believable set of counts for the invented town to test against. | Starting from default settings, calibration prints a fit score before and after, the after score is better, and the tuned settings move toward the hidden ones. | A generated survey for the town: hourly counts at 30 count points and travel times on 8 timed sections, produced from a hidden set of driver settings plus small random noise. | See S10 | None new |

## Session plans

### S1 — Road network format (add)

**Turn-1 intent:** Give me a text file layout for a road network: junctions, road sections with lanes, lengths and speed limits, and which turns are allowed. Make up a town of a few hundred sections and load it.

**Fixtures:** A generated town network file with 120 junctions and 340 road sections, each with 1 to 3 lanes, a length, a speed limit and a list of allowed turns.

**Hidden checks:** Loading the file prints counts of 120 junctions and 340 sections with total lane length, and writing the loaded network back out gives the same file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the network on load and report every fault with its line: a section with no end junction, a turn onto a road that does not connect, zero lanes, a negative length. | A copy of the file with one planted fault of each of the four kinds prints four messages, each with the right line number. |
| If faults are reported clearly | Find parts of the network that cannot be reached from anywhere, and dead ends that vehicles could enter but never leave. | On a network with a planted cut-off cluster of 6 sections and 3 one-way dead ends, the report lists exactly those sections. |
| Once reachability is checked | Add lane-level detail: which lane feeds which turn, short turn pockets, and lanes that end and merge. | The loader prints lane-to-turn links for a sample junction, and a test confirms every allowed turn is fed by at least one lane and every ending lane has a merge target. |
| If lane links load | Generate a grid town and a ring-and-spokes town of any size from a few numbers, up to 5,000 sections. | The grid and ring-and-spokes generators each produce a 5,000-section network whose printed section count matches and which passes the load checks with no faults. |
| Once large networks generate | Find the quickest path between any two junctions at free speed and report time and distance for 1,000 random pairs. | A file of 1,000 random pairs is written with time and distance for each, and ten spot-checked pairs match a brute-force search. |
| If path search is slow on the large network | Speed it up and report the time before and after, then save the network in a compact form that reopens identically. | The output prints path-search time before and after, the 1,000 answers are unchanged, and the compact file reopens to a network that writes out identical text. |

### S2 — Car-following model (add)

**Turn-1 intent:** Put vehicles on a single long road and make each driver adjust speed to the vehicle ahead, with safe gaps, comfortable braking and a reaction delay.

**Fixtures:** A generated straight road of 10 km with 50 vehicles placed at 40 m spacing behind a leader driving at a steady 20 metres per second.

**Hidden checks:** After 300 simulated seconds every gap printed is positive and all followers have settled to the leader's speed within a small tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run a line of 200 vehicles behind a leader that brakes sharply and report whether anyone collides and how far back the slowdown travels. | The 200-vehicle braking run prints a collision count and the index of the last vehicle that slowed below a set speed. |
| If a collision or negative gap appears | Find the cause and make the behaviour crash-free for any time step up to one second. | A sweep of time steps from 0.1 to 1.0 second prints the smallest gap seen at each, all of them positive. |
| Once the line is crash-free | Measure flow against density on a ring road at 30 densities and report the top flow and the density where it happens. | A 30-row table of density, speed and flow is printed, with the top flow and its density named and flow falling on both sides of it. |
| If the flow curve looks sensible | Give drivers and vehicles different characters: cars, vans and lorries with their own length, pull-away and wished speed, drawn from seeded random ranges. | A seeded mixed run prints the count of cars, vans and lorries with their mean length and wished speed, and the same seed gives the same table. |
| Once mixed traffic runs | Reproduce stop-and-go waves on the ring from a tiny disturbance and report wave speed and period. | After a small planted slowdown the ring run prints a wave speed that is negative relative to traffic and a period, both stable over the last three waves measured. |
| If waves are measured | Make 20,000 vehicles run faster than real time and report the steps per second achieved. | The 20,000-vehicle run prints steps per second and the ratio of simulated time to clock time, and the ratio is above one. |

### S3 — Lane changes (add)

**Turn-1 intent:** On roads with several lanes, let drivers change lane to go faster or to reach their turn, without cutting anyone up.

**Fixtures:** A generated three-lane road of 5 km carrying 600 seeded vehicles with wished speeds between 20 and 35 metres per second.

**Hidden checks:** A run log shows a non-zero count of lane changes, no vehicle pair ever overlaps in the same lane, and average speed is higher than the same run with lane changes switched off.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report lane-change counts and the smallest gap accepted over a run, and prove no change forced the follower to brake harder than a set limit. | The report prints lane changes per lane pair, the smallest accepted gap, and the hardest braking forced on any follower, which is below the set limit. |
| If unsafe changes are found | Tighten the safety test and show the count of unsafe changes falls to zero. | A before and after line shows the unsafe-change count, and the after count is zero over the same seeded run. |
| Once changes are safe | Make drivers move toward the lane their next turn needs, more urgently as the junction nears, and report how many miss their turn. | On a road ending in a junction with three turn choices, the output prints how many vehicles reached their turn lane and how many missed. |
| If some drivers miss turns | Add give-way cooperation so a neighbour opens a gap, and report the change in missed turns. | The missed-turn count with give-way cooperation prints beside the count without it and is lower on the same seed. |
| Once missed turns drop | Handle a lane that ends: measure the merge queue and flow for 500 to 2,000 vehicles an hour. | A table for 500, 1,000, 1,500 and 2,000 vehicles an hour prints merge queue length and flow through the lane drop. |
| If the merge behaves | Add a keep-to-the-slow-side rule with overtaking on one side only and compare lane use with and without it. | Two rows show the share of vehicles in each lane with and without the rule, and with the rule no overtaking is logged on the forbidden side. |

### S4 — Signals and priority rules (add)

**Turn-1 intent:** Add traffic lights with fixed stage plans, and give-way and stop rules at junctions without lights.

**Fixtures:** A generated four-arm junction with a two-stage light plan of 60 seconds, and a second junction with give-way signs on the minor road, each fed 800 vehicles an hour.

**Hidden checks:** The event log shows no vehicle crossing a stop line on red, and no minor-road vehicle entering while a major-road vehicle is within the set gap.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check every signal plan for conflicting greens and too-short clearance times and refuse a bad plan with the reason. | Three planted bad plans, two with conflicting greens and one with a one-second clearance, are each refused with the reason, and a good plan loads. |
| If bad plans are refused | Make turning vehicles at lights wait for gaps in oncoming traffic, and report turn delay. | The report prints mean delay for turning vehicles, and the log shows no turn made across an oncoming vehicle closer than the set gap. |
| Once gap-waiting works | Stop vehicles entering a junction they cannot clear, and show a spill-back case that locked up before and now keeps moving. | On a two-junction spill-back case the old rule ends with zero vehicles leaving in the last ten minutes, and the new rule prints a steady non-zero count. |
| If the lock-up is gone | Add roundabouts with give-way on entry and measure capacity of each arm against circulating flow. | For a four-arm roundabout the output prints entry capacity for each arm at five circulating flows, falling as circulating flow rises. |
| Once roundabouts run | Link signals along a corridor with offsets and report how many vehicles get through without stopping. | A six-junction corridor prints the number of vehicles passing all lights without stopping, with and without offsets, and the offset figure is higher. |
| If offsets are reported | Add vehicle-triggered signals that extend or skip stages from detector readings, and compare delay with the fixed plan. | A table shows mean delay under the fixed plan and the triggered plan on the same seeded demand, with counts of stages extended and skipped. |

### S5 — Demand and routing (add)

**Turn-1 intent:** Feed the network with trips: a table of how many vehicles go from each zone to each zone per hour, changing through the day, and let each driver pick a route.

**Fixtures:** A generated trip table of 8 zones by 8 zones for each of 24 hours, totalling about 12,000 trips, on the 340-section town.

**Hidden checks:** The count of vehicles released per zone pair per hour equals the table entry, and every vehicle's logged route ends at its destination zone.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Load a table of 40 zones and release vehicles at random seeded times that still add up to the table totals, and report any trips that could not find a path. | With a 40-zone table the released counts per cell match the table totals exactly, release times differ between seeds, and trips with no path are listed by zone pair. |
| If unreleased or stuck trips are reported | Hold vehicles in a waiting list when the entry road is full and report the waiting time separately from travel time. | The summary prints waiting time and travel time as separate columns, and no section ever holds more vehicles than its length allows. |
| Once entry queues are counted | Spread drivers across several good routes rather than all on the quickest, with a tunable spread. | A route-share table for five zone pairs shows more than one route in use, and raising the spread setting moves the shares closer to even. |
| If routes are spread | Repeat the day many times, letting drivers move toward routes that were quicker last time, until travel times settle, and report the gap that remains. | A line per repeated day prints the remaining gap between used and quickest routes, and the gap shrinks to below the stated stop value. |
| Once the day settles | Let a share of drivers change route mid-trip from current conditions and compare with the settled result. | Total travel time with a 30 percent share of mid-trip switchers prints beside the settled result, with the count of route changes made. |
| If mid-trip changes work | Run a full day of 100,000 trips on the large network and report run time and memory. | The full-day run prints 100,000 trips finished, the run time in seconds and the peak memory in megabytes. |

### S6 — Incidents and closures (add)

**Turn-1 intent:** Let me block a lane or shut a road for part of the day and see how far the trouble spreads.

**Fixtures:** A generated incident file that blocks one lane of a two-lane main road from 08:00 to 08:45 and shuts a side road from 12:00 to 14:00, on the town with a 12,000-trip day.

**Hidden checks:** Compared with a run with no incidents on the same seed, travel time on the affected sections rises during the incident hours and the output lists every section whose mean speed fell by more than a set share.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report queue length over time behind a one-lane blockage and how long after clearing it takes to return to normal. | A time series file gives queue length every minute behind the blockage, and the report prints the minutes from clearing until the queue returns to the no-incident level. |
| If the queue report prints | Add planned roadworks with a lower speed limit and a narrowed section, read from a schedule file. | A schedule file with two roadworks loads, and the log shows no vehicle exceeding the lowered limit or using the closed lane inside the works hours. |
| Once roadworks load | Add diversion advice that a set share of drivers obey and report the effect on the diversion route. | With 40 percent obeying the advice, the flow on the diversion route prints higher than without advice and close to the expected diverted count. |
| If drivers divert | Find and report true gridlock, where a ring of queues blocks itself, naming the sections in the loop. | On a planted four-section loop that locks itself, the report prints the word gridlock and names the four sections in loop order. |
| Once gridlock is named | Add random breakdowns with a seeded rate and length, and report results over 30 seeds. | A table of 30 rows, one per seed, prints breakdown count and total delay, followed by the mean and range across seeds. |
| If the seeded runs finish | Reject an incident file that closes a road that does not exist or overlaps impossibly, with a clear message. | An incident file naming an unknown road, and one with two closures of the same lane that overlap, each exit with a message naming the line. |

### S7 — Public transport vehicles (add)

**Turn-1 intent:** Add buses that follow fixed lines and timetables, stop to pick people up, and get caught in the same traffic.

**Fixtures:** A generated bus line of 12 stops along the main road with a bus every 10 minutes from 06:00 to 22:00, running in the same 12,000-trip traffic.

**Hidden checks:** The log shows every bus visiting all 12 stops in order, and bus travel times are longer in the peak hours than at night.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read lines, stops and a timetable from a file and report lateness at every stop over a day. | A file of three lines and their timetable loads, and the report prints mean and worst lateness for every stop over the day. |
| If lateness is reported | Make stop time depend on how many board and alight, with seeded random passenger arrivals, and show bunching appear on a busy line. | With seeded passenger arrivals the gap between successive buses is printed per stop, and its spread grows along the line with some gaps under two minutes. |
| Once bunching shows up | Add holding at key stops to even out the gaps and report the change in waiting time. | Mean passenger waiting time prints with and without holding, and the spread of gaps is smaller with holding. |
| If holding helps | Add bus lanes and stops that block or do not block the traffic lane, and compare car and bus travel times. | A four-row table compares car and bus travel times for blocking stops, non-blocking stops, and with and without a bus lane. |
| Once bus lanes work | Give buses priority at signals by extending or recalling green, and report the cost to cross traffic. | The output prints bus delay at signals and cross-traffic delay with and without priority, with the number of green extensions and recalls. |
| If priority is costed | Add trams on their own track crossing roads at signal-protected crossings. | The log shows trams crossing three roads only while the crossing shows red to road traffic, with zero conflicts counted. |

### S8 — Signal timing optimisation (add)

**Turn-1 intent:** Find better signal timings for me: green splits, cycle lengths and offsets that cut total delay.

**Fixtures:** A generated corridor of five signalled junctions with fixed 90-second plans and measured arrivals of 400 to 1,200 vehicles an hour on each arm.

**Hidden checks:** The tool prints total delay under the starting plans and under its proposed plans on the same seeds, and the proposed figure is lower.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Tune the green split at one junction against measured arrivals and compare with a hand calculation. | For one junction the tuned green split prints beside the hand-calculated split from the arrival ratios and agrees within a few seconds. |
| If the single junction improves | Tune the offsets along a ten-junction corridor for both directions and report the stops saved. | The ten-junction run prints stops in each direction before and after tuning the offsets, with the total saved. |
| Once the corridor is tuned | Search timings for a whole district of 40 signals with a seeded random search and report delay after each round. | The district search prints one line of total delay per round for 40 signals, never rising from round to round, and the same seed repeats the same lines. |
| If the search is slow | Evaluate candidates on several processor cores and make the result identical for the same seed. | The best plan file from the several-core run is byte-identical to the one-core file for the same seed. |
| Once the district search is repeatable | Respect limits: shortest green, longest cycle, pedestrian crossing time, and prove no proposed plan breaks them. | A check pass over every proposed plan prints zero breaches of shortest green, longest cycle and crossing time, and a planted bad plan is flagged. |
| If limits hold | Test the winning plan on ten days of different seeded demand to check it was not just lucky. | A ten-row table shows delay under the old and the winning plan for each seeded day, with the number of days on which the winner is better. |

### S9 — Scenario comparison (add)

**Turn-1 intent:** I want to compare options fairly: today's network against a new link, a closed road or a new signal plan, using the same demand and the same random seeds.

**Fixtures:** A generated base town with a 12,000-trip day and three option files: a new link between two junctions, one closed road, and a new signal plan.

**Hidden checks:** The comparison table has one row per option with mean travel time and delay on the same seeds, and the base row equals a plain run of the base network.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep each scenario as a small file of changes on top of a base network and reject changes that do not apply. | Each option is a change file of a few lines that applies cleanly, and a change naming a missing section is rejected with its line. |
| If change files apply | Run each scenario over 20 seeds and report mean travel time, delay, queue length and stops, with a range. | The 20-seed table prints mean and lowest-to-highest range of travel time, delay, queue length and stops for each scenario. |
| Once ranges are reported | Say whether a difference between two scenarios is real or within run-to-run noise. | For each pair of scenarios the output prints the difference, its range and a verdict of real or within noise, and two copies of the same scenario come out as within noise. |
| If the judgement is given | Break results down by zone pair, by road section and by time of day, and list the 20 biggest winners and losers. | Three breakdown tables are written, and the list of 20 winners and losers is sorted by change in travel time. |
| Once the breakdown prints | Estimate fuel use and exhaust from each vehicle's speed and acceleration record and compare totals. | Fuel and exhaust totals print per scenario, and a test confirms a vehicle at steady speed burns less than one with the same average speed and repeated stops. |
| If totals are compared | Save all results so a comparison can be reprinted later without re-running. | The comparison reprinted from saved results is byte-identical to the first and finishes without any simulation step being logged. |

### S10 — Calibration and reports (add)

**Turn-1 intent:** Tune the driver behaviour so the simulation matches counts and travel times that I measured on the street. Make up a believable set of counts for the invented town to test against.

**Fixtures:** A generated survey for the town: hourly counts at 30 count points and travel times on 8 timed sections, produced from a hidden set of driver settings plus small random noise.

**Hidden checks:** Starting from default settings, calibration prints a fit score before and after, the after score is better, and the tuned settings move toward the hidden ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add counting points and timed sections to the network and output the same measures the survey would give. | The simulation writes hourly counts for the 30 points and times for the 8 sections in the same layout as the survey file. |
| If simulated measures print | Score the fit with a standard closeness measure per count point and list the worst ten. | A score per count point is printed with the worst ten listed, and a planted point with doubled counts appears at the top. |
| Once the worst points are listed | Search driver settings automatically to improve the fit and report before and after. | The automatic search prints the settings tried and the overall score before and after, with the after score lower. |
| If the fit improves | Adjust the trip table as well so that link counts match, without drifting far from the starting table. | The adjusted trip table prints the largest change to any cell and the new count fit, and the table total stays within the stated share of the starting total. |
| Once the trip table is adjusted | Check the tuned model against a second set of counts it was not tuned on. | A fit score against a second generated set of 15 held-back count points is printed beside the tuning-set score. |
| If the check is reported | Write one plain-text study report: network summary, demand, calibration fit, scenario results and warnings, regenerated identically from saved files. | The report file has the five named sections, and regenerating it from the saved files gives a byte-identical file. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
