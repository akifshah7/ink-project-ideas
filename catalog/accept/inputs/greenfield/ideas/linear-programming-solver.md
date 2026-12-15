# linear-programming-solver — Linear programming solver

## Persona

Production planner who wants each change tried on realistic made-up factory, transport and staffing models and on published test problems with known best values, and asks for the figures that came back.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests/ folder run with unittest; main.py is the start of one command, planlp, whose smoke check prints a two-quantity chairs-and-tables model held in the code, one line per constraint, followed by "planlp smoke ok". Use only the Python standard library: nothing installed from outside and no network. samples/netlib/ already holds real published test problems with a table of their best values, staged before the first session. Generated models and timing tables go under scratch/, which is not kept in the repository.

## Product thinking

I am a planner who has to decide how much to make, ship and store at the lowest cost, and I need a solver of my own that I can understand and trust. The hard parts are numbers that drift through thousands of arithmetic steps, models that have no answer or no limit and must say why, whole-number decisions that multiply the work enormously, and large models where nearly every entry is zero. The product needs a readable model language, a solver for ordinary and whole-number problems, diagnosis of broken models, sensitivity figures, tightening and clean-up steps, scenario comparison, speed on large sparse models and reports that explain the answer in plain words.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Model file language** (add) | I'm starting a linear programming solver in Python called planlp, for deciding how much to make, ship and store at the lowest cost. The first thing I want is to write a model in a text file the way I would on paper: named quantities with limits, a cost to minimise or profit to maximise, and named constraints like 'machine hours: 2 chairs + 3 tables <= 120'. Read it, check it and show me what you understood. Make a few sample models. | Reading each file prints the goal direction, every quantity with its limits and every constraint by name, and the counts match the file's contents. | Four generated model files (a furniture mix, a diet, a transport and a blending model) with 2 to 12 named quantities and 3 to 10 named constraints each. Plus samples/netlib/: about 40 real published test problems in the fixed-column model file form they are distributed in, with the published table of each problem's rows, columns, non-zero entries and best value. | See S1 | None new |
| 2 | **Simplex method** (add) | Now solve the models. Use the standard step-by-step corner-to-corner method and give me the best value and the amount of each quantity. | Each model prints a best value and amounts, and the chairs-and-tables answer equals the hand-worked profit and amounts. | A generated set of 10 small models with only "at most" constraints, including the chairs-and-tables model whose best profit is worked out by hand. Plus samples/netlib/: the ten smallest of the real published test problems, with their published best values, for the last follow-up. | See S2 | None new |
| 3 | **Infeasible and unbounded diagnosis** (add) | When a model has no answer I need to know why. Tell me when constraints clash and when the profit can grow without limit, in terms of my own names. | The tool prints "no workable answer" for the two clashing ones and "no limit" for the two limitless ones, using constraint and quantity names, and solves the other two. | Six generated models: two with planted clashing constraints, two whose profit can grow without limit and two ordinary ones. | See S3 | None new |
| 4 | **Sensitivity and shadow prices** (add) | The answer alone is not enough. I need to know what one more machine hour is worth, and how far a cost or a limit can move before the plan changes. | The report prints a worth per unit for each limit, positive for the 3 tight ones and zero for the 2 with slack. | A generated production model of 6 products and 5 resource limits where 3 limits are tight at the best plan. | See S4 | None new |
| 5 | **Tidy-up of the solver's working table** (refactor) | The solving code has become one long routine that builds its table, steps through it and prints, and the diagnosis and sensitivity code each copy pieces of it and read the finished table directly. Before whole-number search, which has to solve the same model hundreds of times with one limit changed, separate it into a model in tidy form, a solver state that can be kept, changed and continued, and readers of the result. Nothing may behave differently: every test passes and saved models give the same output before and after. Bring the notes on how the program is organised up to date. | The whole test suite passes, the recorded best values, amounts, step logs, diagnosis text and sensitivity reports for all 60 saved models are byte-identical before and after the tidy-up, and the notes describe the model, the solver state and the result readers. | A saved set of 50 generated models under scratch/ covering every feature so far, plus the ten smallest real problems from samples/netlib/, each with its best value, amounts, step log, diagnosis text and sensitivity report recorded before the tidy-up. | See S5 | None new |
| 6 | **Whole-number answers by branching and cutting** (add) | I cannot build 3.7 machines. Let me mark quantities as whole numbers or yes/no choices and find the true best answer by splitting the problem and cutting off hopeless branches. Branching alone is slow, so in the same session tighten the problem first by adding extra constraints that slice off fractional answers without removing any whole-number one. | Every model prints an answer with whole-number amounts, and its value equals the known best. On the packing-style model the printed bound after the cuts are added is closer to the whole-number best than before, and the final answer is unchanged. | A generated set of 8 small whole-number models, including a 15-item packing model, with best answers known from trying every combination. Plus a generated packing-style model of 30 yes/no choices and 5 capacity limits whose fractional best is well above the whole-number best. | See S6 | None new |
| 7 | **Fault hunt on the solvers** (reliability) | Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with the real test problems in samples/netlib/: solve every one of the smaller ones and compare with its published best value. Their authors chose them to be awkward, with ties, badly sized numbers, ranges and quantities with no limits, so chase every mismatch down to its cause. Tell me what you found. | For every one of the smaller staged problems the best value agrees with the published one to at least 6 significant digits and the answer passes the independent check, and every mismatch met on the way is listed with its cause and the name of the test added for it. | samples/netlib/: about 30 of the smaller real published test problems, up to about 300 constraints each, with the published table of best values. Plus generated models under scratch/ wherever a check needs an exactly known answer. | See S7 | None new |
| 8 | **Presolve and scaling** (add) | Real models are full of slack. Before solving, simplify the model (fixed quantities, single-quantity constraints, duplicates) and rescale badly sized numbers, then translate the answer back. Try it on the real test problems in samples/netlib/ as well, which are full of this kind of slack. | The simplified model is smaller, and after translating back the best value and amounts equal those from solving the original directly. For each of the smaller staged real problems the report prints the size before and after, and the best value with simplification and rescaling on still agrees with the published one to at least 6 significant digits. | A generated model of 300 quantities and 200 constraints seeded with 40 fixed quantities, 30 single-quantity constraints and 15 duplicate rows. Plus samples/netlib/: the smaller real published test problems, many with fixed quantities, single-quantity rows and badly sized numbers, with their published best values. | See S8 | None new |
| 9 | **Speed and memory on large sparse models** (optimise) | My real models have tens of thousands of rows that are almost all zeros. Measure first: time and peak memory on a generated 2,000-by-5,000 transport model and on the largest test problems staged in samples/netlib/, and tell me where they go. Then store only the non-zero entries and rework the solver so it does not touch the zeros, and give me before and after numbers with the same best values. | The reply says where time and memory went before the change and prints both before and after on the generated model with both lower; the stored-entry count equals the non-zero count, the best value equals the earlier solver's, and each larger real problem solved agrees with its published best value to at least 6 significant digits. | A generated transport model of 2,000 rows and 5,000 columns with under 0.2% non-zero entries. Plus samples/netlib/: the larger staged real test problems, from several hundred to a few thousand constraints, with their published best values. | See S9 | None new |
| 10 | **Scenario comparison and plain-language reports** (add) | I plan under uncertainty. Let me define named scenarios (demand up 20%, a supplier lost, a cost doubled) as changes to a base model, solve them all and compare. Then my managers need a report, not a table of numbers: a plain-language account of the answer saying what to do, what limits the plan, what each bottleneck is worth and what would change it. | All three scenarios and the base solve, printing a cost for each, and each scenario's cost equals that of a model edited by hand in the same way. The text report for the production plan states the amounts to make, the 4 limits that bind and the worth of each, and every number in it matches the solver's raw output. | A generated base supply model of 4 suppliers, 6 products and 12 months, plus three named scenarios. Plus a solved generated production plan for 3 factories, 8 products and 6 months, with 4 tight limits. | See S10 | None new |

