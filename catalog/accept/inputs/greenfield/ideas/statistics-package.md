# statistics-package — Statistics package

## Persona

Researcher who tests each change on realistic data tables and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a researcher with no statistics software on my machine, and I need a package that takes me from raw data tables to tests, regression and a report I can rerun. The hard parts are the unglamorous ones: messy files with mixed types and missing values, tail probabilities that must be accurate to many digits, regression on columns that nearly repeat each other, fits that fail to settle, and results that change because a step was done in a different order. I check everything against small cases with hand-worked answers and against simulated data where the truth is known. The product needs table import with types, summaries and grouping, distributions and random numbers, hypothesis tests, linear and logistic regression, resampling methods, missing data handling, analysis scripts that rerun, and text and chart-data reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Table import and types** (add) | I want to load a data table from a comma-separated file and have each column's type worked out: whole number, decimal, text, category, date or true/false. Generate a sample of 5,000 rows and 12 columns and print the column summary. | The column summary lists 12 columns with the type the generator intended for each and a row count of 5,000. | A generated comma-separated file of 5,000 rows and 12 columns covering whole numbers, decimals, text, categories, dates and true/false values. | See S1 | None new |
| 2 | **Summaries and grouping** (add) | I need to describe my data. Print count, mean, spread, minimum, quartiles and maximum for number columns and frequency tables for categories, and check the numbers on a small hand-worked table. | The printed count, mean, spread, minimum, quartiles and maximum and the category frequencies match the hand-worked values to six digits. | A hand-worked table of 12 rows with two number columns and one category column, plus the 5,000-row sample. | See S2 | None new |
| 3 | **Distributions and random numbers** (add) | Tests need probabilities. Add the normal, t, chi-square and F distributions with density, cumulative probability and its inverse, and check values against a table of known answers to at least eight digits. | Density, cumulative probability and inverse for all 40 cases match the table to at least eight digits, and the inverse of the cumulative returns the starting point. | A generated table of 40 known answers for the four distributions at set points and settings, worked out by exact or high-precision sums. | See S3 | None new |
| 4 | **Hypothesis tests** (add) | I want the standard tests. Add one-sample, two-sample and paired t-tests with the test value, degrees of freedom, p-value and confidence interval, checked on a small hand-worked example. | Test value, degrees of freedom, p-value and confidence interval for the three t-tests match the hand-worked figures to four decimal places. | A hand-worked example of two groups of 8 values each, also used as paired data and against a fixed value. | See S4 | None new |
| 5 | **Linear regression** (add) | I need to fit lines. Fit a linear regression of one column on several others and report coefficients, standard errors, t values, p-values, R-squared and the residual spread, checked on data simulated from known coefficients. | Fitted coefficients are within two standard errors of the known ones, the residual spread reads 1 within 5 percent, and the useless predictor's p-value is large. | A generated table of 2,000 rows with four predictors and an outcome built from coefficients 2, -1, 0.5 and 0 plus noise of spread 1. | See S5 | None new |
| 6 | **Logistic regression** (add) | Some of my outcomes are yes or no. Fit a logistic regression and report coefficients, standard errors, odds ratios with intervals and the log-likelihood, checked on data simulated from known coefficients. | Fitted coefficients are within two standard errors of the known ones, odds ratios equal the exponential of the coefficients, and the log-likelihood matches a direct sum over rows. | A generated table of 5,000 rows with three predictors and a yes/no outcome drawn from known coefficients 0.5, 1.0, -2.0 and 0. | See S6 | None new |
| 7 | **Resampling methods** (add) | I do not always trust the textbook formulas. Add bootstrap confidence intervals for any statistic of a column by resampling rows with a seed, and compare with the formula interval for a mean. | The bootstrap interval for the mean from 5,000 resamples is within 10 percent in width of the formula interval, and the same seed gives the same endpoints. | A generated column of 200 values drawn from a bell-shaped distribution with mean 50 and spread 10, and seed 11. | See S7 | None new |
| 8 | **Missing data handling** (add) | My real tables have holes. Report the pattern of missing values, which columns go missing together and how many complete rows remain, on a sample table with 15 percent of values removed. | The pattern report prints missing counts per column near 15 percent, lists the planted pair as most often missing together, and the complete-row count equals a direct count. | A generated table of 2,000 rows and 8 columns with 15 percent of values removed, two columns set to go missing together. | See S8 | None new |
| 9 | **Analysis scripts and rerun** (add) | I must be able to rerun everything. Let me write an analysis as a script file of commands, such as load, filter, summarise, test and fit, and run it start to finish with a log. | One command runs the script from start to finish, and the log has one entry per command with its result and no errors. | A generated 15-line script that loads the sample table, filters it, summarises, runs a t-test and fits a regression. | See S9 | None new |
| 10 | **Text and chart-data reports** (add) | I need output I can paste into a paper. Produce a plain-text report from a script run with properly aligned tables for summaries, tests and regressions, with sensible rounding. | The report file has tables whose columns line up at the same character positions on every row, with numbers rounded to a set number of digits and matching the unrounded results. | A finished run of a script producing two summaries, a t-test and a regression on the sample table. | See S10 | None new |

