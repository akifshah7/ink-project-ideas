# data-pipeline-runner — Data pipeline runner

## Persona

Data engineer who tests each change on realistic made-up tables and reports what the run printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am a data engineer and I need a local tool that runs pipelines of steps over files, each step turning input tables into output tables. The difficult parts are running only what actually changed, surviving a failure halfway without leaving half-written outputs, and being able to say exactly which inputs and which version of a step produced any output. Real data is messy, so types, bad rows and late-arriving days all have to be handled rather than assumed away. The product needs a pipeline file format, built-in table transforms, a dependency graph, change detection, data checks with quarantine, lineage, retry and resume, parallel running, backfills over date ranges, and run history with audit reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Pipeline file and step runner** (add) | I want to describe a pipeline in a text file as named steps, each with input files, output files and a command to run, and have the tool run them in the order written. Make a sample pipeline with made-up sales files to try it on. | Running the pipeline prints the 5 step names in the order written, each with a success mark, and every output file named in the pipeline exists with the expected row count. | A generated pipeline file of 5 named steps and three made-up sales files of 1,000 rows each for three regions, with one step set up to fail on request. | See S1 | None new |
| 2 | **Typed table transforms** (add) | Besides outside commands, I want built-in steps that work on comma-separated tables: pick columns, filter rows, compute new columns and sort. Columns should have types such as whole number, decimal, date and text. | A pipeline that picks 4 columns, keeps rows above an amount, adds a computed total and sorts by date writes a file whose row count and first and last rows match the expected values in a test. | A generated orders table of 10,000 rows with whole number, decimal, date and text columns, a customers table of 500 rows, 8 planted wrong-type values, and a generated 1,000,000-row table for timing. | See S2 | None new |
| 3 | **Dependency graph and ordering** (add) | Work out the order of steps from what each one reads and writes instead of the order I wrote them. Print the graph as text. | The printed run order places every step after all steps that write its inputs, and the text graph lists each step with the steps it depends on. | A generated pipeline of 12 steps written in a shuffled order where each step reads files that others write, plus a generated pipeline of 2,000 steps for timing. | See S3 | None new |
| 4 | **Skip unchanged work** (add) | On a second run, steps whose inputs, settings and command have not changed should be skipped. Tell me for each step whether it ran or was skipped and why. | The first run reports all 8 steps as ran, and a second run with nothing changed reports all 8 as skipped with the reason unchanged and leaves every output file's content the same. | A generated 8-step pipeline over five input tables of 2,000 rows each, plus a folder of 10,000 small generated input files for timing. | See S4 | None new |
| 5 | **Data checks and quarantine** (add) | I want checks on tables between steps: required columns, no empty values in key columns, unique keys, values within a range. Rows that fail should go to a quarantine file with the reason rather than stopping everything. | The output holds 4,960 rows, the quarantine file holds the 40 planted rows each with a reason, and the step ends with a success exit code. | A generated customers table of 5,000 rows with 40 planted bad rows (empty keys, repeated keys and out-of-range ages), one table missing a required column, and a 1,000,000-row table for timing. | See S5 | None new |
| 6 | **Lineage of every output** (add) | For any output file I want to see where it came from: which steps, which input files with their fingerprints, which settings and when. Record that on every run. | The lineage command for the final output prints the steps that built it, each input file with its fingerprint, the settings used and the run time, and the same record exists in the lineage file after every run. | A generated 6-step pipeline over three input tables of 3,000 rows each with a join and a grouping, plus 500 generated past run records for timing. | See S6 | None new |
| 7 | **Retry and resume after failure** (add) | When a step fails I want it retried a set number of times with a growing wait, and if the run still fails I want to resume later from where it stopped without redoing finished steps. | The log shows the flaky step tried three times with a longer wait each time before succeeding, and after the run fails on the always-failing step a resume skips the finished steps and starts at that step. | A generated 7-step pipeline with one step that fails its first two attempts, one step that always fails, and a helper script that kills the runner at a chosen step. | See S7 | None new |
| 8 | **Parallel steps** (add) | Run steps that do not depend on each other at the same time, up to a limit I set. The results must be the same as running one at a time. | With a limit of 4 the log never shows more than 4 steps running at once, the run is faster than the one-at-a-time run, and every output file has the same fingerprint as in the one-at-a-time run. | A generated pipeline of 24 steps in 6 independent chains of 4, each step taking a set short time, over generated tables of 2,000 rows, plus one 1,000,000-row table. | See S8 | None new |
| 9 | **Backfills over date ranges** (add) | My pipeline runs once per day of data. I need to rerun it for a range of past dates, each date with its own inputs and outputs. | Running the pipeline for a 14-day range writes one dated output per date, each built only from that date's input, and prints one outcome line per date. | Generated daily sales files for 365 dates of 500 rows each, with 3 dates given a planted broken file and 10 dates already processed. | See S9 | None new |
| 10 | **Run history and audit reports** (add) | Keep a history of every run: when, which steps ran or were skipped, how long, how many rows in and out, and how it ended. Let me list runs and look at one in detail. | The list command prints 100 runs with start time, duration and end state, and the detail of one run shows each step as ran or skipped with its duration and rows in and out. | A generated 6-step pipeline run 100 times by script with varied inputs, including 8 failed runs and one step made slower over time, plus 5,000 generated run records for timing. | See S10 | None new |

