# command-shell — Command shell

## Persona

Systems programmer who feeds the shell realistic scripts and scripted terminal sessions and reports the output and exit statuses seen.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I am a systems programmer and I want my own command shell with its own scripting language, one I understand all the way down. The hard part is the interplay of quoting, expansion order, pipes, open files, signals and background jobs, where small mistakes leave stuck processes, leaked file handles or wrongly split arguments. The product needs a line parser and program launcher, pipelines and redirection, variables and quoting, conditionals and loops, functions and scripts, job control, wildcard expansion, history and line editing, built-in commands with startup files, and a script test harness with clear error reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Line parsing and running programs** (add) | Build a shell that reads a command line, splits it into words, finds the program on the search path, runs it and reports the exit status. Test it by feeding it lines from generated script files rather than by typing. | Feeding each script to the shell gives output equal to the expected file, and the status reported after each line equals the helper's chosen exit status. | Three generated script files of 40 command lines each that run small generated helper programs (one prints its arguments one per line, one exits with a chosen status), with a file of expected output and statuses. | See S1 | None new |
| 2 | **Pipelines and redirection** (add) | Connect commands with pipes and send input and output to files: read from, write to, append, and redirect error output separately. | Every output file made by the script equals its expected file, the appended file has both parts in order, and the error file holds only the text a helper wrote to its error stream. | A generated 2,000-line text file of numbered words and a script of 25 lines using pipes, read-from, write-to, append and separate error redirection. | See S2 | None new |
| 3 | **Variables and quoting** (add) | Add variables, single quotes, double quotes and backslashes, with the rule that what I quote stays one word. | A test runs every line through the argument-printing helper and all 80 produce the expected word list, including quoted values with spaces staying one word. | A generated table of 80 command lines mixing variables, single quotes, double quotes and backslashes, each paired with the exact list of words it must produce. | See S3 | None new |
| 4 | **Conditionals and loops** (add) | Add if/else, while, until, for-over-words, and a case statement with patterns, all spanning multiple lines. | All six scripts print exactly their expected output, including a while loop that counts to 50 and a case statement that sorts 20 words into four groups. | Six generated multi-line scripts, one each for if/else, while, until, for-over-words, case with patterns, and all of them nested, each with an expected output file. | See S4 | None new |
| 5 | **Functions and scripts** (add) | Add functions with arguments, local variables and return values, and running script files with arguments. | The script's output equals the expected file, a global variable printed after a function call still has its old value where the function used a local of the same name, and each return status is as expected. | A generated script file with 12 functions that take arguments, use local variables and return statuses, run with three arguments, plus an expected output file. | See S5 | None new |
| 6 | **Job control** (add) | Add background jobs: start one with a trailing ampersand, list jobs, bring one to the foreground, send one to the background, and wait for it. Test through a scripted terminal session driven by a program, not by hand. | The captured session text shows three job numbers with process numbers, the list command shows all three as running, and wait returns the helper's exit status once the 1-second job ends. | A scripted terminal session, driven by a test program through a pretend terminal, that starts three background sleeper helpers of 1, 2 and 30 seconds and issues list, foreground, background and wait commands. | See S6 | None new |
| 7 | **Globbing and expansion** (add) | Add wildcards (any run of characters, any single character, character sets) expanded against real folders in sorted order. | For all 40 patterns the argument-printing helper receives exactly the expected names in sorted order, covering any-run, single-character and character-set forms. | A generated folder of 200 files whose names mix letters, digits and three extensions, plus a table of 40 wildcard patterns with the sorted list of names each must give. | See S7 | None new |
| 8 | **History and line editing** (add) | Add an interactive line editor: cursor movement, deleting words, recalling and searching history, and completing file and command names. Test it by feeding key sequences through a scripted terminal and checking the resulting line and the control codes sent back. | A test feeds each sequence through a pretend terminal, and all 50 end with the expected line text and cursor position, with the captured control codes matching the stored expected codes for five chosen cases. | A generated set of 50 key-sequence scripts (typed letters, cursor moves, word deletes, history recall and search, completion keys) each paired with the final line the editor must hold, run in a folder of 30 known file names. | See S8 | None new |
| 9 | **Built-in commands and startup files** (add) | Fill out the built-ins: export and unset, aliases, echo, identify-a-command, a folder stack, option setting, resource limits, and timing a command. | The script's output equals the expected file apart from the timing figures, which are checked only for being non-negative numbers in the stated layout. | A generated script of 60 lines that uses each built-in at least three times (export, unset, aliases, echo, identify-a-command, folder stack, option setting, resource limits, timing) with an expected output file. | See S9 | None new |
| 10 | **Script test harness and error reports** (add) | Build a test harness: each test is a script with its expected output, expected error text and expected status; run hundreds and report. | The harness prints 110 passed and 10 failed with the ten failing names listed, and exits non-zero because of the failures. | A generated set of 120 test scripts, each with an expected output file, expected error text and expected status, ten of them built to fail on purpose. | See S10 | None new |

