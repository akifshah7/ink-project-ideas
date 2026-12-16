# call-record-rating-and-mediation — Call record rating and mediation

## Persona

Telecom billing engineer who tries each change on generated switch files, tariffs and subscribers and reports the counts, charges and balances the commands printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The starting folder is a Go module with a main package. Its command, cdrrate, prints its name and runs a first smoke check: it prices a built-in 61-second call at 0.120 a minute, charged as a whole first minute then per second, and prints the charge 0.122 with the word exact. Use only the Go standard library, no outside code and no network. Generated switch files, tariffs, state, rated records and invoices go under scratch/, which is not kept in the repository and is kept under 30 MB.

## Product thinking

I need a system that takes the raw call, message and data records that telephone switches write, cleans and merges them, prices them against tariff plans and produces bills and reconciliation reports. The hard part is that nothing may be lost, counted twice or priced wrongly: switches write different text and binary formats, long calls arrive in parts, files come late, twice or not at all, and a charge depends on destination prefix, time bands, charging steps and allowances used in call order. It ends up with readers for several switch formats, joining of partial records, duplicate and file-sequence control that survives restarts, exact-decimal rating with dated tariffs, bundles and discounts, data session rating, fast processing of a full day, bill runs with invoices and tax, suspense and rerating, and reports that balance every record from switch to bill.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Reading and normalising switch records** (add) | Let's build a call record mediation and rating system in Go, called cdrrate: it takes the raw usage records that telephone switches write, cleans and merges them, prices them against tariff plans and produces bills and reconciliation reports. The first job is reading. Take the delimited text files our first switch writes, with voice, message and data session rows, turn every good row into one common record form, and set aside every bad row with a reason. | The read prints 50,000 rows in, 49,000 accepted and 1,000 rejected, the rejected counts by reason equal the generator's for all 8 kinds, and the accepted records are written in the common form. | A generated file of 50,000 delimited rows from a fixed seed, under 5 MB, mixing voice calls, messages and data sessions, with 1,000 planted bad rows of 8 kinds whose counts the generator reports. | See S1 | None new |
| 2 | **Partial records, duplicates and file control** (add) | Raw records are messier than one row per call. A long call or data session is written as several partial records that have to be joined into one, the same record can turn up twice, a whole file can be sent twice, and a file can go missing. Handle all of that, and keep what is needed between runs on disk so a day's files can be fed in one at a time. | Exactly 300 joined calls come out with total durations equal to the generator's, 500 duplicates are dropped and listed, the twice-delivered file is refused as already processed, and the missing sequence number is reported. | 20 generated files of 10,000 rows for one day in which 300 long calls are split into 2 to 9 partials, some out of order and some across files, with 500 exact duplicate rows, one file delivered twice and one sequence number missing. | See S2 | None new |
| 3 | **Fixed-width and binary switch formats** (support) | We have two more switches and they write nothing like the first: one writes fixed-width text with the record type in the first two characters and continuation lines, the other writes binary records as nested tag, length and value fields. Take both on so their records come out in the same common form, without disturbing anything about the first format: its outputs must not change by a byte. | The common records read from the fixed-width and binary files equal those from the delimited file for all 49,000 good rows, the same 1,000 bad rows are rejected for the matching reasons, and the saved outputs for the first switch are byte-identical. | The same 50,000 calls expressed by the generator in all three formats, each file under 6 MB, so the common records from each must be identical apart from the switch name, plus the saved outputs from the first two sessions. | See S3 | None new |
| 4 | **Tariff plans and rating of calls** (add) | Now price the records. A tariff plan sets the price of a call by where it goes, found from the longest matching prefix of the number, by time of day and day of week, and by charging steps such as a first minute then each second. Read plans and a subscriber list from files, rate every voice and message record, and write the rated records with their charge. | The 40 hand-priced calls come out exact to a thousandth of a currency unit, every chargeable record gets a charge or a stated reason for none, and the total by plan prints with the count of records. | A generated tariff with 3 plans, 400 destination prefixes of 1 to 9 digits, peak, off-peak and weekend bands and 10 public holidays, 3,000 subscribers, 100,000 common records, and 40 calls priced by hand. | See S4 | None new |
| 5 | **Hardening readers, restarts and rating** (reliability) | Go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with the three readers: every way a delimited, fixed-width or binary file can be cut short, padded, mis-encoded or carry lengths that lie must end in a clear rejection with file and position, never a crash and never a made-up record. Tell me what you found. | All 240 broken files are rejected with file, position and reason, none of the 3,000 randomly damaged files crashes the program or yields a record that fails validation, and the reply lists each fault found beside its new test. | A generated folder in scratch/ of 240 broken input files, 80 per format, each damaged in one named way with the outcome expected, under 4 MB in all, plus random byte-level damage applied in memory to 3,000 good files of 100 rows. | See S5 | None new |
| 6 | **Bundles, discounts and data sessions** (add) | Plans are not just prices per minute. A subscriber has allowances, so many minutes, messages and megabytes a month, sometimes several at once, and there are discounts by volume and for favourite numbers. Usage has to be taken from the right allowance in the right order, with only the overflow charged. Add allowances, discounts and the rating of data sessions. | The 6 hand-worked subscribers show the expected allowance used, allowance left and overflow charged; over all subscribers no allowance goes below zero; allowance used plus overflow equals total usage for minutes, messages and megabytes. | 3,000 subscribers on 5 plans with allowances, 400 of them with add-on bundles, a month of 150,000 records in files of under 2 MB each, and 6 subscribers whose whole month is worked by hand. | See S6 | None new |
| 7 | **Throughput on a full day of records** (optimise) | A real day is millions of records, so the rate per second matters. Measure first: generate 500,000 records in memory across the three formats and time each stage, reading, joining and duplicate checks, rating with bundles, and tell me where the time and memory go. Then make it much faster with every output unchanged, and report before and after. | A printed table gives records per second and peak memory per stage before and after, the whole run is at least 5 times faster, and the three checksums are identical. | 500,000 seeded records for 3,000 subscribers generated in memory in the three formats and not written to disk, with a checksum of the rated output and of the reject and duplicate lists recorded before any change. | See S7 | None new |
| 8 | **Bill runs and invoices** (add) | Turn rated usage into bills. Subscribers belong to accounts, accounts are billed on a cycle day, and a bill has the monthly fees, the usage charges, discounts, taxes and a total. Run a bill cycle for the accounts due, and write each invoice as a text document with its figures also in a file other systems can read. | The 5 hand-worked bills match to the cent; for every account the invoice lines add to its total; the bill run's total equals the rated charges for the period plus fees less discounts plus tax, to the cent. | 2,000 accounts holding the 3,000 subscribers over 3 cycle days, the month of 150,000 rated records, 150 mid-month joins, leavers and plan changes, and 5 accounts whose bills are worked by hand. | See S8 | None new |
| 9 | **Suspense, rerating and reconciliation** (add) | Mistakes are found after the fact: a tariff was wrong for a week, a subscriber was on the wrong plan, records could not be rated for want of a subscriber. I need a suspense area for what cannot be rated yet, a way to rate again after a correction, and reports that prove no record and no money fell through between the switch and the bill. | The 2,500 records are parked by reason matching the generator, after the fixes are loaded they are released and rated, and the reconciliation shows for every switch and day that records received equal rejected plus duplicate plus joined plus parked plus rated. | The month of 150,000 records with 2,500 planted to fail rating for 4 reasons, a tariff correction affecting about 9,000 rated calls of which a third are already billed, and daily control totals as each switch would report them. | See S9 | None new |
| 10 | **One staged pipeline with shared state** (refactor) | The program has grown stage by stage and it shows: reading, joining, duplicate checks, rating and billing each open files, keep counters, store state and report errors in their own way, and a new stage or format means copying one of them. Reorganise it into stages with one common shape, one state store, and one way of counting and balancing, so that adding a stage or a format is a small, local job. Behaviour must not change: the whole test suite passes and saved outputs are identical. Bring the notes on how the program is organised up to date. | All 45 saved outputs are byte-identical before and after, the whole test suite passes, state files written before the change are still read, and the notes describe the stages, the state store and the balancing. | Saved in scratch/ before any change: outputs of 45 runs covering the three formats, the 20-file day, rated months, invoices for 200 accounts, rerating and every reconciliation report, under 25 MB in all. | See S10 | None new |