## Session plans

### S1 — Table import and types (add)

**Turn-1 intent:** I want to load a data table from a comma-separated file and have each column's type worked out: whole number, decimal, text, category, date or true/false. Generate a sample of 5,000 rows and 12 columns and print the column summary.

**Fixtures:** A generated comma-separated file of 5,000 rows and 12 columns covering whole numbers, decimals, text, categories, dates and true/false values.

**Hidden checks:** The column summary lists 12 columns with the type the generator intended for each and a row count of 5,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle quoted fields with commas and line breaks inside, other separators, a decimal comma, and files with a byte-order mark, each with a test file. | Five generated test files with quoted commas and line breaks, tabs, semicolons with a decimal comma, and a byte-order mark each load to the same table as the plain version. |
| If type guessing gets a column wrong | Report for each column why its type was chosen and which values disagree, and let me override types in a small schema file. | For a column with 3 planted odd values the report gives the reason for its type and lists those 3 values with row numbers, and a schema file override changes the type. |
| Once types can be overridden | Recognise missing values written several ways, such as empty, NA or a dash, configurable per file, and count them per column. | With empty, NA and dash set as missing markers the per-column missing counts match the numbers the generator planted. |
| Once missing values are counted | Explain bad files: rows with too many or too few fields, a repeated column name, an unreadable character, with row numbers and a choice to skip or stop. | Files with a long row, a short row, a repeated column name and a bad byte each give a message with the row number, and the skip option loads the rest with a count of rows dropped. |
| If a file with 500,000 rows is slow or heavy | Report load time and memory, store columns compactly by type, and speed it up. | Load time and memory for a generated 500,000-row file are printed before and after, both lower after, with identical column summaries. |
| If I want to keep a cleaned table | Save the table with its types to a file that reopens exactly, and write it back out as comma-separated text that reloads to the same table. | A saved table reopens with identical types and values, and the written comma-separated text reloads to a table equal to the original. |

### S2 — Summaries and grouping (add)

**Turn-1 intent:** I need to describe my data. Print count, mean, spread, minimum, quartiles and maximum for number columns and frequency tables for categories, and check the numbers on a small hand-worked table.

**Fixtures:** A hand-worked table of 12 rows with two number columns and one category column, plus the 5,000-row sample.

**Hidden checks:** The printed count, mean, spread, minimum, quartiles and maximum and the category frequencies match the hand-worked values to six digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Group by one or more category columns and summarise each group, including on 5,000 rows with 300 groups. | Grouping the 5,000 rows by a 300-value category prints 300 groups whose counts sum to 5,000 and whose weighted means equal the overall mean. |
| If quartiles differ from my hand-worked values | Offer the common quartile definitions by name, state which is the default, and show all of them on the same small example. | The named quartile definitions are each printed for an 8-value example and match hand-worked answers, with the default named in the output. |
| Once grouping works | Add filtering by conditions, sorting, new columns from formulas, and joining two tables on a key, with clear errors for unknown columns. | Filter, sort, formula and join on generated tables of 1,000 and 50 rows give row counts and probe values matching hand-worked ones, and an unknown column gives an error naming it. |
| Once tables can be reshaped | Build two-way tables of counts with row and column percentages and totals, and reshape between long and wide layouts. | A two-way count table prints row, column and grand totals that agree, percentages summing to 100, and long-to-wide-to-long reshaping returns the original table. |
| If very large and very small numbers are summed together | Use a summation method that keeps accuracy, and show mean and spread stay correct on a column built to break the simple method. | On a column mixing values near 1e16 with values near 1 the printed mean and spread match exact fraction arithmetic, while the simple method's wrong answer is shown beside them. |
| If I want relationships | Add linear and rank correlation tables across all number columns with pairwise counts, and skewness and tail-weight measures. | Correlation tables of both kinds print with pairwise counts, a planted pair reads 0.8 within 0.02, and skewness and tail weight of a generated bell-shaped column read near 0 and 3. |

