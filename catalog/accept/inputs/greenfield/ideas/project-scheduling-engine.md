# project-scheduling-engine — Project scheduling engine

## Persona

Project manager who tries each change on a realistic plan of a few hundred tasks and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a project manager and I need a scheduling tool I can run on my own machine that works out dates from tasks, dependencies, calendars and people, and explains why the end date is what it is. The hard parts are the ones spreadsheets get wrong: dependencies with lags and fixed dates, working days that differ between teams, people booked on two things at once, and estimates that are really ranges. I need a task file format, critical path analysis with a plain explanation, calendars and holidays, resource assignment and levelling, baselines and progress tracking, uncertain durations, what-if scenarios, several projects sharing one pool of people, and text charts and reports I can paste into an update.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Task file and dependencies** (add) | I want to write a plan as a text file: tasks with an identifier, a name, a duration and what each one depends on, grouped under summary tasks. Read it, and make a sample plan of about 200 tasks for an office move so we have something to test with. | The read command reports 200 tasks, 12 summaries and the dependency count, and prints each summary with the number of tasks under it. | A generated plan file of 200 tasks for an office move, under 12 summary tasks, with durations of 1 to 15 days and about 260 dependencies. | See S1 | None new |
| 2 | **Critical path** (add) | Work out the schedule. For every task give me the earliest and latest start and finish and the slack, the project end date, and the chain of tasks that sets it. | The schedule prints earliest and latest start and finish and slack for all 60 tasks, the project length is 47 days, the 9 chain tasks have zero slack, and the 10 hand-worked values match. | A generated plan of 60 tasks with a known longest chain of 9 tasks totalling 47 days and hand-worked slack values for 10 tasks. | See S2 | None new |
| 3 | **Calendars and holidays** (add) | Durations are working days, not calendar days. Add a project calendar with working weekdays, working hours and a holidays file, and schedule to real dates. | A 3-day task starting Thursday finishes the next Monday, no task starts or finishes on a weekend or holiday, and the project end date matches a hand count of working days. | A generated calendar with a Monday-to-Friday week, 8 working hours a day and a holidays file of 10 dates, applied to a 40-task plan starting on a Thursday. | See S3 | None new |
| 4 | **Resource assignment** (add) | Add people and equipment. A resource file lists each with a calendar, availability and cost rate; tasks are assigned resources at a number of units, and I want to see who is doing what and when. | The assignment listing shows each resource's tasks with dates and units, every assigned task names a resource in the file, and total assigned hours equal the sum over tasks of duration times units. | A generated resource file of 12 people and 3 pieces of equipment with calendars, availability and cost rates, assigned across an 80-task plan. | See S4 | None new |
| 5 | **Resource levelling** (add) | The plan has people double-booked. Shift tasks so nobody is over their availability, lengthen the project as little as possible, and tell me what moved and why. | After levelling the weekly load table shows no person over their available hours, every dependency still holds, and the output lists each moved task with its old and new dates. | A generated plan of 50 tasks and 6 people with 8 planted double-bookings in three different weeks. | See S5 | None new |
| 6 | **Baselines and progress** (add) | Once work starts I need to track it. Save the approved plan as a baseline, record actual starts, finishes and percent done as of a status date, and reschedule what remains. | The baseline file is written and unchanged by later steps, the 20 finished tasks show their actual dates, and all remaining work is scheduled on or after the status date. | A generated 60-task plan with a saved baseline and a progress file as of day 30 holding 20 finished, 8 part-done and 4 late-starting tasks. | See S6 | None new |
| 7 | **Uncertain durations** (add) | My estimates are ranges. Let a task carry best, likely and worst durations, run the schedule thousands of times with random draws, and tell me the chance of hitting a date. | The output prints a chance of meeting the target between 0 and 100 percent that is the same on two runs with seed 31, and every run's end date lies between the all-best and all-worst end dates. | A generated plan of 40 tasks each with best, likely and worst durations, a target date 10 days after the likely-case end, and seed 31 for 2,000 runs. | See S7 | None new |
| 8 | **What-if scenarios** (add) | I want to try changes without touching the real plan. A scenario is a small file of changes on top of the plan (add a person, drop a task, change a duration, move a date), and I want to compare the outcomes. | Each scenario prints its own end date and cost, the dropped task is absent and the changed duration present in its schedule, and the base plan file is byte-for-byte unchanged. | A generated base plan of 80 tasks and three scenario files of 2 to 5 changes each (add a person, drop a task, change a duration, move a date). | See S8 | None new |
| 9 | **Multi-project portfolio** (add) | I run several projects that share people. Load a portfolio of plans with one shared resource pool, links between projects, and a priority for each project. | The load command reports 4 projects, 200 tasks, 15 shared people and 6 cross-project links, and each project prints its priority and end date. | A generated portfolio of 4 plans of 50 tasks each with priorities 1 to 4, a shared pool of 15 people and 6 links between projects. | See S9 | None new |
| 10 | **Text charts and reports** (add) | Finish with output I can paste into an update. Draw the schedule as a text bar chart on a time scale, with the critical tasks marked, and write a status report file. | The text chart has one row per task on a weekly scale, the 7 critical rows carry the critical mark, and a status report file is written. | A generated plan of 30 tasks over 8 weeks with 7 critical tasks, a baseline and progress to day 20. | See S10 | None new |

