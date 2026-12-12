# data-pipeline-runner fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated pipeline file of 5 named steps and three made-up sales files of 1,000 rows each for three regions, with one step set up to fail on request. |
| 2 | A generated orders table of 10,000 rows with whole number, decimal, date and text columns, a customers table of 500 rows, 8 planted wrong-type values, and a generated 1,000,000-row table for timing. |
| 3 | A generated pipeline of 12 steps written in a shuffled order where each step reads files that others write, plus a generated pipeline of 2,000 steps for timing. |
| 4 | A generated 8-step pipeline over five input tables of 2,000 rows each, plus a folder of 10,000 small generated input files for timing. |
| 5 | A generated customers table of 5,000 rows with 40 planted bad rows (empty keys, repeated keys and out-of-range ages), one table missing a required column, and a 1,000,000-row table for timing. |
| 6 | A generated 6-step pipeline over three input tables of 3,000 rows each with a join and a grouping, plus 500 generated past run records for timing. |
| 7 | A generated 7-step pipeline with one step that fails its first two attempts, one step that always fails, and a helper script that kills the runner at a chosen step. |
| 8 | A generated pipeline of 24 steps in 6 independent chains of 4, each step taking a set short time, over generated tables of 2,000 rows, plus one 1,000,000-row table. |
| 9 | Generated daily sales files for 365 dates of 500 rows each, with 3 dates given a planted broken file and 10 dates already processed. |
| 10 | A generated 6-step pipeline run 100 times by script with varied inputs, including 8 failed runs and one step made slower over time, plus 5,000 generated run records for timing. |