## Session plans

### S1 — Reading and normalising switch records (add)

**Turn-1 intent:** Let's build a call record mediation and rating system in Go, called cdrrate: it takes the raw usage records that telephone switches write, cleans and merges them, prices them against tariff plans and produces bills and reconciliation reports. The first job is reading. Take the delimited text files our first switch writes, with voice, message and data session rows, turn every good row into one common record form, and set aside every bad row with a reason.

**Fixtures:** A generated file of 50,000 delimited rows from a fixed seed, under 5 MB, mixing voice calls, messages and data sessions, with 1,000 planted bad rows of 8 kinds whose counts the generator reports.

**Hidden checks:** The read prints 50,000 rows in, 49,000 accepted and 1,000 rejected, the rejected counts by reason equal the generator's for all 8 kinds, and the accepted records are written in the common form.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the counts match the generator | Normalise telephone numbers to one full international form. Switches write them with or without the trunk zero, with either international prefix, with the country code missing, and there are short codes and emergency numbers that must be left alone and marked. | A table of 40 numbers as written and as normalised passes in a test, short codes and emergency numbers keep their digits with a kind mark, and a number too long or too short to be valid is rejected with that reason. |
| With numbers in one form | Get the times right. The switch writes local time with an offset; hold universal time inside and keep the subscriber's local time for pricing. A call that runs across the hour when clocks change must have the right length, and a row whose stated length disagrees with its start and end is to be flagged. | A call across the autumn clock change prints a duration of 95 minutes, not 35 or 155, and 30 planted rows whose length disagrees with their times by more than 2 seconds are flagged. |
| When a row is a call that never connected | Record the kind and outcome properly: outgoing, incoming and forwarded calls, messages, data sessions with volumes each way, and whether a call was answered, busy or unanswered. Only answered calls are chargeable, but the others are kept and counted. | The summary counts records by kind and outcome matching the generator, unanswered and busy calls are marked not chargeable, and an answered call of zero seconds is kept with a mark. |
| Once every row has a kind | Write rejected rows to a reject file with a reason code beside the untouched original line, so someone can fix them and feed them back. A corrected reject file must be accepted like any other input. | Each reject line carries the original bytes unchanged, and after a test corrects 200 of them and resubmits, exactly those 200 are accepted and none is counted twice. |
| Given files that state their own totals | Each file has a header with the switch name, a sequence number and a row count, and a trailer with the count and the sum of durations. If the trailer disagrees with what was read, refuse the whole file and say which figure is off. | A file with one row removed and one with a duration altered are both refused naming the count or the sum, and nothing from them reaches the output. |
| Next, for the common record itself | Settle the common record as a compact file form of our own with a version mark, and add an inspect command that prints any record in full. Writing and reading back must lose nothing. | All 49,000 records survive a write and read unchanged, two writes of the same input are byte-identical, and inspect prints a chosen record with every field named. |

