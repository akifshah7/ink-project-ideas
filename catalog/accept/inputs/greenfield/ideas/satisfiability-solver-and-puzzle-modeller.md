# satisfiability-solver-and-puzzle-modeller — Satisfiability solver and puzzle modeller

## Persona

Operations researcher who wants each change tried on generated scheduling and grid-puzzle problems and on published benchmark problems, and asks for the answers and timings.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake project that builds one executable, satsolve, with a CTest smoke test; the smoke check solves a three-clause formula held in the code and prints "satisfiable" with its assignment and "satsolve smoke ok". Use only the C++ standard library: no outside packages and no network. samples/satlib/ already holds real published benchmark problems in clause-file form (uniform random 3-SAT groups of several sizes), staged before the first session. Generated problems, proofs and timing tables go under scratch/, which is not kept in the repository.

## Product thinking

I am an operations researcher and I need a logic solver of my own to answer yes-or-no planning questions: can these shifts be staffed, can this timetable work, does this grid puzzle have a solution. The hard parts are that plain trial and error collapses on anything beyond toy size, that a 'no solution' answer is worthless unless it can be proved and explained, and that nobody wants to write problems as thousands of raw true-or-false clauses. The product needs a fast search core that learns from dead ends, proof output with an independent checker, a readable modelling language for scheduling and puzzles, counting and arithmetic constraints, explanations of why a model cannot be satisfied, best-solution search, and a benchmark suite with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Formula input and basic search** (add) | What I'm after is a satisfiability solver and puzzle modeller in C++ called satsolve, a logic solver for yes-or-no planning questions such as whether a timetable can work or a grid puzzle has a solution. To begin, read a problem written as a list of clauses in a simple text format, numbers for variables and a minus sign for 'not', and tell me whether all clauses can be true at once, with a satisfying assignment when they can. Make some small sample problems, both solvable and not. The real benchmark problems waiting in samples/satlib/ use this same format, so read those as they come, comment lines and trailing oddities included. | The solver prints "satisfiable" with an assignment for the 12 and "unsatisfiable" for the 8, and each printed assignment makes every clause true. Every file in the real 20-variable group is read without complaint and answered "satisfiable" with an assignment that makes every clause true, the number answered equals the number of files, and exhaustive trial agrees on a sample of 50 of them. | Twenty generated clause files of 10 to 50 variables, 12 built with a hidden solution and 8 built to have none. Plus samples/satlib/: the published uniform random 3-SAT group at 20 variables, every problem in it satisfiable by construction, in the same clause format. | See S1 | None new |
| 2 | **Unit propagation** (add) | The search wastes time. When a clause has only one option left, that option is forced; follow all such forced choices straight away, and do it efficiently on big problems. | The solver gives the same answer as before with far fewer decisions, and the printed forced-value count is above zero. | A generated problem of 2,000 variables and 8,000 clauses with a hidden solution and a long chain of forced values. | See S2 | None new |
| 3 | **Conflict learning, restarts and heuristics** (add) | When the search hits a dead end, work out the real cause, remember it as a new clause so the same mistake is never repeated, and jump back to the right point instead of just one step. The solver will still get stuck in bad corners sometimes, so also choose the next variable by how often it was involved in recent dead ends, and restart the search from time to time while keeping what was learned. | All 30 answers match the earlier solver and the printed dead-end totals are lower with learning on. On the 10 medium problems the log shows restart counts above zero, all answers are correct, and the learned-clause count never resets to zero at a restart. | A generated set of 30 problems of 100 to 300 variables at the hard clause ratio, half with hidden solutions. Plus a generated set of 10 medium problems of 500 to 2,000 variables, a mix of random and structured ones. | See S3 | None new |
| 4 | **Speed pass on the search core** (optimise) | Measure before changing anything. Run the real 250-variable problems in samples/satlib/ and a generated 200,000-clause problem, and tell me how the time splits between following forced values, analysing dead ends, choosing the next variable and cleaning out learned clauses. Then speed up the worst part and give me before and after numbers, with every answer unchanged and still verified. | The reply gives the share of time for each part of the search, the total time over the two real 250-variable groups before and after with the after figure lower, and in both runs every problem in the satisfiable group is answered satisfiable with a verified assignment and every problem in the unsatisfiable group is answered unsatisfiable. | samples/satlib/: the published uniform random 3-SAT groups at 250 variables, one satisfiable group and one unsatisfiable group. Plus a generated 200,000-clause problem and a generated 20,000-variable structured problem from fixed seeds. | See S4 | None new |
| 5 | **Proof output and checking** (add) | When the answer is 'no solution' I need proof. Write out every learned clause in order as a proof file, and build a separate checker that confirms each step follows from what came before. Then run it over the real unsatisfiable problems in samples/satlib/. | For each problem the solver writes a proof file and the checker prints "proof accepted" after reading every step. Every problem in the two real unsatisfiable groups is answered "unsatisfiable" with a proof the checker accepts, and the accepted count equals the number of files. | Fifteen generated unsatisfiable problems of 50 to 400 variables, including slot-packing ones. Plus samples/satlib/: the published unsatisfiable uniform random 3-SAT groups at 50 and 100 variables. | See S5 | None new |
| 6 | **Fault hunt on the solver and the checker** (reliability) | Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with a long random campaign: tens of thousands of small generated problems under every combination of settings, each answer compared with exhaustive trial, each assignment tested against its clauses and each 'no' backed by a proof the checker accepts. Tell me what you found. | The campaign prints zero disagreements with exhaustive trial, zero failed assignment tests and zero rejected proofs across all 50,000 problems and 12 settings, and every fault found on the way is listed with its seed, its cause and the name of the test added for it. | A generated campaign under scratch/ of 50,000 seeded problems of 5 to 18 variables with clause lengths 1 to 6 and a wide range of clause ratios, each run under 12 combinations of learning, clean-out, restart schedule and shrinking settings. | See S6 | None new |
| 7 | **Modelling language with counting constraints** (add) | I do not want to write raw clauses. Give me a small language with named yes-or-no variables, tables of them indexed by things like nurse and shift, logical statements (and, or, not, implies, exactly-one) and 'for every' over index ranges, translated to clauses for the solver. Scheduling also needs counting, so by the end of this session I want 'at least 2 nurses per shift' and 'at most 5 shifts per nurse per week' in the language too. | Translating it prints the variable and clause counts, and the solver's answer satisfies every statement when checked against the model. | A generated model file for 4 nurses and 3 shifts using named variables, an indexed table and each of the five statement kinds. Plus a generated staffing case of 8 nurses, 7 days and 3 shifts needing at least 2 nurses per shift and at most 5 shifts per nurse. | See S7 | None new |
| 8 | **Tidy-up: the solver as a reusable engine** (refactor) | The search core was written to be run once from the command line: it reads a file, solves and exits, with its settings and counters held in shared globals, and the modelling language reaches into its insides to hand clauses over. Before we explain clashes and search for best answers, both of which need to solve the same problem many times over, reshape it into one engine that can be given clauses, solved, given more and solved again. Nothing may behave differently: every test passes and saved problems give the same output before and after. Bring the notes on how the program is organised up to date. | The whole test suite passes, and for every saved clause file, model file and real problem the answer, the run figures and the proof file are byte-identical before and after the tidy-up, with the notes describing the engine's few ways in. | A saved set under scratch/ of 60 generated clause files and 15 model files, plus 20 real problems from samples/satlib/, each with its answer, run figures and proof file recorded for a fixed seed before the tidy-up. | See S8 | None new |
| 9 | **Clash explanations and best-answer search** (add) | When a model has no solution, telling me 'no' is not enough. Tell me which of my named rules clash, as a small set I can read. And when there are solutions I often want the best one, not any one: let a model state something to minimise and find the best by solving again and again with a tighter bound. | The tool prints "no solution" and a list of rule names that includes the planted clash and is far shorter than 40. On the assignment model the run prints the bound of each round going down, ends with a best cost of 37, and the final round below 37 is unsatisfiable. | A generated model of 40 named rules for a small roster in which 4 rules were planted to clash. Plus a generated assignment model of 12 tasks and 5 workers with costs, whose lowest total cost of 37 is known from exhaustive trial. | See S9 | None new |
| 10 | **Benchmark suite and reports** (add) | I want to know where the solver stands and catch slowdowns. Build a benchmark set of generated problems of several kinds and a runner that reports results in a table. Use the real published problems in samples/satlib/ alongside the generated ones. | The runner prints a table with one row per problem showing answer, time and dead ends, and all 24 answers match the known ones. Every real problem's answer matches the group it belongs to, and the solved count per real group equals its file count. | samples/satlib/: the published uniform random 3-SAT groups at 50, 100 and 250 variables, satisfiable and unsatisfiable, whose answers are known from the group each file belongs to. Plus a generated benchmark set of 24 problems, random and slot-packing kinds, each with a known answer. | See S10 | None new |

