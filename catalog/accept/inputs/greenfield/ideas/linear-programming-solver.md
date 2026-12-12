# linear-programming-solver — Linear programming solver

## Persona

Production planner who tries each change on realistic made-up factory, transport and staffing models and reports the figures that came back.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a planner who has to decide how much to make, ship and store at the lowest cost, and I need a solver of my own that I can understand and trust. The hard parts are numbers that drift through thousands of arithmetic steps, models that have no answer or no limit and must say why, whole-number decisions that multiply the work enormously, and large models where nearly every entry is zero. The product needs a readable model language, a solver for ordinary and whole-number problems, diagnosis of broken models, sensitivity figures, tightening and clean-up steps, scenario comparison, speed on large sparse models and reports that explain the answer in plain words.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Model file language** (add) | I want to write a model in a text file the way I would on paper: named quantities with limits, a cost to minimise or profit to maximise, and named constraints like 'machine hours: 2 chairs + 3 tables <= 120'. Read it, check it and show me what you understood. Make a few sample models. | Reading each file prints the goal direction, every quantity with its limits and every constraint by name, and the counts match the file's contents. | Four generated model files (a furniture mix, a diet, a transport and a blending model) with 2 to 12 named quantities and 3 to 10 named constraints each. | See S1 | None new |
| 2 | **Simplex method** (add) | Now solve the models. Use the standard step-by-step corner-to-corner method and give me the best value and the amount of each quantity. | Each model prints a best value and amounts, and the chairs-and-tables answer equals the hand-worked profit and amounts. | A generated set of 10 small models with only "at most" constraints, including the chairs-and-tables model whose best profit is worked out by hand. | See S2 | None new |
| 3 | **Infeasible and unbounded diagnosis** (add) | When a model has no answer I need to know why. Tell me when constraints clash and when the profit can grow without limit, in terms of my own names. | The tool prints "no workable answer" for the two clashing ones and "no limit" for the two limitless ones, using constraint and quantity names, and solves the other two. | Six generated models: two with planted clashing constraints, two whose profit can grow without limit and two ordinary ones. | See S3 | None new |
| 4 | **Sensitivity and shadow prices** (add) | The answer alone is not enough. I need to know what one more machine hour is worth, and how far a cost or a limit can move before the plan changes. | The report prints a worth per unit for each limit, positive for the 3 tight ones and zero for the 2 with slack. | A generated production model of 6 products and 5 resource limits where 3 limits are tight at the best plan. | See S4 | None new |
| 5 | **Whole-number variables by branching** (add) | I cannot build 3.7 machines. Let me mark quantities as whole numbers or yes/no choices and find the true best answer by splitting the problem and cutting off hopeless branches. | Every model prints an answer with whole-number amounts, and its value equals the known best. | A generated set of 8 small whole-number models, including a 15-item packing model, with best answers known from trying every combination. | See S5 | None new |
| 6 | **Cutting planes** (add) | Branching alone is slow. Tighten the problem first by adding extra constraints that slice off fractional answers without removing any whole-number one. | After the cuts are added the printed bound is closer to the whole-number best than before, and the final answer is unchanged. | A generated packing-style model of 30 yes/no choices and 5 capacity limits whose fractional best is well above the whole-number best. | See S6 | None new |
| 7 | **Presolve and scaling** (add) | Real models are full of slack. Before solving, simplify the model (fixed quantities, single-quantity constraints, duplicates) and rescale badly sized numbers, then translate the answer back. | The simplified model is smaller, and after translating back the best value and amounts equal those from solving the original directly. | A generated model of 300 quantities and 200 constraints seeded with 40 fixed quantities, 30 single-quantity constraints and 15 duplicate rows. | See S7 | None new |
| 8 | **Scenario comparison** (add) | I plan under uncertainty. Let me define named scenarios (demand up 20%, a supplier lost, a cost doubled) as changes to a base model, solve them all and compare. | All three scenarios and the base solve, printing a cost for each, and each scenario's cost equals that of a model edited by hand in the same way. | A generated base supply model of 4 suppliers, 6 products and 12 months, plus three named scenarios. | See S8 | None new |
| 9 | **Large sparse models** (add) | My real models have tens of thousands of rows that are almost all zeros. Store only the non-zero entries and rework the solver so it does not touch the zeros. | The sparse solver reaches the same best value as the earlier solver and prints a stored-entry count equal to the non-zero count. | A generated transport model of 2,000 rows and 5,000 columns with under 0.2% non-zero entries. | See S9 | None new |
| 10 | **Solution reports with explanations** (add) | My managers need a report, not a table of numbers. Write a plain-language report of the answer: what to do, what limits the plan, what each bottleneck is worth and what would change it. | The text report states the amounts to make, the 4 limits that bind and the worth of each, and every number in it matches the solver's raw output. | A solved generated production plan for 3 factories, 8 products and 6 months, with 4 tight limits. | See S10 | None new |

