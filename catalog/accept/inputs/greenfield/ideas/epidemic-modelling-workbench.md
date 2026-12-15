# epidemic-modelling-workbench — Epidemic modelling workbench

## Persona

Public-health analyst who asks for each model to be shown on realistic invented outbreaks and on the real regional case counts, and goes by the numbers in the written output.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The folder starts with pyproject.toml, src/main.py and a tests/ folder of unittest cases for a command called `epi`; the first smoke check runs a 100-person, 10-day outbreak and prints that susceptible, infected and recovered still add up to 100. Use only the Python standard library, no outside packages and no network. samples/ already holds real data staged before the first session: daily case counts by region for 2020 to 2023 from the JHU CSSE COVID-19 data. Generated towns, run outputs and timing files go in scratch/, which is not kept in the repository.

## Product thinking

I am a public-health analyst and I need a workbench on my own machine for studying outbreaks in invented populations and for fitting models to real published case counts. Outbreaks are hard to model because spread depends on who meets whom, chance matters enormously when numbers are small, reported cases arrive late and incomplete, and many different settings can fit the same curve. The product needs compartment and person-by-person models, repeated random runs with ranges, interventions with timing, fitting to case counts, reporting delays, travel between places, scenario comparison and study files that re-run to the same answer.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Compartment model** (add) | I want to make an epidemic modelling workbench in Python called epi, for studying outbreaks in invented populations and fitting models to published case counts. To begin, build the basic outbreak model where people move from susceptible to infected to recovered, and print the daily numbers for a town of 100,000. | A table of 200 daily rows prints susceptible, infected and recovered, the three sum to 100,000 on every row, and infected rises to one peak then falls. | A generated town of 100,000 people with 10 infected at day zero, a spread rate of 0.3 per day and a recovery time of 7 days. | See S1 | None new |
| 2 | **Age groups and contact matrices** (add) | Split the population into age bands with a table of who meets whom, since children and the elderly behave very differently. | Daily numbers print for each band, band totals stay constant, and the band with the most contacts peaks first and highest. | A generated population of 100,000 split into five age bands with a 5 by 5 table of daily contacts between bands. | See S2 | None new |
| 3 | **Person-by-person model and repeated random runs** (add) | Now model every person separately: households, schools and workplaces, with infection passing along actual contacts. Build a made-up town of 50,000 people. And since one run tells me little when chance matters this much, run the same outbreak many times with different seeds and give me ranges, not single numbers. | A seeded 150-day outbreak prints daily new cases, every case after the first ten has a recorded infector who was infectious at the time, and the same seed gives the same table. Across the 200 seeded runs the output prints the middle value and the low and high ends of total infected, and two different seeds print two different totals. | A generated town of 50,000 people placed into about 20,000 households, 25 schools and 1,500 workplaces from target size tables and a seed. Plus a generated outbreak set-up of 10,000 people, 5 starting cases and a reproduction number of 1.8, to be run under 200 different seeds. | See S3 | None new |
| 4 | **Speed and memory for big towns and many runs** (optimise) | Person-by-person runs and thousand-run batches are where the waiting is now. Measure first: time a 200-day outbreak in a town of 1,000,000 people and a batch of 1,000 exact chance-based runs on 10,000 people, tell me where the time and memory go, then make them faster. Report the numbers before and after, and show that the results for a given seed have not changed. | The reply gives a breakdown of where the time went, the run time, people-days per second and peak memory before and after for both workloads, and a comparison showing the saved daily tables and per-run totals are byte-identical for the same seeds. | A generated town of 1,000,000 people built from the same target tables, and the 10,000-person set-up run under seeds 1 to 1,000, with daily tables and per-run totals saved to scratch/ before any change. | See S4 | None new |
| 5 | **Interventions and timing** (add) | Let me try measures: closing schools, cutting contacts, isolating cases, vaccinating, each starting and stopping on chosen days. | The run with the schedule prints a lower peak and a lower total than the run without, and the daily table changes only from day 30 on. | A generated measure schedule for the five-band town: schools closed from day 30 to day 60 and contacts cut by 40 percent from day 45 to day 90. | See S5 | None new |
| 6 | **Fitting to case counts and reporting delays** (add) | Given a series of daily case counts, find the model settings that explain them. Make up test data from known settings so we can check the answer is recovered, then try it on the real counts in samples/jhu-covid/. Real reports are late and incomplete, so also model the delay from infection to report, weekend dips and under-counting. | On the generated series the fit prints its estimated settings within 10 percent of the known ones and a fitted curve inside the noise band. Loading the real table prints the number of regions and days, which match an independent count of its rows and columns, and for every region the daily new counts worked out from the running totals add back up to the last running total. A fit to the first 120 days with cases in one real region prints its settings and the gap between fitted and reported counts. | samples/jhu-covid/: the real daily confirmed-case table by region for 2020 to 2023 from the JHU CSSE COVID-19 data, kept as published (running totals, one row per region, one column per day). Plus a generated series of 120 daily case counts produced from a known spread rate of 0.25 and 8 starting cases with seeded counting noise, and a generated true infection curve of 150 days peaking on day 60 with a mean report delay of 6 days, a 30 percent weekend dip and 40 percent of infections reported. | See S6 | None new |
| 7 | **Hardening against messy data and broken files** (reliability) | Real case tables are full of trouble: running totals that go down after a correction, weeks of reports dumped on one day, long flat stretches, regions with almost nothing. Go looking for faults yourself across everything built so far, starting with the whole real table in samples/jhu-covid/ and then every input file the workbench reads. Fix what you find, each fix with a test that would have caught it, and tell me what you found. | The reply lists every fault found with the input that showed it and the test added for it, and the whole test suite passes. Every region in the real table gets one status line, the number of status lines equals the number of region rows, and the count of days on which a running total goes down matches a separate short count written only for this check. Every damaged file gives a named message with its line. | samples/jhu-covid/: the full real case table, every region, 2020 to 2023. Plus generated copies of each kind of input file (model description, contact table, measure schedule, case series, town file) damaged on purpose and kept in scratch/, and a generated series with one planted day of 5,000 backlog cases and one day of minus 300. | See S7 | None new |
| 8 | **Spatial patches and travel** (add) | Split the country into places with travel between them, so I can see an outbreak spread from town to town. | A table prints daily infected per town, the outbreak starts in the largest town and each other town's first case comes later, with total population unchanged. | A generated country of 12 towns with populations from 2,000 to 300,000, a 12 by 12 daily travel table and 5 starting cases in the largest town. | See S8 | None new |
| 9 | **One way to describe and run any model** (refactor) | The plain compartment model, the banded one, the person-by-person town, the chance-based runs and the many-places model have each grown their own run loop, their own way of taking measures and their own output tables, and the fitting code only knows about one of them. Tidy this up so every model is run the same way, from one study description and a seed to one daily table, which is what comparing scenarios and keeping whole studies will need next. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date. | The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one way of running a model and which models sit behind it. | A set of 40 seeded sample runs covering every model and feature so far (compartment variants, bands, person-by-person, random batches, measures, fits, delays, places), with their output tables saved to scratch/ before the tidy-up. | See S9 | None new |
| 10 | **Scenario comparison and study files** (add) | Compare what-if cases side by side: no action, early action, late action, different vaccine orders. And keep the whole study in one folder: population, model, data, fits, scenarios and results, so I can reopen it months later and get the same answers. | One table prints total cases, peak and deaths for the four scenarios, and early action shows fewer cases than late action. Reopening the study folder and re-running everything, the fit to the real series included, gives result files byte-identical to the stored ones. | A generated base study on the five-band town with four scenario files: no action, action on day 20, action on day 50 and a vaccine order starting with the oldest. Plus a study folder holding a population file, a model description, one fit and three scenarios with their results, whose case data is the first 120 days with cases for one region copied from samples/jhu-covid/. | See S10 | None new |