### S3 — Distributions and random numbers (add)

**Turn-1 intent:** Tests need probabilities. Add the normal, t, chi-square and F distributions with density, cumulative probability and its inverse, and check values against a table of known answers to at least eight digits.

**Fixtures:** A generated table of 40 known answers for the four distributions at set points and settings, worked out by exact or high-precision sums.

**Hidden checks:** Density, cumulative probability and inverse for all 40 cases match the table to at least eight digits, and the inverse of the cumulative returns the starting point.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the binomial, count-of-rare-events, exponential, gamma, beta and uniform distributions with the same three functions. | The six added distributions pass a test of five known values each to eight digits, and cumulative values rise from 0 to 1 across each range. |
| If far-tail values lose accuracy | Compute upper tails directly rather than as one minus the lower tail, and show probabilities down to one in ten to the fortieth are still correct. | Upper-tail probabilities for the normal beyond 13 spreads and matching far points of the other three print non-zero values near 1e-40 agreeing with known answers to six digits. |
| Once tails are accurate | Add a random number generator of my own with a seed, with draws from every distribution, and check 100,000 draws from each against its expected mean, spread and cumulative curve. | For 100,000 seeded draws from each distribution the sample mean and spread are within 1 percent of expected and the largest gap from the cumulative curve is under 0.01. |
| Once random draws work | Make the generator's stream saveable and restorable, and able to give independent streams for separate tasks, with the same seed always giving the same numbers on any machine. | A saved and restored stream continues with the same next 1,000 numbers, two separate streams have correlation near zero, and the first ten numbers for seed 1 match values stored in a test. |
| If the inverse function fails to settle at extreme probabilities | Make it robust and report the round-trip error across a grid of 10,000 probabilities and settings. | Round-trip error over a grid of 10,000 probabilities and settings is printed with the largest under 1e-9 and zero failures to settle. |
| If I want to check a column against a distribution | Fit a named distribution to data, and report the fitted settings and a goodness-of-fit measure, on simulated data where the truth is known. | Fitting a gamma to 5,000 draws with known settings recovers them within 5 percent and prints a goodness-of-fit measure that does not reject, while a wrong family is rejected. |

### S4 — Hypothesis tests (add)

**Turn-1 intent:** I want the standard tests. Add one-sample, two-sample and paired t-tests with the test value, degrees of freedom, p-value and confidence interval, checked on a small hand-worked example.

**Fixtures:** A hand-worked example of two groups of 8 values each, also used as paired data and against a fixed value.

**Hidden checks:** Test value, degrees of freedom, p-value and confidence interval for the three t-tests match the hand-worked figures to four decimal places.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the version of the two-sample test that does not assume equal spread, chosen by default, with a note in the output on which was used. | The unequal-spread version runs by default with fractional degrees of freedom matching a hand-worked value, and the output line names the version used. |
| Once t-tests are right | Add the chi-square test for count tables, with an exact test for small two-by-two tables and a warning when expected counts are low. | The chi-square value for a generated 3 by 4 table matches the hand-worked one, a small 2 by 2 table gets an exact p-value equal to the enumerated answer, and low expected counts print a warning. |
| Once count tests work | Add one-way analysis of variance with follow-up pairwise comparisons adjusted for the number of comparisons. | For three generated groups of 20 the F value matches a hand-worked figure, and adjusted pairwise p-values equal the raw ones times the number of pairs, capped at 1. |
| If the data are clearly not bell-shaped | Add rank-based versions of the two-sample, paired and several-group tests, handling ties correctly, with exact p-values for small samples. | Rank tests on small tied samples give exact p-values equal to full enumeration, and the three tests' statistics match hand-worked rank sums. |
| If I am planning a study | Add power and sample size sums for t-tests and proportions, and confirm one of them by simulating 10,000 studies. | The power sum for a two-sample test with effect 0.5 and 64 per group prints about 0.80, and a 10,000-study simulation gives a rejection share within 0.015 of it. |
| If a test is given unusable data | Explain groups with one value, constant columns, a category with more than two levels where two are needed, and missing values, instead of printing a meaningless number. | Four generated unusable inputs each give a message naming the problem and the column or group, and no test value is printed. |

