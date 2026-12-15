# delivery-route-optimiser — Delivery route optimiser

## Persona

Logistics planner who tries each change on generated days of a few hundred to a few thousand stops and reports the totals, rule breaks and timings that the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, routeplan, prints its name and runs a first smoke check: it places one depot and four stops on the corners of a 3 by 4 rectangle, visits them in order and prints route length 14 with the word feasible. Use only the Rust standard library, no outside crates and no network. Generated stop lists, distance tables, saved plans and route sheets all go under scratch/, which is not kept in the repository.

## Product thinking

I am a logistics planner and I need a command-line tool that turns a day's list of several hundred delivery stops into routes for our vans. The hard part is that every rule has to hold at once, load limits, the hours each customer will accept a delivery, driver shift length and breaks, while the total distance stays close to the best possible and the answer comes back in seconds. It needs a reader for stops, vehicles and a distance table, a first plan builder, local search that keeps improving the plan, time windows, driver hours and a mixed fleet, pickups paired with deliveries and several depots, an independent plan checker, re-planning during the day when orders arrive or a van breaks down, and printed route sheets with cost breakdowns and side-by-side scenario comparison.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Stops, vehicles and a first plan** (add) | The plan here is routeplan, a command-line delivery route optimiser in Rust that turns a day's list of delivery stops into routes for vans. First, I want to give the tool a file of stops with positions and parcel weights, a file of vans with load limits, and one depot, and get back a plan: which van visits which stops in which order, with the distance of each route. Build the first plan by a sensible construction method and make sure no van is ever over its limit. | The plan command prints 12 or fewer routes covering all 200 stops exactly once, every route's load is at or under 600, the printed total equals the sum of the route distances, and the 6-stop case gives the hand-worked distance. | A seeded generator that writes a day of 200 stops with weights of 1 to 40 kilograms around one depot and 12 vans of 600 kilograms each, plus a small hand-worked case of 6 stops and 2 vans whose best plan is written out in a comment. | See S1 | None new |
| 2 | **Delivery time windows and service times** (add) | Customers only accept deliveries between certain hours, and each stop takes time to unload. Add an earliest and latest time to every stop, a service time, and a driving speed, and build plans where every arrival falls inside its window. A van that arrives early waits. | The plan covers all 300 stops, the timetable for every route shows arrival, wait, start of service and departure, no service starts outside its window, and the plan uses no more than a stated number of vans above the 15 hidden routes. | A generated day of 300 stops where 40 percent have a two-hour window, 20 percent a one-hour window and the rest are open all day, with service times of 3 to 12 minutes; the generator first lays out 15 hidden routes that meet every window so a feasible plan is known to exist. | See S2 | None new |
| 3 | **Local search that improves a plan** (add) | The first plans are only a start. Add an improve command that keeps making small changes, reversing a stretch of a route, moving a stop to another route, swapping stops between routes, and keeps a change only if the plan gets shorter and still meets every rule. Tell me how far the total came down. | Improve lowers the total on the 300-stop day by a printed percentage with zero rule breaks, reaches within 1 percent of the known best on the ring day, and matches the try-every-order answer on at least 190 of the 200 tiny days. | The 300-stop time-window day; a generated ring day of 120 stops spread evenly on four circles around the depot with vans sized to hold exactly one circle, so the best total is known from geometry; and 200 tiny days of 7 stops for comparison against trying every order. | See S3 | None new |
| 4 | **Plans rechecked by an independent checker** (reliability) | Before I trust this with a real day I want you to go looking for ways it gives a wrong or rule-breaking plan. Write a separate checker that reads a saved plan and the day's files and recomputes loads, times and distances from scratch without sharing code with the planner, then throw awkward days at the planner and run every result through it. Fix what you find, give each fix a test that would have caught it, and tell me what turned up. | The reply lists each fault found with its cause; every fix has a named test that fails on the old code; the checker passes all 500 random plans with totals matching the planner's to a stated tolerance; and every awkward day ends in a valid plan or a clear message, never a crash. | A generator of awkward days: stops on top of each other, a stop at the depot, zero-weight parcels, windows one minute wide, windows that close before the depot opens, a single stop, no stops at all, 1,000 stops with one van, and distance tables with zeros and very large entries; plus 500 seeded random days of 20 to 150 stops. | See S4 | None new |
| 5 | **Driver hours, breaks and a mixed fleet** (add) | Vans and drivers are not all alike. Give each vehicle its own load limit, fixed daily cost, cost per kilometre, and shift start and end, and add the working-time rules: a maximum shift length, a maximum driving time, and a 45-minute break before 4.5 hours of driving have passed. Plans should minimise money, not just distance. | Every route in the plan is within its own vehicle's limits and shift, each timetable shows a 45-minute break placed before 4.5 hours of driving accumulate, the hand-worked route places the break where expected, and the report prints fixed and running cost per vehicle summing to the total. | A generated day of 400 stops with windows and a fleet of 6 small vans, 10 medium vans and 4 lorries with different limits and costs, some starting at 06:00 and some at 10:00; and a hand-worked route of 9 stops where the break must fall between the fourth and fifth stop. | See S5 | None new |
| 6 | **Quicker move evaluation on 2,000-stop days** (optimise) | Our busiest days have 2,000 stops and the improve step is too slow to be useful in the time I have each morning. Measure where the time goes on a day of that size, tell me, and then make it faster. Plans found from the same seed and the same number of rounds must stay exactly the same unless you tell me why they differ. | A table gives moves evaluated per second, time to finish the round budget and peak memory before and after; the reply says where the time went; the after figures are clearly better; and the plan from seed 7 is identical to the stored one and passes the independent checker. | A seeded generated day of 2,000 stops with windows, 120 mixed vehicles and a full distance table, a fixed budget of search rounds, and the stored plan and total that the present code reaches from seed 7; timings from an optimised build. | See S6 | None new |
| 7 | **Paired pickups and several depots** (add) | Some jobs are a pickup at one address and a delivery at another, which must be on the same vehicle with the pickup first. We also run from three depots, each with its own vehicles. Add both, and let the plan decide which depot serves each stop. | Every pair is on one vehicle with the pickup before the delivery, the load along each route rises and falls correctly and never exceeds the limit, each vehicle starts and ends at its own depot, and the hand-worked case gives its one feasible order. | A generated day of 350 plain deliveries plus 80 pickup-and-delivery pairs across three depots with 10, 8 and 6 vehicles; and a small hand-worked case with 3 pairs and one van where only one order of the six visits is feasible. | See S7 | None new |
| 8 | **Delivery rules gathered in a single model** (refactor) | I gather the rules now live in too many places: the plan builder, each kind of move, the rebuild step and the timetable printer all carry their own copy of the load, window, break, pairing and depot checks, and adding ride time meant touching most of them. Before re-planning goes in, gather the rules into one place so that a new rule is written once and every part of the search picks it up. Plans and output must not change. | The whole test suite passes; all twelve days give byte-identical plans, timetables and reports before and after; search speed on the 2,000-stop day is within a stated small margin; and the notes on how the program is organised describe the rule model and how to add a rule. | Twelve saved days covering every feature so far (plain, windows, soft windows, mixed fleet, breaks, two trips, pairs, three depots, crates, ride limits, 2,000 stops, and the awkward set), each with its stored plan, timetable and report from a fixed seed and round budget. | See S8 | None new |
| 9 | **Re-planning while the day is running** (add) | Plans meet reality by mid-morning. Add a way to take a plan that is already under way and adjust it: new orders ring in, a van breaks down, a customer cancels, a driver is running late. Stops already done stay done, the stop a van is heading to stays its next stop, and everything else may change, but as little as needed. | After each event the adjusted plan keeps every finished stop where it was, serves every remaining and new stop that can still be served within the rules, passes the independent checker from the current time onward, and prints how many stops changed vehicle. | A generated 400-stop day with its morning plan and a seeded event script: at 10:30 thirty new orders arrive, at 11:15 one van breaks down with 14 stops left, at 12:00 ten stops cancel, and two drivers report 25 minutes behind. | See S9 | None new |
| 10 | **Route sheets, cost breakdowns and scenarios** (add) | Finally I need to hand things to people. Print a route sheet per driver with times and what to load in which order, a management summary with costs and how well vehicles are used, and let me run what-if scenarios, one van fewer, wider windows, a later cut-off, and compare them in one table. | A route sheet is written per vehicle with stops in order, arrival times and a loading list in reverse delivery order; the summary's costs sum to the plan total; and the scenario table prints vehicles, distance, cost, late stops and unserved stops for the base day and all five variations. | The 400-stop mixed-fleet day and a scenario file describing five variations of it: one van fewer, one lorry swapped for two vans, all one-hour windows widened to two, overtime banned, and the third depot closed. | See S10 | None new |