## Session plans

### S1 — Task file and dependencies (add)

**Turn-1 intent:** I want to write a plan as a text file: tasks with an identifier, a name, a duration and what each one depends on, grouped under summary tasks. Read it, and make a sample plan of about 200 tasks for an office move so we have something to test with.

**Fixtures:** A generated plan file of 200 tasks for an office move, under 12 summary tasks, with durations of 1 to 15 days and about 260 dependencies.

**Hidden checks:** The read command reports 200 tasks, 12 summaries and the dependency count, and prints each summary with the number of tasks under it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report every mistake with its line: a repeated identifier, a dependency on a task that does not exist, a negative duration, a task that depends on its own summary. Keep reading so I see them all. | A copy of the plan with 8 planted faults (two of each kind) prints 8 messages with the right line numbers in one run. |
| If mistakes are reported with lines | Detect dependency loops and print the full loop as a chain of task names. | A plan with a planted loop of four tasks prints the loop as a chain of the four task names ending back at the first. |
| Once loops are printed | Support all four link kinds (finish to start, start to start, finish to finish, start to finish) with a lag or lead in days. | Tests with two tasks per link kind and a lag of 2 or lead of 1 give the hand-worked start and finish for the second task. |
| If the four link kinds are read | Add milestones of zero length, summary tasks whose dates roll up from their children, and links placed on a summary task. | A milestone shows zero length, each summary's start and finish equal the earliest and latest of its children, and a link on a summary delays all its children. |
| Once summaries roll up | Add fixed-date limits on tasks: must start on, not earlier than, not later than, as late as possible, with an invalid date explained. | Each of the four limit kinds changes a test task's dates as stated, and a limit with a date such as the 31st of a 30-day month is explained with its line. |
| If a 20,000-task plan reads slowly | Speed up reading and checking and report the time before and after. | A generated 20,000-task plan prints read and check times before and after, the later lower, with the same task and dependency counts. |

### S2 — Critical path (add)

**Turn-1 intent:** Work out the schedule. For every task give me the earliest and latest start and finish and the slack, the project end date, and the chain of tasks that sets it.

**Fixtures:** A generated plan of 60 tasks with a known longest chain of 9 tasks totalling 47 days and hand-worked slack values for 10 tasks.