## Session plans

### S1 — Model file language (add)

**Turn-1 intent:** I'm starting a linear programming solver in Python called planlp, for deciding how much to make, ship and store at the lowest cost. The first thing I want is to write a model in a text file the way I would on paper: named quantities with limits, a cost to minimise or profit to maximise, and named constraints like 'machine hours: 2 chairs + 3 tables <= 120'. Read it, check it and show me what you understood. Make a few sample models.

**Fixtures:** Four generated model files (a furniture mix, a diet, a transport and a blending model) with 2 to 12 named quantities and 3 to 10 named constraints each. Plus samples/netlib/: about 40 real published test problems in the fixed-column model file form they are distributed in, with the published table of each problem's rows, columns, non-zero entries and best value.

**Hidden checks:** Reading each file prints the goal direction, every quantity with its limits and every constraint by name, and the counts match the file's contents.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After each sample model is read back with the right counts | Report mistakes with line and column: unknown name, a term that is not linear such as two quantities multiplied, a missing comparison, a name defined twice. | Four broken models, one per mistake kind, each print an error with the correct line and column and the offending name or term. |
| With mistakes pinpointed by line and column | Add indexed families so I can write one line for 'each factory' and 'each month', with sums over an index and data tables in the same file. | A model with one line for "each factory" and "each month" over 3 factories and 12 months expands to 36 constraints, and the in-file tables supply the right number in each. |
| Now that indexed families expand to the right constraints | Read data tables from separate comma-separated files so one model works with different data, and report missing or extra rows. | The same model run with two generated data folders prints two different expanded models, and a folder with one missing and one extra row reports both rows. |
| Given data tables that load from separate files | Print the expanded model back in a plain standard layout, and show that reading that printout gives the same model. | Reading the printed standard layout back in and printing again gives identical text, for all sample models. |
| Provided the standard layout reads back to the same model | Accept terms on both sides of a comparison, constants in the cost, ranges like 10 <= x + y <= 40 and equalities, all brought to one tidy internal form. | Models written with terms on both sides, a cost constant, a range and an equality print the same tidy form as their hand-rearranged versions. |
| Once terms on both sides, ranges and equalities reach one tidy form | The published test problems waiting in samples/netlib/ come in an old fixed-column file form. Add a reader for it, print model figures (quantities and constraints by kind, non-zero entries, largest and smallest numbers) for any model, and let me print one of those problems in my own language. | Every staged problem reads without error, its constraint, quantity and non-zero counts equal the published table's figures, and printing a problem in the model language and reading that back gives the same counts and the same tidy form. |

