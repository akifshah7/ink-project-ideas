# discrete-event-simulation-toolkit — Discrete-event simulation toolkit

## Persona

Operations analyst who tests each feature on realistic invented models and reports the waiting times and counts that came out.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am an operations analyst and I need a toolkit on my own machine for modelling queues, resources and processes such as clinics, warehouses and call centres. The hard parts are keeping simultaneous events in a fair and repeatable order, describing processes that wait, get interrupted and resume, and above all getting results that are statistically sound rather than one lucky run. The product needs an event calendar, resources and queues, a small modelling language, independent random streams, warm-up handling, replications with confidence ranges, priorities and interruption, breakdowns and shift schedules, experiment grids, a model library and reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Event calendar and clock** (add) | Build the heart of it: a clock and a calendar of future events that fire in time order. | The fired-event log has 10,000 rows with non-decreasing times, and the clock at the end equals the latest event time. | A generated list of 10,000 events with seeded random fire times between 0 and 1,000, each carrying an id. | See S1 | None new |
| 2 | **Resources and queues** (add) | Add things that are in short supply, such as servers, beds and machines, and the queues that form for them. | The log shows the server never serving two customers at once and customers served in arrival order, with a non-zero average wait printed. | A generated single-server set-up with seeded random arrivals averaging one every 10 minutes and service averaging 8 minutes, run for 100,000 customers. | See S2 | None new |
| 3 | **Process language** (add) | I do not want to write programs for every model. Give me a small text language to describe arrivals, steps, waits, choices and routes. | The model text runs for an 8-hour day and prints jobs arrived, jobs finished and the average time in the system. | A generated model text of about 15 lines describing arrivals every 5 minutes on average, one service step using a clerk, and an exit. | See S3 | None new |
| 4 | **Random streams and seeds** (add) | Randomness has to be trustworthy and repeatable. Build the random number source and the usual distributions from scratch. | The same seed prints the same first ten draws on every run, a different seed prints different ones, and the mean of the million is 0.5 within 0.001. | A generated seed value and a request for 1,000,000 uniform draws between zero and one from the new source. | See S4 | None new |
| 5 | **Statistics and warm-up** (add) | The first hours of a run are not typical. Collect statistics properly and throw away the warm-up. | The average wait over all jobs prints lower than the average over the jobs after the warm-up cut, and the cut point is stated. | A generated single-desk run of 50,000 jobs that starts empty and idle with the load at 90 percent of capacity. | See S5 | None new |
| 6 | **Replications and confidence ranges** (add) | Run a model many times independently and give me averages with confidence ranges I can defend. | The output prints the mean wait across the 20 runs with a 95 percent range, and the per-run values differ from each other. | A generated two-server clinic model run for 30 simulated days, to be repeated under 20 different seeds. | See S6 | None new |
| 7 | **Priorities and pre-emption** (add) | Some jobs matter more. Let urgent ones jump the queue or even interrupt work in progress. | Urgent jobs print a shorter average wait than routine ones, and the log shows no routine job starting while an urgent one waits. | A generated single-server set-up with two job classes, 20 percent urgent and 80 percent routine, at 85 percent load over 50,000 jobs. | See S7 | None new |
| 8 | **Breakdowns and schedules** (add) | Real resources are not always there. Add failures, repairs, shift patterns and breaks. | The log shows no job being worked on during any repair period, and the count of failures is close to the run length over 110 hours. | A generated machine with a mean of 100 hours between failures and a mean repair of 10 hours, fed a steady stream of 30-minute jobs for 100,000 hours. | See S8 | None new |
| 9 | **Experiment grids** (add) | Let me vary settings across a grid, such as staff numbers, arrival rates and rules, and run the lot. | The run writes 240 result rows covering every combination exactly ten times. | A generated experiment file with three settings, staff from 2 to 5, arrival rate at three levels and two queue rules, giving 24 combinations with 10 replications each. | See S9 | None new |
| 10 | **Model library and reports** (add) | Ship ready-made models and good reports, so a new analyst can start from something that works. | Running the model from the library prints results within the stored ranges, and the run report names the model and its seed. | A generated library folder with one working call-centre model, its settings file and stored expected results. | See S10 | None new |

