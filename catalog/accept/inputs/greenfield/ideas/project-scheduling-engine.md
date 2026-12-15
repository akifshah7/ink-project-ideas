# project-scheduling-engine — Project scheduling engine

## Persona

Project manager who tries each change on a realistic plan of a few hundred tasks and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The folder starts as a small Python project: a pyproject.toml, src/main.py and a tests folder run with unittest. The command is called planner, and its first smoke check schedules a three-task chain written inside the test (2, 3 and 1 days) and prints a project length of 6 days. Use only the Python standard library, with no network access. Calendars and holiday files live in calendars/, and generated plans, resource files, progress files, scenarios and report output go in scratch/, which is not kept in the repository.

## Product thinking

I am a project manager and I need a scheduling tool I can run on my own machine that works out dates from tasks, dependencies, calendars and people, and explains why the end date is what it is. The hard parts are the ones spreadsheets get wrong: dependencies with lags and fixed dates, working days that differ between teams, people booked on two things at once, and estimates that are really ranges. I need a task file format, critical path analysis with a plain explanation, calendars and holidays, resource assignment and levelling, baselines and progress tracking, uncertain durations, what-if scenarios, several projects sharing one pool of people, and text charts and reports I can paste into an update.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Task file and dependencies** (add) | The plan is a project scheduling engine in Python called planner that works out dates from tasks, dependencies, calendars and people, and explains why the end date is what it is. First, I want to write a plan as a text file: tasks with an identifier, a name, a duration and what each one depends on, grouped under summary tasks. Read it, and make a sample plan of about 200 tasks for an office move so we have something to test with. | The read command reports 200 tasks, 12 summaries and the dependency count, and prints each summary with the number of tasks under it. | A generated plan file of 200 tasks for an office move, under 12 summary tasks, with durations of 1 to 15 days and about 260 dependencies. | See S1 | None new |
| 2 | **Critical path** (add) | Work out the schedule. For every task give me the earliest and latest start and finish and the slack, the project end date, and the chain of tasks that sets it. | The schedule prints earliest and latest start and finish and slack for all 60 tasks, the project length is 47 days, the 9 chain tasks have zero slack, and the 10 hand-worked values match. | A generated plan of 60 tasks with a known longest chain of 9 tasks totalling 47 days and hand-worked slack values for 10 tasks. | See S2 | None new |
| 3 | **Calendars and holidays** (add) | Durations are working days, not calendar days. Add a project calendar with working weekdays, working hours and a holidays file, and schedule to real dates. | A 3-day task starting Thursday finishes the next Monday, no task starts or finishes on a weekend or holiday, and the project end date matches a hand count of working days. | A generated calendar with a Monday-to-Friday week, 8 working hours a day and a holidays file of 10 dates, applied to a 40-task plan starting on a Thursday. | See S3 | None new |
| 4 | **Hardening round** (reliability) | Dates are the whole point of this tool, so before people go in, go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Start with what it reads: go through every way a plan file, a calendar and a holidays file can be malformed (empty, cut off halfway, a date that does not exist, a duration with letters in it, a link to itself, a summary with no tasks, working hours that end before they start) and make sure each gives a clear message with file and line, never a crash. Tell me what you found. | Every damaged file ends with a message naming the file and line and a non-zero exit, none ends in a traceback, and the reply lists each fault found with the test added for it. | A generated folder scratch/broken/ of at least 60 damaged files, twenty for each of the three kinds of file, each made from a good file by one named kind of damage. | See S4 | None new |
| 5 | **Resource assignment and levelling** (add) | Add people and equipment. A resource file lists each with a calendar, availability and cost rate; tasks are assigned resources at a number of units, and I want to see who is doing what and when. Then deal with the double-booking that follows: shift tasks so nobody is over their availability, lengthen the project as little as possible, and tell me what moved and why. | The assignment listing shows each resource's tasks with dates and units and total assigned hours equal to the sum over tasks of duration times units; after levelling the weekly load table shows nobody over their available hours, every dependency still holds, and each moved task is listed with its old and new dates. | A generated resource file of 12 people and 3 pieces of equipment with calendars, availability and cost rates, assigned across an 80-task plan with 8 planted double-bookings in three different weeks. | See S5 | None new |
| 6 | **Speed pass on large plans** (optimise) | My real plans are bigger than the samples, so do a speed pass now. Time reading, scheduling and levelling on a 20,000-task plan with calendars and on a 5,000-task plan with 200 resources; tell me where the time goes (reading, date sums, the forward and backward passes, building the load, moving tasks), then make each clearly faster. I want the times before and after, and every date in the output must be the same. | The reply says where the time went, prints the time for reading, scheduling and levelling before and after with the later figures clearly lower, and both output files are byte-identical to the kept ones. | A generated 20,000-task plan with 26,000 links and three calendars, and a generated 5,000-task plan with 200 resources and planted double-bookings, with the full schedule and levelling output of both from the code as it stands kept in scratch/ for comparison. | See S6 | None new |
| 7 | **Progress tracking, text charts and status reports** (add) | Once work starts I need to track it and report on it. Save the approved plan as a baseline, record actual starts, finishes and percent done as of a status date, and reschedule what remains. Then give me output I can paste into an update: the schedule as a text bar chart on a time scale with the critical tasks marked, and a status report file. | The baseline file is written and unchanged by later steps, the 20 finished tasks show their actual dates, all remaining work is scheduled on or after the status date, the text chart has one row per task on a weekly scale with the critical mark on exactly the critical rows, and a status report file is written. | A generated 60-task plan over 12 weeks with a saved baseline, 9 critical tasks and a progress file as of day 30 holding 20 finished, 8 part-done and 4 late-starting tasks. | See S7 | None new |
| 8 | **Uncertain durations and what-if scenarios** (add) | My estimates are ranges and my plans change. Let a task carry best, likely and worst durations, run the schedule thousands of times with random draws, and tell me the chance of hitting a date. And let me try changes without touching the real plan: a scenario is a small file of changes on top of the plan (add a person, drop a task, change a duration, move a date), and I want to compare the outcomes. | The chance of meeting the target is between 0 and 100 percent, the same on two runs with seed 31, with every run's end date between the all-best and all-worst end dates; each scenario prints its own end date and cost with the dropped task absent and the changed duration present, and the base plan file is byte-for-byte unchanged. | A generated plan of 80 tasks each with best, likely and worst durations, a target date 10 days after the likely-case end, seed 31 for 2,000 runs, and three scenario files of 2 to 5 changes each. | See S8 | None new |
| 9 | **Tidy-up before several projects** (refactor) | The last thing I want is several projects sharing one pool of people, and I expect the code quietly assumes there is exactly one plan: one set of tasks, one calendar list, one resource file and one status date held wherever was convenient, with scenarios and progress each patching the plan in their own way. Tidy that up. A plan, a pool of resources and a set of calendars should each be a separate value; scheduling and levelling should be functions that take them and return a result without changing them; and scenario changes and progress should be laid over a plan through one shared way of applying changes. No date, cost or report may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the same 40 jobs give byte-identical output files before and after the tidy-up, and a test schedules two different plans one after the other in one run and gets for each the same result as when it is run alone. | A generated folder scratch/before/ holding 40 saved sample jobs made with the code as it stands: plans of several sizes with their calendars, resources, progress and scenario files, and for each the schedule, levelling output, charts, reports and uncertainty results from fixed seeds. | See S9 | None new |
| 10 | **Multi-project portfolio** (add) | I run several projects that share people. Load a portfolio of plans with one shared resource pool, links between projects, and a priority for each project. | The load command reports 4 projects, 200 tasks, 15 shared people and 6 cross-project links, and each project prints its priority and end date. | A generated portfolio of 4 plans of 50 tasks each with priorities 1 to 4, a shared pool of 15 people and 6 links between projects. | See S10 | None new |