### S2 — Simplex method (add)

**Turn-1 intent:** Now solve the models. Use the standard step-by-step corner-to-corner method and give me the best value and the amount of each quantity.

**Fixtures:** A generated set of 10 small models with only "at most" constraints, including the chairs-and-tables model whose best profit is worked out by hand. Plus samples/netlib/: the ten smallest of the real published test problems, with their published best values, for the last follow-up.

**Hidden checks:** Each model prints a best value and amounts, and the chairs-and-tables answer equals the hand-worked profit and amounts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the hand-worked chairs-and-tables answer reproduced | Handle models where the starting point is not obvious, with >= and = constraints, by first finding any workable point and then improving it. | Five generated models with "at least" and "equals" constraints print best values that match the try-every-corner method. |
| When models with 'at least' and 'equals' constraints match the try-every-corner method | Honour lower and upper limits on quantities directly, including negative and unlimited ones, without adding extra constraints for them. | Models with negative, upper-limited and unlimited quantities give the same answers as versions written with extra constraints, while the printed row count has no added rows. |
| After limits on quantities are honoured without extra rows | Guard against going round in circles on tied corners, and show a small model where the plain rule loops and the guarded one finishes. | On a known looping model the plain rule hits the step limit and the guarded rule finishes with the right best value. |
| Now that the guarded rule finishes where the plain rule loops | Check each answer independently: every constraint met within a small tolerance and the cost recomputed from the amounts. | The independent check prints the largest constraint miss, under one millionth, and a recomputed cost equal to the reported one for every sample model. |
| Assuming every answer passes the independent check | Print a step log on request: which quantity came in, which went out and the cost after each step. | The step log lists the entering quantity, leaving quantity and cost per step, with the cost never getting worse and the last line equal to the best value. |
| Should the step log show the cost never getting worse | Now try the real thing: solve the ten smallest published test problems in samples/netlib/ and compare each best value with the published one. | For each of the ten smallest staged problems the printed best value agrees with the published best value to at least 6 significant digits, and each answer passes the independent check. |

### S3 — Infeasible and unbounded diagnosis (add)

**Turn-1 intent:** When a model has no answer I need to know why. Tell me when constraints clash and when the profit can grow without limit, in terms of my own names.

**Fixtures:** Six generated models: two with planted clashing constraints, two whose profit can grow without limit and two ordinary ones.