### S2 — Partial records, duplicates and file control (add)

**Turn-1 intent:** Raw records are messier than one row per call. A long call or data session is written as several partial records that have to be joined into one, the same record can turn up twice, a whole file can be sent twice, and a file can go missing. Handle all of that, and keep what is needed between runs on disk so a day's files can be fed in one at a time.

**Fixtures:** 20 generated files of 10,000 rows for one day in which 300 long calls are split into 2 to 9 partials, some out of order and some across files, with 500 exact duplicate rows, one file delivered twice and one sequence number missing.

**Hidden checks:** Exactly 300 joined calls come out with total durations equal to the generator's, 500 duplicates are dropped and listed, the twice-delivered file is refused as already processed, and the missing sequence number is reported.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 300 long calls join up | Make the joining rules explicit: partials carry a call reference, a running number and a last-part mark. When a middle part never arrives, hold the call for a set time and then release it marked incomplete with the duration that is known. | 20 planted calls with a missing part are released after the hold time marked incomplete, their known durations match the generator's, and none is released early. |
| With incomplete calls handled | Everything remembered between files, open partials, the keys of records already seen and the file sequence per switch, must be on disk and survive a stop. Feeding the 20 files in 20 separate runs must give the same output as one run. | The output of 20 separate runs is byte-identical to a single run's, and a run stopped between files 7 and 8 and resumed gives the same result. |
| When two records are the same call | Say exactly what makes a duplicate: same caller, called number, start time, duration and switch call reference. The harder case is two switches each recording the same call; keep one by a stated rule and report the pair. | 150 planted two-switch pairs are each reduced to the record from the originating switch, the pairs are listed, and two genuinely separate calls a second apart are both kept. |
| Once duplicates are defined | The memory of seen records cannot grow for ever. Keep keys for 35 days and drop older ones, and send any record older than that to a too-old pile since it can no longer be checked. | After feeding 40 simulated days the duplicate store holds keys for 35 days only and its file size levels off, and 60 planted records older than the window are listed as too old. |
| Should records arrive after their day is closed | Mark a record that arrives after its day was closed as late, with how many days late, and apply a cut-off I can set beyond which it is parked for a decision, not processed. | With a cut-off of 5 days, 80 planted late records are marked with the right lateness, the 12 beyond the cut-off are parked, and the day's closed totals are reported as changed by the other 68. |
| Next, the order files arrive in | Track the sequence per switch. A file arriving ahead of a missing one is accepted and the gap reported until it fills. A file already processed is recognised by its contents even if it has been renamed. | Feeding files in a shuffled order gives the same output as in order, the gap report empties once the missing file arrives, and a renamed copy of a processed file is refused. |
| To be sure nothing is lost on the way | Print a balance for every file and enforce it: rows in equals records out plus rejected plus duplicates plus parts joined away plus parts still held. A file that does not balance is a fault in the program and must stop the run. | All 20 files print a balanced line, the day's totals balance, and a test that deliberately drops one record inside the pipeline makes the run stop with the file named. |

