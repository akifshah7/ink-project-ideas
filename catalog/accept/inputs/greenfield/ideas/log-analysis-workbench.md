# log-analysis-workbench — Log analysis workbench

## Persona

Operations engineer who tries each feature on generated log folders that look like a real incident and reports the counts, timings and lines the tool printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am an operations engineer and when something breaks I end up digging through gigabytes of log files on a machine with no outside connection. The logs are a mess: several formats in one folder, timestamps in different styles and time zones, multi-line error dumps, and one request scattered over five services' files. I need a workbench with parsers for mixed formats, a query language, a time index so I can jump straight to the bad hour, field extraction rules, totals and histograms, joining across files by request id, grouping of similar lines, spotting unusual time windows, and saved investigations I can rerun and turn into a report.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Parse mixed log formats** (add) | First build a generator that writes a realistic folder of logs from five made-up services in different formats: plain timestamped lines, key=value lines, one-record-per-line structured objects, and an access-log style. Then make the tool read them all into one common record shape with time, level, service and message. | The read command reports 20,000 records in the common shape, and a test comparing time, level, service and message against the side file finds no differences. | A generated folder of 10 log files from five made-up services in four formats, 20,000 lines in total, with a side file giving the true time, level, service and message of each line. | See S1 | None new |
| 2 | **Filter query language** (add) | I want a small query language to filter records: field comparisons, text contains, and/or/not with brackets, for example level is error and service is payments and message contains timeout. | The example query for level error, service payments and message containing timeout returns exactly 300 records, and queries using or, not and brackets return counts equal to those computed by the generator. | A generated set of 50,000 records across five services and four levels, with 300 error records from the payments service whose message contains the word timeout. | See S2 | None new |
| 3 | **Time-range index** (add) | Scanning everything for a ten-minute window is wasteful. Build an index file beside each log that lets a time-bounded query jump straight to the right part of the file. | The index command writes an index file beside the log, and a ten-minute window query returns the same records with and without the index while the printed bytes read are far lower with it. | A generated log file of 500,000 lines covering 24 hours in time order. | See S3 | None new |
| 4 | **Field extraction rules** (add) | Most of the useful data is buried inside the message text. Let me write extraction rules that pull named fields out of messages, such as duration, user id and status code, and keep the rules in a file. | Applying the rule file gives records whose duration, user id and status code fields equal the side file on all 10,000 lines, and a query can filter on the new fields. | A generated log of 10,000 lines whose messages carry a duration, a user id and a status code in three different wordings, with the true values in a side file, plus a rule file of three rules. | See S4 | None new |
| 5 | **Aggregations and histograms** (add) | I need totals, not just lines: count, sum, average, minimum, maximum and percentiles of a field, grouped by one or more other fields. | Count, sum, average, minimum, maximum and the 50th, 95th and 99th percentiles of duration grouped by service equal the generator's totals, and grouping by service and status gives counts that sum to 200,000. | A generated set of 200,000 request records with service, status code and duration fields, plus a small file of the exact totals per service worked out by the generator. | See S5 | None new |
| 6 | **Join across files by request id** (add) | A single request leaves lines in several services' logs. Given a request id, show me every record for it across all files in time order, and let queries work on whole requests. | For 20 sampled request ids, the lookup prints every record listed in the side file across all files in time order, and no others. | A generated folder of logs from five services holding 20,000 requests, each request id appearing in two to five files, with a side file listing every record per request. | See S6 | None new |
| 7 | **Pattern clustering of similar lines** (add) | Out of two million lines, I want to know there are really only a few hundred kinds of message. Group lines that differ only in their variable parts and show each group as a template with a count. | The cluster command prints a list of templates with counts that sum to 200,000, the number of templates is within a few of 150, and lines from one known template land in one group in a sampled check. | A generated log of 200,000 lines made from 150 known message templates with random numbers, ids and paths filled in, with each line's template number in a side file. | See S7 | None new |
| 8 | **Anomaly windows** (add) | Find the time windows where something unusual happened, without me saying what to look for: a jump in error rate, a drop in traffic, a burst of a rare message. | The anomaly command reports a window that overlaps the planted 20-minute stretch, names it as an error-rate jump, and reports no window in the quiet first 24 hours. | A generated log covering 48 hours at a steady rate, with one 20-minute stretch where the error rate jumps tenfold. | See S8 | None new |
| 9 | **Saved investigations and reruns** (add) | An investigation is a series of queries with my notes. Let me save one to a file: the log folder, rule files, each query with a title and a note, and then rerun the whole thing in one command. | The save command writes one investigation file holding the folder, rule file and five titled steps with notes, and the rerun command prints all five results equal to running the queries one at a time. | A generated log folder of 100,000 lines with one rule file, plus a list of five queries with titles and notes. | See S9 | None new |
| 10 | **Gigabyte-scale speed and reports** (add) | Generate a five gigabyte log set and make the common operations fast on it: filter, time window, grouped count and request lookup. Tell me the time and peak memory for each. | A printed table gives time and peak memory for a filter, a time window, a grouped count and a request lookup on the five gigabyte set, and each result equals the count the generator recorded. | A generated log set of five gigabytes across 20 files from five services, covering seven days. | See S10 | None new |