## Session plans

### S1 — Event calendar and clock (add)

**Turn-1 intent:** Build the heart of it: a clock and a calendar of future events that fire in time order.

**Fixtures:** A generated list of 10,000 events with seeded random fire times between 0 and 1,000, each carrying an id.

**Hidden checks:** The fired-event log has 10,000 rows with non-decreasing times, and the clock at the end equals the latest event time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Fire events scheduled for the same instant in a fixed, documented order, and prove it with a test of 1,000 ties. | A test schedules 1,000 events at one instant, and the fired order matches the documented rule on every one of 20 repeats. |
| If ties are ordered | Let an event be cancelled or moved after it was scheduled, and show cancelled events never fire. | Of 5,000 events with 1,200 cancelled and 800 moved, the log shows none of the cancelled ids and each moved id at its new time. |
| Once cancelling works | Schedule and fire 5,000,000 events and report events per second and memory. | The run prints 5,000,000 events fired, events per second and peak memory. |
| If that is slow | Try a different calendar structure, compare the two, and keep the faster. | A two-row table shows events per second for both calendar structures on the same workload, and the kept one is named and is the faster. |
| Once the calendar is fast | Stop a run at a time limit, an event count or a condition, and report why it stopped. | Three runs stop for a time limit, an event count and a condition, and each prints the matching reason with the clock and count at the stop. |
| If stop rules work | Refuse an event scheduled in the past, and add a trace mode that writes every event to a file. | Scheduling an event before the current time returns an error, and the trace file has one line per fired event matching the fired count. |

### S2 — Resources and queues (add)

**Turn-1 intent:** Add things that are in short supply, such as servers, beds and machines, and the queues that form for them.

**Fixtures:** A generated single-server set-up with seeded random arrivals averaging one every 10 minutes and service averaging 8 minutes, run for 100,000 customers.

**Hidden checks:** The log shows the server never serving two customers at once and customers served in arrival order, with a non-zero average wait printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Model a single desk with random arrivals and service and compare average wait and queue length with the textbook formula. | Average wait and queue length print beside the single-desk formula values and agree within 3 percent. |
| If the formula matches | Add several servers, limited waiting room, and customers who leave if the wait is too long. | With three servers, room for ten waiting and a 15-minute patience limit, the output prints counts of served, turned away and left, summing to arrivals. |
| Once leaving works | Offer queue orders: first come, last come, shortest job, and random, and show the effect on waits. | A four-row table of average and longest wait per queue order shows shortest-job with the lowest average wait and equal work done in all four. |
| If orders differ as expected | Let a job need several resources at once without two jobs locking each other out, and detect a deadlock if one arises. | A two-job, two-resource case that would lock up prints a deadlock report naming both jobs, and the same case with ordered claiming finishes. |
| Once deadlock is detected | Add stores of countable stock and tanks of continuous amounts, with waiting when empty or full. | A store of 50 items and a tank of 1,000 litres never go below zero or above capacity in the log, and the time spent waiting on each prints. |
| If stores work | Report for every resource: busy share, average and longest queue, and average and longest wait. | The report has one row per resource with busy share, average and longest queue, and average and longest wait. |

### S3 — Process language (add)

**Turn-1 intent:** I do not want to write programs for every model. Give me a small text language to describe arrivals, steps, waits, choices and routes.

**Fixtures:** A generated model text of about 15 lines describing arrivals every 5 minutes on average, one service step using a clerk, and an exit.

