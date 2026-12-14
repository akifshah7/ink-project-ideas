# survey-sampling-and-weighting-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated frame of 1,000,000 people in about 400,000 households, 2,000 areas and 12 regions with an answers file of true totals and means, a small frame of 1,000 units for repeated-draw tests, and a hand-worked frame of 10 units. |
| 2 | The full generated frame stratified by its 12 regions, whose incomes the generator gives very different spreads, and a hand-worked frame of 3 strata with 50, 30 and 20 units. |
| 3 | The generated frame with its 2,000 areas of 50 to 2,000 households, a size column per area, a copy in which one extra column is made exactly proportional to area size, and a small frame of 40 areas for repeated-draw tests. |
| 4 | A generated set of 200 damaged or awkward frame files (quoted fields with commas and line breaks, a byte-order mark, a missing column, 5 MB fields, mixed line endings, a header only, numbers with thousands separators) and 150 generated design requests with extreme or contradictory settings. |
| 5 | The generated frame with true totals, three designs on it (simple random of 2,000, stratified of 6,000, and 200 areas with 20 households each), 2,000 repeated samples for each, and a hand-worked sample of 10 units. |
| 6 | The stratified sample of 6,000 with simulated nonresponse in which young people in three regions answer half as often, known population counts by region, age group and sex from the frame's answers file, and 500 repeated samples with nonresponse. |
| 7 | 45 saved runs covering every design, the size and allocation tools, all estimates and every adjustment, with their printed output, sample files and weight files saved before the work starts, plus the 1,000,000 frame for comparing timings. |
| 8 | The 1,000,000 frame, a sample of 50,000 people in 2,500 clusters with nonresponse, a weighting chain of class adjustment, raking to region, age group and sex and trimming, a request for 200 group estimates with formula-based margins, a repeated-sampling check of 1,000 samples through the shared harness, and weight and estimate files from a 5,000-person version saved before the work. |
| 9 | The area sample of 200 clusters in 50 strata with nonresponse and raking applied, a simple random sample of 500, the hand-worked sample of 10 units, 1,000 repeated samples with nonresponse and raking, and the 50,000-person sample in 2,500 clusters from the speed work for a full-size run. |
| 10 | The 50,000-person sample with replicate weights, a run file describing the area design, three adjustment steps and 12 tables, and a second generated wave of the survey a year later in which mean income was raised by exactly 3 percent. |