## Session plans

### S1 — Compartment model (add)

**Turn-1 intent:** I want to make an epidemic modelling workbench in Python called epi, for studying outbreaks in invented populations and fitting models to published case counts. To begin, build the basic outbreak model where people move from susceptible to infected to recovered, and print the daily numbers for a town of 100,000.

**Fixtures:** A generated town of 100,000 people with 10 infected at day zero, a spread rate of 0.3 per day and a recovery time of 7 days.

**Hidden checks:** A table of 200 daily rows prints susceptible, infected and recovered, the three sum to 100,000 on every row, and infected rises to one peak then falls.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report peak day, peak size and final share infected, and check the final share against the known equation for several spread rates. | Peak day, peak size and final share print for five spread rates, and each final share matches the final-size equation solved numerically to three digits. |
| With the final share matching the known equation | Add an exposed-but-not-yet-infectious stage, a share who never show signs, and waning protection, chosen from a model description file. | A description file selecting the exposed stage, a 30 percent no-signs share and waning protection runs, and the daily table gains those columns while totals still sum to 100,000. |
| Now that a description file drives the model | Let me define any set of stages and flows in that file and reject one where people leak out or a rate is negative. | A custom five-stage file runs, while a file where a flow has no destination and one with a negative rate are each rejected with the line and reason. |
| Given clear rejections of leaking or negative-rate descriptions | Compare a simple fixed-step method with a careful one over 365 days and report the step size needed for agreement. | The output prints the largest gap between the two methods over 365 days for six step sizes and names the largest step that keeps the gap under the stated tolerance. |
| As soon as the simple and careful methods agree | Add births, deaths and a seasonal swing in spread, and show repeating yearly waves over 20 years. | A 20-year run prints the peak day of each year, and after the early years the peaks fall on the same day of year within a few days. |
| Following a 20-year run with steady yearly peaks | Work out the reproduction number from the model description itself, for any set of stages, and check it against early growth. | The reproduction number worked out from the file prints beside one estimated from the early growth of the run, for three different stage sets, agreeing within 2 percent. |