## Session plans

### S1 — Formula input and basic search (add)

**Turn-1 intent:** What I'm after is a satisfiability solver and puzzle modeller in C++ called satsolve, a logic solver for yes-or-no planning questions such as whether a timetable can work or a grid puzzle has a solution. To begin, read a problem written as a list of clauses in a simple text format, numbers for variables and a minus sign for 'not', and tell me whether all clauses can be true at once, with a satisfying assignment when they can. Make some small sample problems, both solvable and not. The real benchmark problems waiting in samples/satlib/ use this same format, so read those as they come, comment lines and trailing oddities included.

**Fixtures:** Twenty generated clause files of 10 to 50 variables, 12 built with a hidden solution and 8 built to have none. Plus samples/satlib/: the published uniform random 3-SAT group at 20 variables, every problem in it satisfiable by construction, in the same clause format.

**Hidden checks:** The solver prints "satisfiable" with an assignment for the 12 and "unsatisfiable" for the 8, and each printed assignment makes every clause true. Every file in the real 20-variable group is read without complaint and answered "satisfiable" with an assignment that makes every clause true, the number answered equals the number of files, and exhaustive trial agrees on a sample of 50 of them.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the generated and the real problems are all answered correctly | Report bad input with line numbers: a variable number above the declared count, a clause that never ends, a wrong clause count or stray text. | Four bad files, one per mistake kind, each print an error with the right line number and no answer. |
| With bad input reported by line number | Check every 'satisfiable' answer by testing the assignment against all clauses before printing it. | With a test switch that corrupts one assigned value, the built-in check catches it and the solver prints an internal error instead of "satisfiable". |
| Now that every 'satisfiable' answer is tested before it is printed | Tidy the input first: drop clauses that contain a variable and its opposite, remove repeated entries, and treat an empty clause as an immediate 'no'. | A file with tautology clauses and repeated entries prints the counts removed, and a file holding an empty clause answers "unsatisfiable" with zero decisions. |
| Given input tidying that reports what it removed | Write a generator for random problems of a chosen size and clause-to-variable ratio with a fixed seed, and check the solver against exhaustive trial on 500 small ones. | Generating twice with the same seed gives identical files, and the solver agrees with exhaustive trial on all 500 problems of up to 16 variables. |
| Assuming the solver agrees with exhaustive trial on all 500 small problems | Add a time limit and a step limit that end with 'unknown' and a count of the work done. | A hard generated problem run with a 1-second limit and with a 1,000-step limit ends each time with "unknown" and a count of work done. |
| Once a time or step limit ends cleanly with 'unknown' | Print run figures: decisions, dead ends, deepest level and time, in a fixed layout I can compare between runs. | The run figures print in the same four-line layout every time, and two runs on the same file give the same decisions and dead-end counts. |