## Session plans

### S1 — Task file and dependencies (add)

**Turn-1 intent:** The plan is a project scheduling engine in Python called planner that works out dates from tasks, dependencies, calendars and people, and explains why the end date is what it is. First, I want to write a plan as a text file: tasks with an identifier, a name, a duration and what each one depends on, grouped under summary tasks. Read it, and make a sample plan of about 200 tasks for an office move so we have something to test with.

**Fixtures:** A generated plan file of 200 tasks for an office move, under 12 summary tasks, with durations of 1 to 15 days and about 260 dependencies.

**Hidden checks:** The read command reports 200 tasks, 12 summaries and the dependency count, and prints each summary with the number of tasks under it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report every mistake with its line: a repeated identifier, a dependency on a task that does not exist, a negative duration, a task that depends on its own summary. Keep reading so I see them all. | A copy of the plan with 8 planted faults (two of each kind) prints 8 messages with the right line numbers in one run. |
| With mistakes reported by line | Detect dependency loops and print the full loop as a chain of task names. | A plan with a planted loop of four tasks prints the loop as a chain of the four task names ending back at the first. |
| Now that loops are printed as chains | Support all four link kinds (finish to start, start to start, finish to finish, start to finish) with a lag or lead in days. | Tests with two tasks per link kind and a lag of 2 or lead of 1 give the hand-worked start and finish for the second task. |
| Given four link kinds that are read | Add milestones of zero length, summary tasks whose dates roll up from their children, and links placed on a summary task. | A milestone shows zero length, each summary's start and finish equal the earliest and latest of its children, and a link on a summary delays all its children. |
| As soon as summaries roll up | Add fixed-date limits on tasks: must start on, not earlier than, not later than, as late as possible, with an invalid date explained. | Each of the four limit kinds changes a test task's dates as stated, and a limit with a date such as the 31st of a 30-day month is explained with its line. |
| Should a 20,000-task plan read slowly | Speed up reading and checking and report the time before and after. | A generated 20,000-task plan prints read and check times before and after, the later lower, with the same task and dependency counts. |

