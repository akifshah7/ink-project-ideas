# discrete-event-simulation-toolkit — Discrete-event simulation toolkit

## Persona

Operations analyst who tests each feature on realistic invented models and reports the waiting times and counts that came out.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The folder starts as a Go module with a main package for a command called `desim`; the first smoke check schedules three events out of order and prints them fired in time order with the final clock value. Use only the Go standard library, no outside modules and no network. Generated models, traces, results and timing files go in scratch/, which is not kept in the repository, and the ready-made models that ship with the toolkit will live in models/.

## Product thinking

I am an operations analyst and I need a toolkit on my own machine for modelling queues, resources and processes such as clinics, warehouses and call centres. The hard parts are keeping simultaneous events in a fair and repeatable order, describing processes that wait, get interrupted and resume, and above all getting results that are statistically sound rather than one lucky run. The product needs an event calendar, resources and queues, a small modelling language, independent random streams, warm-up handling, replications with confidence ranges, priorities and interruption, breakdowns and shift schedules, experiment grids, a model library and reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Event calendar and clock** (add) | I want to build a discrete-event simulation toolkit in Go called desim, for modelling queues, resources and processes such as clinics, warehouses and call centres. To begin, build the heart of it: a clock and a calendar of future events that fire in time order. | The fired-event log has 10,000 rows with non-decreasing times, and the clock at the end equals the latest event time. | A generated list of 10,000 events with seeded random fire times between 0 and 1,000, each carrying an id. | See S1 | None new |
| 2 | **Resources and queues** (add) | Add things that are in short supply, such as servers, beds and machines, and the queues that form for them. | The log shows the server never serving two customers at once and customers served in arrival order, with a non-zero average wait printed. | A generated single-server set-up with seeded random arrivals averaging one every 10 minutes and service averaging 8 minutes, run for 100,000 customers. | See S2 | None new |
| 3 | **Random streams and seeds** (add) | Randomness has to be trustworthy and repeatable. Build the random number source and the usual distributions from scratch. | The same seed prints the same first ten draws on every run, a different seed prints different ones, and the mean of the million is 0.5 within 0.001. | A generated seed value and a request for 1,000,000 uniform draws between zero and one from the new source. | See S3 | None new |
| 4 | **Process language** (add) | I do not want to write programs for every model. Give me a small text language to describe arrivals, steps, waits, choices and routes. | The model text runs for an 8-hour day and prints jobs arrived, jobs finished and the average time in the system. | A generated model text of about 15 lines describing arrivals every 5 minutes on average, one service step using a clerk, and an exit. | See S4 | None new |
| 5 | **One process engine under everything** (refactor) | The servers, stores and tanks each have their own waiting logic, the early hand-built models drive the calendar directly, and the model language runs through a third path of its own. Tidy this into one process engine: one way for a job to wait, hold, release and move on, used by every kind of resource and by the language, with one place where things worth measuring are announced. That is what proper statistics and, later, interrupting work in progress will need. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date. | The same 40 saved samples give byte-identical logs and reports before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one process engine and what sits on top of it. | A set of 40 seeded sample runs covering every feature so far (calendar workloads, single and several servers, queue orders, stores and tanks, every distribution, changing arrival rates, the clinic and warehouse models in the language), with their logs and reports saved to scratch/ before the tidy-up. | See S5 | None new |
| 6 | **Statistics, warm-up and replications** (add) | The first hours of a run are not typical. Collect statistics properly and throw away the warm-up. Then run a model many times independently and give me averages with confidence ranges I can defend. | The average wait over all jobs prints lower than the average over the jobs after the warm-up cut, and the cut point is stated. Across the 20 clinic runs the output prints the mean wait with a 95 percent range, and the per-run values differ from each other. | A generated single-desk run of 50,000 jobs that starts empty and idle with the load at 90 percent of capacity. Plus a generated two-server clinic model run for 30 simulated days, to be repeated under 20 different seeds. | See S6 | None new |
| 7 | **Hardening models, long runs and repeatability** (reliability) | People will defend decisions with numbers from this, so go looking for faults yourself across everything built so far: broken model text and data files, models that misbehave while running, very long and very large runs, saves interrupted partway, and results compared against textbook answers worked out independently. Fix what you find, each fix with a test that would have caught it, and tell me what you found. | The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, and no run hangs, crashes or prints a not-a-number value. | Generated copies of every kind of input (model text, hourly rate schedule, table of observed values), each damaged on purpose in many ways and kept in scratch/. Plus a set of queue set-ups with known textbook answers at loads from 30 to 95 percent, a run of 100,000,000 events, and models built to go wrong: a step that takes no time in a loop, a resource never released, a negative delay. | See S7 | None new |
| 8 | **Priorities, interruption, breakdowns and shifts** (add) | Some jobs matter more. Let urgent ones jump the queue or even interrupt work in progress. And real resources are not always there, so add failures, repairs, shift patterns and breaks. All of it should be usable from the model language. | Urgent jobs print a shorter average wait than routine ones, and the log shows no routine job starting while an urgent one waits. On the machine run the log shows no job being worked on during any repair period, and the count of failures is close to the run length over 110 hours. | A generated single-server set-up with two job classes, 20 percent urgent and 80 percent routine, at 85 percent load over 50,000 jobs. Plus a generated machine with a mean of 100 hours between failures and a mean repair of 10 hours, fed a steady stream of 30-minute jobs for 100,000 hours. | See S8 | None new |
| 9 | **Speed for big models and many replications** (optimise) | Before I start running whole grids of experiments, make the toolkit quick. Measure first: time 100 replications of the 30-station warehouse model over 30 simulated days each, and tell me events per second, peak memory and where the time goes. Then make it faster, report the numbers before and after, and show the results are unchanged. | The reply gives a breakdown of where the time went, total time, events per second and peak memory before and after, and a comparison showing the results file is byte-identical to the one saved before the change. | The 30-station warehouse model with 5,000 orders a day, run for 30 simulated days under seeds 1 to 100, with the results file saved to scratch/ before any change. | See S9 | None new |
| 10 | **Experiment grids, model library and reports** (add) | Let me vary settings across a grid, such as staff numbers, arrival rates and rules, and run the lot. And ship ready-made models and good reports, so a new analyst can start from something that works. | The grid run writes 240 result rows covering every combination exactly ten times. Running the call-centre model from the library prints results within the stored ranges, and the run report names the model and its seed. | A generated experiment file with three settings, staff from 2 to 5, arrival rate at three levels and two queue rules, giving 24 combinations with 10 replications each. Plus a library folder with one working call-centre model, its settings file and stored expected results. | See S10 | None new |