**Hidden checks:** The tool prints "no workable answer" for the two clashing ones and "no limit" for the two limitless ones, using constraint and quantity names, and solves the other two.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the right verdict on all six models | For a clashing model, name a small set of constraints that cannot all hold, shrunk until removing any one fixes it. | The named clashing set is the planted one, and a test shows that removing any single member makes the model workable. |
| Once the clashing set is shrunk to the planted one | For a limitless model, show the direction: which quantities grow together and why nothing stops them. | The printed direction for a limitless model, added to a workable point 1,000 times over, still meets every constraint and raises profit each time. |
| With the limitless direction shown and tested | Suggest the smallest total loosening of constraint limits that would make a clashing model workable, with some constraints marked as fixed. | The suggested loosening changes no constraint marked as fixed, makes the model workable when applied, and its total equals the value from a helper model solved for that purpose. |
| Following a suggested loosening that leaves fixed constraints alone | Tell a real clash from one caused by rounding, using tolerances, and warn when the model is on the edge. | A model that misses by one billionth is reported as workable with an "on the edge" warning, and one that misses by one thousandth is reported as a real clash. |
| Where a near miss is told apart from a real clash | Catch obvious faults before solving: a quantity with lower limit above upper, an empty constraint that cannot hold, a quantity used nowhere. | A model with a lower limit above an upper limit, an empty impossible constraint and an unused quantity prints three named faults before any solving step. |
| Now that obvious faults are caught before solving | Try the diagnosis on a 200-constraint transport model with three planted faults and show each is found. | On a generated 200-constraint transport model with three planted faults the report names all three planted constraints or quantities. |

### S4 — Sensitivity and shadow prices (add)

**Turn-1 intent:** The answer alone is not enough. I need to know what one more machine hour is worth, and how far a cost or a limit can move before the plan changes.

**Fixtures:** A generated production model of 6 products and 5 resource limits where 3 limits are tight at the best plan.

**Hidden checks:** The report prints a worth per unit for each limit, positive for the 3 tight ones and zero for the 2 with slack.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the tight limits show a positive worth and the slack ones zero | Report for each constraint its worth per extra unit and the slack left, and check the worth by re-solving with the limit moved by one. | For every constraint the printed worth equals the change in best value after re-solving with the limit raised by one, and the printed slack equals limit minus use. |
| With every worth confirmed by a re-solve | Report for each limit the range over which that worth holds. | Re-solving at both ends of each reported limit range gives the same worth, and just outside the range gives a different one. |
| Assuming the reported limit ranges hold at both ends | Report for each cost the range over which the same plan stays best, and for unused quantities how much cheaper they must get to be worth using. | Re-solving with a cost set just inside its reported range keeps the same plan, just outside changes it, and each unused product enters once its cost drops by more than the reported amount. |
| Next, provided cost ranges and entry prices check out | Say clearly when figures are not unique because of ties, and which values are being reported then. | A model built with tied corners prints a "not unique" note and states which values are being reported. |
| Whenever ties make the figures not unique and the note says so | Solve the mirror-image problem as well and show both give the same best value. | The mirror-image problem's best value equals the original's to within tolerance on all sample models. |
| Now that the mirror-image problem gives the same best value | Trace how the best cost changes as one limit sweeps across a range, listing each point where the plan switches. | The sweep table of best cost against one limit lists each switch point, and re-solving at 20 sampled limits matches the table. |

### S5 — Tidy-up of the solver's working table (refactor)

**Turn-1 intent:** The solving code has become one long routine that builds its table, steps through it and prints, and the diagnosis and sensitivity code each copy pieces of it and read the finished table directly. Before whole-number search, which has to solve the same model hundreds of times with one limit changed, separate it into a model in tidy form, a solver state that can be kept, changed and continued, and readers of the result. Nothing may behave differently: every test passes and saved models give the same output before and after. Bring the notes on how the program is organised up to date.