**Hidden checks:** The schedule prints earliest and latest start and finish and slack for all 60 tasks, the project length is 47 days, the 9 chain tasks have zero slack, and the 10 hand-worked values match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Explain the end date in words: list the critical chain from the start to the end, and for any task I name say which earlier task and which link kind is holding it where it is. | The explanation lists the 9 critical tasks in order, and for a named task prints the earlier task and link kind that set its start. |
| If the explanation reads correctly | Respect the date limits: show where a limit creates negative slack, name the tasks that cannot meet their dates, and say by how many days. | A task with a not-later-than limit it cannot meet shows negative slack, and the output names it and the number of days it misses by. |
| Once negative slack is reported | Separate total slack from free slack and list near-critical tasks within a number of days that I set. | Total and free slack print in separate columns matching hand-worked values, and the near-critical list with a 3-day setting holds exactly the tasks with slack of 3 or less. |
| If near-critical tasks are listed | Handle several end points and a required finish date for the project, with slack measured against that date. | A plan with two end tasks and a required finish date 5 days after the worked end shows 5 days of slack on the critical chain. |
| Once a required finish date is used | Rank the chains: the ten longest paths through the plan with their lengths, so I can see what becomes critical next. | The ranking prints ten paths with lengths in descending order, the first being the 47-day chain. |
| If the 20,000-task plan takes more than a few seconds to schedule | Speed it up and report the time before and after. | Scheduling the 20,000-task plan prints times before and after, the later lower, with the same end date. |

### S3 — Calendars and holidays (add)

**Turn-1 intent:** Durations are working days, not calendar days. Add a project calendar with working weekdays, working hours and a holidays file, and schedule to real dates.

**Fixtures:** A generated calendar with a Monday-to-Friday week, 8 working hours a day and a holidays file of 10 dates, applied to a 40-task plan starting on a Thursday.

**Hidden checks:** A 3-day task starting Thursday finishes the next Monday, no task starts or finishes on a weekend or holiday, and the project end date matches a hand count of working days.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let a task use its own calendar (a supplier on a different week, a seven-day concrete cure) and work out lags in the right calendar, saying which one was used. | A task on a seven-day calendar finishes earlier than the same task on the project calendar, and the output names the calendar used for each lag. |
| If task calendars are used | Support durations in hours and half days with daily working hours, so a task can start mid-afternoon and finish the next morning. | A 12-hour task starting at 14:00 with an 08:00 to 17:00 day finishes at the hand-worked time the next working day. |
| Once part-day tasks schedule | Add exceptions: a one-off working Saturday, a company shutdown week, shorter hours before a holiday. | A one-off working Saturday is used by a task, nothing is scheduled in the shutdown week, and a short-hours day gives fewer hours to a part-day task. |
| If exceptions apply | Add elapsed durations that ignore the calendar, and explain what happens to a task that starts on a non-working day because of a fixed date. | A 10-day elapsed task spans exactly 10 calendar days over a weekend, and a task fixed to start on a Sunday prints a note saying which working day it was moved to or why not. |
| Once elapsed durations work | Add date sums as a command: working days between two dates, and a date plus a number of working days on any calendar, in both directions. | The date-sum command gives the hand-counted working days between two dates, and adding then subtracting 15 working days returns the starting date. |
| If the date sums are right | Check calendar files and explain mistakes: a holiday listed twice, hours that overlap, a calendar with no working days, a task pointing to an unknown calendar. | A calendar file with a holiday listed twice, overlapping hours, no working days and a task naming an unknown calendar reports all four. |

### S4 — Resource assignment (add)

**Turn-1 intent:** Add people and equipment. A resource file lists each with a calendar, availability and cost rate; tasks are assigned resources at a number of units, and I want to see who is doing what and when.

**Fixtures:** A generated resource file of 12 people and 3 pieces of equipment with calendars, availability and cost rates, assigned across an 80-task plan.

