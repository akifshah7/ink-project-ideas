# satisfiability-solver-and-puzzle-modeller fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Twenty generated clause files of 10 to 50 variables, 12 built with a hidden solution and 8 built to have none. Plus samples/satlib/: the published uniform random 3-SAT group at 20 variables, every problem in it satisfiable by construction, in the same clause format. |
| 2 | A generated problem of 2,000 variables and 8,000 clauses with a hidden solution and a long chain of forced values. |
| 3 | A generated set of 30 problems of 100 to 300 variables at the hard clause ratio, half with hidden solutions. Plus a generated set of 10 medium problems of 500 to 2,000 variables, a mix of random and structured ones. |
| 4 | samples/satlib/: the published uniform random 3-SAT groups at 250 variables, one satisfiable group and one unsatisfiable group. Plus a generated 200,000-clause problem and a generated 20,000-variable structured problem from fixed seeds. |
| 5 | Fifteen generated unsatisfiable problems of 50 to 400 variables, including slot-packing ones. Plus samples/satlib/: the published unsatisfiable uniform random 3-SAT groups at 50 and 100 variables. |
| 6 | A generated campaign under scratch/ of 50,000 seeded problems of 5 to 18 variables with clause lengths 1 to 6 and a wide range of clause ratios, each run under 12 combinations of learning, clean-out, restart schedule and shrinking settings. |
| 7 | A generated model file for 4 nurses and 3 shifts using named variables, an indexed table and each of the five statement kinds. Plus a generated staffing case of 8 nurses, 7 days and 3 shifts needing at least 2 nurses per shift and at most 5 shifts per nurse. |
| 8 | A saved set under scratch/ of 60 generated clause files and 15 model files, plus 20 real problems from samples/satlib/, each with its answer, run figures and proof file recorded for a fixed seed before the tidy-up. |
| 9 | A generated model of 40 named rules for a small roster in which 4 rules were planted to clash. Plus a generated assignment model of 12 tasks and 5 workers with costs, whose lowest total cost of 37 is known from exhaustive trial. |
| 10 | samples/satlib/: the published uniform random 3-SAT groups at 50, 100 and 250 variables, satisfiable and unsatisfiable, whose answers are known from the group each file belongs to. Plus a generated benchmark set of 24 problems, random and slot-packing kinds, each with a known answer. |