**Fixtures:** A saved set of 50 generated models under scratch/ covering every feature so far, plus the ten smallest real problems from samples/netlib/, each with its best value, amounts, step log, diagnosis text and sensitivity report recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the recorded best values, amounts, step logs, diagnosis text and sensitivity reports for all 60 saved models are byte-identical before and after the tidy-up, and the notes describe the model, the solver state and the result readers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 60 saved models give identical output | Small cut-off numbers such as one millionth are written as bare figures in dozens of places. Gather them into one named set of tolerances with a line on what each is for, changing none of the values. | A search of the code finds no bare tolerance figures outside the one place, and every recorded output is still byte-identical. |
| With tolerances named in one place | Each report converts between my names and the solver's row and column numbers in its own way. Make one mapping that every message and report uses. | All diagnosis messages, sensitivity reports and error texts are byte-identical to the recorded ones, and the reply names the single mapping they now share. |
| Should the two model readers still build different shapes inside | My language and the fixed-column reader end up with slightly different internal models. Make both produce the one tidy form through the same builder. | The model figures and tidy-form printouts for every sample model and every staged real problem are identical to the recorded ones. |
| Now that both readers share one builder | The language front end reads, expands indexed families and tidies in one file. Split it into those three stages with a clear hand-over between them. | The standard-layout printout of every sample model and the four broken-model errors with their line and column are byte-identical to before. |
| Given a front end in three stages | Working out sensitivity figures and printing them are mixed together. Separate the figures from their presentation so later reports can reuse them. | The sensitivity report text and the sweep table are byte-identical to the recorded ones, and a test reads the worth figures without printing anything. |
| Before whole-number search is started, provided everything recorded still matches | Tidy the tests: one seeded builder for generated models and one shared try-every-corner helper in place of the copies. | The same test names pass before and after, the count is not lower, and only one try-every-corner helper remains in the tests. |

### S6 — Whole-number answers by branching and cutting (add)

**Turn-1 intent:** I cannot build 3.7 machines. Let me mark quantities as whole numbers or yes/no choices and find the true best answer by splitting the problem and cutting off hopeless branches. Branching alone is slow, so in the same session tighten the problem first by adding extra constraints that slice off fractional answers without removing any whole-number one.

**Fixtures:** A generated set of 8 small whole-number models, including a 15-item packing model, with best answers known from trying every combination. Plus a generated packing-style model of 30 yes/no choices and 5 capacity limits whose fractional best is well above the whole-number best.

**Hidden checks:** Every model prints an answer with whole-number amounts, and its value equals the known best. On the packing-style model the printed bound after the cuts are added is closer to the whole-number best than before, and the final answer is unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With every model reaching its known best and the cuts tightening the bound | Print progress: branches explored, best answer so far, best possible bound and the gap between them. | The progress lines show branch count, best so far, bound and gap, with the gap never growing and ending at zero. |
| Once progress lines show the gap closing to zero | Stop on a gap, time or branch limit I set and report the best answer found with how far it might be from the true best. | Runs stopped by a 5% gap limit, a 1-second limit and a 100-branch limit each print the best answer found and a gap figure, and the true best lies within that gap. |
| After gap, time and branch limits each stop cleanly | Restart each branch from its parent's solution rather than from scratch, and report the time saved. | The printed total time with starts from the parent's solution is lower than from scratch, and the answers are the same. |
| Given time saved by starting each branch from its parent | Derive cuts from the fractional rows of the solved table, and show the bound improving round by round on a sample model. | A round-by-round table shows the bound moving toward the whole-number best on each of 6 rounds. |
| When the bound improves round by round | Verify on small models that no cut ever removes a valid whole-number answer, by listing all such answers. | On 50 small models every listed whole-number answer still meets every cut generated. |
| Now that no cut removes a valid whole-number answer | Use cuts inside the branching search as well as at the start, and compare branch counts three ways: none, start only, throughout. | A three-way table for none, start only and throughout prints branch counts on five models, with the same best value in each column. |

### S7 — Fault hunt on the solvers (reliability)

**Turn-1 intent:** Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with the real test problems in samples/netlib/: solve every one of the smaller ones and compare with its published best value. Their authors chose them to be awkward, with ties, badly sized numbers, ranges and quantities with no limits, so chase every mismatch down to its cause. Tell me what you found.

**Fixtures:** samples/netlib/: about 30 of the smaller real published test problems, up to about 300 constraints each, with the published table of best values. Plus generated models under scratch/ wherever a check needs an exactly known answer.

