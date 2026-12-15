# statistics-package — Statistics package

## Persona

Researcher who wants each change proven on realistic data tables and on reference datasets with certified results, with the numbers written out in the reply.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The folder starts with pyproject.toml, src/main.py and a tests/ folder of unittest cases for a command called `statpack`; its first smoke check works out the mean and standard deviation of the numbers 1 to 5 and prints 3 and 1.5811. Use only the Python standard library, with no outside packages and no network. `samples/nist-strd/` already holds real reference datasets with certified results, staged before the first session; generated tables and outputs go in `scratch/`, which is not kept in the repository.

## Product thinking

I am a researcher with no statistics software on my machine, and I need a package that takes me from raw data tables to tests, regression and a report I can rerun. The hard parts are the unglamorous ones: messy files with mixed types and missing values, tail probabilities that must be accurate to many digits, regression on columns that nearly repeat each other, fits that fail to settle, and results that change because a step was done in a different order. I check everything against small cases with hand-worked answers against simulated data where the truth is known, and against published reference datasets with certified results. The product needs table import with types, summaries and grouping, distributions and random numbers, hypothesis tests, linear and logistic regression, resampling methods, missing data handling, analysis scripts that rerun, and text and chart-data reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Table import and types** (add) | This project is a statistics package in Python called statpack that goes from raw data tables to tests, regression and a report that can be rerun. First, I want to load a data table from a comma-separated file and have each column's type worked out: whole number, decimal, text, category, date or true/false. Generate a sample of 5,000 rows and 12 columns and print the column summary. | The column summary lists 12 columns with the type the generator intended for each and a row count of 5,000. | A generated comma-separated file of 5,000 rows and 12 columns covering whole numbers, decimals, text, categories, dates and true/false values. | See S1 | None new |
| 2 | **Summaries and grouping** (add) | I need to describe my data. Print count, mean, spread, minimum, quartiles and maximum for number columns and frequency tables for categories, and check the numbers on a small hand-worked table. | The printed count, mean, spread, minimum, quartiles and maximum and the category frequencies match the hand-worked values to six digits. | A hand-worked table of 12 rows with two number columns and one category column, plus the 5,000-row sample. Plus samples/nist-strd/univariate/: the real univariate summary reference sets as published, each a text file with a descriptive header, the certified mean, standard deviation and lag-one autocorrelation, and then the data. | See S2 | None new |
| 3 | **Distributions and hypothesis tests** (add) | Tests need probabilities. Add the normal, t, chi-square and F distributions with density, cumulative probability and its inverse, and check values against a table of known answers to at least eight digits. Then add one-sample, two-sample and paired t-tests with the test value, degrees of freedom, p-value and confidence interval, checked on a small hand-worked example. | Density, cumulative probability and inverse for all 40 cases match the table to at least eight digits with the inverse returning the starting point, and the test value, degrees of freedom, p-value and confidence interval for the three t-tests match the hand-worked figures to four decimal places. | A generated table of 40 known answers for the four distributions at set points and settings, worked out by exact or high-precision sums, and a hand-worked example of two groups of 8 values each, also used as paired data and against a fixed value. Plus samples/nist-strd/anova/: the real one-way analysis of variance reference sets with their certified sums of squares, F value and residual standard deviation, for the follow-up on real data. | See S3 | None new |
| 4 | **Linear and logistic regression** (add) | I need to fit lines, and some of my outcomes are yes or no. Fit a linear regression of one column on several others and report coefficients, standard errors, t values, p-values, R-squared and the residual spread. Then fit a logistic regression and report coefficients, standard errors, odds ratios with intervals and the log-likelihood. Check both on data simulated from known coefficients. | Fitted coefficients of both models are within two standard errors of the known ones, the linear residual spread reads 1 within 5 percent with a large p-value for the useless predictor, odds ratios equal the exponential of the coefficients, and the log-likelihood matches a direct sum over rows. | A generated table of 2,000 rows with four predictors and an outcome built from coefficients 2, -1, 0.5 and 0 plus noise of spread 1, and a generated table of 5,000 rows with three predictors and a yes/no outcome drawn from known coefficients 0.5, 1.0, -2.0 and 0. Plus samples/nist-strd/regression/: the real linear regression reference sets, Longley and Filip among them, with certified coefficients, standard errors, residual standard deviation and R-squared. | See S4 | None new |
| 5 | **Hardening the numbers and the file reader** (reliability) | Before I build more on top I want a hardening round. Go looking for faults yourself, starting with accuracy: run every summary, analysis of variance and regression against all the certified reference sets in samples/nist-strd/ and the distributions against far-tail probabilities with known answers, find every place where digits are lost, and fix it. Add a test for each fault that would have caught it, and tell me what you found. | One command prints the digits of agreement for every certified value in every staged set with none below the limit stated for its difficulty level, upper-tail probabilities near 1e-40 agree with the known answers to six digits, and the reply lists each fault found with the name of its new test. | samples/nist-strd/: all the staged real reference sets (univariate, analysis of variance and linear regression) with their certified values. Plus a generated table of 200 far-tail and extreme-setting probabilities with high-precision known answers, and a generated folder of damaged data files for the follow-ups. | See S5 | None new |
| 6 | **Resampling methods** (add) | I do not always trust the textbook formulas. Add bootstrap confidence intervals for any statistic of a column by resampling rows with a seed, and compare with the formula interval for a mean. | The bootstrap interval for the mean from 5,000 resamples is within 10 percent in width of the formula interval, and the same seed gives the same endpoints. | A generated column of 200 values drawn from a bell-shaped distribution with mean 50 and spread 10, and seed 11. | See S6 | None new |
| 7 | **Speed pass on large tables and resampling** (optimise) | Large tables and resampling have become slow. Measure first: time loading a 500,000-row file, a regression on 200,000 rows with 40 predictors and 10,000 bootstrap resamples of a regression, with peak memory for each, and tell me where the time goes. Then make the slowest part faster and report the before and after numbers with the results unchanged. | The reply says where the time and memory went, prints before and after times with the after figures lower, and the column summaries, the coefficients to ten digits and the interval endpoints for the seed are identical to the stored ones. | A generated 500,000-row, 12-column file, a generated table of 200,000 rows with 40 predictors and a seeded 10,000-resample regression bootstrap, with the column summaries, coefficients and interval endpoints stored before any change. | See S7 | None new |
| 8 | **Missing data handling** (add) | My real tables have holes. Report the pattern of missing values, which columns go missing together and how many complete rows remain, on a sample table with 15 percent of values removed. | The pattern report prints missing counts per column near 15 percent, lists the planted pair as most often missing together, and the complete-row count equals a direct count. | A generated table of 2,000 rows and 8 columns with 15 percent of values removed, two columns set to go missing together. | See S8 | None new |
| 9 | **Results as records instead of printed text** (refactor) | Every analysis prints its output straight from the code that works it out, each with its own layout, its own rounding and its own way of saying which rows were used, and tables are passed around under whatever name a command happened to pick. Next I want scripts that refer to earlier results and reports that lay everything out the same way, which this would make hard. Tidy it so every analysis returns a result record with named values and printing is a separate layer that takes any record. Behaviour must not change: the whole test suite passes and saved runs print identical text. Bring the notes on how the package is organised up to date. | All 40 saved runs print byte-identical output before and after, the full test suite passes, and the organisation notes list each kind of result record with its named values. | A generated set of 40 saved command runs covering import, summaries, every test, both regressions, resampling and missing-data handling, each with its printed output stored before the tidy-up; five of the runs use reference sets from samples/nist-strd/. | See S9 | None new |
| 10 | **Analysis scripts and reports** (add) | I must be able to rerun everything and paste the output into a paper. Let me write an analysis as a script file of commands, such as load, filter, summarise, test and fit, and run it start to finish with a log. Then produce a plain-text report from the run with properly aligned tables for summaries, tests and regressions, with sensible rounding. | One command runs the script from start to finish with one log entry per command and no errors, and the report file has tables whose columns line up at the same character positions on every row, with numbers rounded to a set number of digits and matching the unrounded results. | A generated 15-line script that loads the sample table, filters it, produces two summaries, runs a t-test and fits a regression. | See S10 | None new |

