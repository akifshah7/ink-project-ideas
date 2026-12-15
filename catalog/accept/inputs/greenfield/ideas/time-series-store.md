# time-series-store — Time-series store

## Persona

Monitoring engineer who wants each change tested on realistic generated measurements from hundreds of machines and on real long-running weather station records, and asks for the numbers that came back.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs that builds one command, tsdb; its smoke check stores three points for one labelled series in memory, reads them back in time order and prints them with "tsdb smoke ok". Use only the Rust standard library: no outside crates and no network. samples/ghcn-daily/ already holds real daily weather station records and their station list, staged before the first session. Generated measurement files and data folders go under scratch/, which is not kept in the repository.

## Product thinking

I am a monitoring engineer and I need a local store for the measurements my machines produce, millions of points a day, that stays small on disk and answers questions quickly. The difficult parts are squeezing timestamps and values down without losing accuracy, coping with points that arrive late or out of order, and keeping range and roll-up queries fast when there are thousands of separate series. The product needs ingest with a series index, compressed storage blocks, a query language with functions, filtering and grouping by labels, retention rules, alert checks, and backup with proof that it holds up at scale.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Ingest and series index** (add) | I'd like to build a local time-series store in Rust called tsdb that keeps millions of measurement points small on disk and answers questions about them quickly. First, I want to load measurements from text lines, each with a metric name, some labels like host and region, a timestamp and a value, and have them stored per series so I can list what is there. Generate a sample of a few hundred series to try it on. Then load the real weather station records waiting in samples/ghcn-daily/ the same way, one series per station and kind of reading, labelled by station and country. | After loading, the list command prints 300 series and a total of 60,000 points, with 200 points for each series. For the weather records, the loaded point count equals the count of non-missing daily values that a separate short counting script gives from the same files, and the series count equals the number of station and reading-kind pairs that script finds. | A generated text file of 60,000 measurement lines covering 300 series (6 metrics, 10 hosts, 5 regions), 200 points each at 10-second spacing, for the exact counts. Plus samples/ghcn-daily/: real daily records for about 300 weather stations (station, date, kind of reading, value, quality flags, with days marked as missing), and the station list that comes with them. | See S1 | None new |
| 2 | **Compressed chunks** (add) | Raw storage is too big. Pack each series into blocks that store the gaps between timestamps and the changes between values compactly, and tell me bytes per point before and after. Try it on the real weather series in samples/ghcn-daily/ as well as on generated ones. | The printed bytes per point after packing is well below the 16 bytes of raw storage, and unpacking returns the same 1,000,000 points. Packing the real weather series and unpacking them gives a text export identical to the export taken before packing, and bytes per point is printed for each kind of reading. | A generated set of 100 series of 10,000 points each, with near-regular 10-second timestamps and slowly drifting decimal values. Plus samples/ghcn-daily/: the real daily series loaded earlier, with whole-number readings, long runs of zero rainfall and gaps of days or years. | See S2 | None new |
| 3 | **Range queries** (add) | Let me ask for all points of a series between two times and get them back in time order, quickly, even when the range crosses many blocks and the part still in memory. | A query over a range crossing the block and memory boundary returns points with strictly rising times and a count equal to the range length divided by the spacing. | A generated series of 100,000 points at 10-second spacing, of which the first 95,000 sit in closed blocks and the last 5,000 are still in memory. | See S3 | None new |
| 4 | **Fault hunt on ingest, blocks and range queries** (reliability) | Before we build more on top, go looking for faults yourself in loading, storage and range queries and fix what you find, each with a test that would have caught it. Start with every way a measurement file can be malformed: cut off in the middle of a line, mixed line endings, a line of several megabytes, numbers too large to hold, timestamps far outside any sensible range, label text with odd bytes, an empty file. Each must give a clear message with the line number, never a crash. Tell me what you found. | Every one of the 50 files gives a message naming the line and the fault with no crash trace, the good points in each are loaded and their count equals the note, and each fault found on the way is listed with the name of its new test. | A generated folder under scratch/ of 50 malformed measurement files, one fault each, with a note beside each of how many good points it still holds. | See S4 | None new |
| 5 | **Roll-ups and retention rules** (add) | A year of ten-second data is too much to look at and too much to keep. Let me ask for one value per time bucket (average, lowest, highest, sum, count, first, last) over any range, and by the end of this session let old raw data be dropped by rule while the roll-ups stay. | Hourly buckets over one day return 24 rows, and each of the seven roll-up kinds equals the value computed by a plain loop over the raw points. | A generated year of 10-second data for 5 series, about 3.15 million points each, with values from a seeded daily wave. Plus a generated store with 120 days of data for 50 series and a fixed "now" at the end of the data, for the retention rules. | See S5 | None new |
| 6 | **Query language with label filters and grouping** (add) | Typing options for every query is clumsy. Give me a small query language where I can write a metric, a time range, functions such as rate, difference and moving average, pick series by their labels (equals, not equals, matches a pattern) and add them up by group, for example total requests per region. Try the grouping on the real weather store too, per country and kind of reading. | Each of the 30 queries parses and runs, and the rate of a counter rising by 5 per 10 seconds prints 0.5 per second. Summing requests by region prints 5 rows, and their total equals the sum over all request series for the same range. On the weather store, the count and sum of highest-temperature readings per country for one chosen year equal the figures a separate plain script gives from the source records. | A generated set of 20 counter series and 20 gauge series with 5,000 points each, plus a file of 30 sample queries with expected first results. A generated set of 2,000 series for metrics "requests" and "errors" with labels host (200 values), region (5 values) and env (2 values). Plus samples/ghcn-daily/: the store built from the real station records, with station and country labels, for grouping checks against a separate script. | See S6 | None new |
| 7 | **Tidy-up of how queries are run** (refactor) | Range queries, bucket roll-ups, the language's functions and grouping each walk the blocks and the in-memory part with their own loops, and the same skipping and stitching rules are written out several times. Before alert rules are added on top, turn this into one chain of small steps (pick series, read blocks, bucket, apply a function, group) that every kind of query goes through, so a new function or a new user of queries is a small addition. Nothing may behave differently: every test passes and saved queries give the same output before and after. Bring the notes on how the program is organised up to date. | The whole test suite passes, the 200 saved queries give byte-identical output before and after the tidy-up, and the notes describe the chain of steps and name where a new function would be added. | A generated store of 500 series with stored roll-ups and some late points, and a file of 200 saved queries of every kind so far with their outputs recorded before the tidy-up. | See S7 | None new |
| 8 | **Alert rule evaluation** (add) | I want rules such as 'average processor use above 90% for 10 minutes on any host' checked against the data, with a record of when each alert started and stopped. | The alert log lists exactly those 3 hosts, each with a start and stop time that match the seeded stretch to within one check round. | A generated day of processor-use data for 30 hosts at 10-second spacing, in which 3 hosts have a seeded stretch above 90% lasting 25 minutes. | See S8 | None new |
| 9 | **Speed and size pass at scale** (optimise) | I need proof this copes with real volume. Load 100 million points over 20,000 series and measure ingest speed, disk bytes per point and the time of ten standard queries, then tell me where ingest spends its time and make it faster. Give me the before and after numbers, with the query answers unchanged. | The reply names where ingest time went, prints points per second, disk bytes per point and the ten query times before and after, the after ingest rate is higher, and the ten query outputs are identical in both runs. | A generated load under scratch/ of 100 million points over 20,000 series (20 metrics, 200 hosts, 5 regions) at 10-second spacing, plus a file of ten standard queries with answers saved from a small run where they can be worked out by a plain loop. | See S9 | None new |
| 10 | **Backup, restore and status report** (add) | Before I rely on this I need a backup I can restore from. Add backup and restore, and prove it on the generated store and on the store built from the real weather records in samples/ghcn-daily/. | After backup, deleting the data folder and restoring, the store prints the same series and point counts and the 10 query outputs are identical to the saved ones. For the weather store, a text export of every point taken before the backup and another taken after the restore are byte-identical. | A generated store of 500 series with 20,000 points each, plus a file of 10 standard queries whose answers are saved as text. Plus samples/ghcn-daily/: the store built from the real station records, for a full round trip. | See S10 | None new |

