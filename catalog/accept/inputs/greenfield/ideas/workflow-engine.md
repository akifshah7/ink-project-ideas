# workflow-engine — Workflow engine

## Persona

Business analyst who asks for each change to be tried on realistic made-up approval cases and judges it by what the commands are reported to have printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The folder starts as a Go module with a main package that builds a command called `procrun`. Its first smoke check, `procrun status`, prints the name, a version number and the line `definitions: 0, instances: 0, engine clock: not set`. Use only the Go standard library, with no network access at any point. The example process definitions written along the way are kept in `examples/`; generated cases, organisation files and the engine's saved state go in `scratch/`, which is not kept in the repository.

## Product thinking

I am a business analyst automating approval processes such as expense claims, purchase requests and leave requests, and I need an engine that runs them on one machine from the command line. These processes last days or weeks, wait on people and on timers, and must pick up exactly where they left off after the program stops or crashes. The difficult parts are parallel branches that must join correctly, undoing completed steps when something later fails, and changing a process definition while older instances are still running. The product needs a definition language, an instance runner, human tasks, timers, parallel branches, durable state, compensation, versioned definitions, simulation, and audit and bottleneck reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Definition language and instance runner** (add) | I need a workflow engine in Go called procrun that runs long approval processes, such as expense claims and purchase requests, on one machine from the command line. To begin, I want to write a process as a text file: named steps, the order they go in, conditions on the paths between them, and the data the process carries. Read such a file, check it and print it back in a tidy form. Then start an instance of a definition with some starting data and run it through its automatic steps to the end, printing each step as it happens; an automatic step can set data fields from expressions or run an outside command with data passed in and the result read back. Write an expense approval and a purchase request as examples. | Both files are read without errors, and printing the tidy form and reading it again gives the identical tidy text; running one instance prints each step name in the order taken and ends in a finished state, with data fields set by expressions holding the expected values and the value returned by the outside script present in the instance's data. | Two generated definition files, an expense approval of 9 steps and a purchase request of 12 steps, each with 5 data fields and 6 automatic steps; 50 generated sets of starting data with amounts from 10 to 5,000; a small generated script for a step to run; plus a generated 500-step definition and a script that starts 10,000 instances, kept for timing later. | See S1 | None new |
| 2 | **Human tasks, timers and deadlines** (add) | Some steps wait for a person. I want a task list per person or role, and commands to claim a task, fill in its fields and complete it with a decision such as approve or reject, which the process then follows. Processes also need to wait: for a set time, until a date, and with deadlines on human tasks. Since nobody can sit for three days, give the engine a clock I can set and move forward from the command line. | The task list for a role shows the waiting tasks, and after a person claims one, fills its fields and completes it with reject, the instance's printed trace follows the reject path; with the clock set from the command line, an instance stays waiting when the clock is moved 2 days and moves on after a further 1 day, and a task is shown as overdue once the clock passes its deadline. | The expense approval with 3 human steps, a 3-day wait, a wait until a set date and a 2-day deadline on one task; a generated organisation file of 60 people in 5 roles with managers; 40 started instances; a decision table of 12 rows; plus a script that creates 50,000 waiting timers, kept for timing later. | See S2 | None new |
| 3 | **Room for more than one live position** (refactor) | The runner was written around an instance being at exactly one step at a time, and that idea has spread into running, task lists, timers, listing, and retry and skip. Next I will ask for branches that go forward at the same time, and this would make that very hard. Tidy it up so that an instance holds a set of live positions, with just one in it today, and every task and timer belongs to a position. Nothing may behave differently: the whole test suite passes and saved cases print the same traces as before. Bring the notes on how the program is organised up to date. | The same 40 scripted cases give byte-identical traces, task lists and timer lists before and after the tidy-up, the whole test suite passes, and the organisation notes describe an instance as a set of positions and say which part owns tasks and which owns timers. | A saved set of 40 scripted cases over the expense approval and the purchase request (straight runs, rejects, failed and retried steps, loops, overdue tasks, escalations and clock jumps), each with its printed trace, task list and timer list saved before the tidy-up. | See S3 | None new |
| 4 | **Parallel branches and joins** (add) | I need a step that splits into several branches that proceed at the same time, such as finance review and legal review, and a join that waits for all of them. | After the split the instance shows two live positions, the join does not pass when only one branch is done, and it passes once both are done. | A generated contract approval definition that splits into finance review and legal review with a join, plus 6 variants with conditional, nested and first-of branches, and 20 started instances. | See S4 | None new |
| 5 | **Durable state and restart** (add) | Everything must survive the program stopping. Save instance state to disk as it changes, and on start pick up every instance, task and timer exactly where it was. | After the engine is stopped and started, the lists of instances, tasks and timers print exactly the same text as before the stop. | 200 generated instances of the expense approval at mixed positions with 80 open tasks and 60 waiting timers, plus a generated saved store of 20,000 instances for timing. | See S5 | None new |
| 6 | **Hardening against bad input and bad timing** (reliability) | This will run real approvals for weeks at a time, so before going further go looking for faults yourself. Generate hundreds of random definitions with splits, joins, loops, timers and human tasks, run random cases through them, and compare what the engine does with a second, very plain interpreter written only for the tests. Also go through every way a definition file, a set of starting data or a task's input can be malformed and make sure each one gives a clear message, not a crash. Fix what you find, add a test for each fault that would have caught it, and tell me what you found. | For all 6,000 cases the engine's trace of steps equals the reference interpreter's; each of the 60 malformed files gets a message naming the file, the place and the fault with no crash report and no state changed; and the reply lists every fault found with the test that now covers it. | 300 generated random definitions of 5 to 40 steps with 20 random cases each, a plain reference interpreter kept in the tests, and 60 malformed definition, starting-data and task-input files, each with one named fault. | See S6 | None new |
| 7 | **Compensation on failure** (add) | When a later step fails or a request is rejected, earlier completed steps need undoing, for example releasing a budget reservation. Let me attach an undo action to a step and have the engine run them in reverse order. | When step 4 fails, the ledger file shows the undo actions of steps 3, 2 and 1 in that order, each once, and the instance ends in an undone state. | A generated purchase request definition with 5 steps that each have an undo action writing a line to a ledger file, 30 instances, and a later step set to fail on request. | See S7 | None new |
| 8 | **Versioned definitions with running instances** (add) | I will change definitions while instances are running. Keep every version, let running instances finish on the version they started with, and start new ones on the latest. | After version 2 is added, the 120 running instances still report version 1 and finish on its steps, while a newly started instance reports version 2. | Three generated versions of the expense approval (one adds a step, one removes a step and adds a data field) and 120 running instances spread over all positions of version 1. | See S8 | None new |
| 9 | **Speed with a year's worth of instances and timers** (optimise) | Before the reports go on top I want a speed and memory pass at the size of a year of real use. Measure start-up with 20,000 saved instances, starting 10,000 new instances, one clock move with 50,000 waiting timers, the instance and task lists with filters, and checking the 500-step definition. Tell me where the time and the memory go in each, then make the slow ones quick, and give me before and after numbers with every result unchanged. | A printed table gives time and peak memory before and after for start-up, starting 10,000 instances, a clock move over 50,000 timers, the filtered lists and the 500-step check, with a line saying where the time went in each; every after time is lower or already under its stated limit; and the saved instance, task and timer lists are byte for byte the same afterwards. | The generated saved store of 20,000 instances with 8,000 open tasks, the script that creates 50,000 waiting timers, the script that starts 10,000 instances and the 500-step definition; plus the instance, task and timer lists saved as text before any change. | See S9 | None new |
| 10 | **Simulation, audit trail and bottleneck reports** (add) | Before going live I want to simulate a definition: generate a few thousand made-up cases, with assumed times for each task and assumed chances for each decision, and tell me how long cases take and where they wait. For the real instances I need a full audit trail: every step, decision, who did it, when, and the data before and after, printed in order for one instance. | The simulation report prints the count of finished cases, the average and 90th percentile case time, and waiting time per step, with the shares taken at each decision within 2 points of the assumed chances; and the trail for one real instance prints every step and decision in time order with who did it, when, and the data before and after, with an entry count equal to the instance's recorded event count. | The expense approval with assumed task times and decision chances in a settings file and 5,000 generated cases arriving over 30 simulated days; plus 20,000 generated finished instances of two definitions over a simulated year, worked by 60 people in 5 roles, with 25 planted unusually slow instances. | See S10 | None new |

