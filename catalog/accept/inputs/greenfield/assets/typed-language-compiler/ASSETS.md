# typed-language-compiler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Four generated sample programs of 200 to 400 lines using named values, whole numbers, true/false, text, arithmetic, if, blocks and type annotations, plus a 15-line program with its expected tree written by hand. |
| 2 | A generated 300-line program with 80 named values, half annotated and half not, plus 15 planted type errors listed in an answer file with line and column. |
| 3 | A generated program of 30 functions including five recursive ones (factorial, power, greatest common divisor and two more) and six that take or return functions. |
| 4 | A generated program defining eight record types with two to six named fields and five variant types with two to four cases, building and reading 50 values of them. |
| 5 | A generated program with 25 match expressions over the variant and record types, 18 of them covering every case and 7 planted with a missing case. |
| 6 | A generated program defining a generic list, a generic pair and map and filter functions, used at 40 call sites with whole numbers, text, true/false and records. |
| 7 | Twenty generated sample programs from the earlier sessions' features, each with the output file the tree-walking runner produced. |
| 8 | Thirty generated benchmark programs with constant arithmetic, branches that can never run, small helper functions and repeated calculations, each with its unoptimised output saved. |
| 9 | A generated project of 12 module files with 90 functions, of which 30 are private, and 25 imports between the modules. |
| 10 | A generated set of 40 small test programs written in the language that call each standard library area (lists, text, maps, maybe and result helpers, maths, printing) and state expected values. |