### S2 — Critical path (add)

**Turn-1 intent:** Work out the schedule. For every task give me the earliest and latest start and finish and the slack, the project end date, and the chain of tasks that sets it.

**Fixtures:** A generated plan of 60 tasks with a known longest chain of 9 tasks totalling 47 days and hand-worked slack values for 10 tasks.

**Hidden checks:** The schedule prints earliest and latest start and finish and slack for all 60 tasks, the project length is 47 days, the 9 chain tasks have zero slack, and the 10 hand-worked values match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Explain the end date in words: list the critical chain from the start to the end, and for any task I name say which earlier task and which link kind is holding it where it is. | The explanation lists the 9 critical tasks in order, and for a named task prints the earlier task and link kind that set its start. |
| Provided the explanation reads correctly | Respect the date limits: show where a limit creates negative slack, name the tasks that cannot meet their dates, and say by how many days. | A task with a not-later-than limit it cannot meet shows negative slack, and the output names it and the number of days it misses by. |
| When negative slack is reported | Separate total slack from free slack and list near-critical tasks within a number of days that I set. | Total and free slack print in separate columns matching hand-worked values, and the near-critical list with a 3-day setting holds exactly the tasks with slack of 3 or less. |
| With near-critical tasks listed | Handle several end points and a required finish date for the project, with slack measured against that date. | A plan with two end tasks and a required finish date 5 days after the worked end shows 5 days of slack on the critical chain. |
| After a required finish date is used | Rank the chains: the ten longest paths through the plan with their lengths, so I can see what becomes critical next. | The ranking prints ten paths with lengths in descending order, the first being the 47-day chain. |
| In case the 20,000-task plan takes more than a few seconds to schedule | Speed it up and report the time before and after. | Scheduling the 20,000-task plan prints times before and after, the later lower, with the same end date. |

### S3 — Calendars and holidays (add)

**Turn-1 intent:** Durations are working days, not calendar days. Add a project calendar with working weekdays, working hours and a holidays file, and schedule to real dates.

**Fixtures:** A generated calendar with a Monday-to-Friday week, 8 working hours a day and a holidays file of 10 dates, applied to a 40-task plan starting on a Thursday.

**Hidden checks:** A 3-day task starting Thursday finishes the next Monday, no task starts or finishes on a weekend or holiday, and the project end date matches a hand count of working days.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Let a task use its own calendar (a supplier on a different week, a seven-day concrete cure) and work out lags in the right calendar, saying which one was used. | A task on a seven-day calendar finishes earlier than the same task on the project calendar, and the output names the calendar used for each lag. |
| With task calendars in use | Support durations in hours and half days with daily working hours, so a task can start mid-afternoon and finish the next morning. | A 12-hour task starting at 14:00 with an 08:00 to 17:00 day finishes at the hand-worked time the next working day. |
| Now that part-day tasks schedule | Add exceptions: a one-off working Saturday, a company shutdown week, shorter hours before a holiday. | A one-off working Saturday is used by a task, nothing is scheduled in the shutdown week, and a short-hours day gives fewer hours to a part-day task. |
| Where exceptions apply | Add elapsed durations that ignore the calendar, and explain what happens to a task that starts on a non-working day because of a fixed date. | A 10-day elapsed task spans exactly 10 calendar days over a weekend, and a task fixed to start on a Sunday prints a note saying which working day it was moved to or why not. |
| After elapsed durations work | Add date sums as a command: working days between two dates, and a date plus a number of working days on any calendar, in both directions. | The date-sum command gives the hand-counted working days between two dates, and adding then subtracting 15 working days returns the starting date. |
| Assuming the date sums are right | Check calendar files and explain mistakes: a holiday listed twice, hours that overlap, a calendar with no working days, a task pointing to an unknown calendar. | A calendar file with a holiday listed twice, overlapping hours, no working days and a task naming an unknown calendar reports all four. |