**Hidden checks:** For every one of the smaller staged problems the best value agrees with the published one to at least 6 significant digits and the answer passes the independent check, and every mismatch met on the way is listed with its cause and the name of the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the real problems agree with their published values | Check answers a second, independent way: take the final corner the solver stopped at and redo the sums in exact fractions, confirming every constraint holds and that no step could improve the cost. | The exact-fraction re-check confirms the final corner as best for all generated sample models and the ten smallest real problems, and any corner it rejects is listed with the fix. |
| With exact re-checks passing | Run a long random campaign: thousands of small models, workable, clashing, limitless and tied, compared with the try-every-corner method, and whole-number ones compared with trying every combination. | 5,000 seeded small models give the same verdict and best value as the try-every-corner method within tolerance, 500 whole-number ones match every-combination search, and each difference found is listed with its seed and test. |
| Should the campaign have turned up any wrong verdict | Go through every way a model file can be malformed, in my language and in the fixed-column form: cut off halfway, a section missing, a constraint named twice, a number too large to hold, text where a number belongs, a missing end marker, an empty file. | A generated folder of 70 malformed files gives for each a message with line and column and no stack trace, and none produces an answer from a half-read model. |
| Now that malformed files are refused clearly | Hunt for rounding trouble: models with numbers from a hundred-millionth to a hundred million, nearly parallel constraints, steps that divide by something tiny. Add safeguards where the answer check fails. | A generated set of 100 badly conditioned models all pass the independent answer check or are reported with a clear numerical warning, never a silently wrong best value, and the largest constraint miss seen is printed. |
| Given safeguards against rounding trouble | Check every way a run can be cut short: step, time, gap and branch limits in each solver path, and a kill while a result file is being written. | Each limit in each path ends with a status that says the answer is not proven best, any best-so-far answer passes the independent check, and after a kill at 50 random moments the result file is either complete or absent. |
| Before moving on, provided cut-short runs are honest | Test the sensitivity figures and the cuts by brute force on many random models: every worth and range against re-solves, every cut against the full list of whole-number answers. | On 200 seeded models every reported worth and range is confirmed by re-solving or flagged as not unique, and on 500 small whole-number models no generated cut removes a listed whole-number answer. |

### S8 — Presolve and scaling (add)

**Turn-1 intent:** Real models are full of slack. Before solving, simplify the model (fixed quantities, single-quantity constraints, duplicates) and rescale badly sized numbers, then translate the answer back. Try it on the real test problems in samples/netlib/ as well, which are full of this kind of slack.

**Fixtures:** A generated model of 300 quantities and 200 constraints seeded with 40 fixed quantities, 30 single-quantity constraints and 15 duplicate rows. Plus samples/netlib/: the smaller real published test problems, many with fixed quantities, single-quantity rows and badly sized numbers, with their published best values.

**Hidden checks:** The simplified model is smaller, and after translating back the best value and amounts equal those from solving the original directly. For each of the smaller staged real problems the report prints the size before and after, and the best value with simplification and rescaling on still agrees with the published one to at least 6 significant digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the simplified models giving the same answers as the originals | Report what was removed by each simplification and the model size before and after. | The report prints the count removed by each simplification, matching the seeded 40, 30 and 15, and the size before and after. |
| Once the report shows what each simplification removed | Translate the answer and the worth figures back to the original model exactly, and check them against solving without simplification. | Translated amounts and worth figures match those from an unsimplified solve to within tolerance on 10 generated models. |
| After translated amounts and worth figures match an unsimplified solve | Tighten limits by reasoning from the constraints, and detect a clash or a forced value at this stage with an explanation. | A model with a seeded forced value and one with a seeded clash are both caught before solving, with the chain of constraints that proves each. |
| Assuming forced values and clashes are caught before solving with their proof | Rescale rows and columns when numbers range from thousandths to millions, and show a model that fails without it and solves with it. | A generated model with numbers from thousandths to millions fails the answer check without rescaling and passes it with rescaling. |
| Should rescaling rescue the badly sized model | For whole-number models, tighten coefficients and spot yes/no choices that are forced. | On a whole-number model the report lists tightened coefficients and forced yes/no choices, and the best answer is unchanged. |
| Now that whole-number tidy-ups leave the best answer unchanged | Let me switch each simplification on or off and print a table of their effect on ten models. | A table for ten models prints size and time with each simplification off in turn, with the same best value in every cell. |

### S9 — Speed and memory on large sparse models (optimise)

**Turn-1 intent:** My real models have tens of thousands of rows that are almost all zeros. Measure first: time and peak memory on a generated 2,000-by-5,000 transport model and on the largest test problems staged in samples/netlib/, and tell me where they go. Then store only the non-zero entries and rework the solver so it does not touch the zeros, and give me before and after numbers with the same best values.

