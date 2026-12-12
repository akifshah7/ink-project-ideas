# workflow-engine — Workflow engine

## Persona

Business analyst who tests each change on realistic made-up approval cases and reports what the commands printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am a business analyst automating approval processes such as expense claims, purchase requests and leave requests, and I need an engine that runs them on one machine from the command line. These processes last days or weeks, wait on people and on timers, and must pick up exactly where they left off after the program stops or crashes. The difficult parts are parallel branches that must join correctly, undoing completed steps when something later fails, and changing a process definition while older instances are still running. The product needs a definition language, an instance runner, human tasks, timers, parallel branches, durable state, compensation, versioned definitions, simulation, and audit and bottleneck reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Process definition language** (add) | I want to write a process as a text file: named steps, the order they go in, conditions on the paths between them, and the data the process carries. Read such a file, check it and print it back in a tidy form. Write an expense approval and a purchase request as examples. | Both files are read without errors, and printing the tidy form and reading it again gives the identical tidy text. | Two generated definition files, an expense approval of 9 steps and a purchase request of 12 steps, each with 5 data fields, plus a generated 500-step definition for timing. | See S1 | None new |
| 2 | **Run one process instance** (add) | Start an instance of a definition with some starting data and run it through its automatic steps to the end, printing each step as it happens. Automatic steps can set data fields from expressions. | Running one instance prints each step name in the order taken and ends in a finished state, with data fields set by expressions holding the expected values. | The expense approval definition with 6 automatic steps and 50 generated sets of starting data with amounts from 10 to 5,000, plus a script that starts 10,000 instances. | See S2 | None new |
| 3 | **Human tasks and decisions** (add) | Some steps wait for a person. I want a task list per person or role, and commands to claim a task, fill in its fields and complete it with a decision such as approve or reject, which the process then follows. | The task list for a role shows the waiting tasks, and after a person claims one, fills its fields and completes it with reject, the instance's printed trace follows the reject path. | The expense approval with 3 human steps, a generated organisation file of 60 people in 5 roles with managers, 40 started instances, and a decision table of 12 rows. | See S3 | None new |
| 4 | **Timers and deadlines** (add) | Processes need to wait: for a set time, until a date, and with deadlines on human tasks. Since nobody can sit for three days, give the engine a clock I can set and move forward from the command line. | With the clock set from the command line, an instance stays waiting when the clock is moved 2 days and moves on after a further 1 day, and the task is shown as overdue once the clock passes its deadline. | A generated definition with a 3-day wait, a wait until a set date and a human task with a 2-day deadline, 30 started instances, and a script that creates 50,000 waiting timers. | See S4 | None new |
| 5 | **Parallel branches and joins** (add) | I need a step that splits into several branches that proceed at the same time, such as finance review and legal review, and a join that waits for all of them. | After the split the instance shows two live positions, the join does not pass when only one branch is done, and it passes once both are done. | A generated contract approval definition that splits into finance review and legal review with a join, plus 6 variants with conditional, nested and first-of branches, and 20 started instances. | See S5 | None new |
| 6 | **Durable state and restart** (add) | Everything must survive the program stopping. Save instance state to disk as it changes, and on start pick up every instance, task and timer exactly where it was. | After the engine is stopped and started, the lists of instances, tasks and timers print exactly the same text as before the stop. | 200 generated instances of the expense approval at mixed positions with 80 open tasks and 60 waiting timers, plus a generated saved store of 20,000 instances for timing. | See S6 | None new |
| 7 | **Compensation on failure** (add) | When a later step fails or a request is rejected, earlier completed steps need undoing, for example releasing a budget reservation. Let me attach an undo action to a step and have the engine run them in reverse order. | When step 4 fails, the ledger file shows the undo actions of steps 3, 2 and 1 in that order, each once, and the instance ends in an undone state. | A generated purchase request definition with 5 steps that each have an undo action writing a line to a ledger file, 30 instances, and a later step set to fail on request. | See S7 | None new |
| 8 | **Versioned definitions with running instances** (add) | I will change definitions while instances are running. Keep every version, let running instances finish on the version they started with, and start new ones on the latest. | After version 2 is added, the 120 running instances still report version 1 and finish on its steps, while a newly started instance reports version 2. | Three generated versions of the expense approval (one adds a step, one removes a step and adds a data field) and 120 running instances spread over all positions of version 1. | See S8 | None new |
| 9 | **Simulation of a definition** (add) | Before going live I want to simulate a definition: generate a few thousand made-up cases, with assumed times for each task and assumed chances for each decision, and tell me how long cases take and where they wait. | The report prints the count of finished cases, the average and 90th percentile case time, and waiting time per step, with the shares taken at each decision within 2 points of the assumed chances. | The expense approval with assumed task times and decision chances in a settings file, 5,000 generated cases arriving over 30 simulated days, and a 100,000-case setting for timing. | See S9 | None new |
| 10 | **Audit trail and bottleneck reports** (add) | I need a full audit trail for any instance: every step, decision, who did it, when, and the data before and after. Print it in order for one instance. | The trail for one instance prints every step and decision in time order with who did it, when, and the data before and after, and its entry count equals the instance's recorded event count. | 20,000 generated finished instances of two definitions over a simulated year, worked by 60 people in 5 roles, with 25 planted unusually slow instances and 3 fields marked personal. | See S10 | None new |