### S2 — Age groups and contact matrices (add)

**Turn-1 intent:** Split the population into age bands with a table of who meets whom, since children and the elderly behave very differently.

**Fixtures:** A generated population of 100,000 split into five age bands with a 5 by 5 table of daily contacts between bands.

**Hidden checks:** Daily numbers print for each band, band totals stay constant, and the band with the most contacts peaks first and highest.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once daily numbers print for each band | Make up a believable 16-band population and contact table, check the table is consistent in both directions, and fix it if not. | A generated 16-band table is tested for total contacts from band A to B equalling B to A, the worst mismatch is printed before and after the fix, and the after figure is near zero. |
| Assuming the 16-band table balances in both directions | Give each band its own chance of infection, hospital stay and death, and report outcomes by band. | A table by band prints infections, hospital stays and deaths, and the band totals add up to the whole-town totals. |
| With outcomes by band adding up to the town totals | Split contacts into home, school, work and other, so each can be scaled separately. | Four setting tables sum to the original table, and scaling the school table to zero lowers infections most in the school-age bands. |
| When the home, school, work and other tables scale separately | Work out the reproduction number for the banded model and which bands drive spread most. | The banded reproduction number prints with each band's share of spread, and it matches the early growth rate of a run within a few percent. |
| Having seen which bands drive spread | Merge or split bands when a population file uses different age cut-offs, keeping totals right. | A population file with 10-year cut-offs is re-banded to the 16-band layout and back, and the printed totals match to the person. |
| Provided re-banding keeps totals to the person | Reject a contact table with the wrong shape, negative entries or missing bands with a clear message. | A 15 by 16 table, one with a negative entry and one missing a band each fail with a message naming the problem. |

### S3 — Person-by-person model and repeated random runs (add)

**Turn-1 intent:** Now model every person separately: households, schools and workplaces, with infection passing along actual contacts. Build a made-up town of 50,000 people. And since one run tells me little when chance matters this much, run the same outbreak many times with different seeds and give me ranges, not single numbers.

**Fixtures:** A generated town of 50,000 people placed into about 20,000 households, 25 schools and 1,500 workplaces from target size tables and a seed. Plus a generated outbreak set-up of 10,000 people, 5 starting cases and a reproduction number of 1.8, to be run under 200 different seeds.