### S3 — Fixed-width and binary switch formats (support)

**Turn-1 intent:** We have two more switches and they write nothing like the first: one writes fixed-width text with the record type in the first two characters and continuation lines, the other writes binary records as nested tag, length and value fields. Take both on so their records come out in the same common form, without disturbing anything about the first format: its outputs must not change by a byte.

**Fixtures:** The same 50,000 calls expressed by the generator in all three formats, each file under 6 MB, so the common records from each must be identical apart from the switch name, plus the saved outputs from the first two sessions.

**Hidden checks:** The common records read from the fixed-width and binary files equal those from the delimited file for all 49,000 good rows, the same 1,000 bad rows are rejected for the matching reasons, and the saved outputs for the first switch are byte-identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all three formats agree | Cover the binary format's awkward parts: lengths that take more than one byte, digits packed two to a byte with a filler half-byte on odd lengths, and tags this program does not know, which must be skipped by their length and counted, not choked on. | A test set of 25 hand-built binary records, including a 300-byte field, a 15-digit number and 3 unknown tags, decodes to the expected values, and the unknown tags are counted in the summary. |
| With the binary reader complete | In the fixed-width format a call with extra services is followed by continuation lines that belong to it, and there are record types we ignore. Join continuations to their call and report an orphaned continuation. | 2,000 generated calls with 1 to 3 continuation lines are read as 2,000 records with their services listed, ignored types are counted, and 15 orphaned continuations are rejected with the line number. |
| When a file is fed in without saying what it is | Tell the format from the content and check it against what is configured for that switch. A file in the wrong format for its switch must be refused with a clear message, not read as rubbish. | Each of the 3 formats is recognised from its first bytes, and a binary file presented under the first switch's name is refused naming both the expected and the found format. |
| Next, for variants of the delimited format | Other switches write delimited text with the columns in a different order, other date layouts and durations in tenths of a second. Let a description file say how a delimited variant is laid out, so a new one needs no code. | A fourth generated file with reordered columns, day-first dates and tenth-second durations is read through a description file alone and yields the same 49,000 common records. |
| Given the same call seen by different switches | Check that joining and duplicate handling work across formats: partials of one call split between the fixed-width and binary switches, and a call recorded by two switches in two formats. | 100 planted cross-format pairs are reduced to one record each, 50 calls with partials split across two formats are joined with the right total duration, and the per-file balances still hold. |

### S4 — Tariff plans and rating of calls (add)

**Turn-1 intent:** Now price the records. A tariff plan sets the price of a call by where it goes, found from the longest matching prefix of the number, by time of day and day of week, and by charging steps such as a first minute then each second. Read plans and a subscriber list from files, rate every voice and message record, and write the rated records with their charge.

**Fixtures:** A generated tariff with 3 plans, 400 destination prefixes of 1 to 9 digits, peak, off-peak and weekend bands and 10 public holidays, 3,000 subscribers, 100,000 common records, and 40 calls priced by hand.