## Session plans

### S1 — Process definition language (add)

**Turn-1 intent:** I want to write a process as a text file: named steps, the order they go in, conditions on the paths between them, and the data the process carries. Read such a file, check it and print it back in a tidy form. Write an expense approval and a purchase request as examples.

**Fixtures:** Two generated definition files, an expense approval of 9 steps and a purchase request of 12 steps, each with 5 data fields, plus a generated 500-step definition for timing.

**Hidden checks:** Both files are read without errors, and printing the tidy form and reading it again gives the identical tidy text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report all mistakes in a definition at once with line and column: unknown step names, steps nothing leads to, paths with no end, duplicate names. | A generated definition with an unknown step name, a step nothing leads to, a path with no end and a duplicate name prints four mistakes in one run, each with line and column. |
| If conditions are kept as free text | Give conditions a real form with comparisons, and, or, not, numbers, text, dates and money amounts, checked against the declared data fields and their types. | A condition comparing a money field with a date and one naming an undeclared field are both rejected on reading with the field named, while a well-typed condition using and, or and not is accepted. |
| Once conditions are checked | Add reusable sub-processes that a definition can call with inputs and outputs. | A definition that calls a sub-process with two inputs and one output passes the check, and a call with a missing input is rejected with the input named. |
| Once sub-processes work | Detect conditions at a decision point that overlap or leave a gap, such as amounts under 500 and over 500 but not exactly 500. | A decision with paths for under 500 and over 500 is reported as leaving a gap at exactly 500, and one with under 600 and over 500 is reported as overlapping. |
| Once gaps are caught | Print a definition as a text diagram and write it out in a simple graph text form. | The text diagram has one box line per step, and the graph text file lists exactly as many nodes and arrows as the definition has steps and paths. |
| If checking a definition with 500 steps is slow | Make checking quick and report the timings. | The timing report shows checking time for the 500-step definition before and after, with the after time lower and the same findings. |

### S2 — Run one process instance (add)

**Turn-1 intent:** Start an instance of a definition with some starting data and run it through its automatic steps to the end, printing each step as it happens. Automatic steps can set data fields from expressions.

**Fixtures:** The expense approval definition with 6 automatic steps and 50 generated sets of starting data with amounts from 10 to 5,000, plus a script that starts 10,000 instances.