**Hidden checks:** A seeded 150-day outbreak prints daily new cases, every case after the first ten has a recorded infector who was infectious at the time, and the same seed gives the same table. Across the 200 seeded runs the output prints the middle value and the low and high ends of total infected, and two different seeds print two different totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Run an outbreak and record who infected whom, then report the spread in how many others each person infects. | A who-infected-whom file is written with one row per case, and the report prints the mean and spread of the number of people each case infects. |
| With the infection tree recorded case by case | Give each person their own infectious period and strength so a few cause most cases, and show the effect on die-out chance. | With personal variation on, the share of cases causing 80 percent of infections falls, and over 500 single-seed starts the printed die-out share rises. |
| Should uniform mixing be the next thing to prove | Show that the person-by-person model averaged over many runs agrees with the compartment model when mixing is made uniform. | With uniform mixing, the mean daily curve over 200 runs prints beside the compartment model curve, and the peak size and day agree within the stated tolerance. |
| Now that the two kinds of model agree on peak size and day | Save the built town to a file and reopen it so the same town can be reused across studies. | The saved town reopens with the same counts and a checksum of the contact lists that matches, and an outbreak on the reopened town repeats the original digits. |
| Given a saved town that reopens to the same digits | Add an exact chance-based version of the compartment model and report the middle and the 5 to 95 percent range of daily cases over 1,000 runs. | A file of daily rows gives the middle and the 5 and 95 percent values of cases over 1,000 exact runs, and in every run the people count stays whole and constant. |
| Next, with exact chance-based runs keeping the people count whole | Report the chance an outbreak dies out early from 1, 5 and 20 starting cases and compare with theory. | Die-out shares from 1, 5 and 20 starting cases over 2,000 runs print beside the theory values and agree within sampling error. |

### S4 — Speed and memory for big towns and many runs (optimise)

**Turn-1 intent:** Person-by-person runs and thousand-run batches are where the waiting is now. Measure first: time a 200-day outbreak in a town of 1,000,000 people and a batch of 1,000 exact chance-based runs on 10,000 people, tell me where the time and memory go, then make them faster. Report the numbers before and after, and show that the results for a given seed have not changed.

**Fixtures:** A generated town of 1,000,000 people built from the same target tables, and the 10,000-person set-up run under seeds 1 to 1,000, with daily tables and per-run totals saved to scratch/ before any change.

**Hidden checks:** The reply gives a breakdown of where the time went, the run time, people-days per second and peak memory before and after for both workloads, and a comparison showing the saved daily tables and per-run totals are byte-identical for the same seeds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | The daily loop walks every person whether or not anything can happen to them. Keep track of who is infectious and only visit their contacts, and report how many contact checks a day costs before and after. | Contact checks per day and people-days per second print before and after for the million-person run, and the daily table for the seed is unchanged. |
| Should the thousand-run batch still be the long wait | Add a faster approximate stepping method and show its ranges match the exact one. | The fast method's daily middle and range print beside the exact ones with the largest gap, and both run times are shown. |
| With a fast stepping method matching the exact one | Make any run exactly repeatable from its seed, including when runs are spread across processor cores. | Run number 137 produced alone, in a one-core batch and in a four-core batch gives byte-identical output. |
| Now that batches spread across cores and still repeat exactly | Cut the memory of the big town: report bytes per person, store households, schools, workplaces and contact lists compactly, and show the peak before and after. | Peak memory and bytes per person print before and after for the million-person town, the after peak is under the stated limit, and the checksum of the contact lists is unchanged. |
| Where building and reopening the town takes longer than running it | Time the building of the million-person town and the saving and reopening of its file, find the slow step in each, and speed them up. | Build, save and reopen times print before and after, and the reopened town has the same counts and contact checksum as before. |
| Before leaving speed work | Add a timing command that runs a fixed set of standard workloads (compartment year, banded year, 50,000-person outbreak, 200-run batch) and writes the times to a file, so a later slowdown is noticed at once. | The timing command prints one row per workload, writes them to a file, and a second run prints the percent change against that file for each row. |

### S5 — Interventions and timing (add)

**Turn-1 intent:** Let me try measures: closing schools, cutting contacts, isolating cases, vaccinating, each starting and stopping on chosen days.

**Fixtures:** A generated measure schedule for the five-band town: schools closed from day 30 to day 60 and contacts cut by 40 percent from day 45 to day 90.

