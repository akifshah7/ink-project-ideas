# scripting-language-and-bytecode-machine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 12 script files of about 20 lines each using numbers, text, true and false, arithmetic, comparisons and variables, each with a file of the expected printed lines. |
| 2 | A generated set of 15 scripts using if and else, while loops, counting loops and the and/or operators, each with expected output, including five where the right-hand side of and/or would print if it ran. |
| 3 | A generated set of 20 scripts with functions, including recursive factorial and sequence functions and functions passed as arguments, with expected output files. |
| 4 | A generated set of 10 short scripts of 5 to 30 lines with hand-written expected instruction listings. |
| 5 | A generated script that builds and throws away a list of 1,000 text values in a loop of 100,000 turns, keeping only a running total. |
| 6 | A generated script that builds a list of 500 numbers and a table of 200 word-to-count pairs from literals, plus an expected output file. |
| 7 | A generated script defining three classes, such as a point, an account and a queue, creating 50 objects and calling their methods, with an expected output file. |
| 8 | A generated pair of script files where a function four calls deep divides by zero, plus the expected trace text. |
| 9 | A generated folder of 6 script files where a main script imports three others and each module has two shared and two private names. |
| 10 | A generated two-file script of about 80 lines with three nested function calls, plus a list of debugger commands to feed through standard input. |