## Session plans

### S1 — Ingest and series index (add)

**Turn-1 intent:** I'd like to build a local time-series store in Rust called tsdb that keeps millions of measurement points small on disk and answers questions about them quickly. First, I want to load measurements from text lines, each with a metric name, some labels like host and region, a timestamp and a value, and have them stored per series so I can list what is there. Generate a sample of a few hundred series to try it on. Then load the real weather station records waiting in samples/ghcn-daily/ the same way, one series per station and kind of reading, labelled by station and country.

**Fixtures:** A generated text file of 60,000 measurement lines covering 300 series (6 metrics, 10 hosts, 5 regions), 200 points each at 10-second spacing, for the exact counts. Plus samples/ghcn-daily/: real daily records for about 300 weather stations (station, date, kind of reading, value, quality flags, with days marked as missing), and the station list that comes with them.

**Hidden checks:** After loading, the list command prints 300 series and a total of 60,000 points, with 200 points for each series. For the weather records, the loaded point count equals the count of non-missing daily values that a separate short counting script gives from the same files, and the series count equals the number of station and reading-kind pairs that script finds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both loads count right | Reject bad lines (missing value, bad timestamp, repeated label, not-a-number text) with the line number and reason, and carry on loading the good ones. | A copy of the sample with 40 seeded bad lines of four kinds prints 40 rejections with line number and reason, and still loads the 60,000 good points. |
| With bad lines reported and skipped | Treat the same labels written in a different order as the same series, and show the series count is right on a shuffled copy of the sample. | Loading a copy with the labels on every line shuffled prints the same 300 series and the same per-series point counts. |
| Now that label order makes no difference | Save everything to a data folder and reopen it in a new run with the same series and point counts. | After saving to a data folder, a new run that only opens the folder prints 300 series and 60,000 points. |
| As soon as the saved store reopens with the same counts | Keep a write-ahead file so points accepted just before a kill are still there on restart, and show it with a kill test. | A kill test stops the process at 50 random moments during ingest and each restart holds every point that was accepted before the kill. |
| Given that no accepted point is lost across a kill | Some sources send points late or twice. Accept points that arrive out of order, keep one value per timestamp by a rule I choose (keep first, keep last or reject), and keep query results correct. | After loading a generated stream of 100,000 points for 20 series in which 10% arrive up to 5 minutes late and 2,000 are exact repeats, each series lists its points in rising time order with each timestamp once, equal to the sorted source data without repeats, and the printed repeat count is 2,000. |
| Provided late and repeated points come out in order, once each | Add commands to list metric names, label names, the values a label takes, and the number of series per metric. | The listing commands print 6 metric names, the label names host and region, 10 host values, 5 region values and 50 series per metric. |