## Session plans

### S1 — Parse mixed log formats (add)

**Turn-1 intent:** First build a generator that writes a realistic folder of logs from five made-up services in different formats: plain timestamped lines, key=value lines, one-record-per-line structured objects, and an access-log style. Then make the tool read them all into one common record shape with time, level, service and message.

**Fixtures:** A generated folder of 10 log files from five made-up services in four formats, 20,000 lines in total, with a side file giving the true time, level, service and message of each line.

**Hidden checks:** The read command reports 20,000 records in the common shape, and a test comparing time, level, service and message against the side file finds no differences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect each file's format automatically from its first few hundred lines and print which format was chosen for each file and how sure the guess is. | The detect output prints one line per file with the chosen format and a confidence figure, and all 10 formats equal the generator's. |
| If formats are detected | Understand at least eight timestamp styles, including ones with no year, with fractions of a second, as seconds since 1970, and with time-zone offsets, and convert all to one time line. | A generated file per timestamp style, eight in all, converts to the same known moments on one time line, including the no-year, fraction, seconds-since-1970 and offset cases. |
| If some lines do not fit the format | Keep them as unparsed records with file and line number, count them per file, and never drop them silently. | After planting 50 lines that fit no format, the output shows 50 unparsed records with file and line number, per-file counts that sum to 50, and a record total still equal to the line count. |
| If error dumps span several lines | Attach continuation lines such as indented stack lines to the record they belong to. | A generated error dump with 12 indented stack lines yields one record holding all 12 lines, and the record count does not rise by 12. |
| Once all four formats parse | Read compressed files of the kind the standard library can open, and rotated sets in the right order. | A compressed copy and a rotated set of four files give the same records as the plain files, with the rotated records in time order. |
| If compressed and rotated files work | Write a parser for the structured one-object-per-line format by hand that copes with nesting, escapes and broken lines, and report records per second on a million lines. | The hand-written parser passes tests for nesting, escapes and broken lines, and prints a records-per-second figure for a generated file of a million lines. |

### S2 — Filter query language (add)

**Turn-1 intent:** I want a small query language to filter records: field comparisons, text contains, and/or/not with brackets, for example level is error and service is payments and message contains timeout.

**Fixtures:** A generated set of 50,000 records across five services and four levels, with 300 error records from the payments service whose message contains the word timeout.