## Session plans

### S1 — Stops, vehicles and a first plan (add)

**Turn-1 intent:** The plan here is routeplan, a command-line delivery route optimiser in Rust that turns a day's list of delivery stops into routes for vans. First, I want to give the tool a file of stops with positions and parcel weights, a file of vans with load limits, and one depot, and get back a plan: which van visits which stops in which order, with the distance of each route. Build the first plan by a sensible construction method and make sure no van is ever over its limit.

**Fixtures:** A seeded generator that writes a day of 200 stops with weights of 1 to 40 kilograms around one depot and 12 vans of 600 kilograms each, plus a small hand-worked case of 6 stops and 2 vans whose best plan is written out in a comment.

**Hidden checks:** The plan command prints 12 or fewer routes covering all 200 stops exactly once, every route's load is at or under 600, the printed total equals the sum of the route distances, and the 6-stop case gives the hand-worked distance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 200 stops appear exactly once | Add a second construction method that merges routes by the saving each merge gives, and print both methods side by side on the same day so I can tell which starts closer to a good plan. | A table prints routes used and total distance for both construction methods on the 200-stop day, and both plans pass the load limit on every route. |
| With two ways of building a plan | Let me supply a table of road distances between every pair of places, which need not be the same in both directions, and fall back to straight-line distance when no table is given. | A generated table with one-way detours gives a different total from the straight-line run, and a test confirms a route's distance is the sum of the table entries along it in the direction driven. |
| When a stop file has a mistake in it | Report the line and the reason for missing fields, a negative weight, a repeated stop name, or a parcel heavier than the largest van, and refuse to plan until it is fixed. | Four broken stop files each produce a message naming the line and the fault, the exit status is non-zero, and no plan file is written. |
| Should the vans not be enough for the day | Say so plainly, plan as many stops as fit, and list the stops left over with their total weight so I know how much extra capacity to hire. | A day of 200 stops with only 6 vans prints the count and total weight of unplanned stops, and the planned stops plus the unplanned ones number exactly 200. |
| Once leftover stops are listed | Add a second limit per van, volume in litres next to weight, and make both hold on every route. Show which limit was the tight one on each route. | On a generated day with bulky light parcels every route is within both limits, and the route table has a column naming weight or volume as the tighter limit. |
| Given both limits holding | Save a plan to a text file I can read and load it back, and add a command that prints a single route stop by stop with running load and running distance. | A saved plan reloads to the same total distance to the last digit, and the route command prints a running load that never exceeds the limit and ends at zero back at the depot. |