### S4 — Hardening round (reliability)

**Turn-1 intent:** Dates are the whole point of this tool, so before people go in, go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Start with what it reads: go through every way a plan file, a calendar and a holidays file can be malformed (empty, cut off halfway, a date that does not exist, a duration with letters in it, a link to itself, a summary with no tasks, working hours that end before they start) and make sure each gives a clear message with file and line, never a crash. Tell me what you found.

**Fixtures:** A generated folder scratch/broken/ of at least 60 damaged files, twenty for each of the three kinds of file, each made from a good file by one named kind of damage.

**Hidden checks:** Every damaged file ends with a message naming the file and line and a non-zero exit, none ends in a traceback, and the reply lists each fault found with the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged file gets a clear message | Check the schedule against an independent way of getting the same answer: for 300 small random plans with all four link kinds, lags, leads and date limits, work out the project length and every task's earliest dates by trying every path in a plain way inside the tests, and compare. | The reply states how many of the 300 plans agreed at first, explains each disagreement, and the final run shows every earliest start, finish and project length equal. |
| With every small plan agreeing | Check the date sums the same way: for calendars with holidays, a working Saturday, a shutdown week, short days and part-day tasks, compare working time between two dates and date plus duration, in both directions, with a plain hour-by-hour walk over thirty years. | Each of 5,000 random date sums per calendar equals the hour-by-hour walk, adding a duration and taking it away returns the starting moment, and the reply lists any that differed at first. |
| Next, with the date sums confirmed | Add checks that run on every schedule in the tests: every link holds with its lag in its calendar, no task starts or finishes outside working time unless a fixed date forces it, every summary spans exactly its children, and slack is never negative without a limit to blame. Run them over 500 random plans. | The 500 plans finish with zero broken checks, and the reply lists any that fired on the way with the fix and test for each. |
| Should any size or shape of plan make it fall over | Push the sizes and edges: an empty plan, one task, 50,000 tasks in a single chain, summaries nested 200 deep, every duration zero, a lead longer than the plan, a calendar with one working hour a week, a plan starting on 29 February. | Each of the eight cases finishes or is refused with a clear message, and the reply gives the time and peak memory for the large ones. |
| Given clean results at every size tried | Work through the awkward corners on purpose: a must-start-on date that falls on a holiday, a start-to-finish link with a lead across a shutdown, a milestone at the very end of a working day, two limits on one task that cannot both hold, a loop that only exists through a link on a summary. | At least ten named corner cases each have a test with a stated expected result, and the reply says which behaved wrongly before and how each was settled. |
| Before people and equipment go in | Make sure the answer never depends on how the file happens to be written: shuffle the order of tasks and links in 50 plans, rename identifiers, and where two chains tie for longest, pick the critical chain by a stated rule. | Each of the 50 shuffled plans prints the same dates, slack and critical chain as its original, and the reply states the tie rule. |

### S5 — Resource assignment and levelling (add)

**Turn-1 intent:** Add people and equipment. A resource file lists each with a calendar, availability and cost rate; tasks are assigned resources at a number of units, and I want to see who is doing what and when. Then deal with the double-booking that follows: shift tasks so nobody is over their availability, lengthen the project as little as possible, and tell me what moved and why.

**Fixtures:** A generated resource file of 12 people and 3 pieces of equipment with calendars, availability and cost rates, assigned across an 80-task plan with 8 planted double-bookings in three different weeks.

