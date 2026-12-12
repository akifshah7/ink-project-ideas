# epidemic-modelling-workbench — Epidemic modelling workbench

## Persona

Public-health analyst who tests each model on realistic invented outbreaks and reports the numbers that came out.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a public-health analyst and I need a workbench on my own machine for studying outbreaks in invented populations. Outbreaks are hard to model because spread depends on who meets whom, chance matters enormously when numbers are small, reported cases arrive late and incomplete, and many different settings can fit the same curve. The product needs compartment and person-by-person models, repeated random runs with ranges, interventions with timing, fitting to case counts, reporting delays, travel between places, scenario comparison and study files that re-run to the same answer.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Compartment model** (add) | Build the basic outbreak model where people move from susceptible to infected to recovered, and print the daily numbers for a town of 100,000. | A table of 200 daily rows prints susceptible, infected and recovered, the three sum to 100,000 on every row, and infected rises to one peak then falls. | A generated town of 100,000 people with 10 infected at day zero, a spread rate of 0.3 per day and a recovery time of 7 days. | See S1 | None new |
| 2 | **Age groups and contact matrices** (add) | Split the population into age bands with a table of who meets whom, since children and the elderly behave very differently. | Daily numbers print for each band, band totals stay constant, and the band with the most contacts peaks first and highest. | A generated population of 100,000 split into five age bands with a 5 by 5 table of daily contacts between bands. | See S2 | None new |
| 3 | **Individual-based model** (add) | Now model every person separately: households, schools and workplaces, with infection passing along actual contacts. Build a made-up town of 50,000 people. | A seeded 150-day outbreak prints daily new cases, every case after the first ten has a recorded infector who was infectious at the time, and the same seed gives the same table. | A generated town of 50,000 people placed into about 20,000 households, 25 schools and 1,500 workplaces from target size tables and a seed. | See S3 | None new |
| 4 | **Random runs and ranges** (add) | One run tells me little. Run the same outbreak many times with different seeds and give me ranges, not single numbers. | The output prints the middle value and the low and high ends of total infected across the 200 runs, and running two seeds prints two different totals. | A generated outbreak set-up of 10,000 people, 5 starting cases and a reproduction number of 1.8, to be run under 200 different seeds. | See S4 | None new |
| 5 | **Interventions and timing** (add) | Let me try measures: closing schools, cutting contacts, isolating cases, vaccinating, each starting and stopping on chosen days. | The run with the schedule prints a lower peak and a lower total than the run without, and the daily table changes only from day 30 on. | A generated measure schedule for the five-band town: schools closed from day 30 to day 60 and contacts cut by 40 percent from day 45 to day 90. | See S5 | None new |
| 6 | **Fitting to case counts** (add) | Given a series of daily case counts, find the model settings that explain them. Make up test data from known settings so we can check the answer is recovered. | The fit prints its estimated settings and the curve it implies, and the fitted curve stays within the noise band of the generated counts. | A generated series of 120 daily case counts produced from a known spread rate of 0.25 and 8 starting cases, with seeded counting noise. | See S6 | None new |
| 7 | **Reporting delays** (add) | Reported cases are late and incomplete. Model the delay from infection to report, weekend dips and under-counting. | The reported series totals about 40 percent of the true infections and shows lower values on every sixth and seventh day. | A generated true infection curve of 150 days peaking on day 60, with a mean report delay of 6 days, a 30 percent weekend dip and 40 percent of infections reported. | See S7 | None new |
| 8 | **Spatial patches and travel** (add) | Split the country into places with travel between them, so I can see an outbreak spread from town to town. | A table prints daily infected per town, the outbreak starts in the largest town and each other town's first case comes later, with total population unchanged. | A generated country of 12 towns with populations from 2,000 to 300,000, a 12 by 12 daily travel table and 5 starting cases in the largest town. | See S8 | None new |
| 9 | **Scenario comparison** (add) | Compare what-if cases side by side: no action, early action, late action, different vaccine orders. | One table prints total cases, peak and deaths for the four scenarios, and early action shows fewer cases than late action. | A generated base study on the five-band town with four scenario files: no action, action on day 20, action on day 50 and a vaccine order starting with the oldest. | See S9 | None new |
| 10 | **Study files and reports** (add) | Keep a whole study in one folder: population, model, data, fits, scenarios and results, so I can reopen it months later and get the same answers. | Reopening the folder and re-running everything gives result files byte-identical to the stored ones. | A generated study folder holding a population file, a model description, 120 days of case data, one fit and three scenarios with their results. | See S10 | None new |