## Session plans

### S1 — Model file language (add)

**Turn-1 intent:** I want to write a model in a text file the way I would on paper: named quantities with limits, a cost to minimise or profit to maximise, and named constraints like 'machine hours: 2 chairs + 3 tables <= 120'. Read it, check it and show me what you understood. Make a few sample models.

**Fixtures:** Four generated model files (a furniture mix, a diet, a transport and a blending model) with 2 to 12 named quantities and 3 to 10 named constraints each.

**Hidden checks:** Reading each file prints the goal direction, every quantity with its limits and every constraint by name, and the counts match the file's contents.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes with line and column: unknown name, a term that is not linear such as two quantities multiplied, a missing comparison, a name defined twice. | Four broken models, one per mistake kind, each print an error with the correct line and column and the offending name or term. |
| If mistakes are pinpointed | Add indexed families so I can write one line for 'each factory' and 'each month', with sums over an index and data tables in the same file. | A model with one line for "each factory" and "each month" over 3 factories and 12 months expands to 36 constraints, and the in-file tables supply the right number in each. |
| If indexed families expand correctly | Read data tables from separate comma-separated files so one model works with different data, and report missing or extra rows. | The same model run with two generated data folders prints two different expanded models, and a folder with one missing and one extra row reports both rows. |
| Once outside data loads | Print the expanded model back in a plain standard layout, and show that reading that printout gives the same model. | Reading the printed standard layout back in and printing again gives identical text, for all sample models. |
| If the printout round-trips | Accept terms on both sides of a comparison, constants in the cost, ranges like 10 <= x + y <= 40 and equalities, all brought to one tidy internal form. | Models written with terms on both sides, a cost constant, a range and an equality print the same tidy form as their hand-rearranged versions. |
| Once the tidy form is right | Print model figures: number of quantities and constraints by kind, non-zero entries, and the largest and smallest numbers used. | The figures print counts of quantities and constraints by kind, non-zero entries, and the largest and smallest numbers, matching a count script over the expanded model. |

### S2 — Simplex method (add)

**Turn-1 intent:** Now solve the models. Use the standard step-by-step corner-to-corner method and give me the best value and the amount of each quantity.

**Fixtures:** A generated set of 10 small models with only "at most" constraints, including the chairs-and-tables model whose best profit is worked out by hand.

**Hidden checks:** Each model prints a best value and amounts, and the chairs-and-tables answer equals the hand-worked profit and amounts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle models where the starting point is not obvious, with >= and = constraints, by first finding any workable point and then improving it. | Five generated models with "at least" and "equals" constraints print best values that match the try-every-corner method. |
| If such models solve | Honour lower and upper limits on quantities directly, including negative and unlimited ones, without adding extra constraints for them. | Models with negative, upper-limited and unlimited quantities give the same answers as versions written with extra constraints, while the printed row count has no added rows. |
| If limits are handled directly | Guard against going round in circles on tied corners, and show a small model where the plain rule loops and the guarded one finishes. | On a known looping model the plain rule hits the step limit and the guarded rule finishes with the right best value. |
| Once looping is prevented | Check each answer independently: every constraint met within a small tolerance and the cost recomputed from the amounts. | The independent check prints the largest constraint miss, under one millionth, and a recomputed cost equal to the reported one for every sample model. |
| If answers are checked | Print a step log on request: which quantity came in, which went out and the cost after each step. | The step log lists the entering quantity, leaving quantity and cost per step, with the cost never getting worse and the last line equal to the best value. |
| Once the step log reads well | Generate 300 random small models and compare the best values with a slow try-every-corner method. | A test over 300 seeded random models prints zero differences from the try-every-corner method beyond a small tolerance. |

### S3 — Infeasible and unbounded diagnosis (add)

**Turn-1 intent:** When a model has no answer I need to know why. Tell me when constraints clash and when the profit can grow without limit, in terms of my own names.

