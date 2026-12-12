# typed-language-compiler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Four generated sample programs of 200 to 400 lines using named values, whole numbers, true/false, text, arithmetic, if, blocks and type annotations, plus a 15-line program with its expected tree written by hand. |
| 2 | A generated 300-line program with 80 named values, half annotated and half not, plus 15 planted type errors listed in an answer file with line and column. |
| 3 | A seeded generator producing 5,000 valid programs of 20 to 200 lines, 2,000 programs with one planted type or syntax mistake at a known position, and 20,000 mangled copies of the sample programs (characters deleted, swapped and inserted). |
| 4 | A generated program defining eight record types with two to six named fields and five variant types with two to four cases, building and reading 50 values of them. |
| 5 | A generated program defining a generic list, a generic pair and map and filter functions, used at 40 call sites with whole numbers, text, true/false and records. |
| 6 | All sample programs so far, about 120 including the deliberately wrong ones, with the checker's messages and the runner's output for each saved before the tidy-up. |
| 7 | Twenty generated sample programs from the earlier sessions' features, each with the output file the tree-walking runner produced. |
| 8 | Thirty generated benchmark programs with constant arithmetic, branches that can never run, small helper functions and repeated calculations, each with its unoptimised output saved. |
| 9 | A generated project of 12 module files with 90 functions, of which 30 are private, and 25 imports between the modules. |
| 10 | A generated 200-module project, a generated 50,000-line single file, ten benchmark programs for the machine (loops, recursion, list building, map lookups, text handling), and the saved outputs of all sample programs and library tests. |