**Hidden checks:** The example query for level error, service payments and message containing timeout returns exactly 300 records, and queries using or, not and brackets return counts equal to those computed by the generator.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add number comparisons, lists of allowed values, wildcard and pattern matching on text, and a test for whether a field exists. | Tests show number comparisons, value lists, wildcards, patterns and the field-exists test each return the count the generator computes. |
| If a query has a mistake | Point at the exact position with a plain message and suggest the nearest field name when a field is unknown. | A query with a mistake prints the column of the problem with a plain message, and a misspelled field name prints a suggestion of the nearest real field. |
| If filters work | Add output choices: which fields to show, sort by a field, first N or last N, and output as aligned columns, comma-separated values or one object per line. | Tests show the chosen fields appear in the chosen order, sorting and first N and last N work, and the three output forms each parse back to the same rows. |
| Once output formats work | Add time filters in everyday forms, such as between two times, last 15 minutes before a given moment, and on a given day. | A between-two-times filter, a last-15-minutes-before filter and an on-a-day filter each return the count the generator computes for that range. |
| If a query over a million records is slow | Check the cheapest conditions first, skip parsing fields the query does not need, and report before and after times. | A timing report on a million generated records shows a lower time after the change with the same result count. |
| If the query runs fast | Add a context option that shows N records before and after each hit from the same file, with overlapping ranges merged. | With context 2, each hit prints with two records before and after from the same file, and two hits three lines apart print as one merged block with no repeated line. |

### S3 — Time-range index (add)

**Turn-1 intent:** Scanning everything for a ten-minute window is wasteful. Build an index file beside each log that lets a time-bounded query jump straight to the right part of the file.

**Fixtures:** A generated log file of 500,000 lines covering 24 hours in time order.

**Hidden checks:** The index command writes an index file beside the log, and a ten-minute window query returns the same records with and without the index while the printed bytes read are far lower with it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the saving: time and bytes read for a ten-minute window in a file of two million lines, with and without the index. | A printed comparison for a two-million-line file shows time and bytes read for a ten-minute window with and without the index, both lower with it. |
| If the index speeds things up | Notice when a log has grown or been replaced since indexing; index only the new tail when it grew, and rebuild when it was replaced. | After appending 10,000 lines the tool reports indexing only the tail, after replacing the file it reports a rebuild, and queries on both are correct. |
| If timestamps in a file are not perfectly in order | Still return correct results, and report how out of order the file is. | On a file with 2 percent of lines shuffled out of order, window queries equal a full scan and the tool prints an out-of-order measure above zero. |
| If an index file is damaged or from an older version | Detect it, fall back to scanning with a warning, and offer to rebuild. | A damaged index or one with an old version number triggers a warning, the query still returns the full-scan result, and the rebuild offer is printed. |
| Once indexes stay fresh | Add small per-block summaries, such as which levels and services appear, so blocks that cannot match a filter are skipped; report blocks skipped. | A query for a level that appears in few blocks prints a count of blocks skipped above zero and the same records as a scan. |
| If block skipping works | Index a whole folder using several processor cores and print an overview: time span per file, record counts and gaps where no file has data. | The folder overview after a multi-core index run lists time span and record count per file and reports the planted two-hour gap. |

### S4 — Field extraction rules (add)

**Turn-1 intent:** Most of the useful data is buried inside the message text. Let me write extraction rules that pull named fields out of messages, such as duration, user id and status code, and keep the rules in a file.

**Fixtures:** A generated log of 10,000 lines whose messages carry a duration, a user id and a status code in three different wordings, with the true values in a side file, plus a rule file of three rules.