**Fixtures:** Six generated models: two with planted clashing constraints, two whose profit can grow without limit and two ordinary ones.

**Hidden checks:** The tool prints "no workable answer" for the two clashing ones and "no limit" for the two limitless ones, using constraint and quantity names, and solves the other two.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For a clashing model, name a small set of constraints that cannot all hold, shrunk until removing any one fixes it. | The named clashing set is the planted one, and a test shows that removing any single member makes the model workable. |
| If the clashing set is minimal | For a limitless model, show the direction: which quantities grow together and why nothing stops them. | The printed direction for a limitless model, added to a workable point 1,000 times over, still meets every constraint and raises profit each time. |
| If the limitless direction is shown | Suggest the smallest total loosening of constraint limits that would make a clashing model workable, with some constraints marked as fixed. | The suggested loosening changes no constraint marked as fixed, makes the model workable when applied, and its total equals the value from a helper model solved for that purpose. |
| Once loosening is suggested | Tell a real clash from one caused by rounding, using tolerances, and warn when the model is on the edge. | A model that misses by one billionth is reported as workable with an "on the edge" warning, and one that misses by one thousandth is reported as a real clash. |
| If edge cases are warned about | Catch obvious faults before solving: a quantity with lower limit above upper, an empty constraint that cannot hold, a quantity used nowhere. | A model with a lower limit above an upper limit, an empty impossible constraint and an unused quantity prints three named faults before any solving step. |
| Once early faults are caught | Try the diagnosis on a 200-constraint transport model with three planted faults and show each is found. | On a generated 200-constraint transport model with three planted faults the report names all three planted constraints or quantities. |

### S4 — Sensitivity and shadow prices (add)

**Turn-1 intent:** The answer alone is not enough. I need to know what one more machine hour is worth, and how far a cost or a limit can move before the plan changes.

**Fixtures:** A generated production model of 6 products and 5 resource limits where 3 limits are tight at the best plan.

**Hidden checks:** The report prints a worth per unit for each limit, positive for the 3 tight ones and zero for the 2 with slack.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report for each constraint its worth per extra unit and the slack left, and check the worth by re-solving with the limit moved by one. | For every constraint the printed worth equals the change in best value after re-solving with the limit raised by one, and the printed slack equals limit minus use. |
| If the worths match the re-solves | Report for each limit the range over which that worth holds. | Re-solving at both ends of each reported limit range gives the same worth, and just outside the range gives a different one. |
| If limit ranges are reported | Report for each cost the range over which the same plan stays best, and for unused quantities how much cheaper they must get to be worth using. | Re-solving with a cost set just inside its reported range keeps the same plan, just outside changes it, and each unused product enters once its cost drops by more than the reported amount. |
| Once cost ranges are right | Say clearly when figures are not unique because of ties, and which values are being reported then. | A model built with tied corners prints a "not unique" note and states which values are being reported. |
| If ties are flagged | Solve the mirror-image problem as well and show both give the same best value. | The mirror-image problem's best value equals the original's to within tolerance on all sample models. |
| Once the two agree | Trace how the best cost changes as one limit sweeps across a range, listing each point where the plan switches. | The sweep table of best cost against one limit lists each switch point, and re-solving at 20 sampled limits matches the table. |

### S5 — Whole-number variables by branching (add)

**Turn-1 intent:** I cannot build 3.7 machines. Let me mark quantities as whole numbers or yes/no choices and find the true best answer by splitting the problem and cutting off hopeless branches.

**Fixtures:** A generated set of 8 small whole-number models, including a 15-item packing model, with best answers known from trying every combination.

**Hidden checks:** Every model prints an answer with whole-number amounts, and its value equals the known best.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print progress: branches explored, best answer so far, best possible bound and the gap between them. | The progress lines show branch count, best so far, bound and gap, with the gap never growing and ending at zero. |
| If the gap is shown | Stop on a gap, time or branch limit I set and report the best answer found with how far it might be from the true best. | Runs stopped by a 5% gap limit, a 1-second limit and a 100-branch limit each print the best answer found and a gap figure, and the true best lies within that gap. |
| If limits stop cleanly | Offer different rules for which branch to explore next and which quantity to split on, and compare them on five models. | A table for five models prints branches and time for each rule pair, and all pairs reach the same best values. |
| Once the rules are compared | Restart each branch from its parent's solution rather than from scratch, and report the time saved. | The printed total time with starts from the parent's solution is lower than from scratch, and the answers are the same. |
| If warm starts save time | Find a decent whole-number answer early by rounding and repairing, so hopeless branches are cut sooner. | With rounding and repair on, the log shows a first whole-number answer in the opening branches and a lower final branch count. |
| Once early answers help | Solve a pack-items-by-value model with 60 items and a 12-site depot-opening model, and verify the answers independently. | The 60-item packing answer and the 12-site depot answer pass a separate check script for limits and whole numbers, and their values are printed. |