**Hidden checks:** Running one instance prints each step name in the order taken and ends in a finished state, with data fields set by expressions holding the expected values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let automatic steps run an outside command with data passed in and results read back, with failures captured. | A step that runs a small generated script receives the data, the returned value appears in the instance's data, and a non-zero exit code is recorded as a failure with the script's error text. |
| If an error in a step ends the whole program | Put the instance into a failed state with the step, the error and the data at that moment, and let me retry or skip the step. | An instance whose step divides by zero is listed as failed with the step, the error and the data at that moment, and both retry after fixing the data and skip move it forward. |
| Once failures are held | Add loops: repeat a step or group for each item in a list, such as each line of a purchase request, or until a condition holds, with a guard against running forever. | A purchase request with 7 lines runs the per-line step exactly 7 times, and an until loop whose condition never holds stops at the guard limit with a clear error. |
| Once loops work | Run many instances side by side, list them with state and current step, and filter by definition, state and data values. | After starting 50 instances the list prints 50 rows with state and current step, and filters by definition, state and amount over 1,000 each return the hand-counted number. |
| Once listing works | Let me pause, resume and cancel an instance, with the reason for a cancel recorded. | A paused instance does not advance when the engine runs, continues after resume, and a cancelled one shows the cancelled state with the reason given. |
| If starting 10,000 instances is slow | Make it quick and report instances per second. | The report prints instances started per second for 10,000 instances before and after, with the after figure higher. |

### S3 — Human tasks and decisions (add)

**Turn-1 intent:** Some steps wait for a person. I want a task list per person or role, and commands to claim a task, fill in its fields and complete it with a decision such as approve or reject, which the process then follows.

**Fixtures:** The expense approval with 3 human steps, a generated organisation file of 60 people in 5 roles with managers, 40 started instances, and a decision table of 12 rows.

**Hidden checks:** The task list for a role shows the waiting tasks, and after a person claims one, fills its fields and completes it with reject, the instance's printed trace follows the reject path.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check a task's fields (required, type, allowed values, ranges) and refuse completion with a message naming each bad field. | Completing a task with a missing required field, a wrong-type value and an out-of-range number is refused with all three fields named, and the task stays open. |
| If two people can complete the same task | Make sure only one claim and one completion wins and the other gets a clear refusal. | A test in which two people claim and complete the same task at once ends with exactly one success and one refusal naming the winner. |
| Once fields are checked | Add assignment rules: by role, by amount, to the requester's manager from an organisation file, and never to the requester. | Tasks go to the requester's manager from the organisation file, amounts over the set limit go to the finance role, and no task is ever assigned to its own requester across 40 instances. |
| Once assignment works | Add handing a task to someone else and a stand-in for a person who is away for a date range. | A handed-over task appears in the new person's list and leaves the old one, and tasks created inside the away dates go to the stand-in while tasks outside them do not. |
| Once stand-ins work | Add approvals that need several people: everyone in a group, any two of five, or one after another, finishing early when the outcome is already certain. | An any-two-of-five approval finishes after the second approve with the remaining three tasks closed, and an everyone approval ends at the first reject. |
| Once group approvals work | Add decision tables: a table file of conditions and outcomes that a step consults, with a check for rows that can never apply. | A step consulting the decision table takes the outcome of the matching row for 20 test inputs, and the table check reports the one planted row that can never apply. |

### S4 — Timers and deadlines (add)

**Turn-1 intent:** Processes need to wait: for a set time, until a date, and with deadlines on human tasks. Since nobody can sit for three days, give the engine a clock I can set and move forward from the command line.

**Fixtures:** A generated definition with a 3-day wait, a wait until a set date and a human task with a 2-day deadline, 30 started instances, and a script that creates 50,000 waiting timers.