## Session plans

### S1 — Line parsing and running programs (add)

**Turn-1 intent:** Build a shell that reads a command line, splits it into words, finds the program on the search path, runs it and reports the exit status. Test it by feeding it lines from generated script files rather than by typing.

**Fixtures:** Three generated script files of 40 command lines each that run small generated helper programs (one prints its arguments one per line, one exits with a chosen status), with a file of expected output and statuses.

**Hidden checks:** Feeding each script to the shell gives output equal to the expected file, and the status reported after each line equals the helper's chosen exit status.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add built-in commands to change folder, exit, and print the last exit status, and explain why changing folder has to be built in. | A script that changes folder and then runs a print-folder helper shows the new folder, the status built-in prints the previous helper's status, 'exit 7' ends the shell with status 7, and a short written note explains why folder change is built in. |
| If built-ins work | Give clear messages and the conventional statuses for command not found, not runnable, and a folder given as a command. | A missing command gives status 127, a file without run permission gives 126 and a folder used as a command gives 126, each with a message naming the word typed. |
| Once errors are clear | Run several commands on one line separated by semicolons, and add "and then" and "or else" chaining on success or failure. | A generated file of 30 lines using semicolons, 'and then' and 'or else' produces the expected output file, including cases where the second command must be skipped. |
| If chaining works | Handle comments, blank lines, very long lines and a line continued with a trailing backslash. | A script with 20 comments, 10 blank lines, one 100,000-character line and five lines continued with a backslash runs and prints the expected argument counts. |
| Once long lines work | Pass the environment to programs, and support setting a variable for just one command. | A helper that prints its environment shows an exported variable, and a variable set for one command appears in that command's output but not in the next one's. |
| If the environment passes through | Run 10,000 commands and report how many open file handles and leftover child processes remain; fix any that do. | After 10,000 commands the shell prints its open file handle count and leftover child count, and both equal the figures taken before the run. |

### S2 — Pipelines and redirection (add)

**Turn-1 intent:** Connect commands with pipes and send input and output to files: read from, write to, append, and redirect error output separately.

**Fixtures:** A generated 2,000-line text file of numbered words and a script of 25 lines using pipes, read-from, write-to, append and separate error redirection.