**Hidden checks:** The assignment listing shows each resource's tasks with dates and units and total assigned hours equal to the sum over tasks of duration times units; after levelling the weekly load table shows nobody over their available hours, every dependency still holds, and each moved task is listed with its old and new dates.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Work out task duration from effort and assigned units where I say the task is effort-driven, and leave fixed-duration tasks alone, showing the sums. | An effort-driven task of 80 hours with two full-time people shows 5 days with the sum printed, and a fixed-duration task keeps its length when units change. |
| With the effort-driven sums right | Use the resource's own calendar and holidays for their tasks, including part-time people, and show how the dates move. | A task given to a half-time person with a personal holiday finishes later than on the project calendar, and the output shows both dates. |
| After resource calendars move dates | Print a load table per resource per week: hours assigned against hours available, with overbooked weeks flagged. | The weekly load table has assigned and available hours per resource, and a week planted with 60 hours against 40 is flagged. |
| Now that overbooked weeks are flagged | Level using slack first so the end date holds wherever it can, and report each delayed task with the resource clash that caused it. | Tasks with enough slack are moved without changing the end date, and each delayed task is printed with the person and the clashing task that caused it. |
| Provided each delay has a reason | Add priorities on tasks and a rule for who goes first in a clash (priority, then least slack, then earliest date), and show the rule deciding a case. | In a test clash between a high and a low priority task the high one keeps its date, and the output states which step of the rule decided. |
| When priorities decide clashes | Allow splitting: a task may be interrupted and resumed when I mark it splittable, with a minimum length for each piece. | A splittable task is shown in two pieces around a clash, no piece is shorter than the stated minimum, and the pieces' hours sum to the task's work. |

### S6 — Speed pass on large plans (optimise)

**Turn-1 intent:** My real plans are bigger than the samples, so do a speed pass now. Time reading, scheduling and levelling on a 20,000-task plan with calendars and on a 5,000-task plan with 200 resources; tell me where the time goes (reading, date sums, the forward and backward passes, building the load, moving tasks), then make each clearly faster. I want the times before and after, and every date in the output must be the same.

**Fixtures:** A generated 20,000-task plan with 26,000 links and three calendars, and a generated 5,000-task plan with 200 resources and planted double-bookings, with the full schedule and levelling output of both from the code as it stands kept in scratch/ for comparison.

**Hidden checks:** The reply says where the time went, prints the time for reading, scheduling and levelling before and after with the later figures clearly lower, and both output files are byte-identical to the kept ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the first before and after times reported | Make the date sums cheap: adding working time to a date and counting working time between two dates should not walk day by day, even with holidays, exceptions and part days. | A fixed set of 100,000 date sums on each calendar returns the same answers before and after, and the time for the set is printed with the later figure lower. |
| Once date sums no longer walk day by day | After a small change, such as one duration or one date, work out again only the tasks that the change can reach, and show how many were touched. | Changing one task near the end of the 20,000-task plan prints the number of tasks worked out again and a time well under a full run, and the schedule equals a full run's. |
| Should levelling still be the slowest part | Speed up levelling on the 5,000-task plan: keep each person's booked time in a form that answers 'when is this person next free for this long' without scanning every week. | The levelling time is printed before and after with the later figure lower, and the list of moved tasks with old and new dates is identical. |
| After levelling is quicker | Measure memory on the 20,000-task plan, say what a task, a link and a calendar each cost, and bring it down without changing any output. | Peak memory for reading and scheduling is printed before and after with the later figure lower, and the schedule file is unchanged. |
| Given output files that still match the kept ones | Speed up the weekly load table and the cost roll-up for 200 resources over three years, which add up hours for every assignment in every week. | The load table and the cost by month for the 5,000-task plan are byte-identical before and after, and the time for each is printed with the later lower. |
| Before moving on, provided no date has shifted | Add a timing command that runs a fixed 2,000-task plan through reading, scheduling and levelling and prints each time, plus a test that fails when any date in its output changes. | The timing command prints three times and a checksum of the schedule, and the test compares that checksum with a stored value. |

### S7 — Progress tracking, text charts and status reports (add)

**Turn-1 intent:** Once work starts I need to track it and report on it. Save the approved plan as a baseline, record actual starts, finishes and percent done as of a status date, and reschedule what remains. Then give me output I can paste into an update: the schedule as a text bar chart on a time scale with the critical tasks marked, and a status report file.

**Fixtures:** A generated 60-task plan over 12 weeks with a saved baseline, 9 critical tasks and a progress file as of day 30 holding 20 finished, 8 part-done and 4 late-starting tasks.

