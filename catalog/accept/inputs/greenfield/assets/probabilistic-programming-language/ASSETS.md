# probabilistic-programming-language fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 60 model files from seed 1 of 10 to 80 lines each (a mean with unknown spread, straight-line regression, a grouped model with 8 groups, a growth curve), 80 deliberately broken variants with one mistake each of 16 kinds, and one generated 5,000-line model for parser timing. |
| 2 | The 60 model files with generated data; a table generated in the tests of 400 reference log densities across 12 distributions worked out by independent numerical integration and direct formulas; simulation runs of 200,000 draws per distribution held in memory. |
| 3 | Five generated models with exactly known posteriors and their data from seed 3: normal mean with known spread (100 observations), a binomial proportion with a beta prior, a rate with a gamma prior, a normal with unknown mean and spread, and a correlated two-unknown model; each run for 50,000 draws after warm-up. |
| 4 | Saved outputs of 40 sample runs from fixed seeds: checks and structure listings of 15 models, simulations, prior predictive reports, traces, and sampler runs with summaries for the five exact-posterior models in every update mode. |
| 5 | The five exact-posterior models; a 100-unknown normal with standard deviations from 0.01 to 100 and known moments; a grouped model with 50 groups and 2,000 observations from seed 5; a regression with 10 predictors and 5,000 rows generated with known coefficients; 30 models for gradient checks. |
| 6 | 12 models with exact posteriors; for the calibration check 500 simulated data sets per model for 8 models, run in memory; 70 broken model and data files from a seeded mangler; models with values near 1e-300 and 1e300, zero observations, 1 observation, and an unknown that the data say nothing about. |
| 7 | The exact-posterior models; a two-peaked model where chains can get stuck in different peaks; a slow-mixing model with autocorrelation near 0.99; a heavy-tailed model with infinite variance; generated autoregressive sequences with known autocorrelation as test input for the estimators; 4 chains of 2,000 draws each, each chain's draws file under 4 MB. |
| 8 | The saved outputs of 50 sample runs from fixed seeds covering check, simulate, prior predictive, traces, both samplers, diagnostics and resumed runs; the 1,000 random models from the fault hunt; the 400 reference densities. |
| 9 | The regression with 10 predictors and 20,000 rows; the grouped model with 200 groups and 20,000 observations; a 1,000-unknown normal; all data generated in memory from seed 9; saved draws of the 50 sample runs as the reference. |
| 10 | Generated data from seed 10: a three-component normal mixture of 1,500 points with known components; a change-point series of 400 points with the true change at 230; a sequence of 600 observations from a hidden two-state process; three nested regression models on 2,000 rows where the true model is the middle one; a small 20-point case where leave-one-out prediction is computed exactly by refitting 20 times. |
