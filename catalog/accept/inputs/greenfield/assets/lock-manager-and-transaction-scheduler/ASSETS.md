# lock-manager-and-transaction-scheduler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 200 scripts from seed 1, each with 2 to 5 transactions and 10 to 60 steps over a table of 100 rows, where steps are ordered so no two open transactions touch the same row, with the expected final table for each script written by a separate plain replay. |
| 2 | A generated set of 300 contended scripts over 20 rows with 3 to 6 transactions each and no circular waits, with the expected final table and the expected order in which waiting steps are released, worked out by a separate plain replay of the locking rules. |
| 3 | Thirty small hand-worked histories with known verdicts, half equal to a one-at-a-time order and half not; and a seeded run of 20,000 generated contended scripts without circular waits over 10 rows with 2 to 6 transactions each. |
| 4 | A generated set of 500 scripts each containing one to three planted waiting circles of 2 to 6 transactions, with a record of which transactions form each circle and the step at which it closes. |
| 5 | A generated set of 300 scripts mixing range reads, inserts into those ranges and table-wide updates over two tables of 1,000 rows, with 50 scripts built so that a new row would appear inside a range already read, and expected tables from a plain one-at-a-time replay. |
| 6 | The 1,300 saved scripts from the earlier sessions with their stored step-by-step output, saved histories and final tables, plus the stored wait timelines and deadlock reports, all taken before the reshaping. |
| 7 | A set of 14 classic anomaly scripts written by hand, dirty read, non-repeatable read, phantom, lost update, read skew, write skew and their variants, each with a table of which isolation levels must allow it and which must prevent it; and 2,000 generated contended scripts per level. |
| 8 | A seeded workload of 2,000,000 transfer transactions over 100,000 account rows, with a skewed variant where 1 per cent of accounts take half the traffic; the sum of all balances is known up front, and timings come from an optimised build. |
| 9 | Twelve small transaction sets written by hand with the number of orderings and the set of reachable final results worked out on paper, including a two-transaction transfer pair with 70 orderings and a three-transaction set with 1,680. |
| 10 | A seeded threaded workload of 200,000 transfer transactions that writes each confirmed commit to a separate plain record file, a harness that stops the engine at 100 random points, and a known total of all balances. |
