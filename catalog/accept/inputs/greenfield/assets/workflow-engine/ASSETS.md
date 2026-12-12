# workflow-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Two generated definition files, an expense approval of 9 steps and a purchase request of 12 steps, each with 5 data fields and 6 automatic steps; 50 generated sets of starting data with amounts from 10 to 5,000; a small generated script for a step to run; plus a generated 500-step definition and a script that starts 10,000 instances, kept for timing later. |
| 2 | The expense approval with 3 human steps, a 3-day wait, a wait until a set date and a 2-day deadline on one task; a generated organisation file of 60 people in 5 roles with managers; 40 started instances; a decision table of 12 rows; plus a script that creates 50,000 waiting timers, kept for timing later. |
| 3 | A saved set of 40 scripted cases over the expense approval and the purchase request (straight runs, rejects, failed and retried steps, loops, overdue tasks, escalations and clock jumps), each with its printed trace, task list and timer list saved before the tidy-up. |
| 4 | A generated contract approval definition that splits into finance review and legal review with a join, plus 6 variants with conditional, nested and first-of branches, and 20 started instances. |
| 5 | 200 generated instances of the expense approval at mixed positions with 80 open tasks and 60 waiting timers, plus a generated saved store of 20,000 instances for timing. |
| 6 | 300 generated random definitions of 5 to 40 steps with 20 random cases each, a plain reference interpreter kept in the tests, and 60 malformed definition, starting-data and task-input files, each with one named fault. |
| 7 | A generated purchase request definition with 5 steps that each have an undo action writing a line to a ledger file, 30 instances, and a later step set to fail on request. |
| 8 | Three generated versions of the expense approval (one adds a step, one removes a step and adds a data field) and 120 running instances spread over all positions of version 1. |
| 9 | The generated saved store of 20,000 instances with 8,000 open tasks, the script that creates 50,000 waiting timers, the script that starts 10,000 instances and the 500-step definition; plus the instance, task and timer lists saved as text before any change. |
| 10 | The expense approval with assumed task times and decision chances in a settings file and 5,000 generated cases arriving over 30 simulated days; plus 20,000 generated finished instances of two definitions over a simulated year, worked by 60 people in 5 roles, with 25 planted unusually slow instances. |