### S2 — Compressed chunks (add)

**Turn-1 intent:** Raw storage is too big. Pack each series into blocks that store the gaps between timestamps and the changes between values compactly, and tell me bytes per point before and after. Try it on the real weather series in samples/ghcn-daily/ as well as on generated ones.

**Fixtures:** A generated set of 100 series of 10,000 points each, with near-regular 10-second timestamps and slowly drifting decimal values. Plus samples/ghcn-daily/: the real daily series loaded earlier, with whole-number readings, long runs of zero rainfall and gaps of days or years.

**Hidden checks:** The printed bytes per point after packing is well below the 16 bytes of raw storage, and unpacking returns the same 1,000,000 points. Packing the real weather series and unpacking them gives a text export identical to the export taken before packing, and bytes per point is printed for each kind of reading.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the generated and the real series both unpack to what went in | Prove every value reads back bit-for-bit, including negative zero, very large and very small numbers, and not-a-number markers. | A test packs and unpacks 5,000 special values, among them negative zero, the largest and smallest numbers and not-a-number markers, and every 64-bit pattern matches. |
| With every special value reading back bit for bit | Handle awkward series: perfectly regular timing, jittery timing, long gaps, constant values and counters that only go up; report bytes per point for each kind. | The report prints bytes per point for five generated series kinds, with the constant-value and perfectly regular kinds under one byte per point. |
| When each awkward kind of series has its bytes per point reported | Close a block after a time span or point count I choose and write it to disk with a check value, reporting damage on read with the block's series and time range. | Blocks close at the chosen 2-hour span or 1,000 points, and flipping a byte in one block file makes a read print a damage error naming its series and time range. |
| After a damaged block is reported by series and time range | Keep a small summary per block (first and last time, count, lowest, highest, sum) so later queries can skip blocks without unpacking them. | Each block's stored first time, last time, count, lowest, highest and sum equal the values recomputed from its unpacked points. |
| Assuming each block's stored summary equals a recount | Add whole-number packing for series that only hold integers and choose it automatically, showing the saving. | For generated integer-only series the block header shows integer packing was chosen without being asked, and the printed size is smaller than with decimal packing. |
| Now that whole-number packing is chosen without being asked | Accept points for a block that is already closed by keeping them to one side and folding them in later; queries in between must still be right. | Points sent for a closed block appear in a query made before the fold-in and still appear, once each, after it. |