### S2 — Unit propagation (add)

**Turn-1 intent:** The search wastes time. When a clause has only one option left, that option is forced; follow all such forced choices straight away, and do it efficiently on big problems.

**Fixtures:** A generated problem of 2,000 variables and 8,000 clauses with a hidden solution and a long chain of forced values.

**Hidden checks:** The solver gives the same answer as before with far fewer decisions, and the printed forced-value count is above zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the same answers reached in far fewer decisions | Use the trick of watching just two entries per clause so most clauses are not touched on each step, and show the speed-up on a 50,000-clause problem. | On a generated 50,000-clause problem the printed time with two watched entries is lower than without, and the answer and assignment check are the same. |
| When the two-watched-entries speed-up has been shown | Record for every forced value which clause forced it, and print that chain for any variable on request. | Asking for the reason chain of a forced variable prints clauses that each have all other entries false at that point, ending at a decision or an input single-entry clause. |
| After the reason chain for a forced value prints correctly | Treat two-entry clauses in a faster special way and report the gain. | The printed time on a problem with 60% two-entry clauses is lower with the special handling, with the same answer. |
| Should two-entry clauses run faster with special handling | Before search starts, fix variables that only ever appear one way round and follow up single-entry clauses, reporting how much the problem shrank. | The shrink report prints variables fixed and clauses removed before search, and the answer on the shrunk problem matches the answer on the original. |
| Provided the shrink report matches the answer on the original problem | Add a self-check mode that confirms after every step that no forced value was missed and no watched entry is wrong. | Self-check mode runs 200 generated problems with zero reported missed forced values or wrong watches. |
| Now that self-check mode reports nothing missed | Report forced values per second on a large generated problem and remove the worst slowdown. | The run prints forced values per second before and after the fix on a 200,000-clause generated problem. |