**Hidden checks:** The model text runs for an 8-hour day and prints jobs arrived, jobs finished and the average time in the system.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Describe a three-stage clinic in the language and run it, with error messages that give the line and what was expected. | The three-stage clinic file runs and prints waits per stage, and three planted mistakes each give a message with the line number and the word expected. |
| If errors point to the line | Add choices by chance and by condition, loops, and named sub-processes that can be reused. | A model with a 30 percent chance branch, a condition branch, a loop and a reused sub-process prints branch counts near the stated shares. |
| Once branching works | Add things happening side by side: split a job into parts, work on them separately, and rejoin. | The split-and-rejoin model logs each job rejoining only after all its parts finish, and jobs out equals jobs in. |
| If split and rejoin work | Add attributes on each job, and expressions over them and over system state such as queue length. | A routing rule using a job attribute and the queue length sends jobs as a hand trace of ten jobs predicts. |
| Once expressions work | Check a model before running: unknown names, unreachable steps, resources never released. | The pre-run check on a faulty model lists an unknown name, an unreachable step and an unreleased resource, each with its line. |
| If checks catch faults | Describe a warehouse with 30 stations and 5,000 orders a day in the language and run it at good speed. | The 30-station warehouse model handles 5,000 orders in a simulated day and prints its run time and events per second. |

### S4 — Random streams and seeds (add)

**Turn-1 intent:** Randomness has to be trustworthy and repeatable. Build the random number source and the usual distributions from scratch.

**Fixtures:** A generated seed value and a request for 1,000,000 uniform draws between zero and one from the new source.

**Hidden checks:** The same seed prints the same first ten draws on every run, a different seed prints different ones, and the mean of the million is 0.5 within 0.001.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give every source of randomness in a model its own stream that does not overlap the others. | Two named streams from one seed print different draws, and a test over a million draws from each finds no shared run of values. |
| If streams are separate | Add the common distributions: constant-rate arrivals, bell-shaped, skewed service times, triangular, and draws from a table of observed values. | Each of the five distributions prints ten sample draws, and the table-based one returns only values from its generated table of 200 observations. |
| Once distributions exist | Test each against its expected average, spread and shape over a million draws and print pass or fail. | A table prints measured and expected average and spread plus a shape-test result for each distribution over a million draws, with a pass or fail mark. |
| If the tests pass | Add arrivals whose rate changes through the day from a schedule. | With a 24-row hourly rate schedule, the arrivals counted per hour over 1,000 simulated days match the schedule within 2 percent. |
| Once changing rates work | Add paired runs that use mirrored random numbers to cut noise, and report the gain. | The spread of the average wait across 200 plain pairs and 200 mirrored pairs prints, with the mirrored spread smaller and the reduction as a percent. |
| If mirrored runs help | Show that adding a new random element to a model leaves every other stream's draws unchanged. | The draw logs of the existing streams are byte-identical before and after adding a new random element to the model. |

### S5 — Statistics and warm-up (add)

**Turn-1 intent:** The first hours of a run are not typical. Collect statistics properly and throw away the warm-up.

**Fixtures:** A generated single-desk run of 50,000 jobs that starts empty and idle with the load at 90 percent of capacity.

**Hidden checks:** The average wait over all jobs prints lower than the average over the jobs after the warm-up cut, and the cut point is stated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Collect per-job figures and time-weighted figures correctly, and show the difference on queue length. | Queue length as seen by arriving jobs and as a time-weighted average print as two different numbers, and the time-weighted one matches a hand-worked ten-event case. |
| If both kinds are right | Suggest the warm-up length automatically from the data and compare it with a known case. | The suggested warm-up length prints for a run that starts with a planted backlog of 200 jobs and lies near the time the backlog clears. |
| Once warm-up is suggested | Report percentiles, such as the wait 95 in 100 jobs stay under, without storing every value. | The reported 95 percent wait is within 2 percent of the value from sorting all stored waits, while memory use stays flat as the run grows. |
| If percentiles are right | Give an honest range from one long run by grouping it into batches, checking the batches are independent enough. | The batch report prints the batch count, the link between neighbouring batch means and a range, and warns when that link is above the stated limit. |
| Once batch ranges work | Record a time series of any measure at fixed intervals to a file. | The series file has one row per interval with time and value, and the row count equals run length over interval. |
| If series are written | Print a text histogram of waits and flag when a system never settles because load exceeds capacity. | A text histogram of waits prints with counts per bin summing to the job count, and a run at 110 percent load carries a never-settles flag. |

