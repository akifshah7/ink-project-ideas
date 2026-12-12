# static-analyzer-for-a-small-language fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Five generated sample scripts of 200 to 400 lines each that together use variables, numbers, text, lists, if, while and functions, plus a 20-line script whose expected tree is written out by hand. |
| 2 | A generated 300-line script with 12 planted used-but-never-defined names and 15 planted defined-but-never-used names, with an answer file listing each name and its line. |
| 3 | A generated 250-line script with 60 variables of known kinds and 10 planted mismatches such as adding text to a number, plus an answer file of mismatch lines. |
| 4 | Eight generated functions with hand-counted flow maps: two straight-line, three with if/else and three with nested if, plus an expected block and jump list for each. |
| 5 | A generated 400-line script with nine planted never-run statements (after return or break) and seven planted reads of a variable with no value on some path, with an answer file. |
| 6 | A generated 350-line script with eight planted places where a 'nothing' value reaches arithmetic or a call, six list positions past the end and five divisions by zero, with an answer file. |
| 7 | A generated folder of 25 script files with 120 functions and 60 imports between them, plus an answer file of every caller-callee pair and four planted cross-file mistakes. |
| 8 | A generated project of 12 scripts that trigger 40 findings across eight rules, a settings file that turns two rules off and changes the seriousness of two more, and five in-script silencing comments. |
| 9 | A generated folder of ten scripts with 30 planted findings that have an obvious repair, and a second copy of the folder kept untouched for comparison. |
| 10 | A generated project of 40 scripts with 1,500 old findings, and a second version of it with 12 added findings and none removed. |
