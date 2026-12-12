# data-pipeline-runner fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated pipeline file of 5 named steps and three made-up sales files of 1,000 rows each for three regions, with one step set up to fail on request. |
| 2 | samples/nyc-taxi/: about 200,000 real yellow taxi trip rows from one month, as a comma-separated file with whole number, decimal, date-and-time and text columns. Plus a generated orders table of 10,000 rows with the same four kinds of column, a customers table of 500 rows, 8 planted wrong-type values, and a generated 1,000,000-row table for timing. |
| 3 | A generated pipeline of 12 steps written in a shuffled order where each step reads files that others write, over five input tables of 2,000 rows each; plus a generated pipeline of 2,000 steps and a folder of 10,000 small generated input files kept for timing later. |
| 4 | samples/nyc-taxi/: the real trip rows, which include trips with zero distance, negative fares, empty passenger counts and pickup times outside the month. Plus a generated customers table of 5,000 rows with 40 planted bad rows (empty keys, repeated keys and out-of-range ages), one table missing a required column, and a 1,000,000-row table for timing. |
| 5 | samples/nyc-taxi/: the real trip rows, used whole and with damage applied by script (cut off mid-row, a quote left open, fields dropped from 100 rows). Plus a generated set of 50 malformed tables and 20 malformed pipeline files, each with one named fault. |
| 6 | A generated 7-step pipeline with one step that fails its first two attempts, one step that always fails, and a helper script that kills the runner at a chosen step; plus a generated pipeline of 24 steps in 6 independent chains of 4, each step taking a set short time, over generated tables of 2,000 rows. |
| 7 | samples/nyc-taxi/: the real trip rows, for a true-to-life mix of column types and value lengths. Plus the generated 1,000,000-row table, the generated pipeline of 2,000 steps and the folder of 10,000 small generated input files. |
| 8 | samples/nyc-taxi/: the real trip rows also split into one file per pickup date, with the stray dates outside the month kept as their own small files. Plus generated daily sales files for 365 dates of 500 rows each, with 3 dates given a planted broken file and 10 dates already processed. |
| 9 | A saved set of 40 scripted runs over generated tables (plain, changed input, failing step, retry, resume, parallel, quarantine and a 14-day backfill), each with its printed summary, exit code and output fingerprints saved before the tidy-up, with clock times and durations masked. |
| 10 | A generated 6-step pipeline over three input tables of 3,000 rows each with a join and a grouping, run 100 times by script with varied inputs, including 8 failed runs and one step made slower over time. |