### S6 — Replications and confidence ranges (add)

**Turn-1 intent:** Run a model many times independently and give me averages with confidence ranges I can defend.

**Fixtures:** A generated two-server clinic model run for 30 simulated days, to be repeated under 20 different seeds.

**Hidden checks:** The output prints the mean wait across the 20 runs with a 95 percent range, and the per-run values differ from each other.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run 100 replications across processor cores, with results identical to running them one after another. | The results file from 100 replications on several cores is byte-identical to the one-after-another file. |
| If results are identical | Keep adding replications until the range on a chosen measure is narrower than a target, and report how many it took. | The stopping rule prints the number of replications used and a final range half-width at or below the target. |
| Once the stopping rule works | Compare two designs with matched random numbers and say whether the difference is real. | The paired comparison of two designs prints the mean difference, its range and a verdict, and the matched-seed range is narrower than the unmatched one. |
| If the comparison is sound | Compare ten designs at once and pick the best with a stated chance of being right. | Ten designs with one planted best are compared, the best is named with the stated chance, and over 100 repeats the planted one is picked at least that often. |
| Once selection works | Check on a model with a known answer that the 95 percent ranges really cover the truth about 95 times in 100. | On a single-desk model with a known wait, 1,000 separate ranges are built and the share containing the true value prints between 93 and 97 percent. |
| If coverage is right | Save every replication's results to a file so ranges can be recomputed later. | A file with one row per replication is saved, and ranges recomputed from it equal the printed ones with no run logged. |

### S7 — Priorities and pre-emption (add)

**Turn-1 intent:** Some jobs matter more. Let urgent ones jump the queue or even interrupt work in progress.

**Fixtures:** A generated single-server set-up with two job classes, 20 percent urgent and 80 percent routine, at 85 percent load over 50,000 jobs.

**Hidden checks:** Urgent jobs print a shorter average wait than routine ones, and the log shows no routine job starting while an urgent one waits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add priority classes in queues and report waits by class. | With four priority classes the waits by class print in rising order from the most to the least urgent. |
| If waits by class print | Let an urgent job interrupt a lower one, which later resumes where it stopped or starts again, by setting. | The log shows interrupted jobs later finishing, with total service equal to the original time under resume and longer under restart. |
| Once interruption works | Prevent low-priority jobs waiting forever by raising priority with age, and show the effect. | The longest wait of the lowest class prints with and without ageing and is shorter with it, at the cost of a small rise for the top class. |
| If ageing works | Let a waiting job give up, or be moved to another queue, when a deadline passes. | Counts of jobs that gave up and jobs moved to the second queue print, and none of them waited longer than its deadline. |
| Once deadlines work | Expose all of this in the modelling language and check an emergency-room model against hand-worked cases. | An emergency-room model in the language reproduces three hand-worked cases of five jobs each, event for event. |
| If the model matches | Handle an interrupt arriving at the same instant the job finishes, in a defined way, with a test. | A test with an interrupt and a finish at the same instant gives the documented outcome on every one of 100 repeats. |

### S8 — Breakdowns and schedules (add)

**Turn-1 intent:** Real resources are not always there. Add failures, repairs, shift patterns and breaks.

**Fixtures:** A generated machine with a mean of 100 hours between failures and a mean repair of 10 hours, fed a steady stream of 30-minute jobs for 100,000 hours.