## Session plans

### S1 — Event calendar and clock (add)

**Turn-1 intent:** I want to build a discrete-event simulation toolkit in Go called desim, for modelling queues, resources and processes such as clinics, warehouses and call centres. To begin, build the heart of it: a clock and a calendar of future events that fire in time order.

**Fixtures:** A generated list of 10,000 events with seeded random fire times between 0 and 1,000, each carrying an id.

**Hidden checks:** The fired-event log has 10,000 rows with non-decreasing times, and the clock at the end equals the latest event time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Fire events scheduled for the same instant in a fixed, documented order, and prove it with a test of 1,000 ties. | A test schedules 1,000 events at one instant, and the fired order matches the documented rule on every one of 20 repeats. |
| With ties firing in the documented order every time | Let an event be cancelled or moved after it was scheduled, and show cancelled events never fire. | Of 5,000 events with 1,200 cancelled and 800 moved, the log shows none of the cancelled ids and each moved id at its new time. |
| Now that cancelled events never fire and moved ones fire at their new time | Schedule and fire 5,000,000 events and report events per second and memory. | The run prints 5,000,000 events fired, events per second and peak memory. |
| Should five million events take longer than a few seconds | Try a different calendar structure, compare the two, and keep the faster. | A two-row table shows events per second for both calendar structures on the same workload, and the kept one is named and is the faster. |
| Given a calendar structure chosen by measurement | Stop a run at a time limit, an event count or a condition, and report why it stopped. | Three runs stop for a time limit, an event count and a condition, and each prints the matching reason with the clock and count at the stop. |
| When each stop rule reports its own reason | Refuse an event scheduled in the past, and add a trace mode that writes every event to a file. | Scheduling an event before the current time returns an error, and the trace file has one line per fired event matching the fired count. |

### S2 — Resources and queues (add)

**Turn-1 intent:** Add things that are in short supply, such as servers, beds and machines, and the queues that form for them.

**Fixtures:** A generated single-server set-up with seeded random arrivals averaging one every 10 minutes and service averaging 8 minutes, run for 100,000 customers.