### S3 — Conflict learning, restarts and heuristics (add)

**Turn-1 intent:** When the search hits a dead end, work out the real cause, remember it as a new clause so the same mistake is never repeated, and jump back to the right point instead of just one step. The solver will still get stuck in bad corners sometimes, so also choose the next variable by how often it was involved in recent dead ends, and restart the search from time to time while keeping what was learned.

**Fixtures:** A generated set of 30 problems of 100 to 300 variables at the hard clause ratio, half with hidden solutions. Plus a generated set of 10 medium problems of 500 to 2,000 variables, a mix of random and structured ones.

**Hidden checks:** All 30 answers match the earlier solver and the printed dead-end totals are lower with learning on. On the 10 medium problems the log shows restart counts above zero, all answers are correct, and the learned-clause count never resets to zero at a restart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given correct answers with fewer dead ends and working restarts | Show on a structured problem, such as fitting 9 items in 8 slots, how many dead ends the old and new searches need. | On the 9-items-in-8-slots problem both searches print "unsatisfiable", and the dead-end count with learning is a small fraction of the count without. |
| After learning cuts the dead ends on the slot-packing problem | Shorten each learned clause by removing entries that follow from the others, and report average length before and after. | The printed average learned-clause length after shortening is lower than before on the 30 problems, with the same answers. |
| With learned clauses coming out shorter | Score learned clauses by how useful they look and throw away the weakest half from time to time, keeping memory in check. | The learned-clause count printed over time drops by about half at each clean-out, and answers are unchanged. |
| Now that the periodic clean-out halves the learned clauses | Remember each variable's last value and try it first after a restart, and show the effect on ten sample problems. | A table for the ten problems prints dead ends with and without remembered values, lower in total with them. |
| Assuming remembered values lower the dead-end total | Offer two restart schedules, one fixed pattern and one that reacts to how the search is going, and compare them. | The two restart schedules print their restart points and a side-by-side table of time and dead ends for the ten problems. |
| Following the side-by-side comparison of the two restart schedules | Add a seed for tie-breaking so runs can be repeated exactly, and show the spread of times across 20 seeds. | Two runs with the same seed print identical run figures, and a table shows lowest, middle and highest time across 20 seeds. |

### S4 — Speed pass on the search core (optimise)

**Turn-1 intent:** Measure before changing anything. Run the real 250-variable problems in samples/satlib/ and a generated 200,000-clause problem, and tell me how the time splits between following forced values, analysing dead ends, choosing the next variable and cleaning out learned clauses. Then speed up the worst part and give me before and after numbers, with every answer unchanged and still verified.