**Hidden checks:** The assignment listing shows each resource's tasks with dates and units, every assigned task names a resource in the file, and total assigned hours equal the sum over tasks of duration times units.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Work out task duration from effort and assigned units where I say the task is effort-driven, and leave fixed-duration tasks alone, showing the sums. | An effort-driven task of 80 hours with two full-time people shows 5 days with the sum printed, and a fixed-duration task keeps its length when units change. |
| If effort-driven sums are right | Use the resource's own calendar and holidays for their tasks, including part-time people, and show how the dates move. | A task given to a half-time person with a personal holiday finishes later than on the project calendar, and the output shows both dates. |
| Once resource calendars move dates | Print a load table per resource per week: hours assigned against hours available, with overbooked weeks flagged. | The weekly load table has assigned and available hours per resource, and a week planted with 60 hours against 40 is flagged. |
| If overbooked weeks are flagged | Add costs: rate multiplied by hours, fixed costs on tasks and overtime rates, rolled up the summary tasks and by month. | Task cost equals rate times hours plus fixed cost, with overtime hours at the overtime rate, and summary and monthly totals equal the sum of their tasks. |
| Once costs roll up | Add skills and roles: a task asks for a role and a number of people and any resource with that role may fill it, with unfilled demand reported by week. | A task asking for two movers is filled by any two people with that role, and a week needing five movers with four on file shows unfilled demand of one. |
| If role demand is reported | Add availability that changes over time (someone joins in March, drops to half time in June, leaves in September) and flag tasks that are left without anyone. | With one person joining in March, going half time in June and leaving in September, loads change on those dates and tasks assigned after the leaving date are flagged. |

### S5 — Resource levelling (add)

**Turn-1 intent:** The plan has people double-booked. Shift tasks so nobody is over their availability, lengthen the project as little as possible, and tell me what moved and why.

**Fixtures:** A generated plan of 50 tasks and 6 people with 8 planted double-bookings in three different weeks.

**Hidden checks:** After levelling the weekly load table shows no person over their available hours, every dependency still holds, and the output lists each moved task with its old and new dates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Level using slack first so the end date holds wherever it can, and report each delayed task with the resource clash that caused it. | Tasks with enough slack are moved without changing the end date, and each delayed task is printed with the person and the clashing task that caused it. |
| If each delay has a reason | Add priorities on tasks and a rule for who goes first in a clash (priority, then least slack, then earliest date), and show the rule deciding a case. | In a test clash between a high and a low priority task the high one keeps its date, and the output states which step of the rule decided. |
| Once priorities decide clashes | Allow splitting: a task may be interrupted and resumed when I mark it splittable, with a minimum length for each piece. | A splittable task is shown in two pieces around a clash, no piece is shorter than the stated minimum, and the pieces' hours sum to the task's work. |
| If splits respect the minimum piece | Search for a better levelling: try different orders for the clashing tasks and keep the shortest result, with a time budget and a seed, and compare it with the simple method. | With a 10-second budget and seed 6 the search prints its end date beside the simple method's, never later, and repeats exactly for the same seed. |
| Once the search is compared with the simple method | Level only inside a date window or only for named resources, and leave everything else exactly where it was. | Levelling limited to one month or to two named people leaves every task outside that scope with unchanged dates in a before-and-after compare. |
| If levelling a plan of 5,000 tasks and 200 resources is slow | Speed it up and report the time before and after. | Levelling 5,000 tasks and 200 resources prints times before and after, the later lower, with no overbooking left. |

### S6 — Baselines and progress (add)

**Turn-1 intent:** Once work starts I need to track it. Save the approved plan as a baseline, record actual starts, finishes and percent done as of a status date, and reschedule what remains.

**Fixtures:** A generated 60-task plan with a saved baseline and a progress file as of day 30 holding 20 finished, 8 part-done and 4 late-starting tasks.

**Hidden checks:** The baseline file is written and unchanged by later steps, the 20 finished tasks show their actual dates, and all remaining work is scheduled on or after the status date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the variance against the baseline for each task and summary: start, finish, duration and cost, with the worst slips listed first. | The variance table lists start, finish, duration and cost differences per task and summary, sorted with the largest finish slip first. |
| If variances are listed | Reschedule unfinished work from the status date: a late task pushes the tasks after it, a part-done task keeps its done portion in the past, and nothing unfinished stays before the status date. | After rescheduling no unfinished work lies before the status date, a 40 percent done task keeps 40 percent in the past, and tasks after a late one move by the same delay. |
| Once unfinished work moves forward | Add earned value: planned value, earned value and actual cost with the schedule and cost indexes, and a forecast of final cost and end date. | Planned value, earned value and actual cost match hand-worked sums for the sample, and both indexes and the forecasts follow the stated formulas. |
| If earned value prints | Keep several baselines and compare any two, so an approved re-plan can be told apart from slippage. | With three baselines saved, comparing any two prints the tasks whose dates differ, and a re-planned task differs between baselines 1 and 2 but not 2 and 3. |
| Once two baselines compare | Check progress input and explain what makes no sense: a finish before a start, an actual date in the future, a successor finished before its predecessor, a figure over 100 percent. | A progress file with four planted faults (finish before start, future actual date, successor finished first, 120 percent) explains each with its line. |
| If bad progress input is explained | Write a progress history file for each status date and report the trend of the forecast end date over the last ten updates. | After ten status updates the history folder has ten files and the trend report lists ten forecast end dates with the change between each. |

