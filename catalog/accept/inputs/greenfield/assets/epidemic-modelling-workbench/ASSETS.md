# epidemic-modelling-workbench fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated town of 100,000 people with 10 infected at day zero, a spread rate of 0.3 per day and a recovery time of 7 days. |
| 2 | A generated population of 100,000 split into five age bands with a 5 by 5 table of daily contacts between bands. |
| 3 | A generated town of 50,000 people placed into about 20,000 households, 25 schools and 1,500 workplaces from target size tables and a seed. Plus a generated outbreak set-up of 10,000 people, 5 starting cases and a reproduction number of 1.8, to be run under 200 different seeds. |
| 4 | A generated town of 1,000,000 people built from the same target tables, and the 10,000-person set-up run under seeds 1 to 1,000, with daily tables and per-run totals saved to scratch/ before any change. |
| 5 | A generated measure schedule for the five-band town: schools closed from day 30 to day 60 and contacts cut by 40 percent from day 45 to day 90. |
| 6 | samples/jhu-covid/: the real daily confirmed-case table by region for 2020 to 2023 from the JHU CSSE COVID-19 data, kept as published (running totals, one row per region, one column per day). Plus a generated series of 120 daily case counts produced from a known spread rate of 0.25 and 8 starting cases with seeded counting noise, and a generated true infection curve of 150 days peaking on day 60 with a mean report delay of 6 days, a 30 percent weekend dip and 40 percent of infections reported. |
| 7 | samples/jhu-covid/: the full real case table, every region, 2020 to 2023. Plus generated copies of each kind of input file (model description, contact table, measure schedule, case series, town file) damaged on purpose and kept in scratch/, and a generated series with one planted day of 5,000 backlog cases and one day of minus 300. |
| 8 | A generated country of 12 towns with populations from 2,000 to 300,000, a 12 by 12 daily travel table and 5 starting cases in the largest town. |
| 9 | A set of 40 seeded sample runs covering every model and feature so far (compartment variants, bands, person-by-person, random batches, measures, fits, delays, places), with their output tables saved to scratch/ before the tidy-up. |
| 10 | A generated base study on the five-band town with four scenario files: no action, action on day 20, action on day 50 and a vaccine order starting with the oldest. Plus a study folder holding a population file, a model description, one fit and three scenarios with their results, whose case data is the first 120 days with cases for one region copied from samples/jhu-covid/. |