**Hidden checks:** The 40 hand-priced calls come out exact to a thousandth of a currency unit, every chargeable record gets a charge or a stated reason for none, and the total by plan prints with the count of records.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the hand-priced calls match | Do the prefix lookup properly with a tree of digits, so the longest prefix wins however many there are. Check it against the slow way of trying every prefix. | For 100,000 seeded numbers the tree and the try-every-prefix check name the same destination, and a number matching no prefix is reported as having no destination. |
| With destinations found | A call that starts in one time band and ends in another is priced in parts: across 18:00, across midnight into a weekend, into a public holiday. Each part takes its own rate, in the subscriber's local time. | Hand-worked calls crossing one, two and three band changes print each part with its seconds and rate, and the parts' seconds add to the call's duration. |
| When charging steps differ by plan | Support the usual charging steps: a whole first minute then per second, per 30 seconds, per minute, a connection fee and a minimum charge. Hold money as exact whole thousandths with no floating point, and round each call once at a stated point. | A 61-second call prints 3 different charges under the 3 stepping rules as hand-worked, and summing 100,000 charges in any order gives the same total to the thousandth. |
| Once steps and bands combine | Prices change. Give every rate a from and to date, rate each call on the price in force when it started, and refuse a tariff file where two rates for the same thing overlap in time or leave a gap. | A call at 23:59 on the last day of a rate and one at 00:00 the next day are priced on the old and new rate, and tariff files with a planted overlap and a planted gap are both refused naming the rates. |
| Given numbers that are not ordinary calls | Handle free numbers, premium numbers with a charge per call as well as per minute, calls between two of our own subscribers at an on-network rate, and incoming calls, which are free at home. | Counts and totals print by call class, free calls total zero, on-network calls are recognised by the called number being in the subscriber list, and 8 hand-priced special calls match. |
| Next, for messages | Rate messages per event, with long messages counted in parts, a different price abroad and to premium short codes. | A message of 3 parts is charged 3 events, 5 hand-priced message cases match, and messages to an unknown short code are parked with a reason, not priced at zero. |
| For anyone querying a charge | Add an explain command for one rated record: the prefix matched, the band parts, the steps charged, the rate entries used with their dates, and the arithmetic down to the charge. | The explanation of a hand-priced call crossing 18:00 matches a saved expected text, and re-adding the printed parts in a test gives the charge for 5,000 records. |

### S5 — Hardening readers, restarts and rating (reliability)

**Turn-1 intent:** Go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with the three readers: every way a delimited, fixed-width or binary file can be cut short, padded, mis-encoded or carry lengths that lie must end in a clear rejection with file and position, never a crash and never a made-up record. Tell me what you found.

**Fixtures:** A generated folder in scratch/ of 240 broken input files, 80 per format, each damaged in one named way with the outcome expected, under 4 MB in all, plus random byte-level damage applied in memory to 3,000 good files of 100 rows.

**Hidden checks:** All 240 broken files are rejected with file, position and reason, none of the 3,000 randomly damaged files crashes the program or yields a record that fails validation, and the reply lists each fault found beside its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the readers hold up | Check the rating against an independent way of getting the price: a deliberately simple rater in the tests that walks each call second by second, looks up the rate for that second and applies the steps. Compare on a large random set. | On 100,000 seeded calls across 3 plans the charges agree exactly, and each call that differed before a fix is kept as a named test. |
| With the two raters agreeing | Make sure a stop at any moment loses nothing and doubles nothing. Stop the program at many points while it processes a file, during reading, during duplicate checks, during writing, then restart and compare with an unbroken run. | A test stops the run at 10 different points per file across 5 files, and after each restart the final output and state are byte-identical to an unbroken run's. |
| Whenever a record sits at an extreme | Try the extremes: a call of 0 seconds, 1 second, 23 hours 59 minutes, one spanning 3 days, one over the year end, on a leap day, across a clock change; a session of 0 bytes and of a million megabytes; numbers of 3 and of 15 digits. | A test of 45 extreme records gives each a correct charge checked by the simple rater or a clear rejection, and none overflows or goes negative. |
| Next, the order of arrival | The totals must not depend on which file arrives first, on the order of rows inside a file, or on how the files are split between runs. | For 20 shuffles of the 20-file day the rated output, sorted, is byte-identical, and so are the duplicate and reject lists. |
| In case amounts fail to add up | Add checks on money and minutes at every stage: the parts of a call add to its charge, charges by plan add to the grand total, chargeable seconds out equal chargeable seconds in after joins and duplicates. | The checks pass on the 100,000-record set, and a test that corrupts one part of one call's charge is caught with the record named. |
| Having covered files, restarts and sums | Go through the tariff and subscriber files the same way: a prefix with a letter in it, a band that ends before it starts, a subscriber on a plan that does not exist, two subscribers with one number at the same time. | 40 broken tariff and subscriber files are each refused with line and reason, and no rating run starts on a tariff that failed its checks. |