### S3 — Range queries (add)

**Turn-1 intent:** Let me ask for all points of a series between two times and get them back in time order, quickly, even when the range crosses many blocks and the part still in memory.

**Fixtures:** A generated series of 100,000 points at 10-second spacing, of which the first 95,000 sit in closed blocks and the last 5,000 are still in memory.

**Hidden checks:** A query over a range crossing the block and memory boundary returns points with strictly rising times and a count equal to the range length divided by the spacing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a correct answer across the block and memory boundary | Use the block summaries so a one-hour query over a month of data only opens the blocks it needs, and print how many blocks were opened and skipped. | A one-hour query over a generated month of data prints opened and skipped block counts, with opened at 2 or fewer and the result equal to a full scan. |
| Should the block counts show that unneeded blocks are skipped | Define and test the edges: a range that starts or ends exactly on a point, an empty range, a range before any data and one with the end before the start. | A test of five edge ranges passes: exact start and end points follow the stated rule, the empty and before-data ranges return zero points, and end-before-start prints an error. |
| With the five edge ranges behaving as stated | Add a latest-value lookup as of a given moment, with a limit on how old the value may be before the answer is 'no data'. | The latest-value lookup returns the last point at or before the asked moment, and prints "no data" when that point is older than the 5-minute limit. |
| Following a working latest-value lookup | Return many series from one query by streaming them, so a query over 2,000 series does not hold everything in memory at once; report peak memory. | A query over 2,000 series prints all of them and a peak memory figure that stays about the same when the range is made ten times longer. |
| Where peak memory stays flat as the range grows | Add output as aligned text, comma-separated lines and one record per line, with a row limit that says when results were cut short. | The same query in the three formats gives the same values, and with a row limit of 100 the output has 100 rows plus a line saying results were cut short. |
| Next, with all three output formats agreeing | Let queries run while ingest continues and show that a reader never sees a half-written point or a missing stretch. | While ingest adds 200,000 points, 500 repeated queries each return points with full fields and no missing timestamp inside the already-written stretch. |

### S4 — Fault hunt on ingest, blocks and range queries (reliability)

**Turn-1 intent:** Before we build more on top, go looking for faults yourself in loading, storage and range queries and fix what you find, each with a test that would have caught it. Start with every way a measurement file can be malformed: cut off in the middle of a line, mixed line endings, a line of several megabytes, numbers too large to hold, timestamps far outside any sensible range, label text with odd bytes, an empty file. Each must give a clear message with the line number, never a crash. Tell me what you found.

