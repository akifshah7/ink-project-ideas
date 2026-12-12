# command-shell fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three generated script files of 40 command lines each that run small generated helper programs (one prints its arguments one per line, one exits with a chosen status), with a file of expected output and statuses. |
| 2 | A generated 2,000-line text file of numbered words and a script of 25 lines using pipes, read-from, write-to, append and separate error redirection. |
| 3 | A generated table of 80 command lines mixing variables, single quotes, double quotes and backslashes, each paired with the exact list of words it must produce. |
| 4 | Every script from the earlier sessions (the three 40-line scripts, the 25-line redirection script, the 80-line quoting table and the case tables), with the output, error text and exit status of each recorded before the tidy-up. |
| 5 | Six generated multi-line scripts, one each for if/else, while, until, for-over-words, case with patterns, and all of them nested, each with an expected output file. |
| 6 | A generated set of 120 self-check scripts for the harness, each with an expected output file, expected error text and expected status, ten of them built to fail on purpose; plus a suite folder of at least 300 feature tests written in this session. |
| 7 | A scripted terminal session, driven by a test program through a pretend terminal, that starts three background sleeper helpers of 1, 2 and 30 seconds and issues list, foreground, background and wait commands. |
| 8 | A generated folder of 200 files whose names mix letters, digits and three extensions, plus a table of 40 wildcard patterns with the sorted list of names each must give. |
| 9 | Four generated benchmark scripts (a 200,000-round loop with arithmetic and a function call, 10,000 launches of a tiny helper, a read loop over a generated 100,000-line file, and 1,000 start-run-exit cycles), with their outputs saved before the speed work, plus the full harness suite. |
| 10 | A generated set of 50 key-sequence scripts (typed letters, cursor moves, word deletes, history recall and search, completion keys) each paired with the final line the editor must hold, run in a folder of 30 known file names. |
