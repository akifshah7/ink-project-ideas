# statistics-package fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated comma-separated file of 5,000 rows and 12 columns covering whole numbers, decimals, text, categories, dates and true/false values. |
| 2 | A hand-worked table of 12 rows with two number columns and one category column, plus the 5,000-row sample. Plus samples/nist-strd/univariate/: the real univariate summary reference sets as published, each a text file with a descriptive header, the certified mean, standard deviation and lag-one autocorrelation, and then the data. |
| 3 | A generated table of 40 known answers for the four distributions at set points and settings, worked out by exact or high-precision sums, and a hand-worked example of two groups of 8 values each, also used as paired data and against a fixed value. Plus samples/nist-strd/anova/: the real one-way analysis of variance reference sets with their certified sums of squares, F value and residual standard deviation, for the follow-up on real data. |
| 4 | A generated table of 2,000 rows with four predictors and an outcome built from coefficients 2, -1, 0.5 and 0 plus noise of spread 1, and a generated table of 5,000 rows with three predictors and a yes/no outcome drawn from known coefficients 0.5, 1.0, -2.0 and 0. Plus samples/nist-strd/regression/: the real linear regression reference sets, Longley and Filip among them, with certified coefficients, standard errors, residual standard deviation and R-squared. |
| 5 | samples/nist-strd/: all the staged real reference sets (univariate, analysis of variance and linear regression) with their certified values. Plus a generated table of 200 far-tail and extreme-setting probabilities with high-precision known answers, and a generated folder of damaged data files for the follow-ups. |
| 6 | A generated column of 200 values drawn from a bell-shaped distribution with mean 50 and spread 10, and seed 11. |
| 7 | A generated 500,000-row, 12-column file, a generated table of 200,000 rows with 40 predictors and a seeded 10,000-resample regression bootstrap, with the column summaries, coefficients and interval endpoints stored before any change. |
| 8 | A generated table of 2,000 rows and 8 columns with 15 percent of values removed, two columns set to go missing together. |
| 9 | A generated set of 40 saved command runs covering import, summaries, every test, both regressions, resampling and missing-data handling, each with its printed output stored before the tidy-up; five of the runs use reference sets from samples/nist-strd/. |
| 10 | A generated 15-line script that loads the sample table, filters it, produces two summaries, runs a t-test and fits a regression. |
