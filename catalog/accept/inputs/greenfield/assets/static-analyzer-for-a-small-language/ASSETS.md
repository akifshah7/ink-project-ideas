# static-analyzer-for-a-small-language fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Five generated sample scripts of 200 to 400 lines each that together use variables, numbers, text, lists, if, while and functions, plus a 20-line script whose expected tree is written out by hand. |
| 2 | A generated 300-line script with 12 planted used-but-never-defined names and 15 planted defined-but-never-used names, with an answer file listing each name and its line. |
| 3 | Eight generated functions with hand-counted flow maps: two straight-line, three with if/else and three with nested if, plus an expected block and jump list for each. |
| 4 | A generated set of 300 damaged scripts made by cutting, shuffling and corrupting the sample scripts at seeded points, plus 20 hand-made odd cases (empty file, comments only, a 100,000-character line, brackets nested 500 deep, bytes that are not text). |
| 5 | A generated 350-line script with eight planted places where a 'nothing' value reaches arithmetic or a call, six list positions past the end and five divisions by zero, with an answer file. |
| 6 | A generated folder of 25 script files with 120 functions and 60 imports between them, plus an answer file of every caller-callee pair and four planted cross-file mistakes. |
| 7 | A generated 1,000-file project of about 300,000 lines made from a fixed seed, with its full findings list saved before the speed work starts, plus the earlier 300-file project. |
| 8 | The output of every command on all sample scripts and on the 300-file project, saved to files before the tidy-up starts (about 60 saved outputs). |
| 9 | A generated project of 12 scripts that trigger 40 findings across eight rules, a settings file that turns two rules off and changes the seriousness of two more, and five in-script silencing comments. |
| 10 | A generated folder of ten scripts with 30 planted findings that have an obvious repair, and a second copy of the folder kept untouched for comparison. |