**Fixtures:** A generated folder under scratch/ of 50 malformed measurement files, one fault each, with a note beside each of how many good points it still holds.

**Hidden checks:** Every one of the 50 files gives a message naming the line and the fault with no crash trace, the good points in each are loaded and their count equals the note, and each fault found on the way is listed with the name of its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every malformed file gives a clear message | Write a second, very plain version of the store that keeps a sorted list per series in memory, then run a few hundred random mixes of loads, late points, repeats and range queries against both and fix every difference. | 300 seeded random runs against the store and the plain version end with zero differences, and any difference found on the way is listed with its seed and the test added for it. |
| With the store agreeing with the plain version | Go through every way the data folder can be damaged: each kind of file cut short, emptied, missing, or with one byte flipped. Opening must say which file and what can still be read. | For each kind of file and each of the four kinds of damage, opening the folder prints the file and the fault, every undamaged series still answers queries correctly, and none ends in a crash trace. |
| Should any damaged folder have needed a fix | Interrupt every kind of save: closing a block, writing its summary, trimming the write-ahead file, folding late points in. Kill the process at each step in turn and check the store afterwards. | A test kills the process at each named write step, and after every restart no accepted point is missing, none appears twice, and a full export equals the export of an uninterrupted run. |
| Now that interrupted saves leave a good store | Push the sizes: one series of 50 million points, 200,000 series of one point each, a label value of 1 MB, timestamps at the very ends of the allowed range. Each must work or be refused with the limit named, without memory running away. | Each oversized case prints either a correct count read back or a refusal naming the limit, and the printed peak memory stays under a bound stated in the reply. |
| Given sensible behaviour at those sizes | Attack the packing with numbers it was not designed around: ten million random 64-bit patterns, time gaps too large for the usual field, negative gaps, values that flip between whole and fractional. | Ten million seeded random points pack and unpack with every timestamp and every 64-bit value pattern equal, and each extreme gap case has its own named test. |
| Before moving on, provided the packing held up | Feed a million points in shuffled order with 5% repeats and compare the store against the same data loaded in order. | A dump of the store loaded from one million shuffled points with 5% repeats is identical to a dump of the store loaded in order, and any fix needed is listed with its test. |

### S5 — Roll-ups and retention rules (add)

**Turn-1 intent:** A year of ten-second data is too much to look at and too much to keep. Let me ask for one value per time bucket (average, lowest, highest, sum, count, first, last) over any range, and by the end of this session let old raw data be dropped by rule while the roll-ups stay.

**Fixtures:** A generated year of 10-second data for 5 series, about 3.15 million points each, with values from a seeded daily wave. Plus a generated store with 120 days of data for 50 series and a fixed "now" at the end of the data, for the retention rules.

**Hidden checks:** Hourly buckets over one day return 24 rows, and each of the seven roll-up kinds equals the value computed by a plain loop over the raw points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With all seven roll-up kinds matching a plain loop | Line buckets up to the clock (so hourly buckets start on the hour) with an optional shift, and say exactly which end of the bucket is included. | Hourly bucket start times all fall on the hour, a 15-minute shift moves them to quarter past, and a point exactly on an edge is counted in only the bucket the stated rule names. |
| Once bucket edges follow the stated rule | Choose what empty buckets give: nothing, a blank, the previous value or a straight line between neighbours, and test each on a series with gaps. | On a series with three seeded gaps the four fill modes give no row, a blank row, the previous value, and the midpoint of the neighbours for the same empty bucket. |
| After the four fill modes behave on a gapped series | Store ready-made roll-ups at 1-minute, 1-hour and 1-day levels in the background and have queries use the coarsest level that still gives the exact answer. | The plan line of a one-day-bucket query over a year names the 1-day level, and a 5-minute-bucket query names the 1-minute level, both with answers equal to raw. |
| Now that queries pick the coarsest stored level that is still exact | Old raw data should be dropped and only roll-ups kept. Let me write rules in a settings file like: raw for 7 days, 1-minute for 90 days, 1-hour for 2 years, with different rules per metric, and report mistakes in the file with line numbers. | After applying raw 7 days, 1-minute 90 days and 1-hour 2 years to the 120-day store, the oldest raw point is 7 days before now, the oldest 1-minute point is 90 days before now and all 1-hour data remains; a settings file with one overlap and one bad time span prints both mistakes with line numbers. |
| Given the three rules applied as written | Have a query that spans raw and rolled-up periods stitch them together and mark in the output which level each stretch came from. | A 30-day query returns rows marked raw for the last 7 days and 1-minute before that, with no bucket missing or doubled at the join. |
| Assuming stitched queries join without a missing or doubled bucket | Make dropping old data safe to interrupt and safe to run while queries and ingest continue. | A drop run killed halfway leaves a store that reopens with every kept point readable and every block's check value good, and queries and ingest run during a drop return no errors and no gaps in kept data. |