## Session plans

### S1 — Compartment model (add)

**Turn-1 intent:** Build the basic outbreak model where people move from susceptible to infected to recovered, and print the daily numbers for a town of 100,000.

**Fixtures:** A generated town of 100,000 people with 10 infected at day zero, a spread rate of 0.3 per day and a recovery time of 7 days.

**Hidden checks:** A table of 200 daily rows prints susceptible, infected and recovered, the three sum to 100,000 on every row, and infected rises to one peak then falls.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report peak day, peak size and final share infected, and check the final share against the known equation for several spread rates. | Peak day, peak size and final share print for five spread rates, and each final share matches the final-size equation solved numerically to three digits. |
| If the final size matches | Add an exposed-but-not-yet-infectious stage, a share who never show signs, and waning protection, chosen from a model description file. | A description file selecting the exposed stage, a 30 percent no-signs share and waning protection runs, and the daily table gains those columns while totals still sum to 100,000. |
| Once the description file drives the model | Let me define any set of stages and flows in that file and reject one where people leak out or a rate is negative. | A custom five-stage file runs, while a file where a flow has no destination and one with a negative rate are each rejected with the line and reason. |
| If bad descriptions are rejected | Compare a simple fixed-step method with a careful one over 365 days and report the step size needed for agreement. | The output prints the largest gap between the two methods over 365 days for six step sizes and names the largest step that keeps the gap under the stated tolerance. |
| Once the methods agree | Add births, deaths and a seasonal swing in spread, and show repeating yearly waves over 20 years. | A 20-year run prints the peak day of each year, and after the early years the peaks fall on the same day of year within a few days. |
| If long runs work | Work out the reproduction number from the model description itself, for any set of stages, and check it against early growth. | The reproduction number worked out from the file prints beside one estimated from the early growth of the run, for three different stage sets, agreeing within 2 percent. |

### S2 — Age groups and contact matrices (add)

**Turn-1 intent:** Split the population into age bands with a table of who meets whom, since children and the elderly behave very differently.

**Fixtures:** A generated population of 100,000 split into five age bands with a 5 by 5 table of daily contacts between bands.

**Hidden checks:** Daily numbers print for each band, band totals stay constant, and the band with the most contacts peaks first and highest.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make up a believable 16-band population and contact table, check the table is consistent in both directions, and fix it if not. | A generated 16-band table is tested for total contacts from band A to B equalling B to A, the worst mismatch is printed before and after the fix, and the after figure is near zero. |
| If the table is balanced | Give each band its own chance of infection, hospital stay and death, and report outcomes by band. | A table by band prints infections, hospital stays and deaths, and the band totals add up to the whole-town totals. |
| Once outcomes by band print | Split contacts into home, school, work and other, so each can be scaled separately. | Four setting tables sum to the original table, and scaling the school table to zero lowers infections most in the school-age bands. |
| If settings scale separately | Work out the reproduction number for the banded model and which bands drive spread most. | The banded reproduction number prints with each band's share of spread, and it matches the early growth rate of a run within a few percent. |
| Once the driving bands are named | Merge or split bands when a population file uses different age cut-offs, keeping totals right. | A population file with 10-year cut-offs is re-banded to the 16-band layout and back, and the printed totals match to the person. |
| If re-banding keeps totals | Reject a contact table with the wrong shape, negative entries or missing bands with a clear message. | A 15 by 16 table, one with a negative entry and one missing a band each fail with a message naming the problem. |

### S3 — Individual-based model (add)

**Turn-1 intent:** Now model every person separately: households, schools and workplaces, with infection passing along actual contacts. Build a made-up town of 50,000 people.

**Fixtures:** A generated town of 50,000 people placed into about 20,000 households, 25 schools and 1,500 workplaces from target size tables and a seed.

