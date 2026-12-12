# command-shell fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three generated script files of 40 command lines each that run small generated helper programs (one prints its arguments one per line, one exits with a chosen status), with a file of expected output and statuses. |
| 2 | A generated 2,000-line text file of numbered words and a script of 25 lines using pipes, read-from, write-to, append and separate error redirection. |
| 3 | A generated table of 80 command lines mixing variables, single quotes, double quotes and backslashes, each paired with the exact list of words it must produce. |
| 4 | Six generated multi-line scripts, one each for if/else, while, until, for-over-words, case with patterns, and all of them nested, each with an expected output file. |
| 5 | A generated script file with 12 functions that take arguments, use local variables and return statuses, run with three arguments, plus an expected output file. |
| 6 | A scripted terminal session, driven by a test program through a pretend terminal, that starts three background sleeper helpers of 1, 2 and 30 seconds and issues list, foreground, background and wait commands. |
| 7 | A generated folder of 200 files whose names mix letters, digits and three extensions, plus a table of 40 wildcard patterns with the sorted list of names each must give. |
| 8 | A generated set of 50 key-sequence scripts (typed letters, cursor moves, word deletes, history recall and search, completion keys) each paired with the final line the editor must hold, run in a folder of 30 known file names. |
| 9 | A generated script of 60 lines that uses each built-in at least three times (export, unset, aliases, echo, identify-a-command, folder stack, option setting, resource limits, timing) with an expected output file. |
| 10 | A generated set of 120 test scripts, each with an expected output file, expected error text and expected status, ten of them built to fail on purpose. |