**Fixtures:** samples/satlib/: the published uniform random 3-SAT groups at 250 variables, one satisfiable group and one unsatisfiable group. Plus a generated 200,000-clause problem and a generated 20,000-variable structured problem from fixed seeds.

**Hidden checks:** The reply gives the share of time for each part of the search, the total time over the two real 250-variable groups before and after with the after figure lower, and in both runs every problem in the satisfiable group is answered satisfiable with a verified assignment and every problem in the unsatisfiable group is answered unsatisfiable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after numbers are in | Report forced values per second on a large generated problem and remove the worst slowdown. | The run prints forced values per second before and after the fix on a 200,000-clause generated problem. |
| With forced values per second up | Make choosing the next variable fast with a priority structure, and report decisions per second before and after. | Decisions per second printed after adding the priority structure is higher than before on a 20,000-variable problem. |
| Should memory traffic be the next largest cost | Each clause sits in its own piece of memory. Measure time and peak memory on the 200,000-clause problem, then pack all clauses into one continuous block and measure again. | Time and peak memory on the 200,000-clause problem are printed before and after with both lower, and the answer, decisions and dead-end counts are identical for the same seed. |
| Now that clauses sit in one block | Measure how much time each restart spends redoing work it has already done, and keep the values fixed at the top level and drop clauses they already satisfy instead of rediscovering them. | The printed time spent straight after restarts is lower after the change on the 250-variable unsatisfiable group, with the same answers. |
| Given cheaper restarts | Time reading and tidying a generated file of 5 million clauses, say where it goes, and make reading faster. | Read time for the 5-million-clause file is printed before and after with the after figure lower, and the variable count, clause count and removed-entry counts are identical. |
| Before closing this round, provided reading is no longer the slow step | Measure the cost of each learned-clause clean-out on a long run and cut it, without changing which clauses are kept. | Clean-out time as a share of the run is printed before and after with the after share lower, and the learned-clause counts over time and the final answer are identical for the same seed. |

### S5 — Proof output and checking (add)

**Turn-1 intent:** When the answer is 'no solution' I need proof. Write out every learned clause in order as a proof file, and build a separate checker that confirms each step follows from what came before. Then run it over the real unsatisfiable problems in samples/satlib/.

**Fixtures:** Fifteen generated unsatisfiable problems of 50 to 400 variables, including slot-packing ones. Plus samples/satlib/: the published unsatisfiable uniform random 3-SAT groups at 50 and 100 variables.

**Hidden checks:** For each problem the solver writes a proof file and the checker prints "proof accepted" after reading every step. Every problem in the two real unsatisfiable groups is answered "unsatisfiable" with a proof the checker accepts, and the accepted count equals the number of files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once every generated and real proof is accepted | Keep the checker independent of the solver's search code, and show it rejecting a proof with one line altered. | A proof with one entry changed in one line is rejected with the number of the failing step, and the checker's source imports none of the solver's search files. |
| With an altered proof rejected at the right step | Record clause deletions in the proof so the checker does not carry clauses the solver has dropped, and report checker time with and without. | With deletions recorded the checker accepts the same proofs, and its printed time and peak clause count are lower. |
| When recorded deletions make checking quicker | Have the checker work backwards from the final contradiction and skip steps that were never needed, printing how many it skipped. | The backward checker accepts each proof and prints a skipped-step count above zero. |
| After the backward checker skips steps that were never needed | Write a trimmed proof containing only the needed steps and show it still checks. | The trimmed proof file has fewer lines than the full one and the checker accepts it. |
| Assuming the trimmed proof still checks | Offer a compact binary proof file besides the text one and check both give the same verdict. | The binary proof file is smaller than the text one and both get the same verdict on all 15 problems. |
| Now that the text and binary forms get the same verdict | Run solve-then-check on 200 unsatisfiable generated problems and report any proof that fails, with timings. | The batch run prints 200 problems solved, 200 proofs accepted, zero failures, and solve and check times. |

