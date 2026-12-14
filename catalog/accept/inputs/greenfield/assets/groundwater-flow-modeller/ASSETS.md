# groundwater-flow-modeller fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated grid of 50 rows and 100 columns of 10 m cells with a transmitting capacity of 500 square metres per day everywhere, the level held at 10 m in the first column and 5 m in the last, whose answer is a straight line. |
| 2 | The 50 by 100 grid with recharge of 0.0005 m per day, a generated river crossing it in 60 cells with a bed that passes 200 square metres per day per metre of level difference, 3 wells and a line of 20 drain cells. |
| 3 | A generated 1,000 by 1,000 grid, one million cells, with a transmitting capacity field varying a thousandfold from a fixed seed, 200 wells, a river of 1,400 cells and recharge, saved in scratch/; plus the small hand-worked cases to confirm nothing else moved. |
| 4 | A hand-worked column of 3 layers each 10 m thick with vertical conductivities of 1, 0.1 and 1 m per day, the level held at 10 m in the top layer and 4 m in the bottom; and a generated 3-layer model of 100 by 100 cells with a clay middle layer and wells in the bottom layer. |
| 5 | The 50 by 100 grid as a water-table layer with a flat base at zero, a conductivity of 10 m per day, the level held at 20 m in the first column and 10 m in the last, 990 m apart. |
| 6 | A fixed set of 40 runs saved in scratch/ before the tidy-up starts: every hand-worked case, the river and drain model, the zone budgets, the 3-layer model, the water-table and drying cases, and the first 1,000 levels of the million-cell grid, with every level file, budget and flow file kept. |
| 7 | A generated 401 by 401 grid of cells growing away from a central well, a transmitting capacity of 500 square metres per day, a storage value of 0.0001, flat starting levels, the well pumping 1,000 cubic metres per day for 1 day, and observation points 100 m and 300 m away. |
| 8 | A generated folder in scratch/ of at least 150 broken model, schedule and array files from a fixed seed, each damaged in one named way with the message expected, plus the clean hand-worked and generated models from the earlier sessions. |
| 9 | A generated 2-layer model with 3 conductivity zones of planted values 2, 10 and 40 m per day and a planted recharge rate, run to produce levels at 30 observation wells; the observation file once exact and once with 0.05 m of random error from a fixed seed. |
| 10 | A generated single-layer model with even flow from left to right, conductivity 10 m per day, a slope of 0.005 and a pore space of 0.25; the same with a well pumping 500 cubic metres per day where the transmitting capacity is 500; and two schedule files as scenarios. |