### S6 — Query language with label filters and grouping (add)

**Turn-1 intent:** Typing options for every query is clumsy. Give me a small query language where I can write a metric, a time range, functions such as rate, difference and moving average, pick series by their labels (equals, not equals, matches a pattern) and add them up by group, for example total requests per region. Try the grouping on the real weather store too, per country and kind of reading.

**Fixtures:** A generated set of 20 counter series and 20 gauge series with 5,000 points each, plus a file of 30 sample queries with expected first results. A generated set of 2,000 series for metrics "requests" and "errors" with labels host (200 values), region (5 values) and env (2 values). Plus samples/ghcn-daily/: the store built from the real station records, with station and country labels, for grouping checks against a separate script.

**Hidden checks:** Each of the 30 queries parses and runs, and the rate of a counter rising by 5 per 10 seconds prints 0.5 per second. Summing requests by region prints 5 rows, and their total equals the sum over all request series for the same range. On the weather store, the count and sum of highest-temperature readings per country for one chosen year equal the figures a separate plain script gives from the source records.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the sample queries and both grouping checks pass | Report mistakes in a query with the position and what was expected, for a dozen typical slips like an unclosed bracket or an unknown function. | Twelve broken queries each print an error with a character position and the expected token, matching a table of expected positions. |
| When a broken query is reported at the right position | Make rate handle counters that restart from zero and gaps in the data, and explain the rule it uses. | On a counter with two seeded restarts to zero and one gap, rate never prints a negative value and the total increase matches the seeded total. |
| With counter restarts and gaps handled by a stated rule | Add moving-window functions (average, lowest, highest, change, straight-line forecast) with a window length given in time. | A 5-minute moving average, lowest, highest, change and forecast on a straight-line series give values that match the line's formula. |
| Next, provided the moving-window functions match the line's formula | Support simple patterns on label values (starts with, ends with, contains, a list of choices) and a not-set test. | Starts-with, ends-with, contains, list-of-choices and not-set filters each return the series count a plain script over the label list gives. |
| Now that label patterns pick the right series | Group by one or more labels with sum, average, lowest, highest and count, plus the opposite form: group by everything except the labels I name. | Grouping by region and env gives 10 rows, and grouping by everything except host gives the same 10 rows for each of the five measures. |
| Given grouping that works both ways round | Join two metrics on shared labels, such as errors divided by requests per host, and say what happens to hosts present on only one side. | Errors divided by requests per host prints one row per host on both sides, and the 3 hosts seeded on one side only are handled as the printed rule says. |

### S7 — Tidy-up of how queries are run (refactor)