## Session plans

### S1 — Table import and types (add)

**Turn-1 intent:** This project is a statistics package in Python called statpack that goes from raw data tables to tests, regression and a report that can be rerun. First, I want to load a data table from a comma-separated file and have each column's type worked out: whole number, decimal, text, category, date or true/false. Generate a sample of 5,000 rows and 12 columns and print the column summary.

**Fixtures:** A generated comma-separated file of 5,000 rows and 12 columns covering whole numbers, decimals, text, categories, dates and true/false values.

**Hidden checks:** The column summary lists 12 columns with the type the generator intended for each and a row count of 5,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Handle quoted fields with commas and line breaks inside, other separators, a decimal comma, and files with a byte-order mark, each with a test file. | Five generated test files with quoted commas and line breaks, tabs, semicolons with a decimal comma, and a byte-order mark each load to the same table as the plain version. |
| Should type guessing get a column wrong | Report for each column why its type was chosen and which values disagree, and let me override types in a small schema file. | For a column with 3 planted odd values the report gives the reason for its type and lists those 3 values with row numbers, and a schema file override changes the type. |
| Now that types can be overridden | Recognise missing values written several ways, such as empty, NA or a dash, configurable per file, and count them per column. | With empty, NA and dash set as missing markers the per-column missing counts match the numbers the generator planted. |
| With missing values counted | Explain bad files: rows with too many or too few fields, a repeated column name, an unreadable character, with row numbers and a choice to skip or stop. | Files with a long row, a short row, a repeated column name and a bad byte each give a message with the row number, and the skip option loads the rest with a count of rows dropped. |
| For a file of 500,000 rows that is slow or heavy | Report load time and memory, store columns compactly by type, and speed it up. | Load time and memory for a generated 500,000-row file are printed before and after, both lower after, with identical column summaries. |
| When I want to keep a cleaned table | Save the table with its types to a file that reopens exactly, and write it back out as comma-separated text that reloads to the same table. | A saved table reopens with identical types and values, and the written comma-separated text reloads to a table equal to the original. |

