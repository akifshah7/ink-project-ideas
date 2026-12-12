# election-tally-and-audit-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated election of 3 contests with 4 to 6 made-up candidates each and 20,000 ballots, written by a seeded generator with the true vote totals saved alongside. |
| 2 | Two generated choose-one contests of 30,000 ballots each: one with a clear majority winner and one where the leader has 46 percent and a majority is required. |
| 3 | A generated ranked contest of 6 candidates and 10,000 ballots, with a slow reference count written by the generator to give the expected round totals. |
| 4 | Generated list-vote totals for 8 made-up parties in a 25-seat council with 120,000 valid votes, plus three small hand-worked cases with known seat results. |
| 5 | Twelve small generated contests of 200 to 500 ballots, each built to hold an exact tie at a point that decides the outcome. |
| 6 | A generated election of 4 contests and 15,000 ballots with 900 planted flawed ballots of known kinds. |
| 7 | A generated election of 60 precincts grouped into 12 wards and 3 districts, with 40,000 ballots over 3 contests. |
| 8 | A generated contest of 50,000 ballots in 100 batches with a 6-point margin, and an auditor-readings file for the sampled ballots holding 5 planted differences. |
| 9 | Two generated counts of the same 30,000-ballot election, where the second has 120 ballots read differently, 15 missing and 10 added. |
| 10 | A generated, fully counted election of 5 contests and 40,000 ballots over 30 precincts, including one ranked and one list contest. |