### S2 — Delivery time windows and service times (add)

**Turn-1 intent:** Customers only accept deliveries between certain hours, and each stop takes time to unload. Add an earliest and latest time to every stop, a service time, and a driving speed, and build plans where every arrival falls inside its window. A van that arrives early waits.

**Fixtures:** A generated day of 300 stops where 40 percent have a two-hour window, 20 percent a one-hour window and the rest are open all day, with service times of 3 to 12 minutes; the generator first lays out 15 hidden routes that meet every window so a feasible plan is known to exist.

**Hidden checks:** The plan covers all 300 stops, the timetable for every route shows arrival, wait, start of service and departure, no service starts outside its window, and the plan uses no more than a stated number of vans above the 15 hidden routes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every arrival falls inside its window | Make the first plan builder aware of time: when choosing where to insert a stop, weigh the extra distance against how much it squeezes the stops after it, and show the gain over ignoring time. | A comparison on the 300-stop day prints vans used and distance for time-aware and time-blind insertion, and the time-aware plan uses fewer vans with zero late arrivals. |
| With waiting time shown per stop | Work out for each stop on a route how much later it could be served without making any later stop late, and use that to test an insertion in constant time rather than walking the whole route. | A test on 5,000 random insertions shows the quick slack test and the full walk of the route agree on feasible or not every time, and the timetable prints the slack column. |
| Where a window simply cannot be met | Let me mark windows as soft with a cost per minute late, so the plan still covers the stop and reports the lateness, while hard windows stay hard. | A day with 10 impossible soft windows is fully planned, the report lists those stops with minutes late and the lateness cost, and no hard window is broken. |
| Should total waiting come out large | Let each van leave the depot later than opening time when that removes waiting, and report total waiting before and after. | Total waiting minutes are printed before and after delayed departures, lower after, with the same stops in the same order and no window broken. |
| Now that departures can move | Make driving time depend on the hour of the day, with a slow morning and evening band from a small speed table, and keep the rule that leaving later never gets you there earlier. | A test over 10,000 random departure pairs confirms a later departure never arrives earlier, and the same route's printed duration is longer in the slow band than at midday. |
| For stops that take two visits' worth of unloading | Allow a stop to have several separate windows in a day, such as morning or late afternoon but not lunchtime, and choose the one that suits the route. | A generated day with 30 split-window stops is planned with every such stop served inside one of its windows, and the timetable names which window was used. |