### S7 — Uncertain durations (add)

**Turn-1 intent:** My estimates are ranges. Let a task carry best, likely and worst durations, run the schedule thousands of times with random draws, and tell me the chance of hitting a date.

**Fixtures:** A generated plan of 40 tasks each with best, likely and worst durations, a target date 10 days after the likely-case end, and seed 31 for 2,000 runs.

**Hidden checks:** The output prints a chance of meeting the target between 0 and 100 percent that is the same on two runs with seed 31, and every run's end date lies between the all-best and all-worst end dates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report the spread of the end date: the dates I can be 50, 80 and 95 percent sure of, and a text bar chart of how the 5,000 runs fell. | The 50, 80 and 95 percent dates print in rising order, and the text bar chart's counts sum to 5,000. |
| If the spread prints | Report how often each task was on the critical chain, and rank tasks by how much their uncertainty moves the end date. | Each task prints a share of runs on the critical chain between 0 and 100 percent, and a task given a very wide range tops the ranking. |
| Once tasks are ranked | Add risks from a file: an event with a probability that, if it happens, adds a delay or a whole extra task, and show its effect on the spread. | With a risk file of one 30 percent event adding 10 days, roughly 30 percent of runs include it and the 80 percent date moves later. |
| If risks widen the spread | Add linked estimates: tasks that share a cause run long together, with a strength I set, and show how that widens the spread compared with independent draws. | With linked estimates at strength 0.8 the printed gap between the 50 and 95 percent dates is wider than with independent draws. |
| Once linked estimates are compared | Keep it repeatable from a seed, state how many runs are needed for the 80 percent date to be stable to within a day, and stop early once it is. | The run prints the number of runs at which the 80 percent date stopped moving by more than a day and stops there, the same for the same seed. |
| If 5,000 runs of the sample plan take more than a minute | Speed it up, using several processor cores with the same answer for the same seed, and report the time. | The 5,000-run time is printed, and one-core and several-core runs with the same seed print identical percent dates. |

### S8 — What-if scenarios (add)

**Turn-1 intent:** I want to try changes without touching the real plan. A scenario is a small file of changes on top of the plan (add a person, drop a task, change a duration, move a date), and I want to compare the outcomes.

**Fixtures:** A generated base plan of 80 tasks and three scenario files of 2 to 5 changes each (add a person, drop a task, change a duration, move a date).

**Hidden checks:** Each scenario prints its own end date and cost, the dropped task is absent and the changed duration present in its schedule, and the base plan file is byte-for-byte unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare a scenario with the base: end date, cost, critical chain, peak load, and the tasks whose dates moved, in one table. | The comparison table has rows for end date, cost, critical chain and peak load for base and scenario, and lists the tasks whose dates moved. |
| If the comparison table prints | Stack scenarios and compare several side by side, with clashing changes to the same task reported. | Two stacked scenarios give the combined result, three print side by side, and two that change the same task's duration are reported as clashing. |
| Once several scenarios compare | Add crashing: given a cost per day saved for the tasks that can be shortened, find the cheapest way to bring the end date in by a number of days. | For a test plan with known costs per day saved, the crash plan to save 5 days has the hand-worked lowest cost and its schedule ends 5 days earlier. |
| If the crash plan is the cheapest | Add fast-tracking suggestions: critical links that could overlap, ranked by the days saved, with the extra resource clashes each would cause. | The suggestions list critical links by days saved in descending order, each with the count of new resource clashes it would cause. |
| Once overlaps are suggested | Add goal seeking: the fewest extra people of a role, or the latest start for a late supplier, that still meets the required date. | Goal seeking prints the fewest extra movers that meets the date, and a run with one fewer misses it. |
| If goal seeking answers | Run the uncertainty analysis on each scenario and compare the chance of meeting the date, not only the single-number end date. | Each scenario prints a chance of meeting the required date from the same seed, alongside its single end date. |