**Turn-1 intent:** Range queries, bucket roll-ups, the language's functions and grouping each walk the blocks and the in-memory part with their own loops, and the same skipping and stitching rules are written out several times. Before alert rules are added on top, turn this into one chain of small steps (pick series, read blocks, bucket, apply a function, group) that every kind of query goes through, so a new function or a new user of queries is a small addition. Nothing may behave differently: every test passes and saved queries give the same output before and after. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated store of 500 series with stored roll-ups and some late points, and a file of 200 saved queries of every kind so far with their outputs recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 200 saved queries give byte-identical output before and after the tidy-up, and the notes describe the chain of steps and name where a new function would be added.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved queries give identical output | Times, spans and bucket edges are worked out in several places with slightly different helper code. Put them behind one time type with one set of rounding rules, changing no result. | The bucket-edge, fill and range-edge tests pass unchanged, the 200 saved queries still match, and a search of the code finds bucket arithmetic in one place only. |
| With one time type in use | Blocks, the write-ahead file, stored roll-up levels and the late-points side store each open and write files their own way. Give them one storage layer with a single way to list, read and safely replace a file. | A full export of the store is byte-identical before and after, the kill tests from earlier sessions pass unchanged, and the notes list every file kind that goes through the layer. |
| Should series identity still be worked out in more than one place | Sorting labels and telling whether two label sets are the same series is done separately in loading, in the index and in grouping. Make one piece own it. | Loading the shuffled-label sample gives the same 300 series as before, the grouping outputs are unchanged, and the reply names the one place that now decides series identity. |
| Now that labels are handled in one place | The three output formats and the row limit are repeated in each command. Move them to one writer that every command uses. | Every command's output in all three formats, with and without a row limit, is byte-identical to the recorded output. |
| Given one writer for all output | Replace the mix of text failures inside the code with one set of named failure kinds that keep today's wording and exit codes. | A recorded table of 30 failing commands and queries shows the same message and exit code for each before and after. |
| Before the next feature, provided all recorded output still matches | Tidy the tests: one shared set of builders for generated series, no copied set-up, and the slow scale tests marked so the quick ones can run alone. | The same test names pass before and after, the count is not lower, and the printed time of the quick set is given alongside the full set. |

### S8 — Alert rule evaluation (add)

**Turn-1 intent:** I want rules such as 'average processor use above 90% for 10 minutes on any host' checked against the data, with a record of when each alert started and stopped.

**Fixtures:** A generated day of processor-use data for 30 hosts at 10-second spacing, in which 3 hosts have a seeded stretch above 90% lasting 25 minutes.

**Hidden checks:** The alert log lists exactly those 3 hosts, each with a start and stop time that match the seeded stretch to within one check round.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After exactly the three seeded hosts are logged | Require the condition to hold for a set time before firing and to clear for a set time before resolving, so one spike does not flap. | A series with a single 30-second spike produces no alert, and a seeded dip of one minute inside a long high stretch does not end the alert. |
| With single spikes no longer causing an alert | Add a no-data rule that fires when a series that used to report goes quiet, and tell that apart from a series that was retired. | A series that stops reporting fires the no-data rule after the set wait, while a series marked retired at the same moment does not. |
| Whenever a series that went quiet is caught and a retired one is not | Replay rules over past data and list every alert that would have fired with start, end, peak value and labels. | Replaying the rules over the stored day prints the same 3 alerts with start, end, peak value and labels, the peaks equal to the seeded maximums. |
| Now that rules can be replayed over past data | Fill in message text from the labels and the value that tripped the rule, and report mistakes in the rule file with line numbers. | An alert message template prints the host label and tripping value filled in, and a rule file with two mistakes prints both with their line numbers. |
| Assuming message text is filled in from labels and values | Group alerts that fire together by a label and hold back alerts that depend on another that is already firing. | Five hosts in one region firing together produce one grouped entry, and an alert that depends on an already firing one is listed as held back. |
| Following grouped and held-back alerts | Check 500 rules against 20,000 series and report time per round, speeding up the worst rule kind. | The run prints time per round for 500 rules against 20,000 series, by rule kind, before and after the slowest kind was sped up. |

### S9 — Speed and size pass at scale (optimise)

