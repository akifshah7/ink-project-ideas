# time-series-store — Time-series store

## Persona

Monitoring engineer who tests on realistic generated measurements from hundreds of machines and reports the numbers that came back.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a monitoring engineer and I need a local store for the measurements my machines produce, millions of points a day, that stays small on disk and answers questions quickly. The difficult parts are squeezing timestamps and values down without losing accuracy, coping with points that arrive late or out of order, and keeping range and roll-up queries fast when there are thousands of separate series. The product needs ingest with a series index, compressed storage blocks, a query language with functions, filtering and grouping by labels, retention rules, alert checks, and backup with proof that it holds up at scale.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Ingest and series index** (add) | I want to load measurements from text lines, each with a metric name, some labels like host and region, a timestamp and a value, and have them stored per series so I can list what is there. Generate a sample of a few hundred series to try it on. | After loading, the list command prints 300 series and a total of 60,000 points, with 200 points for each series. | A generated text file of 60,000 measurement lines covering 300 series (6 metrics, 10 hosts, 5 regions), 200 points each at 10-second spacing. | See S1 | None new |
| 2 | **Compressed chunks** (add) | Raw storage is too big. Pack each series into blocks that store the gaps between timestamps and the changes between values compactly, and tell me bytes per point before and after. | The printed bytes per point after packing is well below the 16 bytes of raw storage, and unpacking returns the same 1,000,000 points. | A generated set of 100 series of 10,000 points each, with near-regular 10-second timestamps and slowly drifting decimal values. | See S2 | None new |
| 3 | **Range queries** (add) | Let me ask for all points of a series between two times and get them back in time order, quickly, even when the range crosses many blocks and the part still in memory. | A query over a range crossing the block and memory boundary returns points with strictly rising times and a count equal to the range length divided by the spacing. | A generated series of 100,000 points at 10-second spacing, of which the first 95,000 sit in closed blocks and the last 5,000 are still in memory. | See S3 | None new |
| 4 | **Downsampling and roll-ups** (add) | A year of ten-second data is too much to look at. Let me ask for one value per time bucket (average, lowest, highest, sum, count, first, last) over any range. | Hourly buckets over one day return 24 rows, and each of the seven roll-up kinds equals the value computed by a plain loop over the raw points. | A generated year of 10-second data for 5 series, about 3.15 million points each, with values from a seeded daily wave. | See S4 | None new |
| 5 | **Query language with functions** (add) | Typing options for every query is clumsy. Give me a small query language where I can write a metric, a time range and functions such as rate, difference, moving average and arithmetic between series. | Each of the 30 queries parses and runs, and the rate of a counter rising by 5 per 10 seconds prints 0.5 per second. | A generated set of 20 counter series and 20 gauge series with 5,000 points each, plus a file of 30 sample queries with expected first results. | See S5 | None new |
| 6 | **Label filters and grouping** (add) | I need to pick series by their labels (equals, not equals, matches a pattern) and add them up by group, for example total requests per region. | Summing requests by region prints 5 rows, and their total equals the sum over all request series for the same range. | A generated set of 2,000 series for metrics "requests" and "errors" with labels host (200 values), region (5 values) and env (2 values). | See S6 | None new |
| 7 | **Retention policies** (add) | Old raw data should be dropped and only roll-ups kept. Let me write rules like: raw for 7 days, 1-minute for 90 days, 1-hour for 2 years, with different rules per metric. | After applying raw 7 days, 1-minute 90 days and 1-hour 2 years, the oldest raw point is 7 days before now, the oldest 1-minute point is 90 days before now, and all 1-hour data remains. | A generated store with 120 days of data for 50 series: raw 10-second points plus 1-minute and 1-hour roll-ups, with a fixed "now" at the end of the data. | See S7 | None new |
| 8 | **Out-of-order and late data** (add) | Some machines send points late or twice. Accept points that arrive out of order, decide what to do with repeats, and keep query results correct. | Querying each series after the load returns points in rising time order with each timestamp once, equal to the sorted source data without repeats. | A generated stream of 100,000 points for 20 series in which 10% arrive up to 5 minutes late and 2,000 are exact repeats. | See S8 | None new |
| 9 | **Alert rule evaluation** (add) | I want rules such as 'average processor use above 90% for 10 minutes on any host' checked against the data, with a record of when each alert started and stopped. | The alert log lists exactly those 3 hosts, each with a start and stop time that match the seeded stretch to within one check round. | A generated day of processor-use data for 30 hosts at 10-second spacing, in which 3 hosts have a seeded stretch above 90% lasting 25 minutes. | See S9 | None new |
| 10 | **Backup and scale tests** (add) | Before I rely on this I need a backup I can restore from and proof it copes with real volume. Add backup and restore, then a scale test with hard numbers. | After backup, deleting the data folder and restoring, the store prints the same series and point counts and the 10 query outputs are identical to the saved ones. | A generated store of 500 series with 20,000 points each, plus a file of 10 standard queries whose answers are saved as text. | See S10 | None new |