## Session plans

### S1 — Definition language and instance runner (add)

**Turn-1 intent:** I need a workflow engine in Go called procrun that runs long approval processes, such as expense claims and purchase requests, on one machine from the command line. To begin, I want to write a process as a text file: named steps, the order they go in, conditions on the paths between them, and the data the process carries. Read such a file, check it and print it back in a tidy form. Then start an instance of a definition with some starting data and run it through its automatic steps to the end, printing each step as it happens; an automatic step can set data fields from expressions or run an outside command with data passed in and the result read back. Write an expense approval and a purchase request as examples.

**Fixtures:** Two generated definition files, an expense approval of 9 steps and a purchase request of 12 steps, each with 5 data fields and 6 automatic steps; 50 generated sets of starting data with amounts from 10 to 5,000; a small generated script for a step to run; plus a generated 500-step definition and a script that starts 10,000 instances, kept for timing later.

**Hidden checks:** Both files are read without errors, and printing the tidy form and reading it again gives the identical tidy text; running one instance prints each step name in the order taken and ends in a finished state, with data fields set by expressions holding the expected values and the value returned by the outside script present in the instance's data.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report all mistakes in a definition at once with line and column: unknown step names, steps nothing leads to, paths with no end, duplicate names. | A generated definition with an unknown step name, a step nothing leads to, a path with no end and a duplicate name prints four mistakes in one run, each with line and column. |
| Should conditions still be kept as free text | Give conditions a real form with comparisons, and, or, not, numbers, text, dates and money amounts, checked against the declared data fields and their types. | A condition comparing a money field with a date and one naming an undeclared field are both rejected on reading with the field named, while a well-typed condition using and, or and not is accepted. |
| With conditions checked against the declared fields | Add reusable sub-processes that a definition can call with inputs and outputs. | A definition that calls a sub-process with two inputs and one output passes the check, and a call with a missing input is rejected with the input named. |
| Whenever an error in a step ends the whole program | Put the instance into a failed state with the step, the error and the data at that moment, and let me retry or skip the step. | An instance whose step divides by zero is listed as failed with the step, the error and the data at that moment, and both retry after fixing the data and skip move it forward. |
| Now that failed instances are held for retry or skip | Add loops: repeat a step or group for each item in a list, such as each line of a purchase request, or until a condition holds, with a guard against running forever. | A purchase request with 7 lines runs the per-line step exactly 7 times, and an until loop whose condition never holds stops at the guard limit with a clear error. |
| Given loops that stop at their guard | Run many instances side by side, list them with state and current step, and filter by definition, state and data values. | After starting 50 instances the list prints 50 rows with state and current step, and filters by definition, state and amount over 1,000 each return the hand-counted number. |

