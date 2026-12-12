# satisfiability-solver-and-puzzle-modeller — Satisfiability solver and puzzle modeller

## Persona

Operations researcher who tries each change on generated scheduling and grid-puzzle problems and reports the answers and timings.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am an operations researcher and I need a logic solver of my own to answer yes-or-no planning questions: can these shifts be staffed, can this timetable work, does this grid puzzle have a solution. The hard parts are that plain trial and error collapses on anything beyond toy size, that a 'no solution' answer is worthless unless it can be proved and explained, and that nobody wants to write problems as thousands of raw true-or-false clauses. The product needs a fast search core that learns from dead ends, proof output with an independent checker, a readable modelling language for scheduling and puzzles, counting and arithmetic constraints, explanations of why a model cannot be satisfied, best-solution search, and a benchmark suite with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Formula input and basic search** (add) | Read a problem written as a list of clauses in a simple text format, numbers for variables and a minus sign for 'not', and tell me whether all clauses can be true at once, with a satisfying assignment when they can. Make some small sample problems, both solvable and not. | The solver prints "satisfiable" with an assignment for the 12 and "unsatisfiable" for the 8, and each printed assignment makes every clause true. | Twenty generated clause files of 10 to 50 variables, 12 built with a hidden solution and 8 built to have none. | See S1 | None new |
| 2 | **Unit propagation** (add) | The search wastes time. When a clause has only one option left, that option is forced; follow all such forced choices straight away, and do it efficiently on big problems. | The solver gives the same answer as before with far fewer decisions, and the printed forced-value count is above zero. | A generated problem of 2,000 variables and 8,000 clauses with a hidden solution and a long chain of forced values. | See S2 | None new |
| 3 | **Conflict learning** (add) | When the search hits a dead end, work out the real cause, remember it as a new clause so the same mistake is never repeated, and jump back to the right point instead of just one step. | All 30 answers match the earlier solver and the printed dead-end totals are lower with learning on. | A generated set of 30 problems of 100 to 300 variables at the hard clause ratio, half with hidden solutions. | See S3 | None new |
| 4 | **Restarts and heuristics** (add) | The solver sometimes gets stuck in a bad corner. Choose the next variable by how often it was involved in recent dead ends, and restart the search from time to time while keeping what was learned. | The log shows restart counts above zero, all 10 answers are correct, and the learned-clause count never resets to zero at a restart. | A generated set of 10 medium problems of 500 to 2,000 variables, a mix of random and structured ones. | See S4 | None new |
| 5 | **Proof output and checking** (add) | When the answer is 'no solution' I need proof. Write out every learned clause in order as a proof file, and build a separate checker that confirms each step follows from what came before. | For each problem the solver writes a proof file and the checker prints "proof accepted" after reading every step. | Fifteen generated unsatisfiable problems of 50 to 400 variables, including slot-packing ones. | See S5 | None new |
| 6 | **Modelling language to formulas** (add) | I do not want to write raw clauses. Give me a small language with named yes-or-no variables, tables of them indexed by things like nurse and shift, and logical statements (and, or, not, implies, exactly-one), translated to clauses for the solver. | Translating it prints the variable and clause counts, and the solver's answer satisfies every statement when checked against the model. | A generated model file for 4 nurses and 3 shifts using named variables, an indexed table and each of the five statement kinds. | See S6 | None new |
| 7 | **Cardinality and arithmetic constraints** (add) | Scheduling needs counting: at least 2 nurses per shift, at most 5 shifts per nurse per week, and small whole-number sums. Add these to the language with compact translations. | The printed answer has 2 or more nurses on each of the 21 shifts and no nurse with more than 5, by a count script over the output. | A generated staffing case of 8 nurses, 7 days and 3 shifts needing at least 2 nurses per shift and at most 5 shifts per nurse. | See S7 | None new |
| 8 | **Unsatisfiable-core extraction** (add) | When a model has no solution, telling me 'no' is not enough. Tell me which of my named rules clash, as a small set I can read. | The tool prints "no solution" and a list of rule names that includes the planted clash and is far shorter than 40. | A generated model of 40 named rules for a small roster in which 4 rules were planted to clash. | See S8 | None new |
| 9 | **Optimisation by repeated solving** (add) | Often I want the best answer, not any answer: fewest unfilled requests, lowest cost. Let a model state something to minimise and find the best by solving again and again with a tighter bound. | The run prints the bound of each round going down, ends with a best cost of 37, and the final round below 37 is unsatisfiable. | A generated assignment model of 12 tasks and 5 workers with costs, whose lowest total cost of 37 is known from exhaustive trial. | See S9 | None new |
| 10 | **Benchmark suite and reports** (add) | I want to know where the solver stands and catch slowdowns. Build a benchmark set of generated problems of several kinds and a runner that reports results in a table. | The runner prints a table with one row per problem showing answer, time and dead ends, and all 24 answers match the known ones. | A generated benchmark set of 24 problems, random and slot-packing kinds, each with a known answer. | See S10 | None new |