## Session plans

### S1 — Ingest and series index (add)

**Turn-1 intent:** I want to load measurements from text lines, each with a metric name, some labels like host and region, a timestamp and a value, and have them stored per series so I can list what is there. Generate a sample of a few hundred series to try it on.

**Fixtures:** A generated text file of 60,000 measurement lines covering 300 series (6 metrics, 10 hosts, 5 regions), 200 points each at 10-second spacing.

**Hidden checks:** After loading, the list command prints 300 series and a total of 60,000 points, with 200 points for each series.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Reject bad lines (missing value, bad timestamp, repeated label, not-a-number text) with the line number and reason, and carry on loading the good ones. | A copy of the sample with 40 seeded bad lines of four kinds prints 40 rejections with line number and reason, and still loads the 60,000 good points. |
| If bad lines are reported and skipped | Treat the same labels written in a different order as the same series, and show the series count is right on a shuffled copy of the sample. | Loading a copy with the labels on every line shuffled prints the same 300 series and the same per-series point counts. |
| If label order does not matter | Save everything to a data folder and reopen it in a new run with the same series and point counts. | After saving to a data folder, a new run that only opens the folder prints 300 series and 60,000 points. |
| Once the saved store reopens | Keep a write-ahead file so points accepted just before a kill are still there on restart, and show it with a kill test. | A kill test stops the process at 50 random moments during ingest and each restart holds every point that was accepted before the kill. |
| If no accepted points are lost | Load two million points across 2,000 series and tell me points per second and memory used; speed up whatever is slowest. | The run prints points per second and peak memory for two million points over 2,000 series, with a before and after figure for the step that was sped up. |
| Once the big load is fast enough | Add commands to list metric names, label names, the values a label takes, and the number of series per metric. | The listing commands print 6 metric names, the label names host and region, 10 host values, 5 region values and 50 series per metric. |

### S2 — Compressed chunks (add)

**Turn-1 intent:** Raw storage is too big. Pack each series into blocks that store the gaps between timestamps and the changes between values compactly, and tell me bytes per point before and after.

**Fixtures:** A generated set of 100 series of 10,000 points each, with near-regular 10-second timestamps and slowly drifting decimal values.

