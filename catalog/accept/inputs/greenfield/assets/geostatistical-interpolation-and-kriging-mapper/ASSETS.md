# geostatistical-interpolation-and-kriging-mapper fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated deposit on a 400 by 400 truth grid of 5 m cells built from seed 7 with a stated mean of 1.20 g/t, sampled at 1,500 scattered positions and saved as a sample table in scratch/, plus a hand-typed table of 8 samples whose mean and variance are worked out by hand in the test. |
| 2 | The generated deposit from seed 7 with range 80 m, sill 1.0 and nugget share 0.2, sampled at 3,000 positions, plus a table of 5 samples on a line whose distance classes and values are worked by hand in the test. |
| 3 | Experimental tables from three generated deposits of 3,000 samples each, built with spherical range 80 m, exponential practical range 150 m and bell-shaped range 60 m, all with sill 1.0 and nugget share 0.2, plus a table of exact points computed from a known model with no noise. |
| 4 | The seed 7 deposit with 1,500 samples and its fitted model, a 200 by 200 grid of 10 m cells over the same area, the truth grid averaged to those cells, and a hand-worked case of three samples and one target point with the weights written out in the test. |
| 5 | A generated deposit sampled at 60,000 positions with its fitted two-structure model, a 1,000 by 1,000 grid of 5 m cells, and the saved estimate and variance grids from the run before any change, kept in scratch/ for comparison. |
| 6 | The seed 7 deposit with 1,500 samples, its fitted model and two deliberately wrong models, one with the range a quarter of the true one and one with all nugget, plus 120 generated drillholes of 5 m composites. |
| 7 | Forty saved runs in scratch/ made before the work starts, covering stats, variogram tables, fits, estimates with every search rule, outlines, hard contacts, images, cross-validation in all three modes and the timing command, each with its exact command line and output files. |
| 8 | The seed 7 deposit with 1,500 samples and fitted model, a block layout of 80 by 80 blocks of 25 m, the truth grid averaged to the same blocks, a density of 2.7 tonnes per cubic metre and a bench height of 10 m. |
| 9 | Generated sample sets built to cause trouble: 50 samples on one line, 200 with 20 exact duplicates, 300 with one constant grade, a set of 1,000 with coordinates shifted by 6,500,000 m north and 500,000 m east, and models with zero nugget, all nugget, a 1 m range and a 1,000,000 m range. |
| 10 | The seed 7 deposit with 1,500 samples, the normal-score table and the model fitted on transformed values, a 200 by 200 grid of 10 m cells, and 100 maps drawn from seed 11. |