**Hidden checks:** The run with the schedule prints a lower peak and a lower total than the run without, and the daily table changes only from day 30 on.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Read a schedule of measures from a file and reject overlaps that make no sense or dates outside the run. | A valid schedule file loads, and files with the same measure overlapping itself and with a start day after the run ends are rejected with the line. |
| When nonsense schedules are turned away with their line | Add vaccination with limited daily doses, a chosen age order and imperfect protection that builds up over weeks. | The daily dose count never exceeds the limit, doses go to bands in the chosen order, and the protected count for each dose builds over the stated weeks rather than at once. |
| Once doses respect the daily limit and the age order | Add testing and tracing in the person-by-person model: find contacts of known cases, with delay and limited staff. | The tracing log prints contacts found per day, never more than the staff limit allows, and the mean delay from case to contact isolation. |
| Assuming tracing stays within the staff limit | Add measures that switch on and off by themselves when cases cross a threshold, and report days spent under each. | The report prints the days spent under each triggered measure and every switch day, each matching a threshold crossing in the daily case table. |
| With triggered measures switching on the right days | Show how moving a measure one or two weeks earlier or later changes the total, with ranges. | A five-row table shows the total with its range for a start two weeks early, one week early, on time, one week late and two weeks late, rising with later starts. |
| Then, with the cost of late starts laid out | Search for the cheapest mix of measures that keeps hospital beds in use under a limit. | The search prints the chosen mix with its cost and peak bed use under the limit, and a list of cheaper mixes it tried that all break the limit. |

### S6 — Fitting to case counts and reporting delays (add)

**Turn-1 intent:** Given a series of daily case counts, find the model settings that explain them. Make up test data from known settings so we can check the answer is recovered, then try it on the real counts in samples/jhu-covid/. Real reports are late and incomplete, so also model the delay from infection to report, weekend dips and under-counting.

**Fixtures:** samples/jhu-covid/: the real daily confirmed-case table by region for 2020 to 2023 from the JHU CSSE COVID-19 data, kept as published (running totals, one row per region, one column per day). Plus a generated series of 120 daily case counts produced from a known spread rate of 0.25 and 8 starting cases with seeded counting noise, and a generated true infection curve of 150 days peaking on day 60 with a mean report delay of 6 days, a 30 percent weekend dip and 40 percent of infections reported.

**Hidden checks:** On the generated series the fit prints its estimated settings within 10 percent of the known ones and a fitted curve inside the noise band. Loading the real table prints the number of regions and days, which match an independent count of its rows and columns, and for every region the daily new counts worked out from the running totals add back up to the last running total. A fit to the first 120 days with cases in one real region prints its settings and the gap between fitted and reported counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Give an honest range around each fitted value rather than one number. | Each fitted value prints with a low and high bound, and over 100 freshly generated series the true value lies inside the bounds about as often as the stated level. |
| With honest ranges that hold the truth about as often as stated | Tell me when two settings cannot be told apart from the data, and which extra data would separate them. | On data covering only the first 20 days of growth, the output warns that spread rate and recovery time cannot be separated and names recovery data as the extra data needed. |
| In case two settings cannot be told apart and the warning says so | Fit a spread rate that changes over time in steps, and find the change days. | On data generated with the rate changing on days 40 and 75, the fit prints change days within three days of each. |
| Once the change days are found within three days | Turn true infections into reported cases through a delay spread and a weekday pattern, and show the lag in the peak. | The reported peak prints several days after the true peak, close to the mean delay, and the weekday shares match the pattern given. |
| Now that the reported peak lags the true one by about the mean delay | Go backwards: from reported cases, estimate the true infection curve, with a range. | The backward estimate prints a daily curve with a range, and the true curve lies inside the range on at least 90 percent of days. |
| Given a backward estimate that covers the true curve | Estimate the current reproduction number day by day from reports and flag how unsure the last week is. | A daily reproduction number prints with a range that widens over the last seven days, and those days carry an unsure flag. |

### S7 — Hardening against messy data and broken files (reliability)

**Turn-1 intent:** Real case tables are full of trouble: running totals that go down after a correction, weeks of reports dumped on one day, long flat stretches, regions with almost nothing. Go looking for faults yourself across everything built so far, starting with the whole real table in samples/jhu-covid/ and then every input file the workbench reads. Fix what you find, each fix with a test that would have caught it, and tell me what you found.

**Fixtures:** samples/jhu-covid/: the full real case table, every region, 2020 to 2023. Plus generated copies of each kind of input file (model description, contact table, measure schedule, case series, town file) damaged on purpose and kept in scratch/, and a generated series with one planted day of 5,000 backlog cases and one day of minus 300.