### S3 — Local search that improves a plan (add)

**Turn-1 intent:** The first plans are only a start. Add an improve command that keeps making small changes, reversing a stretch of a route, moving a stop to another route, swapping stops between routes, and keeps a change only if the plan gets shorter and still meets every rule. Tell me how far the total came down.

**Fixtures:** The 300-stop time-window day; a generated ring day of 120 stops spread evenly on four circles around the depot with vans sized to hold exactly one circle, so the best total is known from geometry; and 200 tiny days of 7 stops for comparison against trying every order.

**Hidden checks:** Improve lowers the total on the 300-stop day by a printed percentage with zero rule breaks, reaches within 1 percent of the known best on the ring day, and matches the try-every-order answer on at least 190 of the 200 tiny days.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the ring day comes within 1 percent | Add moves that exchange whole tails between two routes and that move a run of two or three neighbouring stops together, and print how many improvements each kind of move found. | A move table prints tries and accepted improvements per move kind on the 300-stop day, the new moves account for some accepted changes, and the total is lower than before they existed. |
| With five kinds of move in play | Stop the search getting stuck: add a mode that sometimes accepts a slightly worse plan with a chance that falls over time, driven by a seed, and always keeps the best plan seen. | With the same seed two runs print identical totals, the best-seen total is never worse than plain improvement on the three test days, and it is better on at least one. |
| Once seeded runs repeat exactly | Add a tear-out and rebuild step: remove 10 to 30 percent of stops, chosen at random or as a neighbouring cluster or as the costliest ones, and put them back in the best places. Report which tear-out choice paid off most. | A table prints rounds, improvements and distance gained per tear-out choice, and the total on the 300-stop day is at least a printed percentage below the move-only result. |
| Should fewer vans be possible | Add a phase that tries to empty the shortest route by spreading its stops over the others, since each van costs far more than a few extra kilometres. | On the 300-stop day the van count after the phase is at or below the count before, at most one above the 15 hidden routes, and every stop is still served in its window. |
| Given a time limit I set | Let me cap the search by seconds or by rounds, print progress lines of time against best total, and return the best plan found when the limit is hit. | A 5-second cap returns within 6 seconds with a valid plan, the progress lines never show the best total rising, and a 20-second cap gives a total at or below the 5-second one. |
| Next, for the gap to the best possible | Print a lower bound on the total distance that no plan can beat, from a simple argument I can follow, and show how far the plan is above it. | The bound is at or below the known best on the ring day and the 200 tiny days in a test, and the report prints the plan's percentage above the bound for the 300-stop day. |

### S4 — Plans rechecked by an independent checker (reliability)

**Turn-1 intent:** Before I trust this with a real day I want you to go looking for ways it gives a wrong or rule-breaking plan. Write a separate checker that reads a saved plan and the day's files and recomputes loads, times and distances from scratch without sharing code with the planner, then throw awkward days at the planner and run every result through it. Fix what you find, give each fix a test that would have caught it, and tell me what turned up.

**Fixtures:** A generator of awkward days: stops on top of each other, a stop at the depot, zero-weight parcels, windows one minute wide, windows that close before the depot opens, a single stop, no stops at all, 1,000 stops with one van, and distance tables with zeros and very large entries; plus 500 seeded random days of 20 to 150 stops.