**Hidden checks:** Every output file made by the script equals its expected file, the appended file has both parts in order, and the error file holds only the text a helper wrote to its error stream.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run a five-stage pipeline over a 100 MB generated file without stalling and with the right output. | A five-stage pipeline over a 100 MB generated file finishes within a time limit and the final line count and checksum equal values computed directly. |
| If long pipelines work | Close every unused pipe end so a pipeline finishes when a later stage ends early; include a case that hangs if this is wrong. | A pipeline from an endless generator into a take-ten-lines stage finishes within two seconds under the test's time limit and prints exactly ten lines. |
| Once nothing hangs | Add pointing one output at another (errors into the same place as normal output), including the cases where order matters. | A helper that writes to both streams is run with the two redirection orders, and a table shows the output file holding both streams in one order and only normal output in the other. |
| If that works | Add inline input blocks (text up to a marker line, fed as input), with and without variable expansion. | An inline block of five lines is fed to a line counter that prints 5, the unquoted-marker form shows a variable's value, and the quoted-marker form shows the variable name unchanged. |
| Once inline input works | Make a pipeline's status that of its last stage, with an option to fail if any stage failed, and a way to read each stage's status. | A pipeline whose middle stage fails reports status 0 by default and non-zero with the option on, and the per-stage status list prints three values matching each stage. |
| If statuses are available | Apply redirection to built-in commands and to grouped commands, restoring the shell's own input and output afterwards. | After redirecting a built-in and a brace group to files, both files hold the expected text and the next plain command's output appears on the shell's own output again. |

### S3 — Variables and quoting (add)

**Turn-1 intent:** Add variables, single quotes, double quotes and backslashes, with the rule that what I quote stays one word.

**Fixtures:** A generated table of 80 command lines mixing variables, single quotes, double quotes and backslashes, each paired with the exact list of words it must produce.

**Hidden checks:** A test runs every line through the argument-printing helper and all 80 produce the expected word list, including quoted values with spaces staying one word.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Split unquoted variable values into words on a separator set I can change, never split quoted ones, and print a table of cases. | A printed table of 20 cases shows the word count for unquoted and quoted values under the default separators and under a colon separator, matching expected counts. |
| If splitting is right | Add command substitution: the output of one command used as part of another, including nested. | Ten command substitutions, three of them nested two deep, give the expected text, and trailing line ends are dropped as the expected file shows. |
| Once substitution nests | Add whole-number arithmetic expansion with the usual operators, and clear errors for division by zero and bad numbers. | Forty arithmetic expressions print the expected whole numbers, and division by zero and a non-number each give a named error with a non-zero status and no crash. |
| If arithmetic works | Add the default-value, error-if-unset, length, and strip-prefix and strip-suffix forms of variable expansion. | A table of 24 cases covering default value, error-if-unset, length, strip-prefix and strip-suffix prints the expected result for set, empty and unset variables. |
| Once those forms work | Add script arguments by position, the argument count, "all arguments" in both its joined and separate forms, and special variables for the process number and last status. | A script run with the arguments 'a', 'b c' and 'd' prints a count of 3, the second argument as one word, three words for the separate all-arguments form and one for the joined form, plus a numeric process number. |
| If arguments work | Report an unfinished quote or substitution with the line where it began, and add an option that treats unset variables as errors. | A script with a quote opened on line 12 and never closed reports line 12, and with the unset-as-error option a use of an unset variable stops the script with its name in the message. |

### S4 — Conditionals and loops (add)

**Turn-1 intent:** Add if/else, while, until, for-over-words, and a case statement with patterns, all spanning multiple lines.

**Fixtures:** Six generated multi-line scripts, one each for if/else, while, until, for-over-words, case with patterns, and all of them nested, each with an expected output file.

**Hidden checks:** All six scripts print exactly their expected output, including a while loop that counts to 50 and a case statement that sorts 20 words into four groups.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a test built-in that compares text and numbers and checks files (exists, is a folder, is readable, is newer than another). | A generated table of 60 test expressions on text, numbers and files (exists, is a folder, is readable, is newer than) returns the expected status for every row, using files the test creates. |
| If tests work | Add break and continue with a level count that works across nested loops. | A three-level nested loop script using 'break 2' and 'continue 3' prints the expected sequence of counter values. |
| Once nested loops work | Let a loop take its input from a file or a pipeline, line by line, with a read built-in. | A loop reading a 1,000-line generated file with the read built-in, and the same loop fed by a pipeline, each print a line count of 1,000 and the right sum of the numbers. |
| If reading works | Report syntax errors (a missing loop end, a stray closing keyword) with the line of the opening keyword, and run nothing from a broken script. | A script missing its loop end and one with a stray closing keyword are refused with the line number of the opening keyword, and a marker file their first line would create does not exist. |
| Once errors point to the right line | Add a command that prints how the shell understood a script, as an indented tree. | The tree command on the nested script prints an indented outline whose node kinds and depths match an expected file. |
| If the tree prints | Run a loop of 200,000 rounds with arithmetic, report the time, and remove the worst slowness. | A 200,000-round loop with arithmetic prints the right final total and its run time, with before and after times shown for the slowness removed. |