### S2 — Summaries and grouping (add)

**Turn-1 intent:** I need to describe my data. Print count, mean, spread, minimum, quartiles and maximum for number columns and frequency tables for categories, and check the numbers on a small hand-worked table.

**Fixtures:** A hand-worked table of 12 rows with two number columns and one category column, plus the 5,000-row sample. Plus samples/nist-strd/univariate/: the real univariate summary reference sets as published, each a text file with a descriptive header, the certified mean, standard deviation and lag-one autocorrelation, and then the data.

**Hidden checks:** The printed count, mean, spread, minimum, quartiles and maximum and the category frequencies match the hand-worked values to six digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given summaries that match the hand-worked table | Group by one or more category columns and summarise each group, including on 5,000 rows with 300 groups. | Grouping the 5,000 rows by a 300-value category prints 300 groups whose counts sum to 5,000 and whose weighted means equal the overall mean. |
| Where quartiles differ from my hand-worked values | Offer the common quartile definitions by name, state which is the default, and show all of them on the same small example. | The named quartile definitions are each printed for an 8-value example and match hand-worked answers, with the default named in the output. |
| As soon as grouping works | Add filtering by conditions, sorting, new columns from formulas, and joining two tables on a key, with clear errors for unknown columns. | Filter, sort, formula and join on generated tables of 1,000 and 50 rows give row counts and probe values matching hand-worked ones, and an unknown column gives an error naming it. |
| In case very large and very small numbers are summed together | Use a summation method that keeps accuracy, and show mean and spread stay correct on a column built to break the simple method. | On a column mixing values near 1e16 with values near 1 the printed mean and spread match exact fraction arithmetic, while the simple method's wrong answer is shown beside them. |
| For the certified reference sets in samples/nist-strd/univariate/ | Try the summaries on the real reference files: load each univariate set, skipping its descriptive header and reading the certified values out of it, add lag-one autocorrelation to the summaries, and report how many digits of the certified mean, standard deviation and autocorrelation the package reproduces. | A table prints, for every staged univariate set, the number of agreeing digits against the certified mean, standard deviation and lag-one autocorrelation, with at least nine digits on every set, and the row count loaded equals the number of observations stated in each file's header. |
| Whenever I want relationships | Add linear and rank correlation tables across all number columns with pairwise counts, and skewness and tail-weight measures. | Correlation tables of both kinds print with pairwise counts, a planted pair reads 0.8 within 0.02, and skewness and tail weight of a generated bell-shaped column read near 0 and 3. |