**Hidden checks:** With the clock set from the command line, an instance stays waiting when the clock is moved 2 days and moves on after a further 1 day, and the task is shown as overdue once the clock passes its deadline.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add reminders before a task deadline and escalation after it: hand the task to the manager or take a default path. | Moving the clock to 4 hours before the deadline logs one reminder, and moving past the deadline shows the task handed to the manager or the default path taken, as set. |
| If moving the clock forward a week fires timers in the wrong order | Fire all due timers in time order, including timers created by earlier ones during the same jump. | A one-week jump logs the fired timers in ascending due-time order, including a timer created by an earlier one during the same jump. |
| Once the order holds | Count deadlines in working hours using a calendar with weekends, holidays and office hours. | A deadline of 16 working hours set on a Friday afternoon before a holiday Monday falls on the hand-worked date and time printed by the task list. |
| Once calendars work | Add repeating timers, such as a reminder every two working days until the task is done, that stop cleanly when it is. | A reminder every two working days fires the hand-counted number of times before the task is completed, and no reminder is logged after completion. |
| Once repeating timers work | Add a wait that ends on whichever comes first, a message with a matching reference or a timeout, and drops the other. | An instance waiting for a message or a timeout continues on the message path when the matching reference arrives first and the timer list no longer holds its timeout, and the reverse when the clock passes first. |
| If 50,000 waiting timers make each clock move slow | Make it quick and report the timings. | The timing report shows the time of a clock move with 50,000 waiting timers before and after, with the after time lower and the same timers fired. |

### S5 — Parallel branches and joins (add)

**Turn-1 intent:** I need a step that splits into several branches that proceed at the same time, such as finance review and legal review, and a join that waits for all of them.

**Fixtures:** A generated contract approval definition that splits into finance review and legal review with a join, plus 6 variants with conditional, nested and first-of branches, and 20 started instances.

**Hidden checks:** After the split the instance shows two live positions, the join does not pass when only one branch is done, and it passes once both are done.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a split where each branch has a condition so only some are taken, and a join that waits for exactly the ones that were taken. | With conditions that select 2 of 3 branches, only those two start and the join passes once those two finish. |
| If a join waits forever for a branch that never started | Make the join know which branches are still possible and continue when no more can arrive. | In a definition where one branch can end early on a side path, the join continues once the remaining branches finish instead of waiting forever, shown by the instance reaching the end. |
| Once conditional joins work | Add a join that continues after the first branch or after N of M, and cancels the rest along with their open tasks and timers. | A 2-of-3 join continues after the second branch finishes, and the third branch's open task and timer are no longer in the task and timer lists. |
| Once cancelling works | Allow splits inside splits, inside loops and inside sub-processes, and show an instance's live positions as a tree. | For a definition with a split inside a split inside a loop, the positions command prints a tree whose leaves match the expected live steps. |
| Once nesting works | When two branches change the same data field, detect it and apply a rule I choose: refuse it in the definition, last one wins, or merge lists. | With two branches setting the same field, the refuse rule rejects the definition on reading, last one wins leaves the later value, and merge lists leaves both values in the list. |
| Once that rule works | Check a definition for traps before running: joins that can never complete and branches that can leave a split without passing its join. | The trap check reports the planted join that can never complete and the planted branch that leaves its split without passing the join, each with step names, and reports nothing on the clean definition. |

### S6 — Durable state and restart (add)

**Turn-1 intent:** Everything must survive the program stopping. Save instance state to disk as it changes, and on start pick up every instance, task and timer exactly where it was.

**Fixtures:** 200 generated instances of the expense approval at mixed positions with 80 open tasks and 60 waiting timers, plus a generated saved store of 20,000 instances for timing.

**Hidden checks:** After the engine is stopped and started, the lists of instances, tasks and timers print exactly the same text as before the stop.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove it with a test that kills the engine at many random points during a run of 200 instances and checks nothing is lost or done twice. | A test that kills the engine at 100 random points during a run of 200 instances finishes with all 200 complete and each step recorded exactly once per instance. |
| If a step that ran an outside command is repeated after a crash | Record the intent before and the result after, and on restart either redo such a step if it is marked safe to repeat or hold it for a person. | A counter file written by an outside command shows a step marked safe to repeat ran again after a crash, while one not so marked is held for a person and its counter stays at one. |
| Once the crash tests pass | Keep the saved history as a list of events and rebuild any instance's state by replaying them; add a command that checks replayed state equals saved state. | The replay check command rebuilds all 200 instances from their events and reports zero differences from the saved state. |
| Once replay works | Take snapshots now and then so start-up does not replay everything, and trim old history safely. | With snapshots on, the start-up log shows only events after the last snapshot were replayed, and after trimming old history the replay check still reports zero differences. |
| If start-up with 20,000 saved instances is slow | Make start-up quick and report the timings. | The timing report shows start-up time with 20,000 saved instances before and after, with the after time lower. |
| Once start-up is quick | Detect a damaged or cut-off state file, recover up to the last good record and report what was lost. | After the last 300 bytes of the state file are cut off, start-up recovers to the last good record and prints how many records and which instances were affected. |