### S2 — Human tasks, timers and deadlines (add)

**Turn-1 intent:** Some steps wait for a person. I want a task list per person or role, and commands to claim a task, fill in its fields and complete it with a decision such as approve or reject, which the process then follows. Processes also need to wait: for a set time, until a date, and with deadlines on human tasks. Since nobody can sit for three days, give the engine a clock I can set and move forward from the command line.

**Fixtures:** The expense approval with 3 human steps, a 3-day wait, a wait until a set date and a 2-day deadline on one task; a generated organisation file of 60 people in 5 roles with managers; 40 started instances; a decision table of 12 rows; plus a script that creates 50,000 waiting timers, kept for timing later.

**Hidden checks:** The task list for a role shows the waiting tasks, and after a person claims one, fills its fields and completes it with reject, the instance's printed trace follows the reject path; with the clock set from the command line, an instance stays waiting when the clock is moved 2 days and moves on after a further 1 day, and a task is shown as overdue once the clock passes its deadline.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Check a task's fields (required, type, allowed values, ranges) and refuse completion with a message naming each bad field. | Completing a task with a missing required field, a wrong-type value and an out-of-range number is refused with all three fields named, and the task stays open. |
| With task fields checked on completion | Add assignment rules: by role, by amount, to the requester's manager from an organisation file, and never to the requester. | Tasks go to the requester's manager from the organisation file, amounts over the set limit go to the finance role, and no task is ever assigned to its own requester across 40 instances. |
| As soon as assignment follows the organisation file | Add decision tables: a table file of conditions and outcomes that a step consults, with a check for rows that can never apply. | A step consulting the decision table takes the outcome of the matching row for 20 test inputs, and the table check reports the one planted row that can never apply. |
| Now that deadlines show tasks as overdue | Add reminders before a task deadline and escalation after it: hand the task to the manager or take a default path. | Moving the clock to 4 hours before the deadline logs one reminder, and moving past the deadline shows the task handed to the manager or the default path taken, as set. |
| Where moving the clock forward a week fires timers in the wrong order | Fire all due timers in time order, including timers created by earlier ones during the same jump. | A one-week jump logs the fired timers in ascending due-time order, including a timer created by an earlier one during the same jump. |
| Given timers that fire in due-time order | Count deadlines in working hours using a calendar with weekends, holidays and office hours. | A deadline of 16 working hours set on a Friday afternoon before a holiday Monday falls on the hand-worked date and time printed by the task list. |