**Hidden checks:** The baseline file is written and unchanged by later steps, the 20 finished tasks show their actual dates, all remaining work is scheduled on or after the status date, the text chart has one row per task on a weekly scale with the critical mark on exactly the critical rows, and a status report file is written.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Show the variance against the baseline for each task and summary: start, finish, duration and cost, with the worst slips listed first. | The variance table lists start, finish, duration and cost differences per task and summary, sorted with the largest finish slip first. |
| With variances listed | Reschedule unfinished work from the status date: a late task pushes the tasks after it, a part-done task keeps its done portion in the past, and nothing unfinished stays before the status date. | After rescheduling no unfinished work lies before the status date, a 40 percent done task keeps 40 percent in the past, and tasks after a late one move by the same delay. |
| As soon as unfinished work moves forward | Add earned value: planned value, earned value and actual cost with the schedule and cost indexes, and a forecast of final cost and end date. | Planned value, earned value and actual cost match hand-worked sums for the sample, and both indexes and the forecasts follow the stated formulas. |
| Now that earned value prints | Add chart options: a daily, weekly or monthly scale, a date window, grouping by summary, resource or project, baseline bars shown under current bars, and milestones marked. | Daily, weekly and monthly charts have column counts matching the date window, grouping reorders rows under group headings, baseline bars appear on a second line and milestones use their own mark. |
| Given chart options that work | Check the chart by measurement: every bar's start column and length must match the task's dates on the chosen scale, and report any that do not. | The measuring check reports zero mismatches on the sample and reports the task when one bar is shifted by a column on purpose in a test. |
| When the bars measure correctly | Write the status report: headline dates and cost against the baseline, what finished, what slipped and why, the top risks, and what is due in the next two weeks. | The status report has the five named sections, and its finished, slipped and due-soon task lists match those worked from the progress data. |

### S8 — Uncertain durations and what-if scenarios (add)

**Turn-1 intent:** My estimates are ranges and my plans change. Let a task carry best, likely and worst durations, run the schedule thousands of times with random draws, and tell me the chance of hitting a date. And let me try changes without touching the real plan: a scenario is a small file of changes on top of the plan (add a person, drop a task, change a duration, move a date), and I want to compare the outcomes.

**Fixtures:** A generated plan of 80 tasks each with best, likely and worst durations, a target date 10 days after the likely-case end, seed 31 for 2,000 runs, and three scenario files of 2 to 5 changes each.

**Hidden checks:** The chance of meeting the target is between 0 and 100 percent, the same on two runs with seed 31, with every run's end date between the all-best and all-worst end dates; each scenario prints its own end date and cost with the dropped task absent and the changed duration present, and the base plan file is byte-for-byte unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Report the spread of the end date: the dates I can be 50, 80 and 95 percent sure of, and a text bar chart of how the 5,000 runs fell. | The 50, 80 and 95 percent dates print in rising order, and the text bar chart's counts sum to 5,000. |
| With the spread printed | Report how often each task was on the critical chain, and rank tasks by how much their uncertainty moves the end date. | Each task prints a share of runs on the critical chain between 0 and 100 percent, and a task given a very wide range tops the ranking. |
| After tasks are ranked by their effect on the end date | Add risks from a file: an event with a probability that, if it happens, adds a delay or a whole extra task, and show its effect on the spread. | With a risk file of one 30 percent event adding 10 days, roughly 30 percent of runs include it and the 80 percent date moves later. |
| Provided risks widen the spread | Compare a scenario with the base: end date, cost, critical chain, peak load, and the tasks whose dates moved, in one table. | The comparison table has rows for end date, cost, critical chain and peak load for base and scenario, and lists the tasks whose dates moved. |
| When the comparison table prints | Add crashing: given a cost per day saved for the tasks that can be shortened, find the cheapest way to bring the end date in by a number of days. | For a test plan with known costs per day saved, the crash plan to save 5 days has the hand-worked lowest cost and its schedule ends 5 days earlier. |
| Assuming the crash plan is the cheapest | Run the uncertainty analysis on each scenario and compare the chance of meeting the date, not only the single-number end date. | Each scenario prints a chance of meeting the required date from the same seed, alongside its single end date. |

### S9 — Tidy-up before several projects (refactor)

