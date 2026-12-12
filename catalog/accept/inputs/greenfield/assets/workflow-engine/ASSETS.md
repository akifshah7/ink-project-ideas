# workflow-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Two generated definition files, an expense approval of 9 steps and a purchase request of 12 steps, each with 5 data fields, plus a generated 500-step definition for timing. |
| 2 | The expense approval definition with 6 automatic steps and 50 generated sets of starting data with amounts from 10 to 5,000, plus a script that starts 10,000 instances. |
| 3 | The expense approval with 3 human steps, a generated organisation file of 60 people in 5 roles with managers, 40 started instances, and a decision table of 12 rows. |
| 4 | A generated definition with a 3-day wait, a wait until a set date and a human task with a 2-day deadline, 30 started instances, and a script that creates 50,000 waiting timers. |
| 5 | A generated contract approval definition that splits into finance review and legal review with a join, plus 6 variants with conditional, nested and first-of branches, and 20 started instances. |
| 6 | 200 generated instances of the expense approval at mixed positions with 80 open tasks and 60 waiting timers, plus a generated saved store of 20,000 instances for timing. |
| 7 | A generated purchase request definition with 5 steps that each have an undo action writing a line to a ledger file, 30 instances, and a later step set to fail on request. |
| 8 | Three generated versions of the expense approval (one adds a step, one removes a step and adds a data field) and 120 running instances spread over all positions of version 1. |
| 9 | The expense approval with assumed task times and decision chances in a settings file, 5,000 generated cases arriving over 30 simulated days, and a 100,000-case setting for timing. |
| 10 | 20,000 generated finished instances of two definitions over a simulated year, worked by 60 people in 5 roles, with 25 planted unusually slow instances and 3 fields marked personal. |