### S3 — Room for more than one live position (refactor)

**Turn-1 intent:** The runner was written around an instance being at exactly one step at a time, and that idea has spread into running, task lists, timers, listing, and retry and skip. Next I will ask for branches that go forward at the same time, and this would make that very hard. Tidy it up so that an instance holds a set of live positions, with just one in it today, and every task and timer belongs to a position. Nothing may behave differently: the whole test suite passes and saved cases print the same traces as before. Bring the notes on how the program is organised up to date.

**Fixtures:** A saved set of 40 scripted cases over the expense approval and the purchase request (straight runs, rejects, failed and retried steps, loops, overdue tasks, escalations and clock jumps), each with its printed trace, task list and timer list saved before the tidy-up.

**Hidden checks:** The same 40 scripted cases give byte-identical traces, task lists and timer lists before and after the tidy-up, the whole test suite passes, and the organisation notes describe an instance as a set of positions and say which part owns tasks and which owns timers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved cases print the same as before | Automatic steps, outside commands, human tasks, waits and loops are handled by one long run of special cases. Give each kind of step its own piece with the same few operations, so that a new kind such as a split or a join is an addition and not an edit everywhere. | The 40 saved cases still match, the test suite passes, and the notes list the operations every kind of step provides and the steps for adding a new kind. |
| With each kind of step in its own piece | Path conditions, data-setting expressions, task field rules and decision tables each work out values in their own way. Make them share one evaluator with one set of types. | A table of 60 expressions and conditions gives the same results through all four uses before and after, and the type mistakes rejected on reading are reported with the same wording. |
| Where the time of day is read from more than one place | Make every part take the time from the engine's one clock, so no code asks the machine for the time directly and every test is repeatable. | A search of the code reported in the reply shows one place that reads the machine's time, and running the whole test suite twice with the clock set to two different years gives the same results. |
| Next, for reading definitions | Reading the text, checking it and printing the tidy form have grown into each other. Separate them, with each check a small rule of its own, keeping every message, line and column as it is. | The generated definitions with planted mistakes print the same messages with the same lines and columns before and after, and tidy output of both examples is byte for byte the same. |
| Given commands that each read options and print lists their own way | Put the commands on one shared description of options, and make the instance, task and timer lists use one table printer. | Saved output of 30 list and filter commands is byte-identical before and after, and every command's help text lists the same options it accepted before. |
| Before parallel branches are started | The tests build their definitions, people and clocks in many slightly different ways. Give them shared helpers and say how long the suite takes before and after. | The same number of tests pass before and after, the reply gives the suite's run time both times, and the notes say where the shared test helpers live. |