**Hidden checks:** The reply lists every fault found with the input that showed it and the test added for it, and the whole test suite passes. Every region in the real table gets one status line, the number of status lines equals the number of region rows, and the count of days on which a running total goes down matches a separate short count written only for this check. Every damaged file gives a named message with its line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Having heard the first list of faults | Run the load, the backward estimate and the fit over every region of the real table and make each region end in a result or a named reason (too few cases, total went down on these days, backlog on this day), never a crash or a silent wrong number. Region names with commas, quotes and accents must come through unchanged. | One line per region prints its status and any days it flagged, the line count equals the region count, the names written back out are byte-identical to those in the file, and each new kind of trouble found has a test. |
| With every real region accounted for | Handle data dumps and corrections: a day with a huge backlog or a negative count, without wrecking the estimate. | A series with one planted day of 5,000 backlog cases and one day of minus 300 gives an estimate within the stated tolerance of the clean-data estimate, and both days are named in a warning. |
| For every other file the workbench reads | Go through every way a model description, contact table, measure schedule, case series or town file can be malformed: cut off halfway, a missing column, text where a number belongs, a blank line in the middle, an empty file. Make sure each gives a clear message with the line, not a crash. | A table lists each kind of damage tried on each of the five kinds of file with the message it now gives, every case exits with a non-zero code, and each has a test. |
| Whenever a save could be cut off halfway | Make saving a town file and every output table safe against being interrupted: cut the write at many points and show that either the old file is whole or the new one is, never a half file that loads as if it were fine. | A test cuts the write at 200 points for a town file and for an output table, and each time the file on disk loads as the old one, loads as the new one, or is refused with a named message. |
| Now that files and saves are safe | Hunt for extreme settings that break the sums: zero starting cases, a town of one person, a spread rate so high that a careless step would make a count negative, a 50-year run, a measure that removes all contacts. No count may ever be negative or fractional where people are whole. | A printed list of the extreme cases shows each one giving a result checked against a hand-worked value or a named error, zero negative counts across all of them, and tests for those that were wrong before. |
| Should the same seed ever give two different answers | Prove repeatability a harder way: run every seeded sample twice in separate processes, with different core counts, and with the interpreter's own hidden ordering of sets and names shuffled, and remove any place where the result depends on that ordering. | A table shows each sample byte-identical across all the runs, and every ordering dependence found on the way is named with its test. |

### S8 — Spatial patches and travel (add)

**Turn-1 intent:** Split the country into places with travel between them, so I can see an outbreak spread from town to town.

**Fixtures:** A generated country of 12 towns with populations from 2,000 to 300,000, a 12 by 12 daily travel table and 5 starting cases in the largest town.

**Hidden checks:** A table prints daily infected per town, the outbreak starts in the largest town and each other town's first case comes later, with total population unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make up 200 towns with populations and a travel table based on size and distance, and report arrival day of the outbreak in each. | The 200-town run prints an arrival day per town, and towns with more travel from the seed town arrive earlier on average. |
| With an arrival day printed for each of the 200 towns | Separate daily commuting, where people return home, from one-way trips, and show the difference. | Arrival days under commuting and under one-way trips print side by side, and town populations stay fixed with commuting but shift with one-way trips. |
| As soon as commuting and one-way trips give different pictures | Add travel limits between chosen places from a given day and report the delay bought. | With travel to ten chosen towns cut by 90 percent from day 20, the arrival day in each prints later than before with the days of delay. |
| Given a measured delay from the travel limits | Use chance-based spread so small towns can escape entirely, and report the share of runs each town is hit. | Over 500 chance-based runs the share of runs in which each town is hit prints, and small weakly linked towns show a share below one. |
| Where small towns sometimes escape altogether | Combine age bands and places in one model and keep it fast for 200 places by 16 bands. | The 200 by 16 model prints its run time, and summing over bands reproduces the place-only totals when all bands are given the same rates. |
| Unless the combined places-and-bands model turns out slow | Reject a travel table that sends more people out than live there, or names a place that is not listed. | A table with a row sending out more people than the town holds, and one naming an unlisted town, are each refused with the town named. |

### S9 — One way to describe and run any model (refactor)