### S5 — Linear regression (add)

**Turn-1 intent:** I need to fit lines. Fit a linear regression of one column on several others and report coefficients, standard errors, t values, p-values, R-squared and the residual spread, checked on data simulated from known coefficients.

**Fixtures:** A generated table of 2,000 rows with four predictors and an outcome built from coefficients 2, -1, 0.5 and 0 plus noise of spread 1.

**Hidden checks:** Fitted coefficients are within two standard errors of the known ones, the residual spread reads 1 within 5 percent, and the useless predictor's p-value is large.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me write the model as a formula with category columns expanded into indicator columns, interactions and simple transforms such as log and square. | A formula with a three-level category, an interaction and a log term gives a coefficient table with the expected named columns, and fitted values match a fit on hand-built columns. |
| If two predictors nearly repeat each other | Solve the fit by a numerically stable method, report a measure of how inflated each coefficient's error is, and name exactly repeated columns that were dropped. | With two predictors correlated at 0.999 the inflation measure prints above 100 for both, and an exact copy column is named as dropped with the fit still finishing. |
| Once formulas work | Add diagnostics: residuals, leverage, influence of each row and the ten most influential rows, written to a table file. | A diagnostics table file has one row per data row, leverages sum to the number of coefficients, and a planted outlier tops the list of ten most influential rows. |
| Once diagnostics are written | Add predictions for new rows with confidence and prediction intervals, and a comparison of two nested models by an F test. | Predictions for 10 new rows print with prediction intervals wider than confidence intervals, and the nested F test matches a hand-worked value from the two residual sums. |
| If the residual spread is uneven | Offer standard errors that stay valid under uneven spread, and weighted fits, and show the difference on data built with uneven spread. | On data with spread growing with a predictor the robust standard errors differ from the plain ones by over 20 percent, and the weighted fit's coefficients are closer to the truth. |
| If the table has 200,000 rows and 40 predictors | Report the fit time, speed it up, and keep coefficients matching the slow method to ten digits. | Fit time for 200,000 rows and 40 predictors is printed before and after, and coefficients from the fast and slow methods agree to ten digits. |

### S6 — Logistic regression (add)

**Turn-1 intent:** Some of my outcomes are yes or no. Fit a logistic regression and report coefficients, standard errors, odds ratios with intervals and the log-likelihood, checked on data simulated from known coefficients.

**Fixtures:** A generated table of 5,000 rows with three predictors and a yes/no outcome drawn from known coefficients 0.5, 1.0, -2.0 and 0.

**Hidden checks:** Fitted coefficients are within two standard errors of the known ones, odds ratios equal the exponential of the coefficients, and the log-likelihood matches a direct sum over rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report how the fit converged, step by step, and add fit measures: deviance, an information criterion and a likelihood test against the empty model. | A step-by-step log shows the log-likelihood rising each step until the change is tiny, and deviance, the information criterion and the likelihood test match hand sums from the two log-likelihoods. |
| If a predictor separates the outcomes perfectly and the fit runs away | Detect it, name the predictor, stop cleanly, and offer a lightly penalised fit that gives finite answers. | On data with a planted perfectly separating predictor the fit stops with a message naming it, and the penalised fit returns finite coefficients and standard errors. |
| Once fitting is robust | Add predicted probabilities, a classification table at a chosen cut-off, and the area under the curve of true-positive against false-positive rate, with the curve points written to a table. | The classification table at cut-off 0.5 sums to the row count, the area under the curve matches a direct pair-counting sum to six digits, and the curve points are written to a table. |
| Once predictions work | Check calibration by grouping predictions into tenths and comparing predicted with observed rates. | The calibration table has ten rows whose counts sum to the row count, with predicted and observed rates within 0.03 of each other on the simulated data. |
| If the outcome is a count rather than yes or no | Add regression for counts with an exposure term, using the same fitting machinery, checked on simulated data. | A count regression with an exposure term on 5,000 simulated rows recovers the known coefficients within two standard errors. |
| If the outcome column is not two-valued or has missing values | Explain what was found and what is needed, and state how many rows were dropped and why. | A three-valued outcome is refused with the values found listed, and with missing outcomes the output states the number of rows dropped and why. |