**Hidden checks:** The log shows no job being worked on during any repair period, and the count of failures is close to the run length over 110 hours.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give a machine random time between failures and repair time, and report availability against the expected figure. | The measured availability prints beside the expected 100 in 110 and agrees within 1 percent. |
| If availability matches | Choose what happens to the job in hand at failure: wait, restart or move elsewhere. | Under the three settings the job in hand at a failure is seen to wait, to restart from zero or to finish on a second machine, with counts of each. |
| Once job handling works | Add shift calendars: capacity that changes by hour and weekday, read from a file, with a rule for work in hand at shift end. | A generated calendar file of weekday shifts loads, capacity in the log follows it hour by hour, and work in hand at shift end follows the stated rule. |
| If shifts work | Make repairs need a repair crew that is itself a limited resource. | With five machines and one crew, the log never shows two repairs at once, and the average wait for the crew prints. |
| Once repair crews queue | Add planned maintenance that waits for a quiet moment within a window. | Every planned maintenance starts inside its window, and the report prints how many started at an idle moment and how many were forced at the window's end. |
| If maintenance fits its window | Reject a calendar with overlapping shifts or negative capacity with a clear message. | A calendar with two overlapping shifts, and one with a capacity of minus one, are each rejected with the line and reason. |

### S9 — Experiment grids (add)

**Turn-1 intent:** Let me vary settings across a grid, such as staff numbers, arrival rates and rules, and run the lot.

**Fixtures:** A generated experiment file with three settings, staff from 2 to 5, arrival rate at three levels and two queue rules, giving 24 combinations with 10 replications each.

**Hidden checks:** The run writes 240 result rows covering every combination exactly ten times.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define an experiment file naming the settings and their values, and run every combination with replications. | The experiment file's listed values multiply to the number of cells run, and the results file has that many cells times the replication count. |
| If the grid runs | Print a table of results with ranges and mark the best cell under a chosen measure. | A table prints mean and range per cell, with one mark on the cell with the best value of the chosen measure. |
| Once the best cell is marked | Resume a grid that was stopped halfway without redoing finished cells. | A grid stopped after 9 cells resumes, the log shows only the other 15 run, and the final table equals that of an unbroken run. |
| If resume works | For a large grid, run a chosen fraction that still shows each setting's main effect, and report the effects. | For a grid of 64 cells a chosen 16 are run, and each setting's printed main effect is close to the one from the full grid. |
| Once effects are reported | Search for the cheapest staffing that keeps the 95 percent wait under a target. | The search prints the cheapest staffing whose 95 percent wait is under the target, and the next cheaper staffing is shown to miss it. |
| If the search finds an answer | Report how the answer changes if arrivals are 10 percent higher than assumed. | The answer for arrivals 10 percent higher prints beside the original with the change in staff and cost. |

### S10 — Model library and reports (add)

**Turn-1 intent:** Ship ready-made models and good reports, so a new analyst can start from something that works.

**Fixtures:** A generated library folder with one working call-centre model, its settings file and stored expected results.

**Hidden checks:** Running the model from the library prints results within the stored ranges, and the run report names the model and its seed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Include library models written in the language: clinic, call centre, warehouse, repair shop, each with a test of expected results. | Four library models each have a test that passes, and breaking one model's service time makes only that test fail. |
| If library models pass | Let a model include and adjust another model, and reject circular includes. | A model that includes the clinic and changes its staff count runs with the changed value, and two models including each other are rejected with both names. |
| Once includes work | Write a plain-text report for a run: model summary, settings, seeds, results with ranges, and warnings. | The report file has sections for summary, settings, seeds, results with ranges and warnings, and its numbers match the results file. |
| If the report is written | Export results as comma-separated files with a description of each column. | Comma-separated files are written with a notes file describing every column, and the row counts match the results. |
| Once exports work | Add a check command that validates any model and experiment file without running them. | The check command passes all library files with no simulation event logged, and reports a planted unknown resource name with its line. |
| If the check command works | Add a self-test that runs every library model briefly and compares with stored figures. | The self-test prints one pass or fail line per library model against stored figures and exits zero when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