**Hidden checks:** Applying the rule file gives records whose duration, user id and status code fields equal the side file on all 10,000 lines, and a query can filter on the new fields.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support two rule styles: a simple template with named holes, and a full pattern with named groups, and say which rule matched each record on request. | A template rule and a named-group pattern rule extract the same fields from the same lines, and the which-rule option prints the matching rule's name per record. |
| If fields are extracted | Give fields kinds: whole number, decimal, duration with units, byte size with units, time. Convert them so 250ms and 1.2s compare correctly. | Tests show 250ms sorts below 1.2s, byte sizes with different units compare correctly, and whole number, decimal and time fields compare as their kinds. |
| If a rule file has a mistake | Report the rule name and line and carry on with the other rules. | A rule file with one broken rule prints that rule's name and line, and the other rules still extract their fields. |
| Once kinds convert | Add a test command: given a rule file and sample lines with expected fields, show which pass and which fail. | The rule test command on 20 sample lines with expected fields prints 18 passes and 2 failures for the two planted wrong expectations, with expected and found values. |
| If several rules match one line | Apply a clear priority order and let a rule be limited to one service or one file name. | When two rules match a line the higher-priority one wins in a test, and a rule limited to one service or file name does not fire elsewhere. |
| If the rule test command works | Suggest rules automatically: look at a few thousand messages, find the parts that vary, and propose templates with sensible field kinds for me to accept or rename. | On 5,000 generated messages of 15 known shapes, the suggest command proposes templates that cover the 15 shapes with field kinds matching the generator's. |

### S5 — Aggregations and histograms (add)

**Turn-1 intent:** I need totals, not just lines: count, sum, average, minimum, maximum and percentiles of a field, grouped by one or more other fields.

**Fixtures:** A generated set of 200,000 request records with service, status code and duration fields, plus a small file of the exact totals per service worked out by the generator.

**Hidden checks:** Count, sum, average, minimum, maximum and the 50th, 95th and 99th percentiles of duration grouped by service equal the generator's totals, and grouping by service and status gives counts that sum to 200,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add grouping by time bucket, such as per minute or per five minutes, including empty buckets, and print a text histogram with bars scaled to the terminal width. | Per-minute grouping prints one row per minute including zero rows for a planted empty stretch, and the text bars have lengths in proportion to the counts and never pass the given width. |
| If grouped results print | Add top N groups by any measure, a filter on the computed results, and distinct counts. | Top 5 by average duration lists the five highest groups in order, a filter on computed results drops groups below the limit, and distinct counts equal the generator's. |
| If percentiles need every value in memory | Add an approximate method with bounded memory and report its error against the exact answer on a million values. | A printed report on a million values gives the approximate and exact percentiles, the error between them and a memory figure that stays under the stated bound. |
| Once time buckets work | Add a two-way table, for example service down the side and status code across the top, with row and column totals. | The service by status table has row and column totals that each sum to the grand total of 200,000. |
| If there are millions of distinct groups | Keep memory bounded by spilling to temporary files and merging, and prove it with a generated high-variety field. | Grouping on a generated field with five million distinct values finishes with correct spot-checked counts, peak memory under the stated limit and temporary files removed. |
| If the heavy grouping completes | Add rates and ratios, such as errors as a share of all requests per minute, and a comparison of two time windows side by side with the change. | The error share per minute equals errors divided by requests for spot-checked minutes, and the two-window comparison prints both values and the change for each group. |

### S6 — Join across files by request id (add)

**Turn-1 intent:** A single request leaves lines in several services' logs. Given a request id, show me every record for it across all files in time order, and let queries work on whole requests.

**Fixtures:** A generated folder of logs from five services holding 20,000 requests, each request id appearing in two to five files, with a side file listing every record per request.

**Hidden checks:** For 20 sampled request ids, the lookup prints every record listed in the side file across all files in time order, and no others.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a request-level view: one row per request id with start, end, total duration, services touched and whether any error occurred. | The request view has 20,000 rows, and start, end, duration, services touched and error flag match the side file for 100 sampled rows. |
| If the request view works | Print a text timeline for one request showing each service's span, indented by who called whom when a parent id is present. | The text timeline for a request with parent ids prints one line per service span, with each called service indented one level under its caller. |
| If clocks differ between services | Estimate each service's clock offset from call and response pairs, report it and correct the ordering. | With a known clock shift of 800 milliseconds planted on one service, the reported offset is within 50 milliseconds of it and corrected timelines show calls before responses. |
| Once timelines look right | Query on requests: for example requests slower than two seconds that passed through payments and ended in an error. | A request query for slower than two seconds, through payments and ending in an error returns the count the generator computes. |
| If some requests are missing records from one service | Mark them incomplete, count them, and list which service's lines are most often missing. | After removing one service's lines for 500 requests, the tool marks 500 requests incomplete and names that service as most often missing. |
| If joining ten million records is slow or runs out of memory | Use an on-disk id index, and report time and peak memory. | A printed report for a ten-million-record join gives time and peak memory, with memory under the stated limit and lookups equal to the in-memory method on a sample. |