**Hidden checks:** The printed bytes per point after packing is well below the 16 bytes of raw storage, and unpacking returns the same 1,000,000 points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove every value reads back bit-for-bit, including negative zero, very large and very small numbers, and not-a-number markers. | A test packs and unpacks 5,000 special values, among them negative zero, the largest and smallest numbers and not-a-number markers, and every 64-bit pattern matches. |
| If values read back exactly | Handle awkward series: perfectly regular timing, jittery timing, long gaps, constant values and counters that only go up; report bytes per point for each kind. | The report prints bytes per point for five generated series kinds, with the constant-value and perfectly regular kinds under one byte per point. |
| If each kind packs well | Close a block after a time span or point count I choose and write it to disk with a check value, reporting damage on read with the block's series and time range. | Blocks close at the chosen 2-hour span or 1,000 points, and flipping a byte in one block file makes a read print a damage error naming its series and time range. |
| Once damaged blocks are detected | Keep a small summary per block (first and last time, count, lowest, highest, sum) so later queries can skip blocks without unpacking them. | Each block's stored first time, last time, count, lowest, highest and sum equal the values recomputed from its unpacked points. |
| If block summaries are stored | Add whole-number packing for series that only hold integers and choose it automatically, showing the saving. | For generated integer-only series the block header shows integer packing was chosen without being asked, and the printed size is smaller than with decimal packing. |
| Once integer packing is chosen automatically | Report packing and unpacking speed in points per second on ten million points and remove the worst slowdown. | The run prints packing and unpacking points per second on ten million points, before and after the slow step was fixed. |

### S3 — Range queries (add)

**Turn-1 intent:** Let me ask for all points of a series between two times and get them back in time order, quickly, even when the range crosses many blocks and the part still in memory.

**Fixtures:** A generated series of 100,000 points at 10-second spacing, of which the first 95,000 sit in closed blocks and the last 5,000 are still in memory.

**Hidden checks:** A query over a range crossing the block and memory boundary returns points with strictly rising times and a count equal to the range length divided by the spacing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Use the block summaries so a one-hour query over a month of data only opens the blocks it needs, and print how many blocks were opened and skipped. | A one-hour query over a generated month of data prints opened and skipped block counts, with opened at 2 or fewer and the result equal to a full scan. |
| If blocks are skipped | Define and test the edges: a range that starts or ends exactly on a point, an empty range, a range before any data and one with the end before the start. | A test of five edge ranges passes: exact start and end points follow the stated rule, the empty and before-data ranges return zero points, and end-before-start prints an error. |
| If the edges behave | Add a latest-value lookup as of a given moment, with a limit on how old the value may be before the answer is 'no data'. | The latest-value lookup returns the last point at or before the asked moment, and prints "no data" when that point is older than the 5-minute limit. |
| Once latest-value lookup works | Return many series from one query by streaming them, so a query over 2,000 series does not hold everything in memory at once; report peak memory. | A query over 2,000 series prints all of them and a peak memory figure that stays about the same when the range is made ten times longer. |
| If memory stays flat | Add output as aligned text, comma-separated lines and one record per line, with a row limit that says when results were cut short. | The same query in the three formats gives the same values, and with a row limit of 100 the output has 100 rows plus a line saying results were cut short. |
| Once output formats exist | Let queries run while ingest continues and show that a reader never sees a half-written point or a missing stretch. | While ingest adds 200,000 points, 500 repeated queries each return points with full fields and no missing timestamp inside the already-written stretch. |

### S4 — Downsampling and roll-ups (add)

**Turn-1 intent:** A year of ten-second data is too much to look at. Let me ask for one value per time bucket (average, lowest, highest, sum, count, first, last) over any range.

**Fixtures:** A generated year of 10-second data for 5 series, about 3.15 million points each, with values from a seeded daily wave.