### S6 — Fault hunt on the solver and the checker (reliability)

**Turn-1 intent:** Go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with a long random campaign: tens of thousands of small generated problems under every combination of settings, each answer compared with exhaustive trial, each assignment tested against its clauses and each 'no' backed by a proof the checker accepts. Tell me what you found.

**Fixtures:** A generated campaign under scratch/ of 50,000 seeded problems of 5 to 18 variables with clause lengths 1 to 6 and a wide range of clause ratios, each run under 12 combinations of learning, clean-out, restart schedule and shrinking settings.

**Hidden checks:** The campaign prints zero disagreements with exhaustive trial, zero failed assignment tests and zero rejected proofs across all 50,000 problems and 12 settings, and every fault found on the way is listed with its seed, its cause and the name of the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the random campaign comes back clean | Go through every way a clause file can be malformed: header counts wrong in either direction, a variable numbered zero in the header, a number too large to hold, a last clause with no ending, bytes that are not text, an empty file, tabs and mixed line endings, a single line of 10 MB. | A generated folder of 60 malformed files gives for each either an error with the right line number or the documented tolerant reading, never an answer from a half-read problem and never a crash. |
| With malformed input handled | Attack the checker. Take accepted proofs and damage them thousands of ways (drop a line, change one entry, swap two lines, cut the file short, put junk into the binary form) and make sure it never accepts a proof that a slow, obvious re-check of every step would reject. | Over 10,000 seeded damaged proofs the checker never crashes, and every one it accepts is also accepted by a separate slow step-by-step re-check, with any wrongly accepted case found on the way listed with its fix. |
| Should the checker have needed any fix | Push the sizes and limits: 5 million variables with few clauses, one clause of 100,000 entries, a problem far past the memory ceiling, a search that jumps back from thousands of levels deep. | Each case ends with a correct verified answer, "unknown" or a named limit status, none ends in a crash, and each has a named test. |
| Now that extreme sizes end cleanly | Interrupt the solver while it is writing a proof, by the time limit and by killing it, and make sure a cut-off proof can never be mistaken for a finished one. | After a stop at 100 random moments the proof file is either complete and accepted or reported by the checker as incomplete, and never accepted when the solver had not finished. |
| Given proofs that are safe against interruption | Build with the compiler's memory and undefined-behaviour checks switched on and run the whole test suite plus 2,000 mid-sized problems with the internal self-check mode on. | The checked build reports nothing across the suite and the 2,000 problems, self-check mode reports zero missed forced values, and anything found on the way is listed with its test. |
| Before moving on, provided the checked build is clean | Look for answers that are not repeatable: the same seed must give the same run figures and the same proof bytes every time, in a debug build and an optimised build alike. | Twenty repeats of 100 problems give identical run figures and byte-identical proof files for each seed in both builds, and each cause of a difference found is listed with its fix. |

### S7 — Modelling language with counting constraints (add)

**Turn-1 intent:** I do not want to write raw clauses. Give me a small language with named yes-or-no variables, tables of them indexed by things like nurse and shift, logical statements (and, or, not, implies, exactly-one) and 'for every' over index ranges, translated to clauses for the solver. Scheduling also needs counting, so by the end of this session I want 'at least 2 nurses per shift' and 'at most 5 shifts per nurse per week' in the language too.

**Fixtures:** A generated model file for 4 nurses and 3 shifts using named variables, an indexed table and each of the five statement kinds. Plus a generated staffing case of 8 nurses, 7 days and 3 shifts needing at least 2 nurses per shift and at most 5 shifts per nurse.

