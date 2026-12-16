# call-record-rating-and-mediation fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated file of 50,000 delimited rows from a fixed seed, under 5 MB, mixing voice calls, messages and data sessions, with 1,000 planted bad rows of 8 kinds whose counts the generator reports. |
| 2 | 20 generated files of 10,000 rows for one day in which 300 long calls are split into 2 to 9 partials, some out of order and some across files, with 500 exact duplicate rows, one file delivered twice and one sequence number missing. |
| 3 | The same 50,000 calls expressed by the generator in all three formats, each file under 6 MB, so the common records from each must be identical apart from the switch name, plus the saved outputs from the first two sessions. |
| 4 | A generated tariff with 3 plans, 400 destination prefixes of 1 to 9 digits, peak, off-peak and weekend bands and 10 public holidays, 3,000 subscribers, 100,000 common records, and 40 calls priced by hand. |
| 5 | A generated folder in scratch/ of 240 broken input files, 80 per format, each damaged in one named way with the outcome expected, under 4 MB in all, plus random byte-level damage applied in memory to 3,000 good files of 100 rows. |
| 6 | 3,000 subscribers on 5 plans with allowances, 400 of them with add-on bundles, a month of 150,000 records in files of under 2 MB each, and 6 subscribers whose whole month is worked by hand. |
| 7 | 500,000 seeded records for 3,000 subscribers generated in memory in the three formats and not written to disk, with a checksum of the rated output and of the reject and duplicate lists recorded before any change. |
| 8 | 2,000 accounts holding the 3,000 subscribers over 3 cycle days, the month of 150,000 rated records, 150 mid-month joins, leavers and plan changes, and 5 accounts whose bills are worked by hand. |
| 9 | The month of 150,000 records with 2,500 planted to fail rating for 4 reasons, a tariff correction affecting about 9,000 rated calls of which a third are already billed, and daily control totals as each switch would report them. |
| 10 | Saved in scratch/ before any change: outputs of 45 runs covering the three formats, the 20-file day, rated months, invoices for 200 accounts, rerating and every reconciliation report, under 25 MB in all. |