**Hidden checks:** The reply lists each fault found with its cause; every fix has a named test that fails on the old code; the checker passes all 500 random plans with totals matching the planner's to a stated tolerance; and every awkward day ends in a valid plan or a clear message, never a crash.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 500 random plans agree with the checker | Go through every way the three input files can be malformed, cut off halfway, wrong column count, numbers that are not numbers, times like 25:70, a distance table that is not square, and make each give a message with file and line. | A table-driven test feeds at least 30 malformed files and every one ends with a message naming the file and line, a non-zero exit and no partial plan left on disk. |
| Where times are added up along a route | Look for rounding trouble: plans that the planner calls feasible by a hair and the checker calls late, or the other way round. Settle on whole seconds or another exact unit throughout and prove both sides agree. | A test of 2,000 generated routes with windows that close exactly at the arrival second shows the planner and the checker agree on every one, and the reply says which unit is used. |
| Should a saved plan be interrupted while writing | Make saving safe: write to a temporary file and swap it in, so a stop halfway leaves the previous plan intact, and make loading reject a cut-off plan file with a clear message. | A test that stops the save partway finds the earlier plan file unchanged and loadable, and a plan file cut at ten different points is refused each time with the line reached. |
| With the search's bookkeeping under suspicion | After every accepted move in a debug mode, recompute the whole plan's cost and slack from scratch and compare with the running figures the search keeps. Hunt down any drift and fix its cause. | A debug run of 200,000 accepted moves across the five move kinds reports zero mismatches between running and recomputed figures, and any drift found on the way is listed with its test. |
| For days far larger than usual | Run 5,000 stops and 300 vans, and distances up to a hundred thousand kilometres, and look for overflow, runaway memory or a search that never returns. Put sensible limits in place with messages. | The 5,000-stop day returns a checked plan within its time cap with peak memory printed, and oversized distances either work exactly or are refused with the stated limit. |
| Before going further, assuming the hunt has gone quiet | Check the answers themselves a second way: on 300 tiny days of up to 8 stops with windows, compare against trying every assignment and order, and look into every case where the search is beaten by more than a few percent. | The comparison prints how many of the 300 tiny days match the exhaustive best, the worst gap, and for each gap above 3 percent either a fix with a test or a stated reason. |

### S5 — Driver hours, breaks and a mixed fleet (add)

**Turn-1 intent:** Vans and drivers are not all alike. Give each vehicle its own load limit, fixed daily cost, cost per kilometre, and shift start and end, and add the working-time rules: a maximum shift length, a maximum driving time, and a 45-minute break before 4.5 hours of driving have passed. Plans should minimise money, not just distance.

**Fixtures:** A generated day of 400 stops with windows and a fleet of 6 small vans, 10 medium vans and 4 lorries with different limits and costs, some starting at 06:00 and some at 10:00; and a hand-worked route of 9 stops where the break must fall between the fourth and fifth stop.

**Hidden checks:** Every route in the plan is within its own vehicle's limits and shift, each timetable shows a 45-minute break placed before 4.5 hours of driving accumulate, the hand-worked route places the break where expected, and the report prints fixed and running cost per vehicle summing to the total.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After breaks land where the rules need them | Choose the break's place well: take it while waiting for a window when that is possible, so it costs nothing, and report how many breaks were absorbed into waiting. | On the 400-stop day the report prints the number of breaks taken during waits, and total route duration is lower than with breaks always placed at the last allowed moment. |
| With money as the goal | Let the search decide which vehicle type each route should use, swapping a half-empty lorry for a van when that is cheaper, and show the fleet mix before and after. | The fleet mix table shows vehicles used per type before and after, total cost is lower after, and every route still fits its new vehicle. |
| Where some stops need a particular vehicle | Add requirements: a stop can need a tail lift or a refrigerated body, and a vehicle either has it or not. A stop may also bar lorries because of a narrow street. | A day with 50 tail-lift stops and 30 no-lorry stops is planned with every such stop on a suitable vehicle, and the checker confirms it independently. |
| Should overtime be cheaper than another van | Allow a shift to run over by up to a set number of minutes at a cost per minute, and let the plan trade overtime against bringing out an extra vehicle. | With overtime allowed the plan uses at most as many vehicles as without, the report lists overtime minutes and cost per driver, and no shift exceeds the hard cap. |
| Now that overtime is priced | Even out the work: add a setting that penalises the gap between the longest and shortest route durations, and show what balance costs in extra money. | Three settings of the balance weight print the longest-to-shortest duration gap and the total cost, with the gap falling and the cost rising as the weight grows. |
| In case a driver must be back for a second trip | Let a vehicle return to the depot, reload and go out again within one shift, with a reload time, when that beats using another vehicle. | A day with small vans and heavy demand shows at least one vehicle with two trips, loads within the limit on each trip, the reload time in the timetable, and the shift limit kept. |