## Session plans

### S1 — Formula input and basic search (add)

**Turn-1 intent:** Read a problem written as a list of clauses in a simple text format, numbers for variables and a minus sign for 'not', and tell me whether all clauses can be true at once, with a satisfying assignment when they can. Make some small sample problems, both solvable and not.

**Fixtures:** Twenty generated clause files of 10 to 50 variables, 12 built with a hidden solution and 8 built to have none.

**Hidden checks:** The solver prints "satisfiable" with an assignment for the 12 and "unsatisfiable" for the 8, and each printed assignment makes every clause true.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report bad input with line numbers: a variable number above the declared count, a clause that never ends, a wrong clause count or stray text. | Four bad files, one per mistake kind, each print an error with the right line number and no answer. |
| If bad input is reported | Check every 'satisfiable' answer by testing the assignment against all clauses before printing it. | With a test switch that corrupts one assigned value, the built-in check catches it and the solver prints an internal error instead of "satisfiable". |
| If answers are self-checked | Tidy the input first: drop clauses that contain a variable and its opposite, remove repeated entries, and treat an empty clause as an immediate 'no'. | A file with tautology clauses and repeated entries prints the counts removed, and a file holding an empty clause answers "unsatisfiable" with zero decisions. |
| Once tidying works | Write a generator for random problems of a chosen size and clause-to-variable ratio with a fixed seed, and check the solver against exhaustive trial on 500 small ones. | Generating twice with the same seed gives identical files, and the solver agrees with exhaustive trial on all 500 problems of up to 16 variables. |
| If the solver matches exhaustive trial | Add a time limit and a step limit that end with 'unknown' and a count of the work done. | A hard generated problem run with a 1-second limit and with a 1,000-step limit ends each time with "unknown" and a count of work done. |
| Once limits work | Print run figures: decisions, dead ends, deepest level and time, in a fixed layout I can compare between runs. | The run figures print in the same four-line layout every time, and two runs on the same file give the same decisions and dead-end counts. |

### S2 — Unit propagation (add)

**Turn-1 intent:** The search wastes time. When a clause has only one option left, that option is forced; follow all such forced choices straight away, and do it efficiently on big problems.

**Fixtures:** A generated problem of 2,000 variables and 8,000 clauses with a hidden solution and a long chain of forced values.

**Hidden checks:** The solver gives the same answer as before with far fewer decisions, and the printed forced-value count is above zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Use the trick of watching just two entries per clause so most clauses are not touched on each step, and show the speed-up on a 50,000-clause problem. | On a generated 50,000-clause problem the printed time with two watched entries is lower than without, and the answer and assignment check are the same. |
| If the speed-up is shown | Record for every forced value which clause forced it, and print that chain for any variable on request. | Asking for the reason chain of a forced variable prints clauses that each have all other entries false at that point, ending at a decision or an input single-entry clause. |
| If the reasons are recorded | Treat two-entry clauses in a faster special way and report the gain. | The printed time on a problem with 60% two-entry clauses is lower with the special handling, with the same answer. |
| Once two-entry clauses are faster | Before search starts, fix variables that only ever appear one way round and follow up single-entry clauses, reporting how much the problem shrank. | The shrink report prints variables fixed and clauses removed before search, and the answer on the shrunk problem matches the answer on the original. |
| If the problem shrinks | Add a self-check mode that confirms after every step that no forced value was missed and no watched entry is wrong. | Self-check mode runs 200 generated problems with zero reported missed forced values or wrong watches. |
| Once the self-check is clean | Report forced values per second on a large generated problem and remove the worst slowdown. | The run prints forced values per second before and after the fix on a 200,000-clause generated problem. |

### S3 — Conflict learning (add)

**Turn-1 intent:** When the search hits a dead end, work out the real cause, remember it as a new clause so the same mistake is never repeated, and jump back to the right point instead of just one step.