**Hidden checks:** A seeded 150-day outbreak prints daily new cases, every case after the first ten has a recorded infector who was infectious at the time, and the same seed gives the same table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report the make-up of the town: household sizes, school and workplace sizes, and compare with the targets it was built from. | The make-up report prints the built and target shares for household, school and workplace sizes side by side, with the largest gap under 2 percentage points. |
| If the town matches its targets | Run an outbreak and record who infected whom, then report the spread in how many others each person infects. | A who-infected-whom file is written with one row per case, and the report prints the mean and spread of the number of people each case infects. |
| Once the infection tree is recorded | Give each person their own infectious period and strength so a few cause most cases, and show the effect on die-out chance. | With personal variation on, the share of cases causing 80 percent of infections falls, and over 500 single-seed starts the printed die-out share rises. |
| If die-out is measured | Make a town of 1,000,000 run a 200-day outbreak in reasonable time and report speed and memory. | The million-person 200-day run prints its run time, people-days per second and peak memory. |
| Once the large town runs | Show that the person-by-person model averaged over many runs agrees with the compartment model when mixing is made uniform. | With uniform mixing, the mean daily curve over 200 runs prints beside the compartment model curve, and the peak size and day agree within the stated tolerance. |
| If the two models agree | Save the built town to a file and reopen it so the same town can be reused across studies. | The saved town reopens with the same counts and a checksum of the contact lists that matches, and an outbreak on the reopened town repeats the original digits. |

### S4 — Random runs and ranges (add)

**Turn-1 intent:** One run tells me little. Run the same outbreak many times with different seeds and give me ranges, not single numbers.

**Fixtures:** A generated outbreak set-up of 10,000 people, 5 starting cases and a reproduction number of 1.8, to be run under 200 different seeds.

**Hidden checks:** The output prints the middle value and the low and high ends of total infected across the 200 runs, and running two seeds prints two different totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add an exact chance-based version of the compartment model and report the middle and the 5 to 95 percent range of daily cases over 1,000 runs. | A file of daily rows gives the middle and the 5 and 95 percent values of cases over 1,000 exact runs, and in every run the people count stays whole and constant. |
| If 1,000 runs are slow | Add a faster approximate stepping method and show its ranges match the exact one. | The fast method's daily middle and range print beside the exact ones with the largest gap, and both run times are shown. |
| Once the fast method matches | Report the chance an outbreak dies out early from 1, 5 and 20 starting cases and compare with theory. | Die-out shares from 1, 5 and 20 starting cases over 2,000 runs print beside the theory values and agree within sampling error. |
| If die-out chance matches | Make any run exactly repeatable from its seed, including when runs are spread across processor cores. | Run number 137 produced alone, in a one-core batch and in a four-core batch gives byte-identical output. |
| Once runs are repeatable | Report ranges for peak day, peak size and total, and say how many runs are needed before the ranges stop moving. | Ranges for peak day, peak size and total print at 50, 100, 200, 500 and 1,000 runs, with a line naming the count after which they move by less than the stated share. |
| If the run-count advice prints | Save the per-run summaries to a file so ranges can be recomputed later without re-running. | A summary file with one row per run is saved, and recomputing the ranges from it prints the same numbers with no model run logged. |

### S5 — Interventions and timing (add)

**Turn-1 intent:** Let me try measures: closing schools, cutting contacts, isolating cases, vaccinating, each starting and stopping on chosen days.

**Fixtures:** A generated measure schedule for the five-band town: schools closed from day 30 to day 60 and contacts cut by 40 percent from day 45 to day 90.

**Hidden checks:** The run with the schedule prints a lower peak and a lower total than the run without, and the daily table changes only from day 30 on.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read a schedule of measures from a file and reject overlaps that make no sense or dates outside the run. | A valid schedule file loads, and files with the same measure overlapping itself and with a start day after the run ends are rejected with the line. |
| If bad schedules are rejected | Add vaccination with limited daily doses, a chosen age order and imperfect protection that builds up over weeks. | The daily dose count never exceeds the limit, doses go to bands in the chosen order, and the protected count for each dose builds over the stated weeks rather than at once. |
| Once vaccination runs | Add testing and tracing in the person-by-person model: find contacts of known cases, with delay and limited staff. | The tracing log prints contacts found per day, never more than the staff limit allows, and the mean delay from case to contact isolation. |
| If tracing runs | Add measures that switch on and off by themselves when cases cross a threshold, and report days spent under each. | The report prints the days spent under each triggered measure and every switch day, each matching a threshold crossing in the daily case table. |
| Once triggered measures work | Show how moving a measure one or two weeks earlier or later changes the total, with ranges. | A five-row table shows the total with its range for a start two weeks early, one week early, on time, one week late and two weeks late, rising with later starts. |
| If timing effects are shown | Search for the cheapest mix of measures that keeps hospital beds in use under a limit. | The search prints the chosen mix with its cost and peak bed use under the limit, and a list of cheaper mixes it tried that all break the limit. |