**Hidden checks:** The log shows the server never serving two customers at once and customers served in arrival order, with a non-zero average wait printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a clean single-server run | Model a single desk with random arrivals and service and compare average wait and queue length with the textbook formula. | Average wait and queue length print beside the single-desk formula values and agree within 3 percent. |
| Provided wait and queue length agree with the formula | Add several servers, limited waiting room, and customers who leave if the wait is too long. | With three servers, room for ten waiting and a 15-minute patience limit, the output prints counts of served, turned away and left, summing to arrivals. |
| As soon as served, turned away and left add up to arrivals | Offer queue orders: first come, last come, shortest job, and random, and show the effect on waits. | A four-row table of average and longest wait per queue order shows shortest-job with the lowest average wait and equal work done in all four. |
| With queue orders changing waits as expected | Let a job need several resources at once without two jobs locking each other out, and detect a deadlock if one arises. | A two-job, two-resource case that would lock up prints a deadlock report naming both jobs, and the same case with ordered claiming finishes. |
| Once a deadlock is reported with both jobs named | Add stores of countable stock and tanks of continuous amounts, with waiting when empty or full. | A store of 50 items and a tank of 1,000 litres never go below zero or above capacity in the log, and the time spent waiting on each prints. |
| Next, with stores and tanks staying inside their limits | Report for every resource: busy share, average and longest queue, and average and longest wait. | The report has one row per resource with busy share, average and longest queue, and average and longest wait. |

### S3 — Random streams and seeds (add)

**Turn-1 intent:** Randomness has to be trustworthy and repeatable. Build the random number source and the usual distributions from scratch.

**Fixtures:** A generated seed value and a request for 1,000,000 uniform draws between zero and one from the new source.

**Hidden checks:** The same seed prints the same first ten draws on every run, a different seed prints different ones, and the mean of the million is 0.5 within 0.001.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Give every source of randomness in a model its own stream that does not overlap the others. | Two named streams from one seed print different draws, and a test over a million draws from each finds no shared run of values. |
| Assuming named streams share no run of values | Add the common distributions: constant-rate arrivals, bell-shaped, skewed service times, triangular, and draws from a table of observed values. | Each of the five distributions prints ten sample draws, and the table-based one returns only values from its generated table of 200 observations. |
| With the five distributions drawing samples | Test each against its expected average, spread and shape over a million draws and print pass or fail. | A table prints measured and expected average and spread plus a shape-test result for each distribution over a million draws, with a pass or fail mark. |
| Now that every distribution passes its shape test | Add arrivals whose rate changes through the day from a schedule. | With a 24-row hourly rate schedule, the arrivals counted per hour over 1,000 simulated days match the schedule within 2 percent. |
| Given hourly arrival counts that follow the schedule | Add paired runs that use mirrored random numbers to cut noise, and report the gain. | The spread of the average wait across 200 plain pairs and 200 mirrored pairs prints, with the mirrored spread smaller and the reduction as a percent. |
| Where mirrored pairs cut the noise | Show that adding a new random element to a model leaves every other stream's draws unchanged. | The draw logs of the existing streams are byte-identical before and after adding a new random element to the model. |

### S4 — Process language (add)

**Turn-1 intent:** I do not want to write programs for every model. Give me a small text language to describe arrivals, steps, waits, choices and routes.

**Fixtures:** A generated model text of about 15 lines describing arrivals every 5 minutes on average, one service step using a clerk, and an exit.

**Hidden checks:** The model text runs for an 8-hour day and prints jobs arrived, jobs finished and the average time in the system.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Describe a three-stage clinic in the language and run it, with error messages that give the line and what was expected. | The three-stage clinic file runs and prints waits per stage, and three planted mistakes each give a message with the line number and the word expected. |
| When mistakes in a model point to their line | Add choices by chance and by condition, loops, and named sub-processes that can be reused. | A model with a 30 percent chance branch, a condition branch, a loop and a reused sub-process prints branch counts near the stated shares. |
| With branches, loops and reused sub-processes counted | Add things happening side by side: split a job into parts, work on them separately, and rejoin. | The split-and-rejoin model logs each job rejoining only after all its parts finish, and jobs out equals jobs in. |
| As soon as split jobs rejoin only when all parts are done | Add attributes on each job, and expressions over them and over system state such as queue length. | A routing rule using a job attribute and the queue length sends jobs as a hand trace of ten jobs predicts. |
| Having seen routing follow the hand trace | Check a model before running: unknown names, unreachable steps, resources never released. | The pre-run check on a faulty model lists an unknown name, an unreachable step and an unreleased resource, each with its line. |
| Before moving on, provided the pre-run check catches all three faults | Describe a warehouse with 30 stations and 5,000 orders a day in the language and run it at good speed. | The 30-station warehouse model handles 5,000 orders in a simulated day and prints its run time and events per second. |