### S4 — Parallel branches and joins (add)

**Turn-1 intent:** I need a step that splits into several branches that proceed at the same time, such as finance review and legal review, and a join that waits for all of them.

**Fixtures:** A generated contract approval definition that splits into finance review and legal review with a join, plus 6 variants with conditional, nested and first-of branches, and 20 started instances.

**Hidden checks:** After the split the instance shows two live positions, the join does not pass when only one branch is done, and it passes once both are done.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a split where each branch has a condition so only some are taken, and a join that waits for exactly the ones that were taken. | With conditions that select 2 of 3 branches, only those two start and the join passes once those two finish. |
| Should a join wait forever for a branch that never started | Make the join know which branches are still possible and continue when no more can arrive. | In a definition where one branch can end early on a side path, the join continues once the remaining branches finish instead of waiting forever, shown by the instance reaching the end. |
| With conditional joins passing at the right moment | Add a join that continues after the first branch or after N of M, and cancels the rest along with their open tasks and timers. | A 2-of-3 join continues after the second branch finishes, and the third branch's open task and timer are no longer in the task and timer lists. |
| As soon as cancelled branches lose their tasks and timers | Allow splits inside splits, inside loops and inside sub-processes, and show an instance's live positions as a tree. | For a definition with a split inside a split inside a loop, the positions command prints a tree whose leaves match the expected live steps. |
| Now that splits nest inside splits and loops | When two branches change the same data field, detect it and apply a rule I choose: refuse it in the definition, last one wins, or merge lists. | With two branches setting the same field, the refuse rule rejects the definition on reading, last one wins leaves the later value, and merge lists leaves both values in the list. |
| Once the shared-field rule is in place | Check a definition for traps before running: joins that can never complete and branches that can leave a split without passing its join. | The trap check reports the planted join that can never complete and the planted branch that leaves its split without passing the join, each with step names, and reports nothing on the clean definition. |

### S5 — Durable state and restart (add)

**Turn-1 intent:** Everything must survive the program stopping. Save instance state to disk as it changes, and on start pick up every instance, task and timer exactly where it was.

**Fixtures:** 200 generated instances of the expense approval at mixed positions with 80 open tasks and 60 waiting timers, plus a generated saved store of 20,000 instances for timing.

**Hidden checks:** After the engine is stopped and started, the lists of instances, tasks and timers print exactly the same text as before the stop.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Prove it with a test that kills the engine at many random points during a run of 200 instances and checks nothing is lost or done twice. | A test that kills the engine at 100 random points during a run of 200 instances finishes with all 200 complete and each step recorded exactly once per instance. |
| In case a step that ran an outside command is repeated after a crash | Record the intent before and the result after, and on restart either redo such a step if it is marked safe to repeat or hold it for a person. | A counter file written by an outside command shows a step marked safe to repeat ran again after a crash, while one not so marked is held for a person and its counter stays at one. |
| With the crash tests passing | Keep the saved history as a list of events and rebuild any instance's state by replaying them; add a command that checks replayed state equals saved state. | The replay check command rebuilds all 200 instances from their events and reports zero differences from the saved state. |
| Now that replay matches saved state | Take snapshots now and then so start-up does not replay everything, and trim old history safely. | With snapshots on, the start-up log shows only events after the last snapshot were replayed, and after trimming old history the replay check still reports zero differences. |
| Should start-up with 20,000 saved instances be slow | Make start-up quick and report the timings. | The timing report shows start-up time with 20,000 saved instances before and after, with the after time lower. |
| Given a quick start-up | Detect a damaged or cut-off state file, recover up to the last good record and report what was lost. | After the last 300 bytes of the state file are cut off, start-up recovers to the last good record and prints how many records and which instances were affected. |