## Session plans

### S1 — Pipeline file and step runner (add)

**Turn-1 intent:** I want to describe a pipeline in a text file as named steps, each with input files, output files and a command to run, and have the tool run them in the order written. Make a sample pipeline with made-up sales files to try it on.

**Fixtures:** A generated pipeline file of 5 named steps and three made-up sales files of 1,000 rows each for three regions, with one step set up to fail on request.

**Hidden checks:** Running the pipeline prints the 5 step names in the order written, each with a success mark, and every output file named in the pipeline exists with the expected row count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the pipeline file before running and report every problem at once with line numbers: duplicate step names, missing fields, two steps writing the same output. | A generated pipeline file with a duplicate step name, a missing command and two steps writing the same output prints three problems in one run, each with its line number, and runs nothing. |
| If a failing step leaves a half-written output behind | Write outputs to a temporary place and only move them into position when the step succeeds. | After the failing step is run, its output path does not exist and no temporary file is left in the folder. |
| Once failed steps leave nothing behind | Capture what each step prints, including errors, into a log file per step per run, and show the last lines when a step fails. | Each run creates one log file per step holding that step's printed text and errors, and the failed step's last 10 log lines are printed on the screen. |
| Once logs are kept | Add variables and settings per environment in the pipeline file, such as a data folder and a run date, with a clear error for one that is not defined. | Running with two environment settings writes outputs under two different data folders, and a pipeline using an undefined variable stops with an error naming the variable and its line. |
| If a stuck step blocks the run forever | Add a time limit per step that stops it, marks it as timed out and cleans up. | A step that sleeps for 60 seconds with a 2-second limit is stopped within about 2 seconds, marked as timed out in the summary, and leaves no output or child process behind. |
| Once variables work | Let me run a single step, a range of steps or every step with a given tag, and add a dry run that only prints what would happen. | Running one step, a range of steps and a tag each prints only the expected step names, and the dry run prints the planned steps while no output file is created or changed. |

### S2 — Typed table transforms (add)

**Turn-1 intent:** Besides outside commands, I want built-in steps that work on comma-separated tables: pick columns, filter rows, compute new columns and sort. Columns should have types such as whole number, decimal, date and text.

**Fixtures:** A generated orders table of 10,000 rows with whole number, decimal, date and text columns, a customers table of 500 rows, 8 planted wrong-type values, and a generated 1,000,000-row table for timing.

