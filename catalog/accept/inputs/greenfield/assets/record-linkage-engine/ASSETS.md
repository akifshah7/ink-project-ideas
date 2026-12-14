# record-linkage-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated list of 100,000 rows from a fixed seed: 75,000 distinct people, 15,000 of them with one damaged copy and 5,000 with two, written as a comma-separated file with a truth file naming the person behind each row. |
| 2 | A built-in table of 80 hand-worked value pairs with their expected scores, and the first 2,000 rows of the generated list for trying whole-record comparisons. |
| 3 | The generated list of 100,000 rows with its truth file of 30,000 true matching pairs, against a total of 4,999,950,000 possible pairs. |
| 4 | The candidate pairs from the 3-pass blocking of the 100,000-row list, the truth file, and a hand-worked case: a field that agrees in 95 percent of true matches and 1 percent of non-matches. |
| 5 | A generated list of 1,000,000 rows from a fixed seed with 300,000 true matching pairs and its truth file, saved in scratch/, plus the 100,000-row list and its saved match results for comparison. |
| 6 | A generated folder in scratch/ of at least 150 awkward and broken list, truth and settings files from a fixed seed, each with the message or result expected, plus the clean generated lists from the earlier sessions. |
| 7 | The scored pairs from the 100,000-row list, the truth file with its 75,000 people, and a generated list of 20,000 rows with large families of similar names designed to cause chaining. |
| 8 | The groups from the 100,000-row list, a rules file saying how to choose each field's surviving value, and a generated set of 2,000 answered review decisions taken from the truth file with 3 percent deliberately wrong. |
| 9 | A fixed set of 40 runs saved in scratch/ before the tidy-up starts: cleaning, profiling, blocking, scoring, grouping, best records and review files for the people list, the business list and the two-list linking case, with every output file kept. |
| 10 | A saved full run of the 1,000,000-row list, and a generated batch of 10,000 new rows from the same seed family: 4,000 further copies of people already present, 5,500 new people and 500 copies of each other, with a truth file. |