### S5 — Functions and scripts (add)

**Turn-1 intent:** Add functions with arguments, local variables and return values, and running script files with arguments.

**Fixtures:** A generated script file with 12 functions that take arguments, use local variables and return statuses, run with three arguments, plus an expected output file.

**Hidden checks:** The script's output equals the expected file, a global variable printed after a function call still has its old value where the function used a local of the same name, and each return status is as expected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Allow recursion with a depth limit that fails cleanly instead of crashing. | A recursive function computing a factorial to depth 10 prints the right number, and an endless recursion stops with a depth-limit message and non-zero status while the shell process stays alive for the next line. |
| If recursion is bounded | Add a built-in that runs a file inside the current shell, and show how that differs from running it as a separate script. | A variable set in a file run inside the current shell is visible afterwards, and the same file run as a separate script leaves it unset, both shown by printed values. |
| Once that works | Add bracketed groups that run in a copy of the shell and do not affect the parent, and brace groups that do. | A variable and a folder changed inside a bracketed group are unchanged after it, and the same changes in a brace group persist, shown by four printed lines. |
| If the two groups differ correctly | Add handlers that run on exit, on error, and when an interrupt signal arrives. | Three scripts write a marker line from their exit, error and interrupt handlers, and the test sends an interrupt signal to the third and finds its marker line in the output. |
| Once handlers fire | Add an exit-on-error option with the usual exceptions (conditions and chains), and a trace option that prints each command before it runs. | With exit-on-error, a failing plain command stops the script while a failing command in an if condition or an 'or else' chain does not, and the trace option prints each command on the error stream before its output. |
| If tracing works | When a script fails, print a call trail with function names, files and line numbers. | A failure three function calls deep across two files prints a call trail of three lines, each with function name, file and line number matching the generated scripts. |

### S6 — Job control (add)

**Turn-1 intent:** Add background jobs: start one with a trailing ampersand, list jobs, bring one to the foreground, send one to the background, and wait for it. Test through a scripted terminal session driven by a program, not by hand.

**Fixtures:** A scripted terminal session, driven by a test program through a pretend terminal, that starts three background sleeper helpers of 1, 2 and 30 seconds and issues list, foreground, background and wait commands.

**Hidden checks:** The captured session text shows three job numbers with process numbers, the list command shows all three as running, and wait returns the helper's exit status once the 1-second job ends.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Put each pipeline in its own process group and hand the terminal to the foreground one; print the group numbers as evidence. | The printed group numbers show every process of one pipeline sharing a group that differs from the shell's, and the terminal's foreground group equals the foreground pipeline's group while it runs. |
| If groups are right | Handle stop and continue: a stopped foreground job returns the prompt and is listed as stopped. | After the test program sends the stop key to a foreground sleeper, a prompt appears in the captured text and the job list marks that job as stopped, then as running after the background command. |
| Once stopping works | Report finished background jobs at the next prompt with their status, and collect every child so no dead processes linger. | After two background jobs end with statuses 0 and 3, the next prompt is preceded by two 'done' lines showing those statuses, and a process listing taken by the test shows no dead children of the shell. |
| If no dead processes linger | Make an interrupt end the foreground pipeline but never the shell itself. | After the interrupt key is sent during a foreground three-stage pipeline, all three processes are gone, the shell's process still exists and a new prompt appears. |
| Once interrupts are right | Add waiting for one job, for all, and for whichever finishes first, and a kill built-in that accepts job numbers. | Wait on one job returns its status, wait on all returns after the longest job, wait-for-first returns the number of the shortest job, and the kill built-in given '%2' ends job 2. |
| If waiting works | Handle a background job that tries to read the terminal, and warn about running jobs when the shell is asked to exit. | A background job that tries to read the terminal is shown as stopped rather than taking input, and a first exit request with a job still running prints a warning and keeps the shell alive. |