### S3 — Distributions and hypothesis tests (add)

**Turn-1 intent:** Tests need probabilities. Add the normal, t, chi-square and F distributions with density, cumulative probability and its inverse, and check values against a table of known answers to at least eight digits. Then add one-sample, two-sample and paired t-tests with the test value, degrees of freedom, p-value and confidence interval, checked on a small hand-worked example.

**Fixtures:** A generated table of 40 known answers for the four distributions at set points and settings, worked out by exact or high-precision sums, and a hand-worked example of two groups of 8 values each, also used as paired data and against a fixed value. Plus samples/nist-strd/anova/: the real one-way analysis of variance reference sets with their certified sums of squares, F value and residual standard deviation, for the follow-up on real data.

**Hidden checks:** Density, cumulative probability and inverse for all 40 cases match the table to at least eight digits with the inverse returning the starting point, and the test value, degrees of freedom, p-value and confidence interval for the three t-tests match the hand-worked figures to four decimal places.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add the binomial, count-of-rare-events, exponential, gamma, beta and uniform distributions with the same three functions. | The six added distributions pass a test of five known values each to eight digits, and cumulative values rise from 0 to 1 across each range. |
| With the added distributions matching their known values | Add a random number generator of my own with a seed, with draws from every distribution, and check 100,000 draws from each against its expected mean, spread and cumulative curve. | For 100,000 seeded draws from each distribution the sample mean and spread are within 1 percent of expected and the largest gap from the cumulative curve is under 0.01. |
| Unless both groups are known to have equal spread | Add the version of the two-sample test that does not assume equal spread, chosen by default, with a note in the output on which was used. | The unequal-spread version runs by default with fractional degrees of freedom matching a hand-worked value, and the output line names the version used. |
| Now that t-tests are right | Add the chi-square test for count tables, with an exact test for small two-by-two tables and a warning when expected counts are low. | The chi-square value for a generated 3 by 4 table matches the hand-worked one, a small 2 by 2 table gets an exact p-value equal to the enumerated answer, and low expected counts print a warning. |
| Following correct count tests | Add one-way analysis of variance with follow-up pairwise comparisons adjusted for the number of comparisons. | For three generated groups of 20 the F value matches a hand-worked figure, and adjusted pairwise p-values equal the raw ones times the number of pairs, capped at 1. |
| For the certified sets in samples/nist-strd/anova/ | Run the analysis of variance on the real reference sets, which are built to break careless arithmetic with long runs of leading digits that never change, and report the digits of agreement with the certified between and within sums of squares, F value and residual standard deviation. | A table prints agreeing digits per staged set for the certified sums of squares, F value and residual standard deviation, with at least eight digits on the lower and average difficulty sets, the figure reached on the higher difficulty sets stated with the reason for any shortfall, and degrees of freedom equal to the certified ones exactly. |

### S4 — Linear and logistic regression (add)

**Turn-1 intent:** I need to fit lines, and some of my outcomes are yes or no. Fit a linear regression of one column on several others and report coefficients, standard errors, t values, p-values, R-squared and the residual spread. Then fit a logistic regression and report coefficients, standard errors, odds ratios with intervals and the log-likelihood. Check both on data simulated from known coefficients.

**Fixtures:** A generated table of 2,000 rows with four predictors and an outcome built from coefficients 2, -1, 0.5 and 0 plus noise of spread 1, and a generated table of 5,000 rows with three predictors and a yes/no outcome drawn from known coefficients 0.5, 1.0, -2.0 and 0. Plus samples/nist-strd/regression/: the real linear regression reference sets, Longley and Filip among them, with certified coefficients, standard errors, residual standard deviation and R-squared.