### S6 — Hardening against bad input and bad timing (reliability)

**Turn-1 intent:** This will run real approvals for weeks at a time, so before going further go looking for faults yourself. Generate hundreds of random definitions with splits, joins, loops, timers and human tasks, run random cases through them, and compare what the engine does with a second, very plain interpreter written only for the tests. Also go through every way a definition file, a set of starting data or a task's input can be malformed and make sure each one gives a clear message, not a crash. Fix what you find, add a test for each fault that would have caught it, and tell me what you found.

**Fixtures:** 300 generated random definitions of 5 to 40 steps with 20 random cases each, a plain reference interpreter kept in the tests, and 60 malformed definition, starting-data and task-input files, each with one named fault.

**Hidden checks:** For all 6,000 cases the engine's trace of steps equals the reference interpreter's; each of the 60 malformed files gets a message naming the file, the place and the fault with no crash report and no state changed; and the reply lists every fault found with the test that now covers it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the random cases agree with the plain interpreter | Stop the engine at every single point where it writes to disk, not just at random moments, with branches, timers and open tasks in flight and while a snapshot or a trim of old history is under way. | A test that stops the engine at each write point of a scripted 200-instance run, including during a snapshot and during trimming, restarts every time to a state where the replay check reports zero differences and no step is recorded twice. |
| With every write point covered | Look at two things happening at once: two people claiming and completing the same task, and two copies of the engine started on the same saved state. Exactly one must win and the other be told clearly. | A test in which two people claim and complete the same task at once ends with exactly one success and one refusal naming the winner, and a second engine started on the same state folder is refused with a message while the first keeps running. |
| Next, for the clock | Try the awkward clock cases: the clock set backwards, a jump of ten years, many timers due at the same instant, and deadlines that fall on a leap day or across a change of clocks. | Setting the clock backwards is refused or handled as stated with no timer fired twice, a ten-year jump fires every due timer once in due-time order with ties in a stated stable order, and the leap-day and clock-change deadlines fall on hand-worked dates. |
| Should an outside command be able to hang or flood the engine | Make steps that run outside commands safe against a command that never returns, prints many megabytes, returns something unreadable or is killed. | Four generated scripts that hang, print 50 megabytes, return unreadable output and get killed each leave their instance in the failed state with the reason recorded, within the stated time limit, while other instances carry on. |
| Given cases far larger than the examples | Try an instance carrying a list of 100,000 lines, a definition of 5,000 steps, a loop set to a million turns, and a disk that fills up during a save. | The 100,000-line instance and the 5,000-step definition run to the expected end within the stated memory limit, the million-turn loop stops at its guard, and a save that runs out of space gives a clear message and leaves the last good state loadable. |
| Before going back to features | Check awkward text and numbers in names and data: step names with spaces and letters from other alphabets, data with quotes and line breaks, and money amounts with many decimal places. | Thirty awkward names and values pass through a definition, a run and a stop and start of the engine and are printed back byte for byte the same, and money comparisons at a boundary such as exactly 500.00 take the hand-worked path. |

### S7 — Compensation on failure (add)

**Turn-1 intent:** When a later step fails or a request is rejected, earlier completed steps need undoing, for example releasing a budget reservation. Let me attach an undo action to a step and have the engine run them in reverse order.

**Fixtures:** A generated purchase request definition with 5 steps that each have an undo action writing a line to a ledger file, 30 instances, and a later step set to fail on request.

