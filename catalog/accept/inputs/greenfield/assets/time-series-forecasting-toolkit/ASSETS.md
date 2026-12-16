# time-series-forecasting-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated table from seed 1 of 1,200 weekly series of 208 weeks each (about 250,000 rows, under 6 MB) with known level, trend, yearly season and noise per series written to a truth file; a second table of 150 daily series over 3 years with weekly and yearly patterns; 40 monthly series of 10 years. |
| 2 | The 1,200 weekly series with the last 52 weeks used for testing at 13 cut-offs four weeks apart and a horizon of 8 weeks; a hand-written series of 20 points with back-test errors worked by hand for 3 cut-offs; 100 series with a level shift planted in the test span. |
| 3 | The 1,200 weekly series and their truth file of components; 200 series with a season that grows 5 percent a year; 200 series with 2 percent of points replaced by spikes of five times the noise; the 150 daily series with weekly and yearly patterns together. |
| 4 | The 1,200 weekly series; 300 series generated directly from known smoothing models with stated weights (100 each of level-only, damped trend, and trend with multiplicative season); 40 monthly series; hand-worked recursions for a 10-point series with fixed weights. |
| 5 | The 1,200 weekly series with 13 cut-offs and up to 15 candidate forms each (over 200,000 fits); a timing subset of 100 series; the saved selections and forecasts from the previous session as the reference. |
| 6 | 600 series of 300 points generated from known models from seed 6: 200 pure autoregressive of order 1 to 3, 200 mixed with moving-average terms, 200 needing one difference, half with a seasonal term of period 12; the 40 monthly series; the 1,200 weekly series. |
| 7 | Saved outputs of 45 sample runs from fixed seeds covering every command so far: loads, baselines, back-tests of each family on 100 series, decompositions, selections, and diagnostics. |
| 8 | 400 series of 208 weeks generated from known local level, local trend and trend-plus-season models with stated variances and the true hidden states saved; copies with 15 percent of observations removed, including a block of 12 consecutive weeks; a hand-worked 5-step local level filter. |
| 9 | A generated set of awkward series from seed 9: constant, all zero, a single non-zero value, 3 points long, values of 1e12 and 1e-9, strictly alternating, perfectly seasonal with no noise, and series ending in 20 missing periods; 50 damaged store and model files; 2,000 random series for cross-checks, generated in memory. |
| 10 | A generated hierarchy from seed 10: 960 item series in 48 groups, 8 categories and a total, crossed with 4 regions, built so that upper levels are exact sums of the items; item series are noisy and intermittent in places while upper levels are smooth; the last 52 weeks are held for back-testing. |