### S6 — Fitting to case counts (add)

**Turn-1 intent:** Given a series of daily case counts, find the model settings that explain them. Make up test data from known settings so we can check the answer is recovered.

**Fixtures:** A generated series of 120 daily case counts produced from a known spread rate of 0.25 and 8 starting cases, with seeded counting noise.

**Hidden checks:** The fit prints its estimated settings and the curve it implies, and the fitted curve stays within the noise band of the generated counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Fit spread rate and starting cases to 120 days of noisy counts and report how close they are to the truth. | The fitted spread rate and starting cases print beside the true values with the percent error, both within 10 percent. |
| If the fit recovers the truth | Give an honest range around each fitted value rather than one number. | Each fitted value prints with a low and high bound, and over 100 freshly generated series the true value lies inside the bounds about as often as the stated level. |
| Once ranges are given | Tell me when two settings cannot be told apart from the data, and which extra data would separate them. | On data covering only the first 20 days of growth, the output warns that spread rate and recovery time cannot be separated and names recovery data as the extra data needed. |
| If that warning works | Fit a spread rate that changes over time in steps, and find the change days. | On data generated with the rate changing on days 40 and 75, the fit prints change days within three days of each. |
| Once change days are found | Compare two rival model shapes on the same data and say which is better supported. | Two model shapes fitted to data generated from the second one print a score each, and the second is named as better supported. |
| If the fit is slow | Speed up fitting and report time before and after, and cope with missing days and zero counts. | Fit time prints before and after the speed-up, and a series with 10 missing days and 15 zero counts still fits within the earlier error bound. |

### S7 — Reporting delays (add)

**Turn-1 intent:** Reported cases are late and incomplete. Model the delay from infection to report, weekend dips and under-counting.

**Fixtures:** A generated true infection curve of 150 days peaking on day 60, with a mean report delay of 6 days, a 30 percent weekend dip and 40 percent of infections reported.

**Hidden checks:** The reported series totals about 40 percent of the true infections and shows lower values on every sixth and seventh day.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Turn true infections into reported cases through a delay spread and a weekday pattern, and show the lag in the peak. | The reported peak prints several days after the true peak, close to the mean delay, and the weekday shares match the pattern given. |
| If the lag appears | Go backwards: from reported cases, estimate the true infection curve, with a range. | The backward estimate prints a daily curve with a range, and the true curve lies inside the range on at least 90 percent of days. |
| Once the backward estimate works | Estimate the current reproduction number day by day from reports and flag how unsure the last week is. | A daily reproduction number prints with a range that widens over the last seven days, and those days carry an unsure flag. |
| If the last week is flagged | Correct the most recent days for reports still to arrive, using the pattern of past revisions. | With the last ten days of reports held back as they would be in real time, the corrected counts are closer to the final counts than the raw ones, with both errors printed. |
| Once recent days are corrected | Link hospital admissions and deaths with their own delays and fit all three series together. | The joint fit prints one delay per series, and the fitted admission and death delays match the generated ones within two days. |
| If the joint fit runs | Handle data dumps and corrections: a day with a huge backlog or a negative count, without wrecking the estimate. | A series with one planted day of 5,000 backlog cases and one day of minus 300 gives an estimate within the stated tolerance of the clean-data estimate, and both days are named in a warning. |

### S8 — Spatial patches and travel (add)

**Turn-1 intent:** Split the country into places with travel between them, so I can see an outbreak spread from town to town.

**Fixtures:** A generated country of 12 towns with populations from 2,000 to 300,000, a 12 by 12 daily travel table and 5 starting cases in the largest town.