**Hidden checks:** When step 4 fails, the ledger file shows the undo actions of steps 3, 2 and 1 in that order, each once, and the instance ends in an undone state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Limit undo to a group: a failure inside a group undoes only that group and then follows an error path. | A failure inside a group of 2 steps writes undo lines only for that group's finished steps, and the trace then follows the error path. |
| Whenever a failing undo action leaves the instance stuck | Retry it by a rule, then park the instance for a person with a full account of what was and was not undone. | An undo action that always fails is tried the set number of times, then the instance is listed as parked with a printed account of which steps were and were not undone. |
| With undo limited to its group | Handle parallel branches: undo finished branches and cancel running ones in a sensible order. | With one branch finished and one still running when a failure comes, the log shows the running branch cancelled and the finished branch undone in the documented order. |
| Now that branches undo in the documented order | Add error paths by kind of error, so a step can raise a named business error that the nearest matching handler catches. | A step raising a named business error is caught by the nearest handler for that name, and a different named error passes that handler and reaches the outer one, as shown in the trace. |
| As soon as named errors reach the right handler | Survive a crash in the middle of undoing and continue without running any undo action twice. | A test that kills the engine at each point during undoing ends with every undo line in the ledger exactly once. |
| Provided undoing survives a crash | Add a cancel-with-undo command for a running instance and a report showing the outcome of each step's undo. | The cancel-with-undo command on a running instance prints a report with one row per completed step giving its undo outcome, matching the ledger. |

### S8 — Versioned definitions with running instances (add)

**Turn-1 intent:** I will change definitions while instances are running. Keep every version, let running instances finish on the version they started with, and start new ones on the latest.

**Fixtures:** Three generated versions of the expense approval (one adds a step, one removes a step and adds a data field) and 120 running instances spread over all positions of version 1.

**Hidden checks:** After version 2 is added, the 120 running instances still report version 1 and finish on its steps, while a newly started instance reports version 2.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Compare two versions and print what was added, removed and changed in steps, paths, conditions and data fields. | Comparing versions 1 and 3 prints the one added step, one removed step, one changed condition and one new data field that were written into them. |
| With version comparison printing the planted changes | Move a running instance to a newer version, with a check that says whether its current position and data still make sense there. | Moving an instance at a step present in both versions succeeds and it continues on the new steps, while the check for one at a removed step says it cannot move and why. |
| Should a move be refused because the instance sits on a removed step | Let me supply a mapping from old steps to new steps and default values for new fields. | With a mapping file from the removed step to a new step and a default for the new field, the refused instance moves and shows the default value. |
| Now that a mapping file moves the refused instance | Move instances in bulk by filter, with a dry run reporting how many can move, how many cannot and why. | The bulk dry run prints how many of the 120 can move, how many cannot and a reason per group without changing any instance, and the real run moves the same number. |
| Assuming bulk moves match their dry run | Handle the hard positions: inside parallel branches, inside a loop, waiting on a timer, and partway through undoing. | Tests move instances that are inside parallel branches, inside a loop, waiting on a timer and partway through undoing, and each then runs to its expected end. |
| Given the hard positions all move | Retire a version: refuse new starts on it, list instances still on it, and keep versions of sub-processes and decision tables alongside. | After version 1 is retired a start on it is refused, the listing shows the instances still on it, and an instance on version 1 still uses version 1 of its sub-process and decision table. |

### S9 — Speed with a year's worth of instances and timers (optimise)

**Turn-1 intent:** Before the reports go on top I want a speed and memory pass at the size of a year of real use. Measure start-up with 20,000 saved instances, starting 10,000 new instances, one clock move with 50,000 waiting timers, the instance and task lists with filters, and checking the 500-step definition. Tell me where the time and the memory go in each, then make the slow ones quick, and give me before and after numbers with every result unchanged.

**Fixtures:** The generated saved store of 20,000 instances with 8,000 open tasks, the script that creates 50,000 waiting timers, the script that starts 10,000 instances and the 500-step definition; plus the instance, task and timer lists saved as text before any change.