**Hidden checks:** Fitted coefficients of both models are within two standard errors of the known ones, the linear residual spread reads 1 within 5 percent with a large p-value for the useless predictor, odds ratios equal the exponential of the coefficients, and the log-likelihood matches a direct sum over rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Let me write the model as a formula with category columns expanded into indicator columns, interactions and simple transforms such as log and square. | A formula with a three-level category, an interaction and a log term gives a coefficient table with the expected named columns, and fitted values match a fit on hand-built columns. |
| Where two predictors nearly repeat each other | Solve the fit by a numerically stable method, report a measure of how inflated each coefficient's error is, and name exactly repeated columns that were dropped. | With two predictors correlated at 0.999 the inflation measure prints above 100 for both, and an exact copy column is named as dropped with the fit still finishing. |
| With formulas working | Add diagnostics: residuals, leverage, influence of each row and the ten most influential rows, written to a table file. | A diagnostics table file has one row per data row, leverages sum to the number of coefficients, and a planted outlier tops the list of ten most influential rows. |
| For the certified sets in samples/nist-strd/regression/ | Fit the real reference problems, including the Longley set whose predictors nearly repeat each other and the Filip set that needs a tenth-degree polynomial, and report the digits of agreement with the certified coefficients, standard errors, residual standard deviation and R-squared. | A table prints, per staged set, the smallest number of agreeing digits across the certified coefficients and across the standard errors, at least seven on the lower and average difficulty sets, with the figures reached on the higher difficulty ones, Longley and Filip included, printed alongside what was done to reach them. |
| Now that the yes/no fit recovers its coefficients | Report how the fit converged, step by step, and add fit measures: deviance, an information criterion and a likelihood test against the empty model. | A step-by-step log shows the log-likelihood rising each step until the change is tiny, and deviance, the information criterion and the likelihood test match hand sums from the two log-likelihoods. |
| Should a predictor separate the outcomes perfectly and the fit run away | Detect it, name the predictor, stop cleanly, and offer a lightly penalised fit that gives finite answers. | On data with a planted perfectly separating predictor the fit stops with a message naming it, and the penalised fit returns finite coefficients and standard errors. |

### S5 — Hardening the numbers and the file reader (reliability)

**Turn-1 intent:** Before I build more on top I want a hardening round. Go looking for faults yourself, starting with accuracy: run every summary, analysis of variance and regression against all the certified reference sets in samples/nist-strd/ and the distributions against far-tail probabilities with known answers, find every place where digits are lost, and fix it. Add a test for each fault that would have caught it, and tell me what you found.

**Fixtures:** samples/nist-strd/: all the staged real reference sets (univariate, analysis of variance and linear regression) with their certified values. Plus a generated table of 200 far-tail and extreme-setting probabilities with high-precision known answers, and a generated folder of damaged data files for the follow-ups.

**Hidden checks:** One command prints the digits of agreement for every certified value in every staged set with none below the limit stated for its difficulty level, upper-tail probabilities near 1e-40 agree with the known answers to six digits, and the reply lists each fault found with the name of its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the certified sets and far tails are within their limits | Harden the inverse functions: run every distribution's inverse over a grid of 10,000 probabilities and settings, including probabilities within 1e-300 of zero and within 1e-16 of one and very large and very small degrees of freedom. Fix every case that fails to settle or loses digits. | Round-trip error over the grid of 10,000 probabilities and settings is printed with the largest under 1e-9 and zero failures to settle. |
| With probabilities sound | Go through every way a data file can be wrong: ragged rows, a repeated column name, an unreadable byte, a quote never closed, a file cut off mid-row, a header block of unexpected length like those in the reference files, a column that changes type halfway down. Each gives a clear message with the row and never a half-loaded table. | A generated folder of at least 100 damaged files each produces a message naming the row and the fault with a non-zero exit, none crashes, and the skip option reports exactly the planted number of dropped rows. |
| Since results must not depend on the order of things | Shuffle the rows, reorder the columns, reorder the predictors in a formula and rescale a column by a million, then rerun summaries, tests and fits on 50 seeded tables. Anything that should stay the same must stay the same to ten digits; find where it does not and fix it. | A table over 50 seeded tables shows the largest change in each result after shuffling and reordering below 1e-10 relative, and rescaled columns give coefficients scaled by exactly the expected factor to ten digits. |
| For inputs no test or fit can use | Feed every analysis its hopeless cases: a group with one value, a constant column, an outcome that is all yes, more predictors than rows, a perfect fit with zero residual, a column that is entirely missing. Each must explain the problem and name the column or group instead of printing a meaningless number. | Tests for at least 20 unusable inputs each give a message naming the problem and the column or group, and no test value, coefficient or not-a-number is printed. |
| Where an independent way of working out the answer exists | Compare with it: enumerate exact p-values for small samples, solve small regressions in exact fractions, and sum small-sample likelihoods directly, on 500 seeded cases written separately from the main code. Fix every disagreement. | The comparison over 500 seeded small cases prints the largest difference between the package and the exact answers for p-values, coefficients and log-likelihoods, each under 1e-9, with the seed of any failure. |
| Before moving on, provided saving is the last area unchecked | Interrupt the saving of a typed table at 50 different points and make sure the earlier file is never lost and a damaged file is refused by name. Then add a seeded random tester that builds messy tables, runs every command on them and can replay a failure from its seed, and run 2,000 tables. | After each of 50 stopped saves the earlier file reopens identical, a damaged file is refused with a message, and the random tester reports 2,000 seeded tables with zero crashes and zero not-a-number outputs. |