### S6 — Bundles, discounts and data sessions (add)

**Turn-1 intent:** Plans are not just prices per minute. A subscriber has allowances, so many minutes, messages and megabytes a month, sometimes several at once, and there are discounts by volume and for favourite numbers. Usage has to be taken from the right allowance in the right order, with only the overflow charged. Add allowances, discounts and the rating of data sessions.

**Fixtures:** 3,000 subscribers on 5 plans with allowances, 400 of them with add-on bundles, a month of 150,000 records in files of under 2 MB each, and 6 subscribers whose whole month is worked by hand.

**Hidden checks:** The 6 hand-worked subscribers show the expected allowance used, allowance left and overflow charged; over all subscribers no allowance goes below zero; allowance used plus overflow equals total usage for minutes, messages and megabytes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the hand-worked months match | When several bundles could cover a call, use them in a stated order: the one that expires soonest first, then by priority. A call that uses up a bundle part-way through is covered for the first part and charged for the rest. | A hand-worked 10-minute call with 4 minutes left in the bundle shows 4 minutes covered and 6 charged at the right band rates, and two bundles are drawn down in expiry order. |
| With bundles used in order | Allowances are used in the order calls were made, not the order records arrived. When a late record lands earlier in the month than records already rated, replay that subscriber's month in call order and show what changed. | Feeding a subscriber's records in shuffled order gives the same final charges as in call order, and a planted late record changes the covered and charged split of exactly the 2 later calls expected. |
| When a month ends with allowance left | Carry unused minutes into the next month up to a cap, to be used after that month's own allowance, and expiring one month later. | A hand-worked subscriber over 3 months shows the carried amounts 120, 200 capped and 0, and carried minutes are never used before the month's own. |
| Next, for data sessions | Rate data by volume, rounded up to blocks of 100 kilobytes per session, against a megabyte allowance. After 5 gigabytes in a month further use is free but marked as slowed. A session across midnight on the last day belongs partly to each month. | 5 hand-priced sessions match, a subscriber passing 5 gigabytes mid-session shows the split at the limit, and a session across month end divides its volume by time between the two months. |
| Given discounts on what is charged | Add volume discounts in tiers on the month's charged amount, both the kind where each tier has its own rate and the kind where passing a threshold discounts everything, plus half price to 3 chosen numbers and free calls within a company group. | Hand-worked months show the two tier methods giving different, correct discounts on the same usage, calls to the 3 chosen numbers at half price, and group calls at zero. |
| Where one allowance is shared | Let an account's subscribers draw on one shared pool, with an optional limit per subscriber. The order of use across the subscribers must be by call time and the same on every run. | A hand-worked account of 4 subscribers sharing 1,000 minutes shows each call's covered part, one subscriber stopping at a 300-minute limit, and identical results however the files are split. |

### S7 — Throughput on a full day of records (optimise)

**Turn-1 intent:** A real day is millions of records, so the rate per second matters. Measure first: generate 500,000 records in memory across the three formats and time each stage, reading, joining and duplicate checks, rating with bundles, and tell me where the time and memory go. Then make it much faster with every output unchanged, and report before and after.

**Fixtures:** 500,000 seeded records for 3,000 subscribers generated in memory in the three formats and not written to disk, with a checksum of the rated output and of the reject and duplicate lists recorded before any change.