**Fixtures:** A generated set of 30 problems of 100 to 300 variables at the hard clause ratio, half with hidden solutions.

**Hidden checks:** All 30 answers match the earlier solver and the printed dead-end totals are lower with learning on.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show on a structured problem, such as fitting 9 items in 8 slots, how many dead ends the old and new searches need. | On the 9-items-in-8-slots problem both searches print "unsatisfiable", and the dead-end count with learning is a small fraction of the count without. |
| If learning cuts dead ends | Shorten each learned clause by removing entries that follow from the others, and report average length before and after. | The printed average learned-clause length after shortening is lower than before on the 30 problems, with the same answers. |
| If learned clauses get shorter | Score learned clauses by how useful they look and throw away the weakest half from time to time, keeping memory in check. | The learned-clause count printed over time drops by about half at each clean-out, and answers are unchanged. |
| Once clean-out works | Prove the solver still agrees with exhaustive trial on 2,000 small random problems with learning and clean-out on. | A test of 2,000 small random problems with learning and clean-out on prints zero disagreements with exhaustive trial. |
| If the answers still agree | Print the learned clause and the jump-back level for each dead end in a trace mode, for a small example I can follow by hand. | The trace for a 12-variable example prints, per dead end, a learned clause and a jump-back level that match a hand-worked sheet stored with the test. |
| Once the trace is readable | Solve a generated 5,000-variable scheduling-style problem and report time, dead ends and learned-clause counts. | The 5,000-variable scheduling-style problem is solved, its assignment passes the clause check, and time, dead ends and learned-clause counts are printed. |

### S4 — Restarts and heuristics (add)

**Turn-1 intent:** The solver sometimes gets stuck in a bad corner. Choose the next variable by how often it was involved in recent dead ends, and restart the search from time to time while keeping what was learned.

**Fixtures:** A generated set of 10 medium problems of 500 to 2,000 variables, a mix of random and structured ones.

**Hidden checks:** The log shows restart counts above zero, all 10 answers are correct, and the learned-clause count never resets to zero at a restart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Remember each variable's last value and try it first after a restart, and show the effect on ten sample problems. | A table for the ten problems prints dead ends with and without remembered values, lower in total with them. |
| If remembered values help | Offer two restart schedules, one fixed pattern and one that reacts to how the search is going, and compare them. | The two restart schedules print their restart points and a side-by-side table of time and dead ends for the ten problems. |
| If the schedules are compared | Make choosing the next variable fast with a priority structure, and report decisions per second before and after. | Decisions per second printed after adding the priority structure is higher than before on a 20,000-variable problem. |
| Once choosing is fast | Add a seed for tie-breaking so runs can be repeated exactly, and show the spread of times across 20 seeds. | Two runs with the same seed print identical run figures, and a table shows lowest, middle and highest time across 20 seeds. |
| If seeded runs repeat | Let me set the main knobs from the command line and a settings file, with a printout of the settings actually used. | Settings given on the command line override the settings file, and the printed list of settings used shows the overriding values. |
| Once settings are printed | Run all settings combinations over a set of 50 generated problems and print a table of solved counts and total time. | The table has one row per settings combination with solved count out of 50 and total time, and every reported answer is verified. |

### S5 — Proof output and checking (add)

**Turn-1 intent:** When the answer is 'no solution' I need proof. Write out every learned clause in order as a proof file, and build a separate checker that confirms each step follows from what came before.

**Fixtures:** Fifteen generated unsatisfiable problems of 50 to 400 variables, including slot-packing ones.

**Hidden checks:** For each problem the solver writes a proof file and the checker prints "proof accepted" after reading every step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the checker independent of the solver's search code, and show it rejecting a proof with one line altered. | A proof with one entry changed in one line is rejected with the number of the failing step, and the checker's source imports none of the solver's search files. |
| If altered proofs are rejected | Record clause deletions in the proof so the checker does not carry clauses the solver has dropped, and report checker time with and without. | With deletions recorded the checker accepts the same proofs, and its printed time and peak clause count are lower. |
| If deletions speed up checking | Have the checker work backwards from the final contradiction and skip steps that were never needed, printing how many it skipped. | The backward checker accepts each proof and prints a skipped-step count above zero. |
| Once unneeded steps are skipped | Write a trimmed proof containing only the needed steps and show it still checks. | The trimmed proof file has fewer lines than the full one and the checker accepts it. |
| If the trimmed proof checks | Offer a compact binary proof file besides the text one and check both give the same verdict. | The binary proof file is smaller than the text one and both get the same verdict on all 15 problems. |
| Once both forms check | Run solve-then-check on 200 unsatisfiable generated problems and report any proof that fails, with timings. | The batch run prints 200 problems solved, 200 proofs accepted, zero failures, and solve and check times. |