**Hidden checks:** A pipeline that picks 4 columns, keeps rows above an amount, adds a computed total and sorts by date writes a file whose row count and first and last rows match the expected values in a test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add group-and-summarise with count, sum, average, smallest, largest and count of distinct values. | Grouping by region prints count, sum, average, smallest, largest and distinct count per group that match values worked out by a separate plain loop in the tests. |
| If a value of the wrong type slips through | Report the file, row and column of a value that does not fit its declared type, and let me choose between stopping and setting that row aside. | The 8 planted wrong-type values are each reported with file, row and column, and the run either stops at the first or sets 8 rows aside according to the option chosen. |
| Once grouping works | Add joins between two tables, keeping only matches, everything from the left, or everything from both, with clear handling of repeated keys and missing matches. | The three join kinds give the expected row counts on tables with 20 repeated keys and 30 missing matches, with missing sides written as empty values. |
| Once joins work | Add expressions for computed columns and filters with arithmetic, comparisons, text functions, date functions and sensible handling of empty values. | A table of 40 expressions with expected results, covering arithmetic, comparisons, text and date functions and empty values, passes as a test. |
| If a 1,000,000-row file takes too much memory or time | Process large files row by row where possible, sort files larger than memory, and report time and peak memory. | The report prints time and peak memory for filtering and sorting the 1,000,000-row file, with peak memory under the stated limit and the output sorted correctly. |
| Once expressions work | Cope with awkward input: quoted fields with commas and line breaks, other separators, a hidden marker at the start of the file, and decimal commas. | Generated files with quoted commas and line breaks, a semicolon separator, a hidden start marker and decimal commas each load with the expected row count and the expected values in a checked cell. |

### S3 — Dependency graph and ordering (add)

**Turn-1 intent:** Work out the order of steps from what each one reads and writes instead of the order I wrote them. Print the graph as text.

**Fixtures:** A generated pipeline of 12 steps written in a shuffled order where each step reads files that others write, plus a generated pipeline of 2,000 steps for timing.

**Hidden checks:** The printed run order places every step after all steps that write its inputs, and the text graph lists each step with the steps it depends on.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect loops and print the steps in the loop, and detect inputs that no step produces and that do not exist on disk. | A pipeline with a planted 3-step loop prints those three step names, and a pipeline with an input nobody writes and that is not on disk prints that file name and the step that needs it. |
| If the order differs between runs of the same file | Make the order the same every time for the same pipeline file. | Planning the same file 20 times prints the identical order every time, checked by comparing the outputs. |
| Once the order is steady | Let me ask what is upstream and downstream of any step or file, and run one step together with everything it needs. | The upstream and downstream lists for a chosen step match a hand-worked list, and running one step with its needs runs exactly the upstream steps and nothing else. |
| Once upstream questions work | Support inputs given as patterns, such as all files in a folder for a month, and steps that produce one output per input file. | A step with a pattern over 31 generated daily files for one month lists all 31 as inputs, and a one-output-per-input step produces 31 output files. |
| Once patterns work | Let one pipeline file include others, with step names kept apart, and print the combined graph. | A pipeline that includes two others, both holding a step called clean, plans without a name clash, and the combined graph shows both steps under separate prefixes. |
| If planning a pipeline of 2,000 steps is slow | Make planning quick and report the timings. | The timing report shows planning time for the 2,000-step pipeline before and after, with the after time lower and the planned order unchanged. |

### S4 — Skip unchanged work (add)

**Turn-1 intent:** On a second run, steps whose inputs, settings and command have not changed should be skipped. Tell me for each step whether it ran or was skipped and why.

**Fixtures:** A generated 8-step pipeline over five input tables of 2,000 rows each, plus a folder of 10,000 small generated input files for timing.