### S5 — One process engine under everything (refactor)

**Turn-1 intent:** The servers, stores and tanks each have their own waiting logic, the early hand-built models drive the calendar directly, and the model language runs through a third path of its own. Tidy this into one process engine: one way for a job to wait, hold, release and move on, used by every kind of resource and by the language, with one place where things worth measuring are announced. That is what proper statistics and, later, interrupting work in progress will need. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date.

**Fixtures:** A set of 40 seeded sample runs covering every feature so far (calendar workloads, single and several servers, queue orders, stores and tanks, every distribution, changing arrival rates, the clinic and warehouse models in the language), with their logs and reports saved to scratch/ before the tidy-up.

**Hidden checks:** The same 40 saved samples give byte-identical logs and reports before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one process engine and what sits on top of it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Now that every model runs on one engine | Servers, stores and tanks still keep three separate waiting lists with three copies of the queue orders. Give them one waiting list that all of them use. | The reply names the duplicate queue code removed, all four queue orders work on servers, stores and tanks alike in a test, and the 40 samples are byte-identical. |
| With one waiting list in use | The rule for events at the same instant is relied on in several places that each sort things their own way. Make the calendar the only place that decides order, and write the rule down once. | The reply lists the places that used to order events themselves, the 1,000-tie test still passes on 20 repeats, and the samples are unchanged. |
| Where the language reader, checker and runner are tangled together | Separate the model language into three clear steps, reading the text, checking it and running it, sharing one description of the model in between, so a new statement is added in one obvious place in each. | The reply shows the three steps and the shared description, every language sample and every error-message test gives identical output, and a note explains how to add a statement. |
| Seeing reports gather their figures by reaching into each resource | Have the engine announce arrivals, starts, finishes, waits and queue changes in one place, and make the existing resource report listen there. | The resource report for each sample is byte-identical, and the reply names the direct look-ups that were removed. |
| Once measurements come from one place | Split the code into packages by subject (calendar, engine, resources, random, language, reports, commands) with a short note at the top of each saying what belongs there. | The reply lists each package with its line count and purpose, no package depends on one above it in the stated order, and the samples and tests are unchanged. |
| Before statistics go in | Tidy the tests too: shared helpers for a single desk and a small clinic, clear names, and no copies of the same check. | The test list prints with the count before and after, every removed test is named beside the one that covers it, and the suite passes. |

### S6 — Statistics, warm-up and replications (add)

**Turn-1 intent:** The first hours of a run are not typical. Collect statistics properly and throw away the warm-up. Then run a model many times independently and give me averages with confidence ranges I can defend.

**Fixtures:** A generated single-desk run of 50,000 jobs that starts empty and idle with the load at 90 percent of capacity. Plus a generated two-server clinic model run for 30 simulated days, to be repeated under 20 different seeds.

**Hidden checks:** The average wait over all jobs prints lower than the average over the jobs after the warm-up cut, and the cut point is stated. Across the 20 clinic runs the output prints the mean wait with a 95 percent range, and the per-run values differ from each other.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Collect per-job figures and time-weighted figures correctly, and show the difference on queue length. | Queue length as seen by arriving jobs and as a time-weighted average print as two different numbers, and the time-weighted one matches a hand-worked ten-event case. |
| With per-job and time-weighted figures both right | Suggest the warm-up length automatically from the data and compare it with a known case. | The suggested warm-up length prints for a run that starts with a planted backlog of 200 jobs and lies near the time the backlog clears. |
| Given a suggested warm-up near the time the backlog clears | Report percentiles, such as the wait 95 in 100 jobs stay under, without storing every value. | The reported 95 percent wait is within 2 percent of the value from sorting all stored waits, while memory use stays flat as the run grows. |
| Once percentiles come out right with flat memory | Keep adding replications until the range on a chosen measure is narrower than a target, and report how many it took. | The stopping rule prints the number of replications used and a final range half-width at or below the target. |
| Now that replications stop when the range is narrow enough | Compare two designs with matched random numbers and say whether the difference is real. | The paired comparison of two designs prints the mean difference, its range and a verdict, and the matched-seed range is narrower than the unmatched one. |
| Then, with paired comparisons giving a verdict | Check on a model with a known answer that the 95 percent ranges really cover the truth about 95 times in 100. | On a single-desk model with a known wait, 1,000 separate ranges are built and the share containing the true value prints between 93 and 97 percent. |