### S6 — Modelling language to formulas (add)

**Turn-1 intent:** I do not want to write raw clauses. Give me a small language with named yes-or-no variables, tables of them indexed by things like nurse and shift, and logical statements (and, or, not, implies, exactly-one), translated to clauses for the solver.

**Fixtures:** A generated model file for 4 nurses and 3 shifts using named variables, an indexed table and each of the five statement kinds.

**Hidden checks:** Translating it prints the variable and clause counts, and the solver's answer satisfies every statement when checked against the model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the answer back in the model's own names, for example which nurse works which shift, rather than variable numbers. | The answer prints lines such as "nurse 2 works shift 1" for each true table entry, and each shift has exactly one nurse as the model demands. |
| If answers use model names | Report model mistakes with line and column: unknown name, index out of range, wrong number of indexes, mismatched brackets. | Four broken models each print an error with the right line and column for the unknown name, out-of-range index, wrong index count and bad bracket. |
| If model mistakes are pinpointed | Translate nested statements without the clause count exploding, by introducing helper variables, and show clause counts both ways. | For a deeply nested statement the helper-variable translation prints a far lower clause count than the direct one, and both give the same answer. |
| Once the translation stays small | Add 'for every' and 'there is some' over index ranges with filters, such as every pair of different nurses. | A "for every pair of different nurses" statement produces the number of pairs times the instances per pair, and the solution respects all of them. |
| If ranges with filters work | Model a number-placement grid puzzle of size 9 and a queens-on-a-board puzzle of size 20 in the language and solve both. | The printed 9-by-9 grid has every row, column and box holding 1 to 9 once, and the 20 queens share no row, column or diagonal, both by a separate check script. |
| Once both puzzles solve | Let a model read its sizes and fixed data from a separate data file so one model serves many cases. | One model run with three generated data files of different sizes prints three answers sized to match each file. |

### S7 — Cardinality and arithmetic constraints (add)

**Turn-1 intent:** Scheduling needs counting: at least 2 nurses per shift, at most 5 shifts per nurse per week, and small whole-number sums. Add these to the language with compact translations.

**Fixtures:** A generated staffing case of 8 nurses, 7 days and 3 shifts needing at least 2 nurses per shift and at most 5 shifts per nurse.

**Hidden checks:** The printed answer has 2 or more nurses on each of the 21 shifts and no nurse with more than 5, by a count script over the output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Offer more than one translation for 'at most k of n' and pick by size, reporting clauses and helper variables for n=100, k=10. | For n=100 and k=10 a table prints clauses and helper variables for each translation and marks the chosen one as the smallest. |
| If translations are compared | Add weighted sums, such as total cost of chosen items at most 500, and check them against exhaustive trial on small cases. | Weighted-sum limits on 300 generated cases of up to 12 items agree with exhaustive trial in every case. |
| If weighted sums agree | Add whole-number variables with a small range, with equals, less-than, plus and 'all different' between them. | Small models with whole-number variables give values that satisfy equals, less-than, plus and all-different when checked by a script. |
| Once whole numbers work | Add 'no more than 3 in a row' and 'at least 2 rest slots after a night' style sequence rules as ready-made statements. | In the solved roster no person has more than 3 shifts in a row and every night is followed by at least 2 rest slots, by a scan of the output. |
| If sequence rules work | Build a full staffing model, 30 people, 28 days, 3 shifts with skills and requests, generate data for it and solve it. | The generated 30-person, 28-day, 3-shift case is solved and the answer file holds one entry per person per day. |
| Once the staffing model solves | Print the roster as a text table and run an independent check of every rule against it. | The roster prints as a 30-row by 28-column text table, and the independent checker prints zero rule breaks across all rules. |

### S8 — Unsatisfiable-core extraction (add)

**Turn-1 intent:** When a model has no solution, telling me 'no' is not enough. Tell me which of my named rules clash, as a small set I can read.

**Fixtures:** A generated model of 40 named rules for a small roster in which 4 rules were planted to clash.