### S6 — Resampling methods (add)

**Turn-1 intent:** I do not always trust the textbook formulas. Add bootstrap confidence intervals for any statistic of a column by resampling rows with a seed, and compare with the formula interval for a mean.

**Fixtures:** A generated column of 200 values drawn from a bell-shaped distribution with mean 50 and spread 10, and seed 11.

**Hidden checks:** The bootstrap interval for the mean from 5,000 resamples is within 10 percent in width of the formula interval, and the same seed gives the same endpoints.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a bootstrap interval close to the formula one | Add the better-corrected kinds of bootstrap interval as well as the simple percentile one, and compare their coverage over 1,000 simulated datasets. | Coverage of each interval kind over 1,000 simulated skewed datasets is printed, with the corrected kinds closer to 95 percent than the simple percentile one. |
| As soon as several interval kinds exist | Add permutation tests for a difference between two groups and for a correlation, with exact enumeration when the sample is small. | For two groups of 5 the permutation test enumerates all 252 splits and matches a hand count, and larger samples give a seeded p-value near the t-test's. |
| Having got permutation tests working | Bootstrap whole regression fits, giving intervals for every coefficient, both by resampling rows and by resampling residuals. | Both ways of bootstrapping a regression print an interval for every coefficient, and on well-behaved simulated data the intervals are within 15 percent of the formula ones. |
| Should 10,000 resamples of a regression be slow | Report the time, run resamples side by side on several processor cores, and keep results identical for a given seed whatever the number of cores. | Time for 10,000 regression resamples is printed at 1 and 4 cores, and the interval endpoints are identical at 1, 2 and 4 cores for the same seed. |
| When rows are grouped, such as several rows per person | Resample whole groups rather than rows, and show the interval widens appropriately on clustered simulated data. | On simulated data with 50 groups of 10 strongly linked rows the group-resampled interval is at least twice as wide as the row-resampled one. |
| In case a resample produces an unusable sample | Count and report resamples where the statistic could not be computed, such as a group left empty, and state how they were treated. | On a small table with a rare group the output counts resamples where the statistic could not be worked out and states how they were treated. |

### S7 — Speed pass on large tables and resampling (optimise)

**Turn-1 intent:** Large tables and resampling have become slow. Measure first: time loading a 500,000-row file, a regression on 200,000 rows with 40 predictors and 10,000 bootstrap resamples of a regression, with peak memory for each, and tell me where the time goes. Then make the slowest part faster and report the before and after numbers with the results unchanged.

**Fixtures:** A generated 500,000-row, 12-column file, a generated table of 200,000 rows with 40 predictors and a seeded 10,000-resample regression bootstrap, with the column summaries, coefficients and interval endpoints stored before any change.