### S6 — Quicker move evaluation on 2,000-stop days (optimise)

**Turn-1 intent:** Our busiest days have 2,000 stops and the improve step is too slow to be useful in the time I have each morning. Measure where the time goes on a day of that size, tell me, and then make it faster. Plans found from the same seed and the same number of rounds must stay exactly the same unless you tell me why they differ.

**Fixtures:** A seeded generated day of 2,000 stops with windows, 120 mixed vehicles and a full distance table, a fixed budget of search rounds, and the stored plan and total that the present code reaches from seed 7; timings from an optimised build.

**Hidden checks:** A table gives moves evaluated per second, time to finish the round budget and peak memory before and after; the reply says where the time went; the after figures are clearly better; and the plan from seed 7 is identical to the stored one and passes the independent checker.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Stop trying hopeless moves: for each stop keep a short list of its nearest neighbours in distance and in time, and only try moves that bring neighbours together. Show the effect on speed and on final cost. | Moves tried per accepted improvement falls by a printed factor, time to a fixed cost target on the 2,000-stop day is lower, and the final cost is within a stated small margin of the full search. |
| Where a move's cost is still worked out by walking the route | Keep running totals along each route, load so far, time so far, slack, driving since the last break, so that most moves can be judged from a few stored numbers, and update only the routes a move touched. | Average stops visited per move evaluation is printed before and after, much lower after, and the debug mode's recompute-from-scratch comparison reports zero mismatches over 100,000 moves. |
| Next, for the tear-out and rebuild step | Measure the rebuild separately, since it tries every gap for every removed stop, and speed it up by caching the best place for each stop per route until that route changes. | Rebuild time per round on the 2,000-stop day is printed before and after, lower after, with the same stops placed in the same positions for a fixed seed. |
| Should the distance table dominate memory | Measure the memory of the full table for 2,000 and 5,000 places and bring it down, with a compact number type or by storing only what the neighbour lists need plus a fallback. | Peak memory for 2,000 and 5,000 stops is printed before and after, lower after, and every distance lookup in a 1,000,000-pair test returns the same value as the original table. |
| With one thread now quick | Use the other processor cores: run several seeded searches at once with standard threads and keep the best, or split the map into districts improved separately. Results must not depend on thread timing. | With 1, 4 and 8 threads the table prints time and best cost, cost at 8 threads is at or below cost at 1, and two runs with the same seeds and thread count print identical plans. |
| Before leaving the subject, given identical plans from seed 7 | Check the gains on other shapes of day: 200 stops, 5,000 stops, tightly clustered towns, and a day where nearly every stop has a one-hour window. Fix any shape that got slower. | A table gives time to finish the round budget for the four shapes before and after this session, no cell worse than before beyond a stated margin, and every plan passes the checker. |

### S7 — Paired pickups and several depots (add)

**Turn-1 intent:** Some jobs are a pickup at one address and a delivery at another, which must be on the same vehicle with the pickup first. We also run from three depots, each with its own vehicles. Add both, and let the plan decide which depot serves each stop.

**Fixtures:** A generated day of 350 plain deliveries plus 80 pickup-and-delivery pairs across three depots with 10, 8 and 6 vehicles; and a small hand-worked case with 3 pairs and one van where only one order of the six visits is feasible.

**Hidden checks:** Every pair is on one vehicle with the pickup before the delivery, the load along each route rises and falls correctly and never exceeds the limit, each vehicle starts and ends at its own depot, and the hand-worked case gives its one feasible order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every pair rides one vehicle in the right order | Teach the improvement moves about pairs: moving a pickup must move its delivery too, and reversing a stretch must not put a delivery before its pickup. Report how many moves each kind rejects for the pairing rule. | After 100,000 accepted moves on the pairs day the checker finds zero pairing breaks, and the move table has a column of moves refused for the pairing rule. |
| With three depots sharing the work | Allow a vehicle to finish at a different depot from where it started when that saves money, and show how many did. Keep each depot's vehicle count the next morning within a limit I set. | The report lists vehicles ending away from their start, total cost is at or below the fixed-return plan, and no depot ends the day with more vehicles than its limit. |
| Where a parcel must not ride too long | Add a maximum ride time between a pickup and its delivery, for chilled goods, and make the search honour it. | A day where 20 pairs carry a 90-minute ride limit is planned with every one of them delivered within 90 minutes of pickup, shown in a ride-time column. |
| Should a depot run short of stock or doors | Give each depot a limit on total weight it can send out and on how many vehicles can load in the same half hour, and stagger departures to fit. | No depot's outgoing weight exceeds its limit, no half-hour slot has more departures than doors in the printed loading schedule, and all windows are still met. |
| Now that depots have limits | Add returns: empty crates collected at delivery stops that take up space on the way back, so load can grow during a delivery route. | On a day where 100 stops hand back crates, the running load column rises at those stops, never exceeds the limit, and the checker agrees on every route. |
| For stops no depot can serve within the rules | Explain each one: say which rule fails from every depot, the window, the shift, the vehicle requirement, so I can ring the customer with a reason. | A day with 12 deliberately unservable stops prints each with the failing rule per depot, and removing the named rule in a test makes the stop plannable. |