**Hidden checks:** The tool prints "no solution" and a list of rule names that includes the planted clash and is far shorter than 40.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Shrink the clashing set until removing any one rule makes the rest satisfiable, and report the sizes before and after. | The shrunken set is the 4 planted rules, its size before and after is printed, and removing any one of them makes the rest solvable in a test. |
| If the set is minimal | Report the clash in model terms, with rule names and line numbers, never clause numbers. | The clash report shows rule names with model line numbers and contains no clause or variable numbers. |
| If the clash is readable | Solve under temporary assumptions, such as 'suppose nurse 7 is off on Monday', without rebuilding the problem, and report which assumptions caused a failure. | Solving under 5 assumptions returns a failure naming the 2 seeded assumptions that conflict, with the printed clause count unchanged between calls. |
| Once assumptions work | Find several different clashing sets, not just one, up to a number I choose. | With three planted clashes and a limit of 3, three different rule sets are printed, each unsolvable on its own. |
| If several sets are found | Suggest the smallest group of rules to relax so the model becomes solvable, treating some rules as must-keep. | The suggested relax group, once removed, makes the model solvable, contains no must-keep rule, and no smaller group works in an exhaustive test on this model. |
| Once relaxations are suggested | Try it on the staffing model with three deliberately planted contradictions and show each is found. | On the staffing model with three planted contradictions the report lists three clashes, each naming its planted rules. |

### S9 — Optimisation by repeated solving (add)

**Turn-1 intent:** Often I want the best answer, not any answer: fewest unfilled requests, lowest cost. Let a model state something to minimise and find the best by solving again and again with a tighter bound.

**Fixtures:** A generated assignment model of 12 tasks and 5 workers with costs, whose lowest total cost of 37 is known from exhaustive trial.

**Hidden checks:** The run prints the bound of each round going down, ends with a best cost of 37, and the final round below 37 is unsatisfiable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep learned clauses between rounds instead of starting cold, and show the time saved. | The printed total time with learned clauses kept is lower than with cold starts, and the best cost is the same. |
| If rounds reuse earlier work | Offer both stepping the bound down and halving the range, and compare them on three models. | Step-down and halving print their round counts and times on three models and reach the same best values. |
| If the two strategies are compared | Support soft rules with weights, where breaking one costs its weight, and minimise the total. | A model with 20 weighted soft rules reports a lowest broken-weight total equal to the exhaustive result. |
| Once soft rules work | Print the best answer found so far with its gap to the proven bound whenever a time limit stops the search. | With a short time limit the output shows the best answer so far, the proven bound and the gap between them, with the best never below the bound. |
| If the gap is reported | Allow two goals in priority order, such as cover first and fairness second. | With cover first and fairness second, the answer has the best cover value, and no other answer with that cover has better fairness in an exhaustive test. |
| Once priorities work | List all solutions, or count them, for small models, with a way to treat some variables as the only ones that matter. | The count for a small model equals exhaustive trial, and limiting to chosen variables gives the count of distinct value sets on those variables. |

### S10 — Benchmark suite and reports (add)

**Turn-1 intent:** I want to know where the solver stands and catch slowdowns. Build a benchmark set of generated problems of several kinds and a runner that reports results in a table.

**Fixtures:** A generated benchmark set of 24 problems, random and slot-packing kinds, each with a known answer.

**Hidden checks:** The runner prints a table with one row per problem showing answer, time and dead ends, and all 24 answers match the known ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Include random, slot-packing, grid-puzzle, queens, graph-colouring and staffing families at three sizes each, all generated from fixed seeds. | The set folder holds 18 groups (six families at three sizes), and generating it again from the same seeds gives byte-identical files. |
| If the families are generated | Verify every result in the run: assignments against clauses, 'no' answers through the proof checker. | The run table gains a verified column that reads "yes" on every row, from the assignment check or the proof checker. |
| If every result is verified | Save results to a file and compare two saved runs, flagging problems that got slower by more than a set share or changed answer. | Comparing two saved runs flags the one problem seeded to be 50% slower and the one whose answer was altered in the file. |
| Once runs can be compared | Profile the slowest family and speed up the worst part, showing the before and after table. | A before and after table for the slowest family shows a lower total time with the same answers. |
| If the family got faster | Add a memory ceiling and report peak memory per problem. | Each row shows peak memory, and a problem run under a low ceiling ends with a "memory limit" status instead of crashing. |
| Once memory is reported | Write a summary report to a text file: solved counts per family, time totals, the hardest problems and the settings used. | The summary file lists solved counts per family, total times, the five hardest problems and the settings used, matching the run table. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