**Turn-1 intent:** The plain compartment model, the banded one, the person-by-person town, the chance-based runs and the many-places model have each grown their own run loop, their own way of taking measures and their own output tables, and the fitting code only knows about one of them. Tidy this up so every model is run the same way, from one study description and a seed to one daily table, which is what comparing scenarios and keeping whole studies will need next. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date.

**Fixtures:** A set of 40 seeded sample runs covering every model and feature so far (compartment variants, bands, person-by-person, random batches, measures, fits, delays, places), with their output tables saved to scratch/ before the tidy-up.

**Hidden checks:** The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the one way of running a model and which models sit behind it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Now that every model runs the same way | Measures are still applied by separate code in each model. Give them one path, so a school closure or a vaccination order is written once and works on every model that has the pieces it needs, with a clear message where it does not apply. | The reply names the measure code removed from each model, the 40 samples are byte-identical, and a test runs one schedule file against three kinds of model. |
| With measures going through one path | Random numbers are drawn wherever the code happens to need one. Give each purpose (town building, infection, delays, noise) its own seeded stream so adding a feature cannot shift another's numbers, while today's outputs stay the same. | Each random stream is named in the reply with what uses it, and the 40 samples are still byte-identical. |
| Where each file reader checks its input its own way | The readers for descriptions, tables, schedules and case series each have their own checking and their own style of message. Put the shared work (lines, columns, numbers, named errors) in one place with the wording unchanged. | A printed list shows every named error with an input that triggers it, all still covered by tests, and the bad-input outputs are identical to before. |
| Seeing output tables written in many slightly different ways | Give every table one writer that knows its columns and what they mean, so a later report or export can list any table without special cases. | A command lists every table the workbench can produce with its columns and a one-line meaning for each, and all 40 samples still match byte for byte. |
| Once tables share one writer | Split the code by subject (models, towns, chance, measures, fitting, delays, places, files, commands) with a short note at the top of each part saying what belongs there. | The reply lists each part with its line count and purpose, no part is over the stated size, and the samples and tests are unchanged. |
| Before scenarios go in | Tidy the tests too: shared helpers for small towns and short series, clear names, the slow ones marked so the quick set runs in seconds, and no copies of the same check. | The test list prints with counts and run time before and after, every removed test is named beside the one that covers it, and the suite passes. |

### S10 — Scenario comparison and study files (add)

**Turn-1 intent:** Compare what-if cases side by side: no action, early action, late action, different vaccine orders. And keep the whole study in one folder: population, model, data, fits, scenarios and results, so I can reopen it months later and get the same answers.

**Fixtures:** A generated base study on the five-band town with four scenario files: no action, action on day 20, action on day 50 and a vaccine order starting with the oldest. Plus a study folder holding a population file, a model description, one fit and three scenarios with their results, whose case data is the first 120 days with cases for one region copied from samples/jhu-covid/.

**Hidden checks:** One table prints total cases, peak and deaths for the four scenarios, and early action shows fewer cases than late action. Reopening the study folder and re-running everything, the fit to the real series included, gives result files byte-identical to the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Keep each scenario as a small file of changes on a base study and run them all with matched seeds. | Each scenario is a change file of a few lines, all four run with the same seed list, and the seed list is printed in the output. |
| With all four scenarios run on one printed seed list | Report cases, hospital days and deaths averted against the baseline, with ranges. | For each scenario the cases, hospital days and deaths averted against the baseline print with a 5 to 95 percent range, and the baseline row is all zeros. |
| When averted cases, hospital days and deaths have their ranges | Add costs per measure-day and per dose and rank scenarios by cost for each death averted. | A ranking prints cost and cost for each death averted per scenario, sorted from cheapest, and each cost equals measure-days and doses times their unit prices. |
| Now that scenarios are ranked by cost | Check a study folder on open and list everything missing, out of date or inconsistent. | On a copy with one file deleted, one input edited after its result and one band count mismatch, the check lists exactly those three problems. |
| Assuming the folder check lists exactly the planted problems | Re-run only the parts whose inputs changed and say what was skipped. | After changing one scenario file, the re-run log shows only that scenario run again and names everything else as skipped. |
| Finally, once only the changed parts are re-run | Write a plain-text report with the main tables, the settings used and the seeds. | The report file holds the main tables, every setting and every seed, and the numbers in it match the result files. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