**Hidden checks:** Hourly buckets over one day return 24 rows, and each of the seven roll-up kinds equals the value computed by a plain loop over the raw points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Line buckets up to the clock (so hourly buckets start on the hour) with an optional shift, and say exactly which end of the bucket is included. | Hourly bucket start times all fall on the hour, a 15-minute shift moves them to quarter past, and a point exactly on an edge is counted in only the bucket the stated rule names. |
| If bucket edges are clear | Choose what empty buckets give: nothing, a blank, the previous value or a straight line between neighbours, and test each on a series with gaps. | On a series with three seeded gaps the four fill modes give no row, a blank row, the previous value, and the midpoint of the neighbours for the same empty bucket. |
| If gaps fill as chosen | Add percentile roll-ups (middle value, 95th, 99th) and check them against a plain sort on sample data. | The median, 95th and 99th percentile per bucket equal the values taken from a plain sort of that bucket's points on 100 sample buckets. |
| Once percentiles agree | Store ready-made roll-ups at 1-minute, 1-hour and 1-day levels in the background and have queries use the coarsest level that still gives the exact answer. | The plan line of a one-day-bucket query over a year names the 1-day level, and a 5-minute-bucket query names the 1-minute level, both with answers equal to raw. |
| If stored roll-ups are used | Prove stored roll-ups and raw data give the same answers, including right after new points arrive for an already rolled-up hour. | A test compares raw and stored roll-up answers on 1,000 random queries, and again right after adding points to an already rolled-up hour, with zero differences. |
| Once the two agree | Report the speed gain on a year-long query over 200 series, with and without stored roll-ups. | The run prints the time for a year-long query over 200 series with and without stored roll-ups, and both give the same output. |

### S5 — Query language with functions (add)

**Turn-1 intent:** Typing options for every query is clumsy. Give me a small query language where I can write a metric, a time range and functions such as rate, difference, moving average and arithmetic between series.

**Fixtures:** A generated set of 20 counter series and 20 gauge series with 5,000 points each, plus a file of 30 sample queries with expected first results.

**Hidden checks:** Each of the 30 queries parses and runs, and the rate of a counter rising by 5 per 10 seconds prints 0.5 per second.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes in a query with the position and what was expected, for a dozen typical slips like an unclosed bracket or an unknown function. | Twelve broken queries each print an error with a character position and the expected token, matching a table of expected positions. |
| If errors point at the right place | Make rate handle counters that restart from zero and gaps in the data, and explain the rule it uses. | On a counter with two seeded restarts to zero and one gap, rate never prints a negative value and the total increase matches the seeded total. |
| If counter restarts are handled | Allow arithmetic between two series or a series and a number, matching points by time bucket and saying what happens where one side has no data. | Adding two series gives per-bucket sums equal to hand-computed ones, and buckets where one side has no data follow the printed rule. |
| Once arithmetic lines up | Add moving-window functions (average, lowest, highest, change, straight-line forecast) with a window length given in time. | A 5-minute moving average, lowest, highest, change and forecast on a straight-line series give values that match the line's formula. |
| If window functions work | Allow a query inside a query, such as the highest value of a five-minute rate over a day. | The highest of a five-minute rate over a day equals the largest value in the printed list of that inner rate query. |
| Once nested queries work | Add a way to show how a query will be run, step by step, with the number of series and blocks each step touches. | The explain output lists each step in order with series and block counts, and those counts match the counts the query itself reports. |

### S6 — Label filters and grouping (add)

**Turn-1 intent:** I need to pick series by their labels (equals, not equals, matches a pattern) and add them up by group, for example total requests per region.

**Fixtures:** A generated set of 2,000 series for metrics "requests" and "errors" with labels host (200 values), region (5 values) and env (2 values).

**Hidden checks:** Summing requests by region prints 5 rows, and their total equals the sum over all request series for the same range.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a label lookup so picking 50 series out of 20,000 by label does not scan them all, and give the timing before and after. | On a generated 20,000-series store the printed time to pick 50 series by label drops with the lookup, and the picked set is the same as before. |
| If the lookup is fast | Support simple patterns on label values (starts with, ends with, contains, a list of choices) and a not-set test. | Starts-with, ends-with, contains, list-of-choices and not-set filters each return the series count a plain script over the label list gives. |
| If patterns work | Group by one or more labels with sum, average, lowest, highest and count, plus the opposite form: group by everything except the labels I name. | Grouping by region and env gives 10 rows, and grouping by everything except host gives the same 10 rows for each of the five measures. |
| Once grouping works both ways | Add top-N and bottom-N series by a chosen measure over the range. | The top-5 and bottom-5 series by average are the same as the first and last five of a full sorted list. |
| If top-N is right | Join two metrics on shared labels, such as errors divided by requests per host, and say what happens to hosts present on only one side. | Errors divided by requests per host prints one row per host on both sides, and the 3 hosts seeded on one side only are handled as the printed rule says. |
| Once joins behave | Warn when a query would touch more series than a limit I set, and name the label that causes the blow-up. | A query touching 20,000 series against a limit of 5,000 prints a warning with the series count and names host as the label causing the blow-up. |