**Turn-1 intent:** I need proof this copes with real volume. Load 100 million points over 20,000 series and measure ingest speed, disk bytes per point and the time of ten standard queries, then tell me where ingest spends its time and make it faster. Give me the before and after numbers, with the query answers unchanged.

**Fixtures:** A generated load under scratch/ of 100 million points over 20,000 series (20 metrics, 200 hosts, 5 regions) at 10-second spacing, plus a file of ten standard queries with answers saved from a small run where they can be worked out by a plain loop.

**Hidden checks:** The reply names where ingest time went, prints points per second, disk bytes per point and the ten query times before and after, the after ingest rate is higher, and the ten query outputs are identical in both runs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the ingest numbers improve | Take the slowest of the ten standard queries, show which step costs the most, and speed it up. | The slowest of the ten queries is named with its costly step and its before and after times, and its output is unchanged. |
| With the slowest query dealt with | Measure picking 50 series out of 20,000 by label, and build or improve the label lookup so it does not scan them all. | The printed time to pick 50 series by label on the 20,000-series store is lower after the change, and the picked set is the same as before. |
| Should packing or unpacking be the next largest cost | Measure packing and unpacking in points per second on ten million points and remove the worst slowdown. | Packing and unpacking points per second on ten million points are printed before and after, with packed bytes identical and every point reading back the same. |
| Now that packing is faster | Measure peak memory during the 100-million-point load, say what holds it, and bring it down without slowing ingest. | Peak memory for the load is printed before and after with the after figure lower, ingest points per second is not lower than before, and the store's export is unchanged. |
| Given lower memory during loading | Time opening the 20,000-series store after an unclean stop, including replaying the write-ahead file, and cut the wait. | Open time after a kill is printed before and after with the after figure lower, and every point accepted before the kill is still present. |
| Before closing this round, provided opening is quick | Merge the many small blocks into larger ones in the background and show the effect on disk size and query speed. | After merging, the block count drops from thousands to hundreds, the query results are unchanged, and the before and after disk size and query time are printed. |

### S10 — Backup, restore and status report (add)

**Turn-1 intent:** Before I rely on this I need a backup I can restore from. Add backup and restore, and prove it on the generated store and on the store built from the real weather records in samples/ghcn-daily/.

**Fixtures:** A generated store of 500 series with 20,000 points each, plus a file of 10 standard queries whose answers are saved as text. Plus samples/ghcn-daily/: the store built from the real station records, for a full round trip.

**Hidden checks:** After backup, deleting the data folder and restoring, the store prints the same series and point counts and the 10 query outputs are identical to the saved ones. For the weather store, a text export of every point taken before the backup and another taken after the restore are byte-identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With both stores restored and matching | Take a backup while ingest is running that restores to one exact moment, and check a restored copy answers a set of queries the same as the original. | A backup taken during ingest restores to a store whose newest point is at the recorded moment, and the 10 queries match the original limited to that moment. |
| Once a backup taken during ingest restores to its exact moment | Add backups that hold only what changed since the last one, and restore from a chain of them. | After a full backup and three change-only backups, restoring the chain gives query answers equal to the live store, and each change-only backup is smaller than the full one. |
| After a chain of change-only backups restores correctly | Add a verify command that reads every block, checks its check value and summary, and reports damage without changing anything. | The verify command reports the one block with a seeded flipped byte by series and time range, and no file's size or change time differs afterwards. |
| Now that verify finds seeded damage without changing anything | Let me restore only part of a backup: chosen metrics, chosen label values or a time range. | Restoring one metric for one region and one week gives a store holding only those series and times, and its query answers equal the original store's answers limited the same way. |
| Given a working partial restore | Let me delete one series or a time range on request, with the space given back on the next tidy-up. | After deleting one series and a one-day range of another, queries return no points for them and the folder size is smaller after the next tidy-up. |
| Provided deletes give their space back | Write a status report covering series count, points, disk use by level, oldest and newest data, late-point counts and firing alerts. | The status report prints series count, points, disk use per level, oldest and newest times, late-point counts and firing alerts that match the individual commands. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