### S7 — Pattern clustering of similar lines (add)

**Turn-1 intent:** Out of two million lines, I want to know there are really only a few hundred kinds of message. Group lines that differ only in their variable parts and show each group as a template with a count.

**Fixtures:** A generated log of 200,000 lines made from 150 known message templates with random numbers, ids and paths filled in, with each line's template number in a side file.

**Hidden checks:** The cluster command prints a list of templates with counts that sum to 200,000, the number of templates is within a few of 150, and lines from one known template land in one group in a sampled check.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show for each template its count, first and last time seen, services, and three sample lines. | Each template row shows count, first and last time seen, services and three sample lines that fit the template. |
| If templates are found | Let me tune how eager the grouping is, and show how the number of groups changes across settings. | A printed table shows the number of groups at five settings of the eagerness option, changing steadily in one direction. |
| If numbers, ids and addresses split groups that should be one | Recognise common variable kinds first, such as numbers, hex ids, paths, addresses and quoted text, and mask them. | With masking on, lines that differ only in numbers, hex ids, paths, addresses or quoted text fall in one group, and the group count moves closer to 150. |
| Once grouping is stable | Save the template list to a file and classify new logs against it, reporting lines that match no known template. | Classifying a new generated log against the saved template file reports the 200 lines from five planted unseen templates as unmatched. |
| If the saved templates reopen | Compare two time windows: templates that are new, gone, or changed in rate by more than a threshold. | The window comparison lists the planted new template, the planted vanished one, and the one whose rate changed by more than the threshold. |
| If clustering two million lines is slow | Make it a single pass with bounded memory and report lines per second. | A printed figure gives lines per second for two million lines, peak memory stays under the stated bound, and the template list matches the earlier method on the same input. |

### S8 — Anomaly windows (add)

**Turn-1 intent:** Find the time windows where something unusual happened, without me saying what to look for: a jump in error rate, a drop in traffic, a burst of a rare message.

**Fixtures:** A generated log covering 48 hours at a steady rate, with one 20-minute stretch where the error rate jumps tenfold.

**Hidden checks:** The anomaly command reports a window that overlaps the planted 20-minute stretch, names it as an error-rate jump, and reports no window in the quiet first 24 hours.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Generate an incident log with three planted problems at known times and show the tool finds all three and how close the reported start times are. | On a generated incident log with three planted problems, the output lists three windows and prints each reported start time beside the planted one, all within a few minutes. |
| If planted problems are found | For each window, explain what changed: which service, level, template or field value accounts for most of the difference from normal. | Each window's explanation names the service, level, template or field value that the generator planted as the cause. |
| If normal daily rhythm triggers false alarms | Learn the usual pattern by hour of day and day of week from a baseline period and compare against that. | On a log with a daily rhythm and a baseline week, the windows flagged at the normal daily peak drop to zero while the planted problem is still found. |
| Once explanations are given | Detect slow drifts and sudden silences too, such as a service that stops logging entirely. | A planted slow drift and a service that stops logging for an hour are both reported, with the silence naming the service and its start time. |
| If several windows are reported | Rank them by seriousness, merge neighbours, and let me set sensitivity; report how many are flagged at three settings. | Windows print in descending seriousness with neighbours merged, and the counts flagged at three sensitivity settings rise with sensitivity. |
| If ranking works | Also check number fields, such as a rising 95th-percentile duration, and report the moment it left its normal band. | For a planted rise in the 95th-percentile duration, the report gives the moment it left its normal band within a few minutes of the planted time. |