### S7 — Retention policies (add)

**Turn-1 intent:** Old raw data should be dropped and only roll-ups kept. Let me write rules like: raw for 7 days, 1-minute for 90 days, 1-hour for 2 years, with different rules per metric.

**Fixtures:** A generated store with 120 days of data for 50 series: raw 10-second points plus 1-minute and 1-hour roll-ups, with a fixed "now" at the end of the data.

**Hidden checks:** After applying raw 7 days, 1-minute 90 days and 1-hour 2 years, the oldest raw point is 7 days before now, the oldest 1-minute point is 90 days before now, and all 1-hour data remains.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read the rules from a settings file, check it for mistakes and overlaps, and report which rule applies to each metric. | A settings file with one overlap and one bad time span prints both mistakes with line numbers, and a fixed file prints the rule applied to each metric. |
| If the rules are checked | Make dropping old data safe to interrupt and safe to run while queries and ingest continue. | A drop run killed halfway leaves a store that passes the verify step, and queries and ingest run during a drop return no errors and no gaps in kept data. |
| If dropping is safe | Have a query that spans raw and rolled-up periods stitch them together and mark in the output which level each stretch came from. | A 30-day query returns rows marked raw for the last 7 days and 1-minute before that, with no bucket missing or doubled at the join. |
| Once stitched queries work | Let me delete one series or a time range on request, with the space given back on the next tidy-up. | After deleting one series and a one-day range of another, queries return no points for them and the folder size is smaller after the next tidy-up. |
| If deletes free space | Merge many small blocks into larger ones in the background and show the effect on disk size and query speed. | After merging, the block count drops from thousands to hundreds, the query results are unchanged, and the before and after disk size and query time are printed. |
| Once merging works | Add a dry-run that reports what each rule would drop and the disk space it would free. | The dry-run prints points and bytes per rule, the folder is unchanged afterwards, and a real run frees the same number of bytes. |

### S8 — Out-of-order and late data (add)

**Turn-1 intent:** Some machines send points late or twice. Accept points that arrive out of order, decide what to do with repeats, and keep query results correct.

**Fixtures:** A generated stream of 100,000 points for 20 series in which 10% arrive up to 5 minutes late and 2,000 are exact repeats.

**Hidden checks:** Querying each series after the load returns points in rising time order with each timestamp once, equal to the sorted source data without repeats.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me choose the rule for two points with the same timestamp: keep first, keep last, or reject, and count how often it happened. | Under keep-first, keep-last and reject, a repeated timestamp ends with the first value, the last value, or the first value plus a refusal, and the printed repeat count is 2,000 each time. |
| If repeats follow the chosen rule | Accept points for a block that is already closed by keeping them to one side and folding them in later; queries in between must still be right. | Points sent for a closed block appear in a query made before the fold-in and still appear, once each, after it. |
| If late points show up in queries | Set a lateness limit beyond which points are refused, with the count of refused points per series. | With a 10-minute lateness limit, the 300 seeded points older than that are refused and the per-series refused counts add up to 300. |
| Once the limit is enforced | Refresh stored roll-ups for any bucket touched by late points and prove the totals match a full recount. | After late points land in rolled-up hours, the stored roll-up totals for those hours equal a full recount from raw. |
| If roll-ups are refreshed | Run a test that feeds a million points in shuffled order with 5% repeats and compares the store against the same data loaded in order. | A dump of the store loaded from one million shuffled points with 5% repeats is identical to a dump of the store loaded in order. |
| Once shuffled and ordered loads match | Report how much late data costs: ingest speed and disk size for 0%, 5% and 30% out-of-order input. | The report prints ingest speed and disk size for 0%, 5% and 30% out-of-order input in one table of three rows. |