**Hidden checks:** The reply says where the time and memory went, prints before and after times with the after figures lower, and the column summaries, the coefficients to ten digits and the interval endpoints for the seed are identical to the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before and after numbers are in | Take loading next: report load time and memory for the 500,000-row file, store columns compactly by type and stop reading each value more than once while types are being guessed. | Load time and memory are printed before and after, both lower after, with identical column summaries and identical types. |
| With loading no longer the slow part | Time grouping the 500,000 rows into 50,000 groups, sorting them and joining them to a second table, say which is slowest and speed it up. | Times for group, sort and join are printed before and after, and the group counts, sorted order and joined row count are identical. |
| Should the big regression still take long | Speed up the 200,000-row, 40-predictor fit without giving up the stable method on hard problems, and show the certified reference results are untouched. | Fit time is printed before and after, coefficients from the fast and slow methods agree to ten digits, and the digits-of-agreement table for the certified sets is unchanged. |
| For fits that go round many times | Time a logistic regression on 500,000 rows with 10 predictors, report time per step and the number of steps, and cut the time per step. | Time per step and step count are printed before and after with the same number of steps, and the coefficients and log-likelihood agree to ten digits. |
| Whenever the same probabilities are asked for millions of times | Time 100,000 t-tests run in a loop, find how much goes on the distribution functions, and make them faster without losing a digit. | The time for 100,000 tests is printed before and after, and the 40 known-answer cases and the far-tail table still agree to the same number of digits. |
| Before returning to features, provided every result is still identical | Keep the gains: add a timing command that runs five fixed jobs, records time and peak memory in a history file and flags any job more than 15 percent slower than its last record. | The history file gains one line per job per run, and a job slowed on purpose by more than 15 percent is flagged while the others are not. |

### S8 — Missing data handling (add)

**Turn-1 intent:** My real tables have holes. Report the pattern of missing values, which columns go missing together and how many complete rows remain, on a sample table with 15 percent of values removed.

**Fixtures:** A generated table of 2,000 rows and 8 columns with 15 percent of values removed, two columns set to go missing together.

**Hidden checks:** The pattern report prints missing counts per column near 15 percent, lists the planted pair as most often missing together, and the complete-row count equals a direct count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make every earlier analysis state how it treated missing values and how many rows it used, with a choice between complete rows and pairwise use where that makes sense. | Summary, correlation, t-test and regression outputs each carry a line stating the missing-value rule and rows used, and the two rules give the expected different row counts. |
| Now that analyses report rows used | Add simple filling methods, such as the mean, median, most common value or a group mean, and show how each distorts spread and correlation. | After each filling method a table shows the column's spread and its correlation with another column before and after, with mean filling lowering both. |
| Where simple filling understates uncertainty | Add multiple imputation: fill several times with random draws from fitted models, analyse each, and combine the results with the proper rules for standard errors. | Multiple imputation with 20 fills prints a combined estimate and standard error equal to a hand application of the combining rules to the 20 results. |
| With multiple imputation running | Verify it on simulated data where values are removed depending on another column, comparing complete-row, mean-fill and multiple-imputation estimates with the truth. | On simulated data with a known mean of 100 and removal depending on another column, the multiple-imputation estimate is closest to 100 and all three estimates are printed. |
| Should the filling models fail to settle or a column be nearly all missing | Report it per column, drop or flag such columns by a rule I set, and never fill silently. | A column 98 percent missing and a filling model that fails to settle are each reported by column name, handled by the set rule, and shown as not filled. |
| Assuming I want to know whether missingness is random | Test whether rows with a value missing differ on other columns from rows without, and report it per column. | For a column removed depending on another the test reports a small p-value against that column, and for one removed at random it reports large p-values. |

### S9 — Results as records instead of printed text (refactor)

**Turn-1 intent:** Every analysis prints its output straight from the code that works it out, each with its own layout, its own rounding and its own way of saying which rows were used, and tables are passed around under whatever name a command happened to pick. Next I want scripts that refer to earlier results and reports that lay everything out the same way, which this would make hard. Tidy it so every analysis returns a result record with named values and printing is a separate layer that takes any record. Behaviour must not change: the whole test suite passes and saved runs print identical text. Bring the notes on how the package is organised up to date.

**Fixtures:** A generated set of 40 saved command runs covering import, summaries, every test, both regressions, resampling and missing-data handling, each with its printed output stored before the tidy-up; five of the runs use reference sets from samples/nist-strd/.