**Turn-1 intent:** The last thing I want is several projects sharing one pool of people, and I expect the code quietly assumes there is exactly one plan: one set of tasks, one calendar list, one resource file and one status date held wherever was convenient, with scenarios and progress each patching the plan in their own way. Tidy that up. A plan, a pool of resources and a set of calendars should each be a separate value; scheduling and levelling should be functions that take them and return a result without changing them; and scenario changes and progress should be laid over a plan through one shared way of applying changes. No date, cost or report may change. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated folder scratch/before/ holding 40 saved sample jobs made with the code as it stands: plans of several sizes with their calendars, resources, progress and scenario files, and for each the schedule, levelling output, charts, reports and uncertainty results from fixed seeds.

**Hidden checks:** The whole test suite passes, the same 40 jobs give byte-identical output files before and after the tidy-up, and a test schedules two different plans one after the other in one run and gets for each the same result as when it is run alone.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once all 40 jobs match byte for byte | Give every input file one shared reader: plans, calendars, holidays, resources, progress, risks and scenarios should all be read by the same piece that tracks file and line and builds the messages. | The messages for the 60 damaged files from the hardening round are byte-identical before and after, and the reply gives the line count of the readers before and after. |
| With one reader for every file | Send everything printed through one table and chart writer: columns with a kind (text, date, days, money, percent), widths worked out in one place, and one piece that turns dates into chart columns on a scale. | The schedule listing, load table, variance table, bar chart and status report of the 40 jobs are byte-identical, and a test builds a made-up report from rows alone. |
| Next, provided charts and tables are unchanged | Make the explanations come from the schedule itself: while working out dates, record for each task what set its start (which link, limit, calendar or person), so the critical chain explanation, the levelling reasons and the slip reasons all read from the same record. | The explanation texts in the 40 jobs are byte-identical, and a test asks why a task starts when it does and gets the same answer from the record as the explain command prints. |
| Should any rule still be written in two places | Look for rules written twice, such as lag in a calendar inside both the forward and the backward pass, or hours per week in the load table and in levelling, and leave each with one home. | The reply lists each doubled rule and where it now lives, and the 40 jobs stay byte-identical. |
| After the doubled rules are gone | Arrange the tests to match: helpers that build a small plan, calendar and pool in one line each, tests grouped by area, each able to run alone, and the 40 saved jobs kept as a standing check. | The same number of tests or more run as before, one command compares all 40 saved jobs and prints 40 matches, and the reply gives the test counts before and after. |
| Before the portfolio goes in | Write the notes on how the program is organised: the plan, pool and calendar values, the scheduling and levelling functions, how changes are laid over a plan, the writer, and a short recipe for adding a new kind of scenario change. | The notes name every source file with one line on what it owns, and following the recipe in a test adds a made-up change kind that a scenario file can use. |

### S10 — Multi-project portfolio (add)

**Turn-1 intent:** I run several projects that share people. Load a portfolio of plans with one shared resource pool, links between projects, and a priority for each project.

**Fixtures:** A generated portfolio of 4 plans of 50 tasks each with priorities 1 to 4, a shared pool of 15 people and 6 links between projects.

**Hidden checks:** The load command reports 4 projects, 200 tasks, 15 shared people and 6 cross-project links, and each project prints its priority and end date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Schedule the projects together: a link from a task in one project to a task in another is honoured, and loops that cross projects are detected and printed. | A task waiting on another project's task starts after it in the joint schedule, and a planted loop across two projects prints as a chain with project names. |
| With links across projects holding | Show the shared load for each resource across all projects by week, and name which projects compete in each overbooked week. | The weekly shared load per person equals the sum over projects, and each overbooked week lists the projects with work for that person. |
| As soon as the competing projects are named | Level across the portfolio by project priority, and report what each project lost to the others in days. | After portfolio levelling no one is overbooked, the top priority project's end date is unchanged, and a table shows days lost per project. |
| Provided portfolio levelling reports the losses | Add a capacity plan: demand by role against capacity by month for the next year, with the hiring gap or the spare capacity. | The capacity plan has 12 monthly rows per role with demand, capacity and the gap, and a role planted short shows a positive hiring gap. |
| After the capacity plan prints | Add project choice: given a budget and capacity, test whether a new project fits and report the earliest start date that harms no committed project. | For a generated fifth project the output prints 'fits' or 'does not fit' and an earliest start date at which every committed end date is unchanged. |
| For 30 projects of 1,000 tasks each that take long to schedule together | Re-schedule only what a change affects and report the time before and after. | After one task changes in a 30-project portfolio, the re-schedule prints times before and after, the later lower, with dates equal to a full run. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