**Hidden checks:** A printed table gives time and peak memory before and after for start-up, starting 10,000 instances, a clock move over 50,000 timers, the filtered lists and the 500-step check, with a line saying where the time went in each; every after time is lower or already under its stated limit; and the saved instance, task and timer lists are byte for byte the same afterwards.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the table shows where the time goes | Starting instances is probably held back by saving after every step. Find a way to save less often that is exactly as safe, and report instances per second. | The report prints instances started per second for 10,000 instances before and after with the after figure higher, and the test that kills the engine at 100 random points still ends with every step recorded exactly once. |
| With instances starting faster | Make a clock move quick when 50,000 timers are waiting, by keeping the timers in due-time order instead of looking at every one. | The timing report shows the time of a clock move with 50,000 waiting timers before and after, with the after time lower and the same timers fired in the same order. |
| Should task lists and filtered instance lists still read every instance | Keep the lists by role, person, state and definition up to date as things change, so a list or a filter only touches what it prints. | List and filter times on the 20,000-instance store are given before and after with the after times lower, and the printed rows equal those of the slow way for 40 saved filters. |
| Next, for memory | Stop holding every finished instance in memory. Load an instance when something needs it, and report peak memory at 20,000 and at 100,000 saved instances. | Peak memory at 20,000 and at 100,000 saved instances is printed before and after with both after figures lower, and the replay check still reports zero differences. |
| Where the saved history has grown large on disk | Measure the size of the saved state and what a snapshot costs, store it more compactly, and make stores written in the old form still open. | The report gives the size on disk and the snapshot time before and after with both lower, and a store saved in the old form opens and prints the same instance, task and timer lists. |
| Given a large definition that is slow to check | Make the checks on a definition quick at 500 steps, including the gap and overlap check and the check for joins that can never complete, and report the timings. | The timing report shows checking time for the 500-step definition before and after, with the after time lower and the same findings. |

### S10 — Simulation, audit trail and bottleneck reports (add)

**Turn-1 intent:** Before going live I want to simulate a definition: generate a few thousand made-up cases, with assumed times for each task and assumed chances for each decision, and tell me how long cases take and where they wait. For the real instances I need a full audit trail: every step, decision, who did it, when, and the data before and after, printed in order for one instance.

**Fixtures:** The expense approval with assumed task times and decision chances in a settings file and 5,000 generated cases arriving over 30 simulated days; plus 20,000 generated finished instances of two definitions over a simulated year, worked by 60 people in 5 roles, with 25 planted unusually slow instances.

**Hidden checks:** The simulation report prints the count of finished cases, the average and 90th percentile case time, and waiting time per step, with the shares taken at each decision within 2 points of the assumed chances; and the trail for one real instance prints every step and decision in time order with who did it, when, and the data before and after, with an entry count equal to the instance's recorded event count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add limited staff: each role has a number of people and working hours, tasks queue for them, and the report shows waiting time and how busy each role is. | With 2 approvers working 8 hours a day, the report prints queue waiting time and a busy share between 0 and 100 percent per role, and adding a third approver lowers the waiting time. |
| Should two runs with the same settings give different numbers | Make a run repeatable from a seed number. | Two runs with the same seed print identical reports, and a different seed prints different numbers. |
| With staffing and seeds in place | Compare two scenarios side by side, such as one more approver against a higher automatic approval limit, with ranges from repeated runs so I can tell real differences from luck. | The side-by-side table gives each scenario's average case time with a range from 20 repeated runs and says whether the ranges overlap. |
| Now that the trail prints every step in order | Report across instances the average and 90th percentile time per step, waiting against working time, and rank the worst bottlenecks. | The bottleneck report prints average and 90th percentile time per step split into waiting and working, and ranks first the step given the longest generated wait. |
| In case the trail could be edited without anyone noticing | Chain the records so that a verify command detects tampering or missing entries. | After one trail record is edited and one removed by hand, the verify command reports both with their positions, and reports clean on an untouched trail. |
| Given a bottleneck report that ranks the slowest step first | Find unusual instances (far slower than normal, many loops, escalated, undone) and give the reason for each. | The unusual-instance listing includes the 25 planted slow instances, each with a reason such as time far above normal or number of loops. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