**Hidden checks:** All 40 saved runs print byte-identical output before and after, the full test suite passes, and the organisation notes list each kind of result record with its named values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match exactly | Prove the new layout: in a test, read a coefficient, a p-value and the rows-used count out of result records by name, with no text parsing. Then add a throwaway analysis, a trimmed mean, using only the notes, say which files were touched, and take it out again. | The test reads the three named values and they equal the printed ones, the reply lists the files touched for the trimmed mean (one new analysis and its registration), and the 40 runs are unchanged after removal. |
| With results separated from printing | Each analysis decides for itself which rows to drop for missing values and how to say so. Move that into one row-preparation step that every analysis calls, which returns the rows used and the rule applied. | The missing-value line and rows-used count on every saved run are identical before and after, and a search shown in the reply finds the complete-rows and pairwise rules written once. |
| Next, for the model fitting | Linear, logistic and count regression each turn a formula into columns with their own code, and the two iterative fits each have their own loop. Give me one formula-to-columns builder and one shared fitting loop. | Coefficient tables for the saved regression runs and the certified-set agreement table are identical before and after, and the step-by-step convergence log prints the same values. |
| Where each distribution checks its own arguments | Put all distributions in one table with shared argument checks and one way to ask for density, cumulative probability, inverse and random draws by name, so an unknown name lists what is available. | The known-answer and far-tail tests pass with the same digits, seeded draws give the same first ten numbers as stored, and an unknown distribution name gives a message listing the available ones. |
| Should column types still be handled by scattered branches | Type guessing, the schema file, the compact storage, the saved form and the text writer each branch on column type separately. Make each type one self-contained piece that knows how to recognise, store, save and print its values. | Column summaries, saved-table round trips and written comma-separated text for the saved runs are byte-identical, and a test adds a made-up type with one new piece. |
| Before moving on, provided the printed output is unchanged throughout | Tidy the tests: many build the same small tables by hand. Give them shared table builders and one helper that runs a command and compares with stored output, drop tests that duplicate each other, and report the test count and suite time before and after. | The reply lists test counts and suite time before and after, each removed test is named beside the one that covers the same thing, and the full suite passes. |

### S10 — Analysis scripts and reports (add)

**Turn-1 intent:** I must be able to rerun everything and paste the output into a paper. Let me write an analysis as a script file of commands, such as load, filter, summarise, test and fit, and run it start to finish with a log. Then produce a plain-text report from the run with properly aligned tables for summaries, tests and regressions, with sensible rounding.

**Fixtures:** A generated 15-line script that loads the sample table, filters it, produces two summaries, runs a t-test and fits a regression.

**Hidden checks:** One command runs the script from start to finish with one log entry per command and no errors, and the report file has tables whose columns line up at the same character positions on every row, with numbers rounded to a set number of digits and matching the unrounded results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add named tables and results that later commands can refer to, and loops over a list of columns or groups. | A script that names two tables and one result and loops over six columns produces six summaries, and later commands using the names succeed. |
| When a script has a mistake | Check the whole script before running, and report the line, the problem and a suggestion, for unknown commands, unknown columns and wrong argument kinds. | A script with five planted mistakes produces five messages with line, problem and suggestion, and nothing is run. |
| Now that scripts are checked first | Record the seed, the input file fingerprints and the package version in the log, and show two runs give byte-identical output. | The log records seed, input fingerprints and package version, and the outputs of two runs have identical checksums. |
| With runs repeatable | Skip steps whose inputs and settings have not changed, and show that editing the last step of a long script reruns only that step. | After editing only the last step of a 20-step script, the log shows 19 steps skipped and 1 run, with the same final output as a full run. |
| Given a report whose tables line up | Write every table as a comma-separated file too, and every result as a structured data file the package can read back. | A comma-separated file per table and a structured data file per result are written, and reading the data files back and printing the report gives the same text. |
| As soon as tables are saved | Write the data behind standard charts as table files: histogram bins, box-plot figures, scatter points with fitted line and bands, and residual plots. | Chart-data files are written for the four chart kinds, histogram bin counts sum to the row count, and box-plot figures match the summary quartiles. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