**Hidden checks:** Translating it prints the variable and clause counts, and the solver's answer satisfies every statement when checked against the model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the translated model solved and checked against its statements | Print the answer back in the model's own names, for example which nurse works which shift, rather than variable numbers. | The answer prints lines such as "nurse 2 works shift 1" for each true table entry, and each shift has exactly one nurse as the model demands. |
| Once answers are printed in the model's own names | Report model mistakes with line and column: unknown name, index out of range, wrong number of indexes, mismatched brackets. | Four broken models each print an error with the right line and column for the unknown name, out-of-range index, wrong index count and bad bracket. |
| After model mistakes are pinpointed by line and column | Model a number-placement grid puzzle of size 9 and a queens-on-a-board puzzle of size 20 in the language and solve both. | The printed 9-by-9 grid has every row, column and box holding 1 to 9 once, and the 20 queens share no row, column or diagonal, both by a separate check script. |
| Now that both puzzles solve and pass the separate check | Scheduling needs counting: at least 2 nurses per shift, at most 5 shifts per nurse per week, and small whole-number sums. Add these to the language with compact translations. | The printed answer has 2 or more nurses on each of the 21 shifts and no nurse with more than 5, by a count script over the output. |
| Given a roster that meets every count | Add weighted sums, such as total cost of chosen items at most 500, and check them against exhaustive trial on small cases. | Weighted-sum limits on 300 generated cases of up to 12 items agree with exhaustive trial in every case. |
| Assuming weighted sums agree with exhaustive trial | Build a full staffing model, 30 people, 28 days, 3 shifts with skills and requests, generate data for it, solve it, print the roster as a text table and run an independent check of every rule against it. | The generated 30-person, 28-day, 3-shift case is solved, the roster prints as a 30-row by 28-column text table, and the independent checker prints zero rule breaks across all rules. |

### S8 — Tidy-up: the solver as a reusable engine (refactor)

**Turn-1 intent:** The search core was written to be run once from the command line: it reads a file, solves and exits, with its settings and counters held in shared globals, and the modelling language reaches into its insides to hand clauses over. Before we explain clashes and search for best answers, both of which need to solve the same problem many times over, reshape it into one engine that can be given clauses, solved, given more and solved again. Nothing may behave differently: every test passes and saved problems give the same output before and after. Bring the notes on how the program is organised up to date.

**Fixtures:** A saved set under scratch/ of 60 generated clause files and 15 model files, plus 20 real problems from samples/satlib/, each with its answer, run figures and proof file recorded for a fixed seed before the tidy-up.

**Hidden checks:** The whole test suite passes, and for every saved clause file, model file and real problem the answer, the run figures and the proof file are byte-identical before and after the tidy-up, with the notes describing the engine's few ways in.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every saved problem gives identical output through the engine | Forced-value following, learning, clean-out and the proof writer all poke at the stored clauses directly. Put the clauses behind one store with a small set of operations that the rest must use. | Run figures and proof bytes are identical for all saved problems, and a search of the code finds clause memory touched only inside the store. |
| With clauses behind one store | Limits, the seed, the restart schedule and the learning switches are read from the command line into globals in several different places. Make one settings record that is built once and handed to the engine. | Answers and run figures are byte-identical for 20 recorded combinations of command-line settings, and no global setting remains. |
| Should printing still be tangled into the search | Answer printing, run figures and the reason-chain printout are mixed into the search loop. Have the search report events and move all printing into separate printers. | The reason-chain printouts, the four-line run figures and every answer output are byte-identical to the recorded ones. |
| Now that printing is separate | The text and binary proof writers are two copies of the same logic. Make one writer with two encodings. | Text and binary proof files for the 15 generated unsatisfiable problems are byte-identical to the recorded ones, and the checker accepts them all. |
| Given a single proof writer | The language translator is one long file that reads, checks names and emits clauses in a single pass. Split it into a reader that builds a tree, a checker and a translator. | The clause files produced from the 15 saved models are byte-identical before and after, and the four broken models print the same errors with the same line and column. |
| Before the next feature, provided all recorded output still matches | Reorganise the build into separate parts for the engine, the checker and the language with a thin command on top, keeping every test name and keeping the checker free of search code. | The build lists the separate parts, the same test names pass as before, and the checker part still includes none of the engine's search files. |

### S9 — Clash explanations and best-answer search (add)

**Turn-1 intent:** When a model has no solution, telling me 'no' is not enough. Tell me which of my named rules clash, as a small set I can read. And when there are solutions I often want the best one, not any one: let a model state something to minimise and find the best by solving again and again with a tighter bound.