### S8 — Delivery rules gathered in a single model (refactor)

**Turn-1 intent:** I gather the rules now live in too many places: the plan builder, each kind of move, the rebuild step and the timetable printer all carry their own copy of the load, window, break, pairing and depot checks, and adding ride time meant touching most of them. Before re-planning goes in, gather the rules into one place so that a new rule is written once and every part of the search picks it up. Plans and output must not change.

**Fixtures:** Twelve saved days covering every feature so far (plain, windows, soft windows, mixed fleet, breaks, two trips, pairs, three depots, crates, ride limits, 2,000 stops, and the awkward set), each with its stored plan, timetable and report from a fixed seed and round budget.

**Hidden checks:** The whole test suite passes; all twelve days give byte-identical plans, timetables and reports before and after; search speed on the 2,000-stop day is within a stated small margin; and the notes on how the program is organised describe the rule model and how to add a rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the twelve days reproducing exactly | Prove the point by moving one existing rule, the vehicle requirement, to the new form in a single file, and show that no move code mentions tail lifts or refrigeration any more. | A search of the move and rebuild code finds no mention of vehicle requirements, the 50 tail-lift day still plans identically, and the reply names the one file that holds the rule. |
| Next, for the cost side | Distance, fixed cost, overtime, lateness and balance are added up in scattered places with their own weights. Make one cost description that the search, the report and the checker comparison all read. | Every cost term appears once in the cost description, the report's breakdown still sums to the total on all twelve days, and outputs are byte-identical. |
| Where routes are stored as bare lists of numbers | Give routes, stops and vehicles proper types with the running totals kept inside the route, so a move cannot forget to refresh them, and remove the loose index juggling. | The recompute-from-scratch debug mode reports zero mismatches over 100,000 moves, the build has no warnings, and the saved plans are unchanged. |
| Should the five move kinds repeat the same scaffolding | Give moves one shared shape, propose, judge, apply, undo, so the search loop treats them alike and a sixth move is a small addition. Keep the per-move statistics. | The search loop no longer names individual moves, the move table prints the same counts as the stored ones for seed 7, and the reply states how many lines of repeated code went. |
| Once moves share a shape | Separate reading and writing of files from planning, so the planner can be driven from tests with days built in memory, and move the generators and test builders into one place. | At least ten tests now build their day in memory without touching disk, the test count is the same or higher, and command output on the twelve days is unchanged. |
| Before re-planning goes in, provided nothing printed has moved | Lay the crate out in modules by job, input, distances, rules, cost, construction, moves, search, checker, reports, commands, and bring the notes up to date with a line on what each owns. | The build and tests pass with no warnings, the independent checker still shares no code with the rule module, and the notes list each module with its job. |

### S9 — Re-planning while the day is running (add)

**Turn-1 intent:** Plans meet reality by mid-morning. Add a way to take a plan that is already under way and adjust it: new orders ring in, a van breaks down, a customer cancels, a driver is running late. Stops already done stay done, the stop a van is heading to stays its next stop, and everything else may change, but as little as needed.

**Fixtures:** A generated 400-stop day with its morning plan and a seeded event script: at 10:30 thirty new orders arrive, at 11:15 one van breaks down with 14 stops left, at 12:00 ten stops cancel, and two drivers report 25 minutes behind.