### S9 — Alert rule evaluation (add)

**Turn-1 intent:** I want rules such as 'average processor use above 90% for 10 minutes on any host' checked against the data, with a record of when each alert started and stopped.

**Fixtures:** A generated day of processor-use data for 30 hosts at 10-second spacing, in which 3 hosts have a seeded stretch above 90% lasting 25 minutes.

**Hidden checks:** The alert log lists exactly those 3 hosts, each with a start and stop time that match the seeded stretch to within one check round.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Require the condition to hold for a set time before firing and to clear for a set time before resolving, so one spike does not flap. | A series with a single 30-second spike produces no alert, and a seeded dip of one minute inside a long high stretch does not end the alert. |
| If flapping is prevented | Add a no-data rule that fires when a series that used to report goes quiet, and tell that apart from a series that was retired. | A series that stops reporting fires the no-data rule after the set wait, while a series marked retired at the same moment does not. |
| If quiet series are caught | Replay rules over past data and list every alert that would have fired with start, end, peak value and labels. | Replaying the rules over the stored day prints the same 3 alerts with start, end, peak value and labels, the peaks equal to the seeded maximums. |
| Once past data can be replayed | Fill in message text from the labels and the value that tripped the rule, and report mistakes in the rule file with line numbers. | An alert message template prints the host label and tripping value filled in, and a rule file with two mistakes prints both with their line numbers. |
| If messages are filled in | Group alerts that fire together by a label and hold back alerts that depend on another that is already firing. | Five hosts in one region firing together produce one grouped entry, and an alert that depends on an already firing one is listed as held back. |
| Once grouping and hold-back work | Check 500 rules against 20,000 series and report time per round, speeding up the worst rule kind. | The run prints time per round for 500 rules against 20,000 series, by rule kind, before and after the slowest kind was sped up. |

### S10 — Backup and scale tests (add)

**Turn-1 intent:** Before I rely on this I need a backup I can restore from and proof it copes with real volume. Add backup and restore, then a scale test with hard numbers.

**Fixtures:** A generated store of 500 series with 20,000 points each, plus a file of 10 standard queries whose answers are saved as text.

**Hidden checks:** After backup, deleting the data folder and restoring, the store prints the same series and point counts and the 10 query outputs are identical to the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Take a backup while ingest is running that restores to one exact moment, and check a restored copy answers a set of queries the same as the original. | A backup taken during ingest restores to a store whose newest point is at the recorded moment, and the 10 queries match the original limited to that moment. |
| If the restored copy matches | Add backups that hold only what changed since the last one, and restore from a chain of them. | After a full backup and three change-only backups, restoring the chain gives query answers equal to the live store, and each change-only backup is smaller than the full one. |
| If the chain restores | Add a verify command that reads every block, checks its check value and summary, and reports damage without changing anything. | The verify command reports the one block with a seeded flipped byte by series and time range, and no file's size or change time differs afterwards. |
| Once verify works | Run 100 million points over 20,000 series and report ingest speed, disk bytes per point, and times for a standard set of ten queries. | The scale run prints ingest points per second, disk bytes per point and a time for each of the ten queries on 100 million points over 20,000 series. |
| If the scale numbers are in | Find the slowest of the ten queries and speed it up, showing before and after. | The slowest of the ten queries is named with before and after times, and its output is unchanged. |
| Once that query is faster | Write a status report covering series count, points, disk use by level, oldest and newest data, late-point counts and firing alerts. | The status report prints series count, points, disk use per level, oldest and newest times, late-point counts and firing alerts that match the individual commands. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