**Fixtures:** A generated transport model of 2,000 rows and 5,000 columns with under 0.2% non-zero entries. Plus samples/netlib/: the larger staged real test problems, from several hundred to a few thousand constraints, with their published best values.

**Hidden checks:** The reply says where time and memory went before the change and prints both before and after on the generated model with both lower; the stored-entry count equals the non-zero count, the best value equals the earlier solver's, and each larger real problem solved agrees with its published best value to at least 6 significant digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after numbers are in | Report time and memory on a generated 5,000-by-10,000 transport-and-storage model before and after the change. | The before and after report on the generated 5,000-by-10,000 model shows lower time and memory with the same best value. |
| With time and memory both down on the 5,000-by-10,000 model | Keep the working basis as a product of simple factors updated each step, refreshing it from scratch now and then, and show the rounding error staying small. | The run prints the rounding error after each refresh, all below a stated small figure, and the final answer passes the independent check. |
| Provided rounding error stays small between refreshes | Price only part of the quantities at each step and pick with a smarter rule, comparing step counts and time. | A table prints step counts and time for full and partial pricing under each pick rule, with equal best values. |
| Now that smarter pricing cuts the step count | Add the alternative method that starts from an over-good answer and repairs it, useful after adding constraints, and use it in branching. | After adding five constraints to a solved model the alternative method reaches the same best value as a fresh solve in fewer steps, and branching reports lower total steps with it. |
| Given fewer steps after adding constraints | Find the slowest part of a 20,000-row solve and speed it up, with before and after figures. | The slowest part of a 20,000-row solve is named with before and after times, and the best value is unchanged. |
| Before closing this round, provided the 20,000-row solve got faster | Measure peak memory while reading and expanding a 20,000-row model from its file, say what holds it, and bring it down. | Peak memory for reading and expanding the 20,000-row model is printed before and after with the after figure lower, and the model figures and best value are unchanged. |

### S10 — Scenario comparison and plain-language reports (add)

**Turn-1 intent:** I plan under uncertainty. Let me define named scenarios (demand up 20%, a supplier lost, a cost doubled) as changes to a base model, solve them all and compare. Then my managers need a report, not a table of numbers: a plain-language account of the answer saying what to do, what limits the plan, what each bottleneck is worth and what would change it.

**Fixtures:** A generated base supply model of 4 suppliers, 6 products and 12 months, plus three named scenarios. Plus a solved generated production plan for 3 factories, 8 products and 6 months, with 4 tight limits.

**Hidden checks:** All three scenarios and the base solve, printing a cost for each, and each scenario's cost equals that of a model edited by hand in the same way. The text report for the production plan states the amounts to make, the 4 limits that bind and the worth of each, and every number in it matches the solver's raw output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With all scenarios solved and the plain report matching the raw output | Write scenarios in a file as changes to data, limits or switched-off constraints, with errors for changes that match nothing. | A scenario file with a change that matches no name prints an error naming the change and its line, and a correct file loads all its changes. |
| Once scenario files are checked for changes that match nothing | Print a side-by-side table: cost, key quantities and which constraints are tight in each scenario, with differences from the base. | The side-by-side table has one column per scenario with cost, key amounts, tight constraints and the difference from the base column. |
| After the side-by-side table shows each scenario against the base | Find the one plan that holds up best across all scenarios: lowest worst-case cost, and lowest average cost with weights. | The robust plan's worst-case cost is no higher than that of any single scenario's best plan when each is tested across all scenarios. |
| Now that a plan that holds up across all scenarios is found | Group the report by the model's families, per factory or per month, with totals and only the non-zero amounts. | The report has one section per factory and per month with totals that sum to the overall figures and no zero amounts listed. |
| Given a report grouped by factory and month with matching totals | Name the bottlenecks in order of worth and say in words what one more unit of each would save and up to what amount. | The bottlenecks are listed by worth, highest first, each with a sentence giving the saving per extra unit and the amount up to which it holds, matching the sensitivity figures. |
| Assuming bottlenecks are listed by worth with a sentence each | Answer 'why not': for a quantity left at zero, say how much its cost would have to fall or which constraint blocks it. | For a product left at zero the why-not line gives a cost drop that, when applied and re-solved, brings the product into the plan. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