**Hidden checks:** The first run reports all 8 steps as ran, and a second run with nothing changed reports all 8 as skipped with the reason unchanged and leaves every output file's content the same.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Decide by file content, not by file time, so saving a file again without changing it does not cause a rerun. | After an input file is saved again with the same content but a new file time, the next run still reports every step as skipped. |
| If changing a step's settings does not cause a rerun | Count the step's command, settings and the variables it uses as part of what it depends on. | Changing one step's command, one setting and one variable in turn each causes that step to be reported as ran with the reason naming what changed. |
| Once content decides | If a rerun step produces identical output, do not rerun the steps after it. | After a change to an input that does not alter one step's output, that step is reported as ran and the steps after it as skipped because the output was identical. |
| Once the early stop works | Notice when an output was deleted or edited by hand, rebuild it and say so. | After one output file is deleted and another is edited by hand, the next run rebuilds exactly those two and prints a line for each saying why. |
| If checking 10,000 input files for changes is slow | Remember fingerprints for files whose size and time are unchanged, and report timings for a run where nothing changed. | The timing report shows the time of an unchanged run over 10,000 input files before and after remembering fingerprints, with the after time lower. |
| Once the unchanged run is quick | Add a command that explains why a given step would run now, and a force option for one step and everything after it. | The explain command prints the changed input behind a step's rerun, and the force option on step 4 reports steps 4 to 8 as ran and steps 1 to 3 as skipped. |

### S5 — Data checks and quarantine (add)

**Turn-1 intent:** I want checks on tables between steps: required columns, no empty values in key columns, unique keys, values within a range. Rows that fail should go to a quarantine file with the reason rather than stopping everything.

**Fixtures:** A generated customers table of 5,000 rows with 40 planted bad rows (empty keys, repeated keys and out-of-range ages), one table missing a required column, and a 1,000,000-row table for timing.

**Hidden checks:** The output holds 4,960 rows, the quarantine file holds the 40 planted rows each with a reason, and the step ends with a success exit code.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add whole-table checks: row count within a band of the previous run, totals that must match between an input and an output, and every key in one table existing in another. | A row count outside the band of the previous run, a total that differs between input and output, and 5 keys missing from the other table are each reported by the whole-table checks with the numbers involved. |
| If one bad file floods the quarantine | Add a threshold that stops the step when more than a set share of rows fail, and say which check tripped it. | With a threshold of 5 percent, a generated file with 20 percent bad rows stops the step with a failure exit code and a message naming the check that tripped it. |
| Once thresholds work | Let me correct quarantined rows and feed them back in, so only those rows are processed again and merged into the output. | After the 40 quarantined rows are corrected and fed back, the log shows only 40 rows processed and the output holds 5,000 rows with unique keys. |
| Once corrected rows flow back | Add a profile of each table by column, with counts, empties, distinct values, smallest, largest and most common values, and compare it with the previous run to flag drift. | The profile prints counts, empties, distinct values, smallest, largest and most common values per column, and a second run on a table with a shifted column prints a drift flag for that column. |
| Once profiles work | Detect when an input's columns changed (added, removed, renamed or a new type) and fail with a clear description before any step uses it. | Inputs with an added column, a removed column, a renamed column and a changed type each fail before any step runs, with a message describing the change. |
| If the checks slow the 1,000,000-row run noticeably | Run all checks for a table in a single pass and report the cost with and without checks. | The report prints run time on the 1,000,000-row table with and without checks, and the log shows the table was read once for all checks. |

### S6 — Lineage of every output (add)

**Turn-1 intent:** For any output file I want to see where it came from: which steps, which input files with their fingerprints, which settings and when. Record that on every run.

**Fixtures:** A generated 6-step pipeline over three input tables of 3,000 rows each with a join and a grouping, plus 500 generated past run records for timing.

**Hidden checks:** The lineage command for the final output prints the steps that built it, each input file with its fingerprint, the settings used and the run time, and the same record exists in the lineage file after every run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Go down to columns: for a column in an output, show which input columns and expressions it was built from through the built-in steps. | For a computed column in the output, the command prints the two input columns and the expression it came from, matching the pipeline file. |
| If lineage is missing for outputs of skipped steps | Keep lineage correct for outputs that were reused from an earlier run. | After a run in which 4 steps were skipped, the lineage of their outputs still names the earlier run that produced them and the right input fingerprints. |
| Once column lineage works | Go the other way: given an input file or column, list every output that a change to it would affect. | Given one input column, the impact listing prints exactly the outputs and columns that a hand-worked list for the sample pipeline contains. |
| Once impact listing works | Let me pick a row in an output by its key and trace it back to the input rows that fed it, through filters, joins and grouping. | Tracing one output row by key prints the input rows that fed it, and for a grouped row the number of input rows equals the count in that group. |
| Once row tracing works | Add a command that checks stored outputs still match their recorded lineage and reports files that were changed outside the tool. | After one stored output is edited outside the tool, the check command reports that file as not matching its recorded fingerprint and reports the others as matching. |
| If lineage records after 500 runs are large or slow to search | Store them compactly, keep questions quick, and report size and timings. | The report prints the lineage store size and question times after 500 runs, before and after the compact form, with both size and time lower. |