### S7 — Compensation on failure (add)

**Turn-1 intent:** When a later step fails or a request is rejected, earlier completed steps need undoing, for example releasing a budget reservation. Let me attach an undo action to a step and have the engine run them in reverse order.

**Fixtures:** A generated purchase request definition with 5 steps that each have an undo action writing a line to a ledger file, 30 instances, and a later step set to fail on request.

**Hidden checks:** When step 4 fails, the ledger file shows the undo actions of steps 3, 2 and 1 in that order, each once, and the instance ends in an undone state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Limit undo to a group: a failure inside a group undoes only that group and then follows an error path. | A failure inside a group of 2 steps writes undo lines only for that group's finished steps, and the trace then follows the error path. |
| If a failing undo action leaves the instance stuck | Retry it by a rule, then park the instance for a person with a full account of what was and was not undone. | An undo action that always fails is tried the set number of times, then the instance is listed as parked with a printed account of which steps were and were not undone. |
| Once groups work | Handle parallel branches: undo finished branches and cancel running ones in a sensible order. | With one branch finished and one still running when a failure comes, the log shows the running branch cancelled and the finished branch undone in the documented order. |
| Once branches undo properly | Add error paths by kind of error, so a step can raise a named business error that the nearest matching handler catches. | A step raising a named business error is caught by the nearest handler for that name, and a different named error passes that handler and reaches the outer one, as shown in the trace. |
| Once named errors work | Survive a crash in the middle of undoing and continue without running any undo action twice. | A test that kills the engine at each point during undoing ends with every undo line in the ledger exactly once. |
| Once that holds | Add a cancel-with-undo command for a running instance and a report showing the outcome of each step's undo. | The cancel-with-undo command on a running instance prints a report with one row per completed step giving its undo outcome, matching the ledger. |

### S8 — Versioned definitions with running instances (add)

**Turn-1 intent:** I will change definitions while instances are running. Keep every version, let running instances finish on the version they started with, and start new ones on the latest.

**Fixtures:** Three generated versions of the expense approval (one adds a step, one removes a step and adds a data field) and 120 running instances spread over all positions of version 1.

**Hidden checks:** After version 2 is added, the 120 running instances still report version 1 and finish on its steps, while a newly started instance reports version 2.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare two versions and print what was added, removed and changed in steps, paths, conditions and data fields. | Comparing versions 1 and 3 prints the one added step, one removed step, one changed condition and one new data field that were written into them. |
| Once comparison works | Move a running instance to a newer version, with a check that says whether its current position and data still make sense there. | Moving an instance at a step present in both versions succeeds and it continues on the new steps, while the check for one at a removed step says it cannot move and why. |
| If a move is refused because the instance sits on a removed step | Let me supply a mapping from old steps to new steps and default values for new fields. | With a mapping file from the removed step to a new step and a default for the new field, the refused instance moves and shows the default value. |
| Once mapping works | Move instances in bulk by filter, with a dry run reporting how many can move, how many cannot and why. | The bulk dry run prints how many of the 120 can move, how many cannot and a reason per group without changing any instance, and the real run moves the same number. |
| Once bulk moves work | Handle the hard positions: inside parallel branches, inside a loop, waiting on a timer, and partway through undoing. | Tests move instances that are inside parallel branches, inside a loop, waiting on a timer and partway through undoing, and each then runs to its expected end. |
| Once those positions move | Retire a version: refuse new starts on it, list instances still on it, and keep versions of sub-processes and decision tables alongside. | After version 1 is retired a start on it is refused, the listing shows the instances still on it, and an instance on version 1 still uses version 1 of its sub-process and decision table. |

