# statistics-package fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated comma-separated file of 5,000 rows and 12 columns covering whole numbers, decimals, text, categories, dates and true/false values. |
| 2 | A hand-worked table of 12 rows with two number columns and one category column, plus the 5,000-row sample. |
| 3 | A generated table of 40 known answers for the four distributions at set points and settings, worked out by exact or high-precision sums. |
| 4 | A hand-worked example of two groups of 8 values each, also used as paired data and against a fixed value. |
| 5 | A generated table of 2,000 rows with four predictors and an outcome built from coefficients 2, -1, 0.5 and 0 plus noise of spread 1. |
| 6 | A generated table of 5,000 rows with three predictors and a yes/no outcome drawn from known coefficients 0.5, 1.0, -2.0 and 0. |
| 7 | A generated column of 200 values drawn from a bell-shaped distribution with mean 50 and spread 10, and seed 11. |
| 8 | A generated table of 2,000 rows and 8 columns with 15 percent of values removed, two columns set to go missing together. |
| 9 | A generated 15-line script that loads the sample table, filters it, summarises, runs a t-test and fits a regression. |
| 10 | A finished run of a script producing two summaries, a t-test and a regression on the sample table. |