### S7 — Retry and resume after failure (add)

**Turn-1 intent:** When a step fails I want it retried a set number of times with a growing wait, and if the run still fails I want to resume later from where it stopped without redoing finished steps.

**Fixtures:** A generated 7-step pipeline with one step that fails its first two attempts, one step that always fails, and a helper script that kills the runner at a chosen step.

**Hidden checks:** The log shows the flaky step tried three times with a longer wait each time before succeeding, and after the run fails on the always-failing step a resume skips the finished steps and starts at that step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Tell failures worth retrying from ones that are not, such as a bad pipeline file or a failed data check, by exit code or by a rule I set. | A step failing with an exit code marked as not worth retrying is tried once only, while one with a retryable code is tried the set number of times, as shown by the attempt counts in the log. |
| If killing the tool mid-run leaves a mess | On the next start, detect the interrupted run, clean up half-written files and offer to resume; prove it with a test that kills a run partway. | A test that kills the runner partway finds on the next start a message about the interrupted run, no half-written files in the folder, and a resume that finishes with the same outputs as an unbroken run. |
| Once resume works | When a step fails, keep running the steps that do not depend on it and report clearly what was done, what failed and what was not attempted. | With one step failing, the summary lists the independent steps as done, the failed step as failed and the steps depending on it as not attempted. |
| Once partial runs report well | Stop two runs of the same pipeline in the same folder from colliding, with a lock that recovers if its owner died. | A second run started in the same folder while one is active is refused with a message, and a lock left by a killed process is taken over on the next start. |
| Once locking works | Add steps that must always run at the end, such as cleanup or a summary, even when earlier steps failed. | With an earlier step failing, the log shows the cleanup and summary steps marked always-run still ran last. |
| If retries hide a step that fails now and then | Report steps that needed retries across recent runs, with how often and how long the waits were. | The retry report over 20 recorded runs lists the flaky step with the number of runs that needed retries and the total wait time, and lists no step that never retried. |

### S8 — Parallel steps (add)

**Turn-1 intent:** Run steps that do not depend on each other at the same time, up to a limit I set. The results must be the same as running one at a time.

**Fixtures:** A generated pipeline of 24 steps in 6 independent chains of 4, each step taking a set short time, over generated tables of 2,000 rows, plus one 1,000,000-row table.

**Hidden checks:** With a limit of 4 the log never shows more than 4 steps running at once, the run is faster than the one-at-a-time run, and every output file has the same fingerprint as in the one-at-a-time run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the printed progress readable while several steps run: one line per event with step name and time, and logs per step never mixed. | Every progress line holds one event with a step name and a time, and each step's log file contains only that step's own marker lines. |
| If two steps writing to the same folder clash | Detect steps that could interfere with each other and refuse them or keep them apart. | A pipeline with two steps writing into the same folder with overlapping file names is refused with both step names, or the log shows they never ran at the same time. |
| Once output is tidy | Add named limits, such as at most two steps marked heavy at once and at most one step touching a given file. | With a limit of two heavy steps and one step per named file, the log's start and end times show at most two heavy steps overlapping and none overlapping on the same file. |
| Once limits work | When one step fails in a parallel run, stop starting new ones, let me choose whether running ones finish or are stopped, and leave the run resumable. | When one step fails, no new step starts after the failure time in the log, running steps finish or are stopped according to the option, and a resume completes the rest. |
| Once failures are handled | Split a single built-in transform over a large table into chunks worked on at the same time, giving the same output byte for byte. | A built-in transform on the 1,000,000-row table split into 8 chunks gives an output file with the same fingerprint as the unsplit run. |
| If the parallel run is not much faster | Report where the time went: waiting versus working per step, the longest chain that sets the minimum time, and a suggested limit. | The report prints waiting and working time per step, the longest chain with its total time, and a suggested limit. |