### S7 — Hardening models, long runs and repeatability (reliability)

**Turn-1 intent:** People will defend decisions with numbers from this, so go looking for faults yourself across everything built so far: broken model text and data files, models that misbehave while running, very long and very large runs, saves interrupted partway, and results compared against textbook answers worked out independently. Fix what you find, each fix with a test that would have caught it, and tell me what you found.

**Fixtures:** Generated copies of every kind of input (model text, hourly rate schedule, table of observed values), each damaged on purpose in many ways and kept in scratch/. Plus a set of queue set-ups with known textbook answers at loads from 30 to 95 percent, a run of 100,000,000 events, and models built to go wrong: a step that takes no time in a loop, a resource never released, a negative delay.

**Hidden checks:** The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, and no run hangs, crashes or prints a not-a-number value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Having heard the first list of faults | Go through every way a model text, a rate schedule or a table of observed values can be malformed: cut off halfway, an unclosed block, a name used twice, text where a number belongs, a rate below zero, an empty file. Make sure each gives a clear message with the line, not a crash. | A table lists each kind of damage tried on each of the three kinds of file with the message it now gives, every case exits with a non-zero code, and each has a test. |
| With broken files answered clearly | Catch models that go wrong while running: a loop of steps that takes no time and so never lets the clock move, a job that holds a resource for ever, a negative delay, a division by zero in an expression. Stop with the line of the model and what happened. | Each planted misbehaving model stops with a named message giving the model line and the clock, within a stated number of events, and each has a test. |
| For answers that can be worked out a second way | Check the toolkit against textbook results it does not share code with: one desk, several servers, limited waiting room and two desks in a row, at five loads each, using replications so the comparison is a range and not one number. | A table prints the textbook value and the simulated range for wait and queue length in every case, the range covers the textbook value in at least 19 of 20 rows, and each case is a test. |
| Whenever a run is far longer than any tried so far | Run 100,000,000 events and a clock that reaches very large times, and look for trouble: counts that wrap, small service times lost when added to a huge clock value, averages that lose accuracy, memory that creeps up. | The long run prints its event count, final clock, peak memory at ten points through the run and the average wait beside the textbook value, with memory flat and the average inside tolerance. |
| Now that long runs hold up | Make writing trace files and results files safe against being interrupted: cut the write at many points and show that what is on disk is either the old file, the new one, or a file whose last whole row is good and which is reported as cut short. | A test cuts the write at 200 points for a trace file and for a results file, and each time the file loads whole or is reported as cut short with the number of good rows. |
| Should the same seed ever give two different answers | Prove repeatability a harder way: run every seeded sample twenty times in separate processes and remove any place where the order of an unordered collection, the time of day or the number of cores leaks into the result. | A table shows each sample byte-identical across the twenty runs, and every leak found on the way is named with its test. |

### S8 — Priorities, interruption, breakdowns and shifts (add)

**Turn-1 intent:** Some jobs matter more. Let urgent ones jump the queue or even interrupt work in progress. And real resources are not always there, so add failures, repairs, shift patterns and breaks. All of it should be usable from the model language.

**Fixtures:** A generated single-server set-up with two job classes, 20 percent urgent and 80 percent routine, at 85 percent load over 50,000 jobs. Plus a generated machine with a mean of 100 hours between failures and a mean repair of 10 hours, fed a steady stream of 30-minute jobs for 100,000 hours.

**Hidden checks:** Urgent jobs print a shorter average wait than routine ones, and the log shows no routine job starting while an urgent one waits. On the machine run the log shows no job being worked on during any repair period, and the count of failures is close to the run length over 110 hours.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add priority classes in queues and report waits by class. | With four priority classes the waits by class print in rising order from the most to the least urgent. |
| With waits by class in rising order | Let an urgent job interrupt a lower one, which later resumes where it stopped or starts again, by setting. | The log shows interrupted jobs later finishing, with total service equal to the original time under resume and longer under restart. |
| Once interrupted jobs resume or restart by setting | Prevent low-priority jobs waiting forever by raising priority with age, and show the effect. | The longest wait of the lowest class prints with and without ageing and is shorter with it, at the cost of a small rise for the top class. |
| Given ageing that rescues the lowest class | Give a machine random time between failures and repair time, and report availability against the expected figure. | The measured availability prints beside the expected 100 in 110 and agrees within 1 percent. |
| When measured availability matches 100 in 110 | Choose what happens to the job in hand at failure: wait, restart or move elsewhere. | Under the three settings the job in hand at a failure is seen to wait, to restart from zero or to finish on a second machine, with counts of each. |
| Assuming the job in hand is handled as each setting says | Add shift calendars: capacity that changes by hour and weekday, read from a file, with a rule for work in hand at shift end. | A generated calendar file of weekday shifts loads, capacity in the log follows it hour by hour, and work in hand at shift end follows the stated rule. |