### S7 — Globbing and expansion (add)

**Turn-1 intent:** Add wildcards (any run of characters, any single character, character sets) expanded against real folders in sorted order.

**Fixtures:** A generated folder of 200 files whose names mix letters, digits and three extensions, plus a table of 40 wildcard patterns with the sorted list of names each must give.

**Hidden checks:** For all 40 patterns the argument-printing helper receives exactly the expected names in sorted order, covering any-run, single-character and character-set forms.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Skip hidden files unless the pattern starts with a dot, and leave the pattern untouched when nothing matches, with an option to make that an error. | In a folder with 10 hidden files, '*' gives none of them and '.*' gives them, a pattern matching nothing is passed through unchanged, and with the option on it gives an error and non-zero status. |
| If those rules hold | Add brace lists and number ranges, and the home-folder shorthand, get the order of all expansion steps right, and print a table of tricky cases. | A printed table of 30 tricky cases mixing brace lists, number ranges, home shorthand, variables and wildcards matches the expected words for every row. |
| Once the order is right | Add a recursive wildcard that descends into subfolders. | In a generated tree of 500 files five levels deep, the recursive wildcard for one extension returns the same sorted list a test builds by walking the tree. |
| If recursion works | Make quoting switch off wildcards character by character, including inside case-statement patterns. | A table of 20 patterns with single characters quoted or backslashed matches the expected names, including a file whose name holds a real star, and a case statement with a quoted star matches only that literal. |
| Once quoting is right | Expand in a folder of 100,000 files without slowness, and give a clear error when the argument list passes the system limit. | Expanding '*' in a generated folder of 100,000 files completes in under two seconds with a count of 100,000, and passing them all to an outside program gives a clear 'argument list too long' message. |
| If big folders work | Add extended patterns (either-or, anything-but, repeated) behind an option. | With the option on, 15 extended patterns give the expected names, and with it off the same patterns are treated as plain text. |

### S8 — History and line editing (add)

**Turn-1 intent:** Add an interactive line editor: cursor movement, deleting words, recalling and searching history, and completing file and command names. Test it by feeding key sequences through a scripted terminal and checking the resulting line and the control codes sent back.

**Fixtures:** A generated set of 50 key-sequence scripts (typed letters, cursor moves, word deletes, history recall and search, completion keys) each paired with the final line the editor must hold, run in a folder of 30 known file names.

**Hidden checks:** A test feeds each sequence through a pretend terminal, and all 50 end with the expected line text and cursor position, with the captured control codes matching the stored expected codes for five chosen cases.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Save history to a file and reload it, with a size limit, skipping repeats and lines that start with a space. | After a session of 30 lines with the limit set to 20, the history file holds 20 lines with no neighbouring repeats and none starting with a space, and a new shell recalls the last one with the up key. |
| If history persists | Add history references inside a line: the previous command, its last argument, by number and by prefix. | A table of 15 history references (previous command, its last argument, by number, by prefix) expands to the expected lines, and a reference to a missing entry gives an error. |
| Once references expand | Handle lines wider than the terminal and multi-byte characters so the reported cursor column is right. | With the pretend terminal 40 columns wide, a 100-character line and a line of 20 two-column characters each report the expected cursor row and column in the captured position codes. |
| If wide lines are right | Complete commands in first position and files elsewhere, filling in the common prefix and listing the choices. | The completion key on a unique prefix fills in the whole name, on a shared prefix fills in the common part and prints the choices, with commands offered in first position and files elsewhere. |
| Once completion works | Show a continuation prompt for unfinished input (open quote, open loop) and recall a multi-line command as one editable entry. | An open quote and an open loop each bring up the continuation prompt text in the capture, and after the command runs, one press of the up key recalls all its lines as one entry. |
| If multi-line recall works | Restore the terminal settings on every exit path, including after a crash signal, and keep the history file intact when two shells exit at once. | Terminal settings read by the test before start equal those after a normal exit, after an interrupt and after a crash signal, and after two shells exit at once the history file holds every line from both with none cut in half. |