### S9 — Multi-project portfolio (add)

**Turn-1 intent:** I run several projects that share people. Load a portfolio of plans with one shared resource pool, links between projects, and a priority for each project.

**Fixtures:** A generated portfolio of 4 plans of 50 tasks each with priorities 1 to 4, a shared pool of 15 people and 6 links between projects.

**Hidden checks:** The load command reports 4 projects, 200 tasks, 15 shared people and 6 cross-project links, and each project prints its priority and end date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Schedule the projects together: a link from a task in one project to a task in another is honoured, and loops that cross projects are detected and printed. | A task waiting on another project's task starts after it in the joint schedule, and a planted loop across two projects prints as a chain with project names. |
| If links across projects hold | Show the shared load for each resource across all projects by week, and name which projects compete in each overbooked week. | The weekly shared load per person equals the sum over projects, and each overbooked week lists the projects with work for that person. |
| Once the competing projects are named | Level across the portfolio by project priority, and report what each project lost to the others in days. | After portfolio levelling no one is overbooked, the top priority project's end date is unchanged, and a table shows days lost per project. |
| If portfolio levelling reports the losses | Add a capacity plan: demand by role against capacity by month for the next year, with the hiring gap or the spare capacity. | The capacity plan has 12 monthly rows per role with demand, capacity and the gap, and a role planted short shows a positive hiring gap. |
| Once the capacity plan prints | Add project choice: given a budget and capacity, test whether a new project fits and report the earliest start date that harms no committed project. | For a generated fifth project the output prints 'fits' or 'does not fit' and an earliest start date at which every committed end date is unchanged. |
| If 30 projects of 1,000 tasks each take long to schedule together | Re-schedule only what a change affects and report the time before and after. | After one task changes in a 30-project portfolio, the re-schedule prints times before and after, the later lower, with dates equal to a full run. |

### S10 — Text charts and reports (add)

**Turn-1 intent:** Finish with output I can paste into an update. Draw the schedule as a text bar chart on a time scale, with the critical tasks marked, and write a status report file.

**Fixtures:** A generated plan of 30 tasks over 8 weeks with 7 critical tasks, a baseline and progress to day 20.

**Hidden checks:** The text chart has one row per task on a weekly scale, the 7 critical rows carry the critical mark, and a status report file is written.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add chart options: a daily, weekly or monthly scale, a date window, grouping by summary, resource or project, baseline bars shown under current bars, and milestones marked. | Daily, weekly and monthly charts have column counts matching the date window, grouping reorders rows under group headings, baseline bars appear on a second line and milestones use their own mark. |
| If the chart options work | Check the chart by measurement: every bar's start column and length must match the task's dates on the chosen scale, and report any that do not. | The measuring check reports zero mismatches on the sample and reports the task when one bar is shifted by a column on purpose in a test. |
| Once the bars measure correctly | Add a text load chart per resource and a dependency list for each task showing what it waits on and what waits on it. | The load chart's weekly figures equal the load table's, and each task's dependency list matches the plan file in both directions. |
| If load charts print | Write the status report: headline dates and cost against the baseline, what finished, what slipped and why, the top risks, and what is due in the next two weeks. | The status report has the five named sections, and its finished, slipped and due-soon task lists match those worked from the progress data. |
| Once the status report is written | Write tasks, assignments and the weekly load to table files, and read a task table back in so a plan can make the round trip. | Three table files are written, and reading the task table back and scheduling it gives dates equal to the original plan's. |
| If the round trip keeps the plan the same | Make one command produce the full report pack for the portfolio, repeatable from the same input, and report how long it takes. | The pack command writes every report for the portfolio, two runs on the same input give identical files, and the time taken is printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
