# epidemic-modelling-workbench fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated town of 100,000 people with 10 infected at day zero, a spread rate of 0.3 per day and a recovery time of 7 days. |
| 2 | A generated population of 100,000 split into five age bands with a 5 by 5 table of daily contacts between bands. |
| 3 | A generated town of 50,000 people placed into about 20,000 households, 25 schools and 1,500 workplaces from target size tables and a seed. |
| 4 | A generated outbreak set-up of 10,000 people, 5 starting cases and a reproduction number of 1.8, to be run under 200 different seeds. |
| 5 | A generated measure schedule for the five-band town: schools closed from day 30 to day 60 and contacts cut by 40 percent from day 45 to day 90. |
| 6 | A generated series of 120 daily case counts produced from a known spread rate of 0.25 and 8 starting cases, with seeded counting noise. |
| 7 | A generated true infection curve of 150 days peaking on day 60, with a mean report delay of 6 days, a 30 percent weekend dip and 40 percent of infections reported. |
| 8 | A generated country of 12 towns with populations from 2,000 to 300,000, a 12 by 12 daily travel table and 5 starting cases in the largest town. |
| 9 | A generated base study on the five-band town with four scenario files: no action, action on day 20, action on day 50 and a vaccine order starting with the oldest. |
| 10 | A generated study folder holding a population file, a model description, 120 days of case data, one fit and three scenarios with their results. |