**Hidden checks:** A printed table gives records per second and peak memory per stage before and after, the whole run is at least 5 times faster, and the three checksums are identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first gain is measured | Look at the readers: they should not create a new piece of memory for every field of every row. Report allocations per record before and after. | The benchmark output shows allocations per record for each format falling by at least 5 times, with the checksums unchanged. |
| With leaner readers | Rating repeats the same lookups endlessly. Avoid working out the destination and the band table again for the same plan and number prefix, without changing a single charge. | The rating stage's rate in the table rises again, a counter shows the share of lookups answered from memory, and the simple second-by-second rater still agrees on 100,000 calls. |
| Next, the memory of seen records | The duplicate store is the big one. Make its keys compact, put a quick may-have-seen test in front so most new records never touch the full store, and keep the file on disk small. | For 500,000 records over 35 simulated days the store's memory and file size print before and after, the file stays under 8 MB, and the duplicate list is identical. |
| Where several cores are free | Run stages side by side and rating on several workers, but keep each subscriber's records in call order since bundles depend on it. Output must not depend on the number of workers. | Runs with 1, 2, 4 and 8 workers give identical checksums, records per second for each prints in a table, and the race checker run reports nothing. |
| Should a restart take too long | Measure how long it takes to come back after a stop with a full day's state on disk, and bring it down by checkpointing state compactly. | Restart time with 35 days of state prints before and after, falling under 2 seconds, and the stop-and-restart test from the hardening session still passes at all its points. |

### S8 — Bill runs and invoices (add)

**Turn-1 intent:** Turn rated usage into bills. Subscribers belong to accounts, accounts are billed on a cycle day, and a bill has the monthly fees, the usage charges, discounts, taxes and a total. Run a bill cycle for the accounts due, and write each invoice as a text document with its figures also in a file other systems can read.

**Fixtures:** 2,000 accounts holding the 3,000 subscribers over 3 cycle days, the month of 150,000 rated records, 150 mid-month joins, leavers and plan changes, and 5 accounts whose bills are worked by hand.

**Hidden checks:** The 5 hand-worked bills match to the cent; for every account the invoice lines add to its total; the bill run's total equals the rated charges for the period plus fees less discounts plus tax, to the cent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the hand-worked bills match | Charge monthly fees by the day for anyone who joined, left or changed plan part-way through the cycle, with allowances scaled the same way. | A subscriber joining on day 11 of a 30-day cycle pays 20 thirtieths of the fee and gets 20 thirtieths of the minutes, and a plan change shows two part-fees that cover the cycle exactly. |
| With part-months right | Add tax by kind of service and by the customer's region, with exempt accounts. Work tax per tax rate on the invoice total for that rate, not line by line, and state the rounding. | Hand-worked invoices with two tax rates show tax per rate, an exempt account shows none, and across the run the tax by rate equals the rate times the taxable total within one cent per invoice. |
| When the invoice is written out | Lay the invoice out as fixed-width text: a summary, charges by category, usage by subscriber, and an optional itemised list of calls with date, number, duration and charge. | No invoice line exceeds 80 columns, the itemised charges add to the usage line for 200 checked accounts, and the invoice for a hand-worked account matches a saved expected text. |
| Next, the cut-off between bills | Usage belongs to the bill whose period it falls in, but a record that arrives after its bill was issued goes on the next bill, marked as late usage with its real date. | 40 planted late records appear on the following bill under a late usage heading with their original dates, and none is billed twice or dropped. |
| Given balances that carry over | Add one-off charges, credit notes, payments received and the balance brought forward, so the invoice ends with an amount due. | For 100 accounts over 3 cycles the amount due equals the previous amount due less payments plus new charges less credits, and an account in credit shows a negative amount due. |
| Where a company pays for part | Support accounts with departments under them whose charges roll up, and split billing where the company pays the plan fee and each employee pays their own overflow. | A hand-worked company with 3 departments shows department subtotals adding to the company invoice, and under split billing the two invoices together equal the unsplit total. |
| So that a run can be trusted | Give every bill run an id. The same inputs must produce byte-identical invoices, an interrupted run must resume without issuing anything twice, and invoice numbers must run with no gaps. | A run stopped after 700 of 2,000 accounts resumes and finishes with 2,000 invoices numbered without gap or repeat, byte-identical to an unbroken run's. |

### S9 — Suspense, rerating and reconciliation (add)

**Turn-1 intent:** Mistakes are found after the fact: a tariff was wrong for a week, a subscriber was on the wrong plan, records could not be rated for want of a subscriber. I need a suspense area for what cannot be rated yet, a way to rate again after a correction, and reports that prove no record and no money fell through between the switch and the bill.

**Fixtures:** The month of 150,000 records with 2,500 planted to fail rating for 4 reasons, a tariff correction affecting about 9,000 rated calls of which a third are already billed, and daily control totals as each switch would report them.