**Hidden checks:** A table prints daily infected per town, the outbreak starts in the largest town and each other town's first case comes later, with total population unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make up 200 towns with populations and a travel table based on size and distance, and report arrival day of the outbreak in each. | The 200-town run prints an arrival day per town, and towns with more travel from the seed town arrive earlier on average. |
| If arrival days print | Separate daily commuting, where people return home, from one-way trips, and show the difference. | Arrival days under commuting and under one-way trips print side by side, and town populations stay fixed with commuting but shift with one-way trips. |
| Once commuting is modelled | Add travel limits between chosen places from a given day and report the delay bought. | With travel to ten chosen towns cut by 90 percent from day 20, the arrival day in each prints later than before with the days of delay. |
| If the delay is measured | Use chance-based spread so small towns can escape entirely, and report the share of runs each town is hit. | Over 500 chance-based runs the share of runs in which each town is hit prints, and small weakly linked towns show a share below one. |
| Once hit chances print | Combine age bands and places in one model and keep it fast for 200 places by 16 bands. | The 200 by 16 model prints its run time, and summing over bands reproduces the place-only totals when all bands are given the same rates. |
| If the combined model is fast | Reject a travel table that sends more people out than live there, or names a place that is not listed. | A table with a row sending out more people than the town holds, and one naming an unlisted town, are each refused with the town named. |

### S9 — Scenario comparison (add)

**Turn-1 intent:** Compare what-if cases side by side: no action, early action, late action, different vaccine orders.

**Fixtures:** A generated base study on the five-band town with four scenario files: no action, action on day 20, action on day 50 and a vaccine order starting with the oldest.

**Hidden checks:** One table prints total cases, peak and deaths for the four scenarios, and early action shows fewer cases than late action.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep each scenario as a small file of changes on a base study and run them all with matched seeds. | Each scenario is a change file of a few lines, all four run with the same seed list, and the seed list is printed in the output. |
| If matched runs finish | Report cases, hospital days and deaths averted against the baseline, with ranges. | For each scenario the cases, hospital days and deaths averted against the baseline print with a 5 to 95 percent range, and the baseline row is all zeros. |
| Once averted figures print | Add costs per measure-day and per dose and rank scenarios by cost for each death averted. | A ranking prints cost and cost for each death averted per scenario, sorted from cheapest, and each cost equals measure-days and doses times their unit prices. |
| If the ranking prints | Run a grid of 400 scenarios over two settings and print a text table of outcomes with the best region marked. | A 20 by 20 text table of outcomes prints with a mark on the best cells, and the marked cells hold the lowest values in the saved grid file. |
| Once the grid runs | Show which uncertain inputs change the ranking and which do not. | A sensitivity table lists each uncertain input with whether the top-ranked scenario changes across its range. |
| If the sensitivity is reported | Store all results so any table can be reprinted later without re-running. | Any table reprinted from stored results is byte-identical to the first print, with no model run logged. |

### S10 — Study files and reports (add)

**Turn-1 intent:** Keep a whole study in one folder: population, model, data, fits, scenarios and results, so I can reopen it months later and get the same answers.

**Fixtures:** A generated study folder holding a population file, a model description, 120 days of case data, one fit and three scenarios with their results.

**Hidden checks:** Reopening the folder and re-running everything gives result files byte-identical to the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check a study folder on open and list everything missing, out of date or inconsistent. | On a copy with one file deleted, one input edited after its result and one band count mismatch, the check lists exactly those three problems. |
| If problems are listed | Re-run only the parts whose inputs changed and say what was skipped. | After changing one scenario file, the re-run log shows only that scenario run again and names everything else as skipped. |
| Once partial re-runs work | Write a plain-text report with the main tables, the settings used and the seeds. | The report file holds the main tables, every setting and every seed, and the numbers in it match the result files. |
| If the report is written | Export every table as comma-separated files with a note describing each column. | One comma-separated file per table is written with a notes file describing every column, and the row counts match the tables. |
| Once tables export | Open a study saved in the earliest layout and bring it forward without loss. | A generated folder in the first layout opens, is saved in the current layout and gives the same result tables. |
| If old studies open | Add a one-command self-test that builds a small study from nothing, runs every stage and compares with stored expected figures. | The self-test command builds a small study, runs each stage and prints a pass or fail line per stage and an exit code of zero when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