**Hidden checks:** After each event the adjusted plan keeps every finished stop where it was, serves every remaining and new stop that can still be served within the rules, passes the independent checker from the current time onward, and prints how many stops changed vehicle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the four events are absorbed | Put a price on disruption: each stop that changes vehicle or moves more than 30 minutes costs something, so the adjusted plan does not reshuffle the whole day for a small saving. Show the trade-off. | Three disruption prices print stops moved and total cost after the 10:30 event, with stops moved falling as the price rises, and price zero giving the cheapest plan. |
| With a broken-down van's stops handed out | Handle its load properly: parcels still on board must be fetched from where it stopped by another vehicle with room, or wait for a rescue vehicle from the depot, whichever is cheaper. | The adjusted plan shows a vehicle visiting the breakdown point before delivering any of the stranded parcels, loads stay within limits, and the cost of both options is printed. |
| When a new order cannot be fitted today | Say so within a second with the reason and the cheapest way to make it fit, such as widening its window by a stated amount or paying a stated overtime. | For five unfittable orders the command prints a reason and a concrete relaxation each, and applying the relaxation in a test makes the order fit. |
| Should an answer be needed while the customer is on the phone | Add a quick quote: given a new order, list the three cheapest feasible slots with vehicle, arrival time and added cost, without changing the plan until I confirm one. | A quote for 50 generated orders returns in a printed average time under a stated limit, each offered slot passes the checker when applied, and the plan file is untouched until confirmed. |
| Now that quotes are quick | Keep a log of every event and every plan version through the day, and add a command that replays the day and shows the plan as it stood at any time. | Replaying the event script from the log reproduces each plan version byte for byte, and the plan at 11:00 shows the 10:30 orders but not the breakdown. |
| For a driver who keeps slipping behind | Project lateness forward from the reported delay, warn which later windows are now at risk, and suggest handing specific stops to a nearby vehicle. | With a 25-minute delay the warning lists the stops whose windows will be missed, the suggested handover removes every one of them from the list, and the receiving route stays feasible. |

### S10 — Route sheets, cost breakdowns and scenarios (add)

**Turn-1 intent:** Finally I need to hand things to people. Print a route sheet per driver with times and what to load in which order, a management summary with costs and how well vehicles are used, and let me run what-if scenarios, one van fewer, wider windows, a later cut-off, and compare them in one table.

**Fixtures:** The 400-stop mixed-fleet day and a scenario file describing five variations of it: one van fewer, one lorry swapped for two vans, all one-hour windows widened to two, overtime banned, and the third depot closed.

**Hidden checks:** A route sheet is written per vehicle with stops in order, arrival times and a loading list in reverse delivery order; the summary's costs sum to the plan total; and the scenario table prints vehicles, distance, cost, late stops and unserved stops for the base day and all five variations.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the scenario table prints six rows | Add per-customer and per-district cost: share each route's cost among its stops in a fair, explained way so I can see which districts lose money at our delivery fee. | The per-stop shares sum to each route's cost exactly, the district table sums to the plan total, and the reply states the sharing rule in two sentences. |
| With costs shared out | Draw each plan as a plain image file with depots, stops and coloured routes, and print measured facts about it, so the picture can be checked without being looked at. | An image file is written for the 400-stop plan, the printed count of distinct route colours equals the number of routes, and the count of stop markers equals the stops planned. |
| Where two plans for the same day differ | Add a compare command that lists stops that changed vehicle, changed position or changed arrival by more than a set number of minutes, with the cost difference by term. | Comparing the base plan with the one-van-fewer plan lists the moved stops, the count matches an independent count in a test, and cost differences by term sum to the total difference. |
| Should the same customers recur every week | Plan a whole week: stops with a visit pattern such as Monday and Thursday, or any two days at least two apart, are assigned to days and then routed, keeping the same driver for the same customer where that is cheap. | A generated week of 900 visits is planned over five days with every visit pattern honoured, each day passing the checker, and the share of customers with a single driver printed. |
| Given a week of plans | Export plans and summaries as comma-separated files that load into a spreadsheet, and read a plan back from such a file after someone has edited the order by hand, checking the edited plan and saying what it breaks. | An exported plan re-imports to the same total, and a hand-edited copy with two stops swapped is accepted with its new cost or refused with the broken rule named. |
| To close the loop on a full day | Run a full drill on a 2,000-stop, three-depot day: build, improve for 60 seconds, check, apply a 20-event script, and print sheets and summary, with the time of each stage and the final gap above the lower bound. | The drill prints a time per stage, the checker passes after every event, 120 or fewer route sheets are written, and the gap above the lower bound is printed as a percentage. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