### S9 — Built-in commands and startup files (add)

**Turn-1 intent:** Fill out the built-ins: export and unset, aliases, echo, identify-a-command, a folder stack, option setting, resource limits, and timing a command.

**Fixtures:** A generated script of 60 lines that uses each built-in at least three times (export, unset, aliases, echo, identify-a-command, folder stack, option setting, resource limits, timing) with an expected output file.

**Hidden checks:** The script's output equals the expected file apart from the timing figures, which are checked only for being non-negative numbers in the stated layout.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read a login startup file and an interactive startup file in the right situations, and report which was read when. | Each of two generated startup files sets a marker variable, and four runs (login, interactive, both, script) print which files were read in line with an expected table. |
| If startup files load | Add a customisable prompt with codes for folder, user, last status and job count. | A prompt set with codes for folder, user, last status and job count shows the expected text in the scripted terminal capture after a failing command and with one background job. |
| Once the prompt works | Add a formatted-print built-in with width, padding and escape handling, tested against a table of expected outputs. | A table of 50 formatted-print cases covering width, padding, left alignment and escapes gives output byte-equal to the expected column. |
| If formatted print matches | Add an option-parsing built-in for scripts, and a help built-in that documents every built-in. | A generated script using the option-parsing built-in handles five argument lists including an unknown option and a missing value as expected, and the help built-in prints an entry for every name in the built-in list. |
| Once help is complete | Remember where commands were found and refresh that memory when the search path changes. | After a command is run once, a same-named helper placed in an earlier search-path folder is ignored until the search path variable is set again, after which it is the one that runs, shown by printed locations. |
| If the refresh works | Add a restricted mode that forbids changing folder, changing the search path and redirecting output, and show each refusal. | In restricted mode, changing folder, setting the search path and redirecting output to a file are each refused with a message and non-zero status, and no file is created. |

### S10 — Script test harness and error reports (add)

**Turn-1 intent:** Build a test harness: each test is a script with its expected output, expected error text and expected status; run hundreds and report.

**Fixtures:** A generated set of 120 test scripts, each with an expected output file, expected error text and expected status, ten of them built to fail on purpose.

**Hidden checks:** The harness prints 110 passed and 10 failed with the ten failing names listed, and exits non-zero because of the failures.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write at least 300 tests across every feature so far and fix what they expose. | The suite folder holds at least 300 tests tagged across every feature area, and the run prints all passed with a count per area. |
| If the suite passes | On failure show a line-by-line difference between expected and actual, and add a per-test time limit that kills a hung test. | A failing test prints a line-by-line difference marking expected and actual lines, and a test that loops forever is killed at its two-second limit and reported as timed out while the run continues. |
| Once hung tests are killed | Add a check-only mode that reads scripts without running them and reports all errors and suspicious constructs, such as an unquoted variable in a test or a function never called. | Check-only mode on a generated script with three syntax errors, four unquoted variables in tests and two functions never called reports those nine items by line and leaves the marker file the script would create absent. |
| If check-only mode reports | Feed the shell 50,000 random and mangled scripts and confirm it never crashes or hangs. | A run of 50,000 seeded random and mangled scripts prints 50,000 handled with zero crashes and zero timeouts. |
| Once it survives that | Run the whole suite with the compiler's memory-error checks switched on, report leaked memory and leaked file handles, and fix them. | The suite run on a build with memory-error checks prints zero errors, zero leaked bytes and no file handles left open beyond the standard three. |
| If nothing leaks | Record time per test and compare against saved results, flagging tests that got slower or changed status since the last run. | The harness writes a time per test to a results file, and a second run with one test slowed by a sleep and one made to fail flags exactly those two against the saved results. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
