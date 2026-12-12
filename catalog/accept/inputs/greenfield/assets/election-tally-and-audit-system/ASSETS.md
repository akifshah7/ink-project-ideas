# election-tally-and-audit-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | samples/sf-cvr/: the published cast vote records for one ranked-choice contest from a San Francisco city election, a few tens of thousands of ballots, with the city's published results report for that contest saved beside them as text. Plus a generated election of 3 contests with 4 to 6 made-up candidates each and 20,000 ballots, written by a seeded generator with the true vote totals saved alongside. |
| 2 | Two generated choose-one contests of 30,000 ballots each: one with a clear majority winner and one where the leader has 46 percent and a majority is required. |
| 3 | samples/sf-cvr/: the real ranked-choice contest converted in the first session, with the round-by-round totals from the city's published results report. Plus a generated ranked contest of 6 candidates and 10,000 ballots, with a slow reference count written by the generator to give the expected round totals. |
| 4 | Generated files from fixed seeds: a 500,000-ballot election of 3 contests, and a 300,000-ballot ranked contest with 20 candidates and 4 seats, plus the totals and round tables for each recorded before any change. |
| 5 | samples/sf-cvr/: the real contest again, whose ballots include genuine blanks, overvotes and skipped rankings, with the counts of blank, overvoted and exhausted ballots from the city's published results report. Plus a generated election of 4 contests and 15,000 ballots with 900 planted flawed ballots of known kinds. |
| 6 | A saved set of 40 counts over five generated elections and the converted real contest (choose-one, multi-seat, two-round, ranked with each rankings setting, multi-seat ranked with both surplus rules, with adjudication files and held ballots), each with its full printed output recorded before the tidy-up. |
| 7 | Generated list-vote totals for 8 made-up parties in a 25-seat council with 120,000 valid votes, three small hand-worked cases with known seat results, and twelve small generated contests of 200 to 500 ballots, each built to hold an exact tie at a point that decides the outcome. |
| 8 | A generated contest of 50,000 ballots in 100 batches with a 6-point margin and an auditor-readings file for the sampled ballots holding 5 planted differences, plus two generated counts of the same 30,000-ballot election, where the second has 120 ballots read differently, 15 missing and 10 added. |
| 9 | samples/sf-cvr/: the real cast vote records with the city's published results report, used as an end-to-end case with genuine irregular ballots. Plus a generated set of 80 awkward elections and files with the expected outcome beside each: broken lines, wrong encodings, duplicate identifiers, empty contests, all-blank ballots, exact ties and exact-threshold totals under every method, and files cut off at twenty different points. |
| 10 | A generated, fully counted election of 5 contests and 40,000 ballots over 60 precincts grouped into 12 wards and 3 districts, including one ranked and one list contest. |