### S9 — Saved investigations and reruns (add)

**Turn-1 intent:** An investigation is a series of queries with my notes. Let me save one to a file: the log folder, rule files, each query with a title and a note, and then rerun the whole thing in one command.

**Fixtures:** A generated log folder of 100,000 lines with one rule file, plus a list of five queries with titles and notes.

**Hidden checks:** The save command writes one investigation file holding the folder, rule file and five titled steps with notes, and the rerun command prints all five results equal to running the queries one at a time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Store a short summary of each step's result when saving, and on rerun show which steps now give a different result. | After adding lines that change two steps' results, the rerun marks exactly those two steps as changed and the other three as the same. |
| Once the saved file reopens and reruns | Add variables, such as the incident start time or a service name, so the same investigation can be rerun against another incident with different values. | Rerunning with a different start time and service name given as variables returns the counts the generator computes for the second incident. |
| If variables work | Let a step use the result of an earlier step, for example the request ids found in step 2 feeding the filter in step 4. | A step that filters on request ids from an earlier step returns only records with those ids, as a count check against the earlier step confirms. |
| If a step fails on rerun because a file or field is missing | Report that step clearly and continue with the steps that do not depend on it. | With one file removed, the rerun reports the failing step and the steps depending on it as skipped, and still prints results for the rest. |
| If steps can chain | Cache step results keyed by query and file state so unchanged steps return instantly, with a command to show and clear the cache. | A second rerun reports all steps served from the cache in far less time, the show command lists the entries, and after clear the next run computes them again. |
| If caching works | Add a small library of ready-made investigations, such as an error-spike triage and a slow-request breakdown, and run each on the generated incident. | Each ready-made investigation runs on the generated incident and prints results for every step, with the error-spike triage naming the planted service. |

### S10 — Gigabyte-scale speed and reports (add)

**Turn-1 intent:** Generate a five gigabyte log set and make the common operations fast on it: filter, time window, grouped count and request lookup. Tell me the time and peak memory for each.

**Fixtures:** A generated log set of five gigabytes across 20 files from five services, covering seven days.

**Hidden checks:** A printed table gives time and peak memory for a filter, a time window, a grouped count and a request lookup on the five gigabyte set, and each result equals the count the generator recorded.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Split big files at safe line boundaries and process parts on all cores, keeping output order the same as a single-core run. | A multi-core run gives output byte-identical to the single-core run in less time, and no line is split or lost at part boundaries as the record count shows. |
| If parallel scanning works | Find the three slowest spots with measurements and fix them, reporting each before and after. | A report lists three slow spots, each with a before and after measurement and the after figure lower. |
| If memory grows with file size | Make every operation stream with a stated memory ceiling, and add a test that fails if the ceiling is passed. | The memory test runs each operation on a one gigabyte and a five gigabyte set, shows peak memory under the stated ceiling for both, and fails when the ceiling is set below real use. |
| Once speed and memory are under control | Turn a saved investigation into a plain-text or markdown report file: titles, notes, result tables, histograms and the anomaly summary. | The report file holds each step's title, note and result table, a text histogram and the anomaly summary, and its table numbers equal the rerun output. |
| If a run is interrupted | Clean up temporary files and leave indexes and caches consistent, and show progress for long runs as percentage and time remaining on the error stream. | After a run is killed partway no temporary files remain, the indexes and caches pass their checks, and the error stream of a long run holds lines with percentage and time remaining. |
| If the report file is written | Add a benchmark command that runs a fixed set of ten queries and saves timings, and a compare command that flags any that got slower than a saved earlier run. | The benchmark command saves ten timings, and the compare command flags the one query made slower on purpose against a saved earlier run. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