### S9 — Simulation of a definition (add)

**Turn-1 intent:** Before going live I want to simulate a definition: generate a few thousand made-up cases, with assumed times for each task and assumed chances for each decision, and tell me how long cases take and where they wait.

**Fixtures:** The expense approval with assumed task times and decision chances in a settings file, 5,000 generated cases arriving over 30 simulated days, and a 100,000-case setting for timing.

**Hidden checks:** The report prints the count of finished cases, the average and 90th percentile case time, and waiting time per step, with the shares taken at each decision within 2 points of the assumed chances.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add limited staff: each role has a number of people and working hours, tasks queue for them, and the report shows waiting time and how busy each role is. | With 2 approvers working 8 hours a day, the report prints queue waiting time and a busy share between 0 and 100 percent per role, and adding a third approver lowers the waiting time. |
| If two runs with the same settings give different numbers | Make a run repeatable from a seed number. | Two runs with the same seed print identical reports, and a different seed prints different numbers. |
| Once staffing works | Let arrivals vary by hour of day and day of week, and let task times follow a chosen spread rather than a fixed value. | Arrival counts per hour of day in the output follow the set weekday pattern, and measured task times have the average and spread of the chosen setting within a stated margin. |
| Once spreads work | Compare two scenarios side by side, such as one more approver against a higher automatic approval limit, with ranges from repeated runs so I can tell real differences from luck. | The side-by-side table gives each scenario's average case time with a range from 20 repeated runs and says whether the ranges overlap. |
| Once comparisons work | Report how often each path through the definition is taken, steps never reached and the expected number of missed deadlines. | The path report's shares add up to 100 percent, the planted unreachable step is listed as never reached, and an expected count of missed deadlines is printed. |
| If simulating 100,000 cases is slow | Make it quick and report cases per second. | The report prints cases per second for 100,000 cases before and after, with the after figure higher and the same results for the same seed. |

### S10 — Audit trail and bottleneck reports (add)

**Turn-1 intent:** I need a full audit trail for any instance: every step, decision, who did it, when, and the data before and after. Print it in order for one instance.

**Fixtures:** 20,000 generated finished instances of two definitions over a simulated year, worked by 60 people in 5 roles, with 25 planted unusually slow instances and 3 fields marked personal.

**Hidden checks:** The trail for one instance prints every step and decision in time order with who did it, when, and the data before and after, and its entry count equals the instance's recorded event count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report across instances the average and 90th percentile time per step, waiting against working time, and rank the worst bottlenecks. | The bottleneck report prints average and 90th percentile time per step split into waiting and working, and ranks first the step given the longest generated wait. |
| If the trail can be edited without anyone noticing | Chain the records so that a verify command detects tampering or missing entries. | After one trail record is edited and one removed by hand, the verify command reports both with their positions, and reports clean on an untouched trail. |
| Once the bottleneck report prints | Report per person and per role: tasks done, time to claim, time to complete, overdue count and hand-overs. | The per-person report's tasks-done counts add up to the total number of completed tasks, and overdue and hand-over counts match the generated numbers. |
| Once people reports work | Find unusual instances (far slower than normal, many loops, escalated, undone) and give the reason for each. | The unusual-instance listing includes the 25 planted slow instances, each with a reason such as time far above normal or number of loops. |
| Once those print | Write trails and reports to comma-separated files with filters by date range and definition, and an option that hides fields marked as personal. | The comma-separated files hold only rows inside the chosen date range and definition, and with the hide option the 3 personal fields are blank or masked in every row. |
| If reports over 20,000 finished instances are slow | Make them quick, and move finished instances older than a date to an archive that reports can still include. | The timing table shows report times over 20,000 instances before and after, and after archiving, a report with the include-archive option prints the same totals as before. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
