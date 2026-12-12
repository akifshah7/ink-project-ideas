# linear-programming-solver fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Four generated model files (a furniture mix, a diet, a transport and a blending model) with 2 to 12 named quantities and 3 to 10 named constraints each. Plus samples/netlib/: about 40 real published test problems in the fixed-column model file form they are distributed in, with the published table of each problem's rows, columns, non-zero entries and best value. |
| 2 | A generated set of 10 small models with only "at most" constraints, including the chairs-and-tables model whose best profit is worked out by hand. Plus samples/netlib/: the ten smallest of the real published test problems, with their published best values, for the last follow-up. |
| 3 | Six generated models: two with planted clashing constraints, two whose profit can grow without limit and two ordinary ones. |
| 4 | A generated production model of 6 products and 5 resource limits where 3 limits are tight at the best plan. |
| 5 | A saved set of 50 generated models under scratch/ covering every feature so far, plus the ten smallest real problems from samples/netlib/, each with its best value, amounts, step log, diagnosis text and sensitivity report recorded before the tidy-up. |
| 6 | A generated set of 8 small whole-number models, including a 15-item packing model, with best answers known from trying every combination. Plus a generated packing-style model of 30 yes/no choices and 5 capacity limits whose fractional best is well above the whole-number best. |
| 7 | samples/netlib/: about 30 of the smaller real published test problems, up to about 300 constraints each, with the published table of best values. Plus generated models under scratch/ wherever a check needs an exactly known answer. |
| 8 | A generated model of 300 quantities and 200 constraints seeded with 40 fixed quantities, 30 single-quantity constraints and 15 duplicate rows. Plus samples/netlib/: the smaller real published test problems, many with fixed quantities, single-quantity rows and badly sized numbers, with their published best values. |
| 9 | A generated transport model of 2,000 rows and 5,000 columns with under 0.2% non-zero entries. Plus samples/netlib/: the larger staged real test problems, from several hundred to a few thousand constraints, with their published best values. |
| 10 | A generated base supply model of 4 suppliers, 6 products and 12 months, plus three named scenarios. Plus a solved generated production plan for 3 factories, 8 products and 6 months, with 4 tight limits. |