### S7 — Resampling methods (add)

**Turn-1 intent:** I do not always trust the textbook formulas. Add bootstrap confidence intervals for any statistic of a column by resampling rows with a seed, and compare with the formula interval for a mean.

**Fixtures:** A generated column of 200 values drawn from a bell-shaped distribution with mean 50 and spread 10, and seed 11.

**Hidden checks:** The bootstrap interval for the mean from 5,000 resamples is within 10 percent in width of the formula interval, and the same seed gives the same endpoints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the better-corrected kinds of bootstrap interval as well as the simple percentile one, and compare their coverage over 1,000 simulated datasets. | Coverage of each interval kind over 1,000 simulated skewed datasets is printed, with the corrected kinds closer to 95 percent than the simple percentile one. |
| Once several interval kinds exist | Add permutation tests for a difference between two groups and for a correlation, with exact enumeration when the sample is small. | For two groups of 5 the permutation test enumerates all 252 splits and matches a hand count, and larger samples give a seeded p-value near the t-test's. |
| Once permutation tests work | Bootstrap whole regression fits, giving intervals for every coefficient, both by resampling rows and by resampling residuals. | Both ways of bootstrapping a regression print an interval for every coefficient, and on well-behaved simulated data the intervals are within 15 percent of the formula ones. |
| If 10,000 resamples of a regression are slow | Report the time, run resamples side by side on several processor cores, and keep results identical for a given seed whatever the number of cores. | Time for 10,000 regression resamples is printed at 1 and 4 cores, and the interval endpoints are identical at 1, 2 and 4 cores for the same seed. |
| If rows are grouped, such as several rows per person | Resample whole groups rather than rows, and show the interval widens appropriately on clustered simulated data. | On simulated data with 50 groups of 10 strongly linked rows the group-resampled interval is at least twice as wide as the row-resampled one. |
| If a resample produces an unusable sample | Count and report resamples where the statistic could not be computed, such as a group left empty, and state how they were treated. | On a small table with a rare group the output counts resamples where the statistic could not be worked out and states how they were treated. |

### S8 — Missing data handling (add)

**Turn-1 intent:** My real tables have holes. Report the pattern of missing values, which columns go missing together and how many complete rows remain, on a sample table with 15 percent of values removed.

**Fixtures:** A generated table of 2,000 rows and 8 columns with 15 percent of values removed, two columns set to go missing together.

**Hidden checks:** The pattern report prints missing counts per column near 15 percent, lists the planted pair as most often missing together, and the complete-row count equals a direct count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make every earlier analysis state how it treated missing values and how many rows it used, with a choice between complete rows and pairwise use where that makes sense. | Summary, correlation, t-test and regression outputs each carry a line stating the missing-value rule and rows used, and the two rules give the expected different row counts. |
| Once analyses report rows used | Add simple filling methods, such as the mean, median, most common value or a group mean, and show how each distorts spread and correlation. | After each filling method a table shows the column's spread and its correlation with another column before and after, with mean filling lowering both. |
| If simple filling understates uncertainty | Add multiple imputation: fill several times with random draws from fitted models, analyse each, and combine the results with the proper rules for standard errors. | Multiple imputation with 20 fills prints a combined estimate and standard error equal to a hand application of the combining rules to the 20 results. |
| Once multiple imputation runs | Verify it on simulated data where values are removed depending on another column, comparing complete-row, mean-fill and multiple-imputation estimates with the truth. | On simulated data with a known mean of 100 and removal depending on another column, the multiple-imputation estimate is closest to 100 and all three estimates are printed. |
| If the filling models fail to settle or a column is nearly all missing | Report it per column, drop or flag such columns by a rule I set, and never fill silently. | A column 98 percent missing and a filling model that fails to settle are each reported by column name, handled by the set rule, and shown as not filled. |
| If I want to know whether missingness is random | Test whether rows with a value missing differ on other columns from rows without, and report it per column. | For a column removed depending on another the test reports a small p-value against that column, and for one removed at random it reports large p-values. |