**Fixtures:** A generated model of 40 named rules for a small roster in which 4 rules were planted to clash. Plus a generated assignment model of 12 tasks and 5 workers with costs, whose lowest total cost of 37 is known from exhaustive trial.

**Hidden checks:** The tool prints "no solution" and a list of rule names that includes the planted clash and is far shorter than 40. On the assignment model the run prints the bound of each round going down, ends with a best cost of 37, and the final round below 37 is unsatisfiable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the planted clash named and the best cost of 37 reached | Shrink the clashing set until removing any one rule makes the rest satisfiable, and report the sizes before and after. | The shrunken set is the 4 planted rules, its size before and after is printed, and removing any one of them makes the rest solvable in a test. |
| After the clashing set is shrunk to the four planted rules | Solve under temporary assumptions, such as 'suppose nurse 7 is off on Monday', without rebuilding the problem, and report which assumptions caused a failure. | Solving under 5 assumptions returns a failure naming the 2 seeded assumptions that conflict, with the printed clause count unchanged between calls. |
| Now that solving under assumptions names the ones in conflict | Try it on the staffing model with three deliberately planted contradictions and show each is found. | On the staffing model with three planted contradictions the report lists three clashes, each naming its planted rules. |
| Given all three planted contradictions found in the staffing model | Keep learned clauses between rounds instead of starting cold, and show the time saved. | The printed total time with learned clauses kept is lower than with cold starts, and the best cost is the same. |
| Provided keeping learned clauses between rounds saves time | Support soft rules with weights, where breaking one costs its weight, and minimise the total. | A model with 20 weighted soft rules reports a lowest broken-weight total equal to the exhaustive result. |
| When weighted soft rules reach the exhaustive result | Print the best answer found so far with its gap to the proven bound whenever a time limit stops the search. | With a short time limit the output shows the best answer so far, the proven bound and the gap between them, with the best never below the bound. |

### S10 — Benchmark suite and reports (add)

**Turn-1 intent:** I want to know where the solver stands and catch slowdowns. Build a benchmark set of generated problems of several kinds and a runner that reports results in a table. Use the real published problems in samples/satlib/ alongside the generated ones.

**Fixtures:** samples/satlib/: the published uniform random 3-SAT groups at 50, 100 and 250 variables, satisfiable and unsatisfiable, whose answers are known from the group each file belongs to. Plus a generated benchmark set of 24 problems, random and slot-packing kinds, each with a known answer.

**Hidden checks:** The runner prints a table with one row per problem showing answer, time and dead ends, and all 24 answers match the known ones. Every real problem's answer matches the group it belongs to, and the solved count per real group equals its file count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once every generated and real problem matches its known answer | Include random, slot-packing, grid-puzzle, queens, graph-colouring and staffing families at three sizes each, all generated from fixed seeds. | The set folder holds 18 groups (six families at three sizes), and generating it again from the same seeds gives byte-identical files. |
| With six families generated at three sizes each | Verify every result in the run: assignments against clauses, 'no' answers through the proof checker. | The run table gains a verified column that reads "yes" on every row, from the assignment check or the proof checker. |
| After every result in the table is verified | Save results to a file and compare two saved runs, flagging problems that got slower by more than a set share or changed answer. | Comparing two saved runs flags the one problem seeded to be 50% slower and the one whose answer was altered in the file. |
| Should comparing two saved runs flag the seeded slowdown and the altered answer | Profile the slowest family and speed up the worst part, showing the before and after table. | A before and after table for the slowest family shows a lower total time with the same answers. |
| Now that the slowest family has a better after table | Add a memory ceiling and report peak memory per problem. | Each row shows peak memory, and a problem run under a low ceiling ends with a "memory limit" status instead of crashing. |
| Assuming peak memory is reported and the ceiling ends runs cleanly | Write a summary report to a text file: solved counts per family, time totals, the hardest problems and the settings used. | The summary file lists solved counts per family, total times, the five hardest problems and the settings used, matching the run table. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