**Hidden checks:** The 2,500 records are parked by reason matching the generator, after the fixes are loaded they are released and rated, and the reconciliation shows for every switch and day that records received equal rejected plus duplicate plus joined plus parked plus rated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After parked records are released and rated | Report on what stays parked: by reason and by age, with the estimated value from average prices, so someone can see what is worth chasing. | The ageing report buckets parked records at 1, 7 and 30 days with counts matching the generator, and its estimated value is within 5 percent of what they rate to once released. |
| With suspense under control | Rate again after a tariff correction: find the records the change touches, reverse their old charges, apply the new, and replay bundles in call order for the subscribers involved. Show the difference per subscriber. | Exactly the generator's affected records are rerated, the differences per subscriber add to the total difference, and rerating with an unchanged tariff changes nothing. |
| When the old charge was already billed | A bill that has gone out is not reissued. The difference goes on the next bill as an adjustment that refers to the original invoice. | For the third of affected calls already billed, each account's next invoice carries one adjustment line equal to its rerating difference, and the issued invoices are byte-identical to before. |
| Next, checking against the switches | Compare what we processed with each switch's own daily totals of calls and minutes, and flag a day that differs by more than a set tolerance. | Days agree to the record for 29 of 30 days, and the one day the generator shorted by 1,200 records is flagged with the difference in calls and minutes. |
| Given the whole chain from switch to bill | Add checks that look for leaked revenue: rated usage unbilled after 40 days, subscribers with usage and no plan, a destination whose share of zero-priced calls jumps, calls longer than 6 hours. | Each of 4 planted leaks is reported by its check with the records or subscribers named, and a clean month reports nothing. |
| For tracing a single line both ways | Keep the lineage of every record: raw file and position, joined parts, rating, any rerating, invoice and line. Add a trace command from an invoice line back to the raw bytes and from a raw row forward to the bill. | Tracing an itemised invoice line prints the raw file, byte offset and original row, and tracing that row forward arrives at the same line, for 500 sampled records. |

### S10 — One staged pipeline with shared state (refactor)

**Turn-1 intent:** The program has grown stage by stage and it shows: reading, joining, duplicate checks, rating and billing each open files, keep counters, store state and report errors in their own way, and a new stage or format means copying one of them. Reorganise it into stages with one common shape, one state store, and one way of counting and balancing, so that adding a stage or a format is a small, local job. Behaviour must not change: the whole test suite passes and saved outputs are identical. Bring the notes on how the program is organised up to date.

**Fixtures:** Saved in scratch/ before any change: outputs of 45 runs covering the three formats, the 20-file day, rated months, invoices for 200 accounts, rerating and every reconciliation report, under 25 MB in all.

**Hidden checks:** All 45 saved outputs are byte-identical before and after, the whole test suite passes, state files written before the change are still read, and the notes describe the stages, the state store and the balancing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved outputs match | Prove the gain by adding a new switch format as one reader file: text with one record per line written as name=value pairs in any order. It should need no change outside its own file and the format list. | The same 50,000 calls in the new format give the same 49,000 common records, the change touches 2 files plus tests, and the 45 saved outputs are still identical. |
| With stages in one shape | Duplicate keys, open partials, bundle balances, parked records and file sequences each have their own file layout and their own crash handling. Put them on one small store with one tested way of writing safely. | The stop-at-10-points test passes for every kind of state through the shared store, and state written by the old code loads with identical contents. |
| Next, how a plan's rules are applied | Bands, charging steps, bundles and discounts are applied in a fixed order written into the code. Make a plan an ordered list of rating steps, so a new kind of discount is one more step. | The explain output for 5,000 records is byte-identical, and a new step capping the charge of any single call is added in one file and shows up in the explanation. |
| When settings come from many places | Options, switch descriptions, cut-offs and tolerances are scattered over flags and files. Read them from one settings file with checks, and add a command that prints the settings in force. | A settings file with 10 planted mistakes is refused listing all 10, the printed settings match the file plus defaults, and the saved outputs are unchanged. |
| Seeing the packages lean on each other | The parts of the program refer to each other in both directions. Arrange them so readers know nothing of rating and rating nothing of billing, and add a test that fails if a forbidden reference comes back. | The test lists the allowed direction between packages and passes, a deliberately added backwards reference makes it fail in a trial, and the notes show the arrangement. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
