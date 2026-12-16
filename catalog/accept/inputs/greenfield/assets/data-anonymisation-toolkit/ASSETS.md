# data-anonymisation-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator that writes a person table of 200,000 rows and 14 columns (about 7 MB) with skewed, realistic value frequencies and 500 planted rare combinations, plus an answer file with the number of groups, the unique rows and the group-size histogram counted by the generator as it writes. |
| 2 | The 200,000-row table with hierarchy files for 7 identifying columns having 3 to 6 levels each (about 9,000 level combinations); a small 2,000-row table with 4 columns where the generator finds the best combination by trying all 180; and expected results for k of 3, 5 and 10. |
| 3 | A mangler that produces 15,000 damaged or awkward variants of small tables and settings files in memory (ragged rows, quotes inside quotes, a byte-order mark, mixed line endings, invalid byte sequences, a 3 MB single field, duplicate column names, empty files); and 300 seeded small tables of 50 to 500 rows with random hierarchies for which brute force over all level combinations is feasible. |
| 4 | The 200,000-row table with a diagnosis column of 60 codes and an income column; 500 planted groups in which everyone shares one diagnosis; and 200 small tables of up to 14 rows for which the generator finds the fewest cells to blank by exhaustive search. |
| 5 | A 300,000-row table generated in memory from a seed (a 6 MB extract may be written and removed after the run); the earlier 200,000-row table and 300 small tables with their stored results and checksums of the released files. |
| 6 | The 200,000-row person table with household ids and districts; a numeric table of 100,000 rows with 5 skewed money columns; and seeded noise runs of 200,000 draws per setting whose spread the tests can measure. |
| 7 | Generated two-way and three-way tables with margins (up to 60 by 40, and 20 by 15 by 6) built from the person table and a business table of 30,000 firms with turnover; 300 small tables up to 5 by 5 whose least-cost suppression pattern is found by the generator by exhaustive search. |
| 8 | A generated survey of 60,000 households and 150,000 persons with 300 planted distinctive households (for example eight people, three generations); the same data as fixed-width files with a layout file, about 6 MB in all; and the stored outputs of all earlier sample runs. |
| 9 | Forty saved sample runs covering recoding, suppression, diversity, swapping, micro-aggregation, seeded noise, table protection, household and fixed-width releases, with the command lines used and checksums of every output file taken before the tidy-up. |
| 10 | Six planned releases from the 200,000-row source (two record files, three tables, one noisy set of counts) run in sequence, with usefulness figures for two of them computed by the generator through a separate, plainly written route. |
