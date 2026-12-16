# protocol-model-checker fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Twelve generated model files between 20 and 400 lines covering every type and operator, plus 30 small files each holding one planted mistake (unknown name, type clash, assignment out of range, missing guard). |
| 2 | A generated mutual exclusion model for 2 to 4 processes with a planted flaw that lets two processes into the critical section, a correct version of it, and a sliding-puzzle model whose reachable state count, 181,440, is known from counting arrangements. |
| 3 | Generated models of an alternating-bit sender and receiver over a lossy channel, a two-phase commit with 3 participants, a token ring of 5 nodes and a leader election on a ring of 4, each in a correct and a flawed version. |
| 4 | 2,000 generated random models of 3 to 8 variables and 2 to 10 actions from fixed seeds, 500 model files damaged by random deletion, duplication and byte flips, and 40 hand-written edge models (empty sets, ranges of one value, arrays of length one, zero processes). |
| 5 | Generated models: a mutual exclusion that is safe but starves one process, a fair version of it, the token ring where every node eventually holds the token only under weak fairness, and a retransmission protocol that needs strong fairness on the lossy channel. |
| 6 | A generated ring protocol sized to 5.2 million distinct states and a commit protocol of 1.1 million states with wide records; nothing is written to scratch/ during timing runs apart from a small results file. |
| 7 | The mutual exclusion model for 2 to 6 processes, the commit protocol for 3 to 6 participants, a model of 4 independent counters whose full state count is 10^4, and 500 random process models for comparing verdicts. |
| 8 | A saved set of 60 runs across all sample models covering every search choice, reduction, fairness setting and worker count, with their summary and trace files recorded before the work starts. |
| 9 | The 1.1 million state commit model for stop-and-resume, with saved progress files each kept under 8 MB by splitting and removed after the test; a deliberately enormous counter model for walks, with a flaw 40 steps deep. |
| 10 | An abstract atomic commit specification of about 30 lines and the detailed two-phase commit model with a mapping; a flawed detailed version that lets a participant commit before all votes arrive; an abstract register and a detailed replicated register with 3 replicas. |
