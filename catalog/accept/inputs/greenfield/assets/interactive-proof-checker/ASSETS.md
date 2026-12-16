# interactive-proof-checker fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated file of 400 definitions that should check (function composition, the standard combinators, encodings of booleans, pairs and numbers as functions, with proofs of simple implications) and 200 that should not, each with one planted mistake of a known kind; plus generated terms of up to 50,000 nodes for depth and size. |
| 2 | A generated file of 40 valid inductive declarations (with parameters, with indices such as length-indexed vectors, nested through function arguments, mutually unrelated) and 30 invalid ones with a planted fault; and a file of 300 small theorems proved by writing the recursion principle out by hand, such as n + 0 = n and the length of two lists appended. |
| 3 | The whole test suite and every proof file written so far, about 1,100 accepted and 430 rejected items, with their printed types and messages saved under scratch/ before the change as one result file per input, under 3 MB in all. |
| 4 | The earlier proof files rewritten with implicit arguments by a generator, 800 items; a file of 150 unification puzzles with their expected solutions or expected failure; and 100 terms that leave something genuinely undetermined. |
| 5 | A generated set of 500 theorems with scripts (propositional logic, quantifiers, equalities on numbers and lists by induction), 120 scripts with a planted wrong step, and 40 scripts whose expected goal display after every step is written out in full. |
| 6 | A written list of at least 25 attack files, each a known trick (a universe inside itself, a non-positive type hidden behind a definition, recursion that is not smaller, an unknown escaping its scope, taking a proof apart into data); 20,000 random well-formed terms and 20,000 mutations of accepted proofs, generated in memory; 500 damaged proof files. |
| 7 | The library itself, written during the session and aimed at 600 or more theorems in at least 12 module files; a generated set of 200 search queries with the theorem each should find; and 150 exercise statements that should be provable in at most five steps from the library. |
| 8 | The 46 remaining files in the old format, about 900 items, with the type the core assigned to each recorded beforehand; the full library; the complete test suite. |
| 9 | A generated collection of 300 broken proofs in 20 kinds (wrong lemma, arguments in the wrong order, missing case, induction on the wrong variable, rewrite in the wrong direction, a forgotten hypothesis, a goal that is simply false), each tagged with the line at fault and the kind; 60 of them with a full expected explanation text. |
| 10 | The library of 600 or more theorems, the generated file of 20,000 small theorems, a set of 30 computation-heavy proofs by reflexivity such as sorting a 200-element list inside the checker, all checked in memory with timings; exports written once before and once after for comparison, each under 8 MB. |