### S9 — Backfills over date ranges (add)

**Turn-1 intent:** My pipeline runs once per day of data. I need to rerun it for a range of past dates, each date with its own inputs and outputs.

**Fixtures:** Generated daily sales files for 365 dates of 500 rows each, with 3 dates given a planted broken file and 10 dates already processed.

**Hidden checks:** Running the pipeline for a 14-day range writes one dated output per date, each built only from that date's input, and prints one outcome line per date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Skip dates that are already complete and up to date, and show a table of dates with their status before I confirm. | The status table printed before confirming shows the 10 processed dates as complete, and after the run the log shows those dates were skipped. |
| If one bad date stops the whole range | Carry on with the other dates, report an outcome per date at the end, and add a command to retry only the failed dates. | With 3 broken dates in the range, the other dates finish, the end report shows an outcome per date, and the retry command runs only those 3. |
| Once outcomes per date work | Handle steps that need earlier days, such as a seven-day rolling average, so dates run in the right order and the first days of a range pull in what they need. | For a seven-day rolling average the log shows dates run in ascending order and the first day of the range read the six earlier days, and a checked average matches a hand-worked value. |
| Once look-back works | Add weekly and monthly steps that build from daily outputs and rerun only when one of their days changed. | After one daily output is changed, only the weekly and monthly outputs containing that day are rebuilt, as shown by ran and skipped marks. |
| Once weekly and monthly steps work | Handle late data: when an input for an old date changes, list the dates and summaries now out of date and rebuild only those. | After an old date's input is changed, the listing names that date, the six later dates using it in the rolling average and its week and month, and the rebuild runs only those. |
| If a 365-day backfill is slow | Run several dates at once within the limits and report total time before and after. | The report prints total time for the 365-day backfill one date at a time and several at once, with the second lower and all output fingerprints the same. |

### S10 — Run history and audit reports (add)

**Turn-1 intent:** Keep a history of every run: when, which steps ran or were skipped, how long, how many rows in and out, and how it ended. Let me list runs and look at one in detail.

**Fixtures:** A generated 6-step pipeline run 100 times by script with varied inputs, including 8 failed runs and one step made slower over time, plus 5,000 generated run records for timing.

**Hidden checks:** The list command prints 100 runs with start time, duration and end state, and the detail of one run shows each step as ran or skipped with its duration and rows in and out.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare two runs: what changed in inputs, settings, step durations, row counts and outputs. | Comparing two chosen runs prints the one input, one setting and two row counts that were made to differ, plus the change in each step's duration. |
| If history records can be edited without anyone noticing | Chain the history records so that a verify command detects tampering or missing entries. | After one history record is edited and another removed by hand, the verify command reports both problems with their positions, and it reports clean on an untouched history. |
| Once comparison works | Report trends across the last 100 runs: steps getting slower, row counts drifting and failure rates, with a plain text chart. | The trend report over 100 runs names the planted slowing step, prints a failure rate of 8 percent and prints a text chart with one mark per run. |
| Once trends work | Produce an audit report for one output over a date range: every version produced, from which inputs, by which version of the step, passing which checks. | The audit report for one output over a date range lists each version produced with its input fingerprints, the step version and the checks passed, matching the recorded runs. |
| Once the audit report prints | Add clean-up rules that remove old logs, temporary files and old output versions while keeping what the audit report needs, with a preview first. | The clean-up preview lists what would be removed without removing anything, and after the real clean-up the audit report for the same range prints the same content as before. |
| If history after 5,000 runs is slow to list or search | Make it quick and report the timings. | The timing table shows list and search times over 5,000 runs before and after, with the after times lower. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
