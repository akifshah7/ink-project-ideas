# scripting-language-and-bytecode-machine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 27 script files of about 20 lines each with a file of expected printed lines for each: 12 using numbers, text, true and false, arithmetic, comparisons and variables, and 15 using if and else, while loops, counting loops and the and/or operators, including five where the right-hand side of and/or would print if it ran. |
| 2 | A generated set of 20 scripts with functions, including recursive factorial and sequence functions and functions passed as arguments, with expected output files. |
| 3 | A generated set of 10 short scripts of 5 to 30 lines with hand-written expected instruction listings. |
| 4 | A generated script that builds and throws away a list of 1,000 text values in a loop of 100,000 turns, keeping only a running total. |
| 5 | A seeded generator that damages each existing test script in 200 ways (deleted characters, swapped tokens, cut-off endings, stray bytes), a generator of 5,000 random valid small scripts, a generated script 100,000 lines long, one with expressions nested 10,000 deep, and a second build of the program with the compiler's address and undefined-behaviour checks on. |
| 6 | A generated script that builds a list of 500 numbers and a table of 200 word-to-count pairs from literals, and a second generated script defining three classes, such as a point, an account and a queue, creating 50 objects and calling their methods; each with an expected output file. |
| 7 | Every test script written so far with its stored expected output, the stored instruction listings for the 10 listing scripts, and five saved compiled files written by the old code. |
| 8 | A generated pair of script files where a function four calls deep divides by zero, plus the expected trace text; and a generated folder of 6 script files where a main script imports three others and each module has two shared and two private names. |
| 9 | Six benchmark scripts with stored expected output, and a generated text of 2,000,000 lines for the word-frequency program; timings are taken as the best of five runs on an optimised build. |
| 10 | A generated two-file script of about 80 lines with three nested function calls, plus a list of debugger commands to feed through standard input. |