### S9 — Speed for big models and many replications (optimise)

**Turn-1 intent:** Before I start running whole grids of experiments, make the toolkit quick. Measure first: time 100 replications of the 30-station warehouse model over 30 simulated days each, and tell me events per second, peak memory and where the time goes. Then make it faster, report the numbers before and after, and show the results are unchanged.

**Fixtures:** The 30-station warehouse model with 5,000 orders a day, run for 30 simulated days under seeds 1 to 100, with the results file saved to scratch/ before any change.

**Hidden checks:** The reply gives a breakdown of where the time went, total time, events per second and peak memory before and after, and a comparison showing the results file is byte-identical to the one saved before the change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | The model language is being worked out afresh at every step of every job. Prepare each model once before the run, names looked up and expressions ready, and report steps per second before and after. | Language steps per second print before and after, and the results file is unchanged. |
| Should the calendar show up as the next slow spot | Count how much memory is handed out per event and cut it by reusing event records, and report the figures before and after. | Memory handed out per event and events per second print before and after on the five-million-event workload, and the fired-event log is unchanged. |
| With one run as quick as it will go | Run 100 replications across processor cores, with results identical to running them one after another. | The results file from 100 replications on several cores is byte-identical to the one-after-another file. |
| Now that several cores give the same file | Look at what the statistics cost: measure the share of run time spent collecting figures, and make collecting cheap for measures nobody asked for. | The share of time spent on statistics prints before and after, and every reported figure is unchanged. |
| Where a very long run keeps every job in memory | Run ten million jobs through the warehouse and keep memory flat by letting finished jobs go and keeping only running summaries. | Peak memory prints at ten points through the run before and after, the after figures stay level, and the report matches the one from before. |
| Before leaving speed work | Add a timing command that runs a fixed set of standard workloads (calendar, single desk, clinic, warehouse, 20 replications) and writes the times to a file, so a later slowdown is noticed at once. | The timing command prints one row per workload, writes them to a file, and a second run prints the percent change against that file for each row. |

### S10 — Experiment grids, model library and reports (add)

**Turn-1 intent:** Let me vary settings across a grid, such as staff numbers, arrival rates and rules, and run the lot. And ship ready-made models and good reports, so a new analyst can start from something that works.

**Fixtures:** A generated experiment file with three settings, staff from 2 to 5, arrival rate at three levels and two queue rules, giving 24 combinations with 10 replications each. Plus a library folder with one working call-centre model, its settings file and stored expected results.

**Hidden checks:** The grid run writes 240 result rows covering every combination exactly ten times. Running the call-centre model from the library prints results within the stored ranges, and the run report names the model and its seed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print a table of results with ranges and mark the best cell under a chosen measure. | A table prints mean and range per cell, with one mark on the cell with the best value of the chosen measure. |
| With the best cell marked in the table | Resume a grid that was stopped halfway without redoing finished cells. | A grid stopped after 9 cells resumes, the log shows only the other 15 run, and the final table equals that of an unbroken run. |
| As soon as a stopped grid resumes without redoing finished cells | Search for the cheapest staffing that keeps the 95 percent wait under a target. | The search prints the cheapest staffing whose 95 percent wait is under the target, and the next cheaper staffing is shown to miss it. |
| Following a staffing answer with the next cheaper one shown to miss | Include library models written in the language: clinic, call centre, warehouse, repair shop, each with a test of expected results. | Four library models each have a test that passes, and breaking one model's service time makes only that test fail. |
| Now that four library models each pass their own test | Write a plain-text report for a run: model summary, settings, seeds, results with ranges, and warnings. | The report file has sections for summary, settings, seeds, results with ranges and warnings, and its numbers match the results file. |
| Finally, once the run report matches the results file | Add a self-test that runs every library model briefly and compares with stored figures. | The self-test prints one pass or fail line per library model against stored figures and exits zero when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