### S9 — Analysis scripts and rerun (add)

**Turn-1 intent:** I must be able to rerun everything. Let me write an analysis as a script file of commands, such as load, filter, summarise, test and fit, and run it start to finish with a log.

**Fixtures:** A generated 15-line script that loads the sample table, filters it, summarises, runs a t-test and fits a regression.

**Hidden checks:** One command runs the script from start to finish, and the log has one entry per command with its result and no errors.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add named tables and results that later commands can refer to, and loops over a list of columns or groups. | A script that names two tables and one result and loops over six columns produces six summaries, and later commands using the names succeed. |
| If a script has a mistake | Check the whole script before running, and report the line, the problem and a suggestion, for unknown commands, unknown columns and wrong argument kinds. | A script with five planted mistakes produces five messages with line, problem and suggestion, and nothing is run. |
| Once scripts are checked first | Record the seed, the input file fingerprints and the package version in the log, and show two runs give byte-identical output. | The log records seed, input fingerprints and package version, and the outputs of two runs have identical checksums. |
| Once runs are repeatable | Skip steps whose inputs and settings have not changed, and show that editing the last step of a long script reruns only that step. | After editing only the last step of a 20-step script, the log shows 19 steps skipped and 1 run, with the same final output as a full run. |
| If I want to type commands one at a time | Add an interactive prompt that accepts the same commands, keeps a history, and can save the session as a script. | A scripted session fed through standard input runs four commands, the history command lists them, and the saved script reruns to the same output. |
| If a step fails midway | Stop with a clear message, keep the results so far, and let me resume from the failed step after fixing the script. | A script failing at step 7 of 10 stops naming the step, results of steps 1 to 6 remain on disk, and after the fix a resume runs only steps 7 to 10. |

### S10 — Text and chart-data reports (add)

**Turn-1 intent:** I need output I can paste into a paper. Produce a plain-text report from a script run with properly aligned tables for summaries, tests and regressions, with sensible rounding.

**Fixtures:** A finished run of a script producing two summaries, a t-test and a regression on the sample table.

**Hidden checks:** The report file has tables whose columns line up at the same character positions on every row, with numbers rounded to a set number of digits and matching the unrounded results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write every table as a comma-separated file too, and every result as a structured data file the package can read back. | A comma-separated file per table and a structured data file per result are written, and reading the data files back and printing the report gives the same text. |
| Once tables are saved | Write the data behind standard charts as table files: histogram bins, box-plot figures, scatter points with fitted line and bands, and residual plots. | Chart-data files are written for the four chart kinds, histogram bin counts sum to the row count, and box-plot figures match the summary quartiles. |
| Once chart data is written | Add rough text charts in the report itself, such as a histogram and a scatter made of characters, with the axis ranges printed. | The report contains a character histogram whose bar lengths are in proportion to the bin counts and a character scatter, each with its axis ranges printed. |
| If rounding hides or exaggerates results | Apply consistent rules, such as p-values shown to three places with very small ones as a bound and estimates to a set number of significant digits, configurable in one place. | P-values print to three places with tiny ones as below 0.001, estimates to the set significant digits, and changing the one setting changes every table. |
| If I rerun after the data changes | Compare the new report with the previous one and list every number that changed and by how much. | After changing 10 data rows the comparison lists each changed number with old value, new value and difference, and an unchanged rerun lists none. |
| If the report is long | Add a contents list, numbered tables, a methods section generated from the commands used, and a list of warnings raised during the run. | The long report starts with a contents list matching the numbered tables, and includes a methods section naming each command used and a list of the warnings raised. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