### S6 — Cutting planes (add)

**Turn-1 intent:** Branching alone is slow. Tighten the problem first by adding extra constraints that slice off fractional answers without removing any whole-number one.

**Fixtures:** A generated packing-style model of 30 yes/no choices and 5 capacity limits whose fractional best is well above the whole-number best.

**Hidden checks:** After the cuts are added the printed bound is closer to the whole-number best than before, and the final answer is unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Derive cuts from the fractional rows of the solved table, and show the bound improving round by round on a sample model. | A round-by-round table shows the bound moving toward the whole-number best on each of 6 rounds. |
| If the bound improves | Add cover cuts for capacity-style constraints with yes/no choices, and show a case where they help. | On a model seeded to respond to cover cuts the printed bound gap is smaller with them than without. |
| If cover cuts help | Verify on small models that no cut ever removes a valid whole-number answer, by listing all such answers. | On 50 small models every listed whole-number answer still meets every cut generated. |
| Once cuts are proven safe | Drop cuts that have stopped mattering and cap the number per round, so the model does not bloat. | With a cap of 20 cuts per round and dropping on, the printed constraint count stays under a ceiling across rounds while the bound is no worse. |
| If cut management works | Use cuts inside the branching search as well as at the start, and compare branch counts three ways: none, start only, throughout. | A three-way table for none, start only and throughout prints branch counts on five models, with the same best value in each column. |
| Once the three are compared | Keep cut coefficients tidy to avoid rounding trouble, and report the largest error seen in any cut. | The run prints the largest cut error seen, below the stated tolerance, on all sample models. |

### S7 — Presolve and scaling (add)

**Turn-1 intent:** Real models are full of slack. Before solving, simplify the model (fixed quantities, single-quantity constraints, duplicates) and rescale badly sized numbers, then translate the answer back.

**Fixtures:** A generated model of 300 quantities and 200 constraints seeded with 40 fixed quantities, 30 single-quantity constraints and 15 duplicate rows.

**Hidden checks:** The simplified model is smaller, and after translating back the best value and amounts equal those from solving the original directly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report what was removed by each simplification and the model size before and after. | The report prints the count removed by each simplification, matching the seeded 40, 30 and 15, and the size before and after. |
| If the shrink is reported | Translate the answer and the worth figures back to the original model exactly, and check them against solving without simplification. | Translated amounts and worth figures match those from an unsimplified solve to within tolerance on 10 generated models. |
| If translated answers match | Tighten limits by reasoning from the constraints, and detect a clash or a forced value at this stage with an explanation. | A model with a seeded forced value and one with a seeded clash are both caught before solving, with the chain of constraints that proves each. |
| Once limits are tightened | Rescale rows and columns when numbers range from thousandths to millions, and show a model that fails without it and solves with it. | A generated model with numbers from thousandths to millions fails the answer check without rescaling and passes it with rescaling. |
| If rescaling rescues the model | For whole-number models, tighten coefficients and spot yes/no choices that are forced. | On a whole-number model the report lists tightened coefficients and forced yes/no choices, and the best answer is unchanged. |
| Once whole-number tidy-ups work | Let me switch each simplification on or off and print a table of their effect on ten models. | A table for ten models prints size and time with each simplification off in turn, with the same best value in every cell. |

### S8 — Scenario comparison (add)

**Turn-1 intent:** I plan under uncertainty. Let me define named scenarios (demand up 20%, a supplier lost, a cost doubled) as changes to a base model, solve them all and compare.

**Fixtures:** A generated base supply model of 4 suppliers, 6 products and 12 months, plus three named scenarios.

