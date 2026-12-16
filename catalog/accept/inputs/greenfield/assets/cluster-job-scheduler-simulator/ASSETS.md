# cluster-job-scheduler-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generated trace of 500 machines in 3 sizes and 150,000 tasks in 30,000 jobs spread over a simulated week, about 6 MB; and 12 hand-worked traces of at most 10 tasks with the start and finish time of every task written out. |
| 2 | The week-long trace with three resources per task; and 200 packing-only cases of 1,000 long tasks all arriving at time zero, each built by the generator by cutting N full machines into pieces, so the smallest possible number of machines is known to be N. |
| 3 | 40 saved runs covering each policy and option on the hand-worked, packing and week-long traces, each with its stored outcome file and summary. |
| 4 | A generated trace with 8 tenants of very different shapes, some processor-heavy and some memory-heavy, one of them submitting 60 percent of all work; and 20 hand-worked small cases, including the classic one of 9 processors and 18 units of memory shared by a tenant whose tasks need 1 processor and 4 memory and one whose tasks need 3 processors and 1 memory, where the right answer is 3 tasks and 2 tasks. |
| 5 | A generated trace with 3 priority classes, 10 percent of it production, including 300 large jobs that need 50 machines at once, every task carrying a declared run time; and 15 hand-worked cases covering eviction choice and reservations. |
| 6 | A seeded trace of 500,000 tasks on 10,000 machines over a simulated month, generated in memory and never written to disk; the outcome checksums of that trace under 6 policies taken with the stepped loop before any change; and the 40 saved runs. |
| 7 | A generated cluster of 2,000 machines in 40 racks, the 150,000-task trace, and a seeded failure plan of about 300 machine failures, 2 rack outages and one rolling maintenance of every machine. |
| 8 | 60 saved runs with stored outcome files and utilisation series, 5 state files saved while the stepped loop was in use, and 10 settings files that still name the stepping option. |
| 9 | A plan of 6 policies at 3 load levels with 10 seeds each, 180 runs of 50,000 tasks generated in memory; among the policies, two that are the same policy under different names and two known from earlier sessions to differ widely. |
| 10 | 3,000 seeded random small traces run under every policy with a rule checker; waiting-line cases at 5 load levels on 10 identical machines with 200,000 tasks each, generated in memory; and 250 malformed trace, settings and state files. |
