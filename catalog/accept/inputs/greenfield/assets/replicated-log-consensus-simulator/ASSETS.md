# replicated-log-consensus-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Runs of 3, 5 and 7 nodes over 20,000 ticks each for 200 seeds, with message delays of 1 to 20 ticks; and a hand-worked three-node schedule of 14 events with the expected term and leader written out in a test. |
| 2 | Runs of five nodes receiving 5,000 seeded set and delete commands over 2,000 keys while the script forces eight leader changes and two partitions, for 100 seeds; and a hand-worked case of three nodes with conflicting log tails and the expected logs after repair. |
| 3 | Ten thousand seeded runs of 3 to 7 nodes over 30,000 ticks each with random partitions, loss up to 40 percent, duplication, reordering and delays up to 500 ticks; a set of 15 hand-built nasty schedules; and a deliberately broken build behind test flags for each rule, to prove each checker can fail. |
| 4 | Five-node runs with 5,000 commands in which the script crashes and restarts nodes 30 times, including the leader, two nodes at once and a node in the middle of a write, for 200 seeds; and a hand-worked case of a node that votes, crashes and is asked for its vote again. |
| 5 | Runs with 8 clients issuing 4,000 operations over 20 keys while the chaos script injects partitions, crashes and loss, for 100 seeds; a hand-written history of 10 operations that is consistent and one of 10 that is not, with the reason stated in the test. |
| 6 | Event logs, timelines, final dumps and checker verdicts for 300 saved runs across elections, replication, crashes and clients, including all the hand-worked schedules, stored with checksums before the reshaping. |
| 7 | Five-node runs of 100,000 commands over 5,000 keys with a snapshot every 10,000 entries, one follower partitioned for long enough to miss three snapshots, for 50 seeds; and a hand-worked case with the expected log start and snapshot position on each node. |
| 8 | A seeded ten-million-tick chaos run with eight clients, and a batch of 10,000 seeds of 30,000 ticks each; the checksum of each run's full event log and final dump stored before any change; timings from an optimised build with the timeline output off. |
| 9 | Runs that grow a cluster from 3 to 7 nodes and shrink it to 3 while 20,000 client commands flow and chaos faults fire, for 200 seeds; and a hand-built schedule in which adding two nodes at once without the safeguard would elect two leaders. |
| 10 | Six deliberately broken builds behind test flags (double vote, commit of an old-term entry, missing log check on votes, stale read, two changes at once, snapshot without sessions), each of which the search must find; and failing chaos scripts of 200 to 400 lines to shrink. |