**Hidden checks:** All three scenarios and the base solve, printing a cost for each, and each scenario's cost equals that of a model edited by hand in the same way.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write scenarios in a file as changes to data, limits or switched-off constraints, with errors for changes that match nothing. | A scenario file with a change that matches no name prints an error naming the change and its line, and a correct file loads all its changes. |
| If scenario files are checked | Print a side-by-side table: cost, key quantities and which constraints are tight in each scenario, with differences from the base. | The side-by-side table has one column per scenario with cost, key amounts, tight constraints and the difference from the base column. |
| If the table reads well | Start each scenario from the base solution to save time, and report steps saved. | The printed step counts with a start from the base solution are lower than cold starts for each scenario, with equal costs. |
| Once warm starts save steps | Find the one plan that holds up best across all scenarios: lowest worst-case cost, and lowest average cost with weights. | The robust plan's worst-case cost is no higher than that of any single scenario's best plan when each is tested across all scenarios. |
| If the robust plan is found | Fix the base plan's first-stage choices and report how much each scenario costs when stuck with them. | With first-stage choices fixed, each scenario's printed cost is at least its own best cost, and the difference is shown per scenario. |
| Once the cost of sticking is shown | Sweep two inputs over a grid and write a table of best cost for each pair to a comma-separated file. | The saved comma-separated file has one row per grid pair, 10 by 10, and five sampled cells match direct solves. |

### S9 — Large sparse models (add)

**Turn-1 intent:** My real models have tens of thousands of rows that are almost all zeros. Store only the non-zero entries and rework the solver so it does not touch the zeros.

**Fixtures:** A generated transport model of 2,000 rows and 5,000 columns with under 0.2% non-zero entries.

**Hidden checks:** The sparse solver reaches the same best value as the earlier solver and prints a stored-entry count equal to the non-zero count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report time and memory on a generated 5,000-by-10,000 transport-and-storage model before and after the change. | The before and after report on the generated 5,000-by-10,000 model shows lower time and memory with the same best value. |
| If the figures improve | Keep the working basis as a product of simple factors updated each step, refreshing it from scratch now and then, and show the rounding error staying small. | The run prints the rounding error after each refresh, all below a stated small figure, and the final answer passes the independent check. |
| If error stays small | Price only part of the quantities at each step and pick with a smarter rule, comparing step counts and time. | A table prints step counts and time for full and partial pricing under each pick rule, with equal best values. |
| Once pricing is smarter | Add the alternative method that starts from an over-good answer and repairs it, useful after adding constraints, and use it in branching. | After adding five constraints to a solved model the alternative method reaches the same best value as a fresh solve in fewer steps, and branching reports lower total steps with it. |
| If the alternative method works | Find the slowest part of a 20,000-row solve and speed it up, with before and after figures. | The slowest part of a 20,000-row solve is named with before and after times, and the best value is unchanged. |
| Once that part is faster | Save and load a solved state so a huge model can be continued or re-solved after a small change without starting over. | Loading a saved state and changing one limit re-solves in far fewer steps than from scratch, with the same best value as a full solve. |

### S10 — Solution reports with explanations (add)

**Turn-1 intent:** My managers need a report, not a table of numbers. Write a plain-language report of the answer: what to do, what limits the plan, what each bottleneck is worth and what would change it.

**Fixtures:** A solved generated production plan for 3 factories, 8 products and 6 months, with 4 tight limits.

**Hidden checks:** The text report states the amounts to make, the 4 limits that bind and the worth of each, and every number in it matches the solver's raw output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Group the report by the model's families, per factory or per month, with totals and only the non-zero amounts. | The report has one section per factory and per month with totals that sum to the overall figures and no zero amounts listed. |
| If grouping is clear | Name the bottlenecks in order of worth and say in words what one more unit of each would save and up to what amount. | The bottlenecks are listed by worth, highest first, each with a sentence giving the saving per extra unit and the amount up to which it holds, matching the sensitivity figures. |
| If bottlenecks are explained | Answer 'why not': for a quantity left at zero, say how much its cost would have to fall or which constraint blocks it. | For a product left at zero the why-not line gives a cost drop that, when applied and re-solved, brings the product into the plan. |
| Once why-not works | For whole-number models, report the proven gap, and what the answer would be if fractions were allowed. | For a whole-number model the report prints the proven gap and the fractional best value, and the fractional value is at least as good as the whole-number one. |
| If the gap is explained | Let me write units and descriptions beside names in the model so the report uses them. | With units and descriptions written beside names in the model, the report shows them next to every amount and the bare names no longer appear alone. |
| Once units appear | Write the report as text and as comma-separated tables, and add a compare report between two saved solutions. | The comma-separated tables hold the same numbers as the text report, and the compare report lists exactly the amounts that differ between two saved solutions. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
