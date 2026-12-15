# command-shell — Command shell

## Persona

Systems programmer who asks for the shell to be fed realistic scripts and scripted terminal sessions and goes by the output and exit statuses the replies report.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project that builds one C executable, plus a CTest smoke test. The command is called vesh, and its first smoke check feeds it a one-line script that runs a helper printing 'hello' and confirms the reported exit status is 0. Use only the C standard library together with the operating system's own calls for processes, files and terminals; no other libraries and no network. Generated scripts, helper programs and large test folders go under scratch/, which is not kept in the repository; the harness tests will live in suite/.

## Product thinking

I am a systems programmer and I want my own command shell with its own scripting language, one I understand all the way down. The hard part is the interplay of quoting, expansion order, pipes, open files, signals and background jobs, where small mistakes leave stuck processes, leaked file handles or wrongly split arguments. The product needs a line parser and program launcher, pipelines and redirection, variables and quoting, conditionals and loops, functions and scripts, job control, wildcard expansion, history and line editing, built-in commands with startup files, and a script test harness with clear error reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Line parsing and running programs** (add) | I want my own command shell, written in C and called vesh, with its own scripting language. To begin, build a shell that reads a command line, splits it into words, finds the program on the search path, runs it and reports the exit status. Test it by feeding it lines from generated script files rather than by typing. | Feeding each script to the shell gives output equal to the expected file, and the status reported after each line equals the helper's chosen exit status. | Three generated script files of 40 command lines each that run small generated helper programs (one prints its arguments one per line, one exits with a chosen status), with a file of expected output and statuses. | See S1 | None new |
| 2 | **Pipelines and redirection** (add) | Connect commands with pipes and send input and output to files: read from, write to, append, and redirect error output separately. | Every output file made by the script equals its expected file, the appended file has both parts in order, and the error file holds only the text a helper wrote to its error stream. | A generated 2,000-line text file of numbered words and a script of 25 lines using pipes, read-from, write-to, append and separate error redirection. | See S2 | None new |
| 3 | **Variables and quoting** (add) | Add variables, single quotes, double quotes and backslashes, with the rule that what I quote stays one word. | A test runs every line through the argument-printing helper and all 80 produce the expected word list, including quoted values with spaces staying one word. | A generated table of 80 command lines mixing variables, single quotes, double quotes and backslashes, each paired with the exact list of words it must produce. | See S3 | None new |
| 4 | **Reader, tree, expansion and runner pulled apart** (refactor) | So far the shell reads a line and acts on it as it goes, and splitting, quoting, expansion and launching are tangled together in a few long routines. Before I ask for multi-line if, loops and functions, tidy this up: one stage that turns text into tokens, one that builds a command tree, one that expands words in a fixed, written-down order, and one that runs the tree. Nothing about how scripts behave may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, every saved script gives byte-identical output, error text and statuses before and after, the four stages sit in separate source files with their own unit tests, and the notes describe them. | Every script from the earlier sessions (the three 40-line scripts, the 25-line redirection script, the 80-line quoting table and the case tables), with the output, error text and exit status of each recorded before the tidy-up. | See S4 | None new |
| 5 | **Conditionals, loops, functions and scripts** (add) | Add if/else, while, until, for-over-words, and a case statement with patterns, all spanning multiple lines. | All six scripts print exactly their expected output, including a while loop that counts to 50 and a case statement that sorts 20 words into four groups. | Six generated multi-line scripts, one each for if/else, while, until, for-over-words, case with patterns, and all of them nested, each with an expected output file. | See S5 | None new |
| 6 | **Test harness and fault hunt** (reliability) | Time to go looking for faults in everything built so far. Build a test harness where each test is a script with its expected output, expected error text and expected status. Then write at least 300 tests across every feature, aimed at the awkward corners of quoting, expansion order, redirection and nested constructs, fix what they expose, and tell me what you found. | On the self-check set the harness prints 110 passed and 10 failed with the ten failing names listed and exits non-zero; the 300-test suite ends with all passed and a count per feature area; and the reply lists each fault the tests exposed together with the test that now covers it. | A generated set of 120 self-check scripts for the harness, each with an expected output file, expected error text and expected status, ten of them built to fail on purpose; plus a suite folder of at least 300 feature tests written in this session. | See S6 | None new |
| 7 | **Job control** (add) | Add background jobs: start one with a trailing ampersand, list jobs, bring one to the foreground, send one to the background, and wait for it. Test through a scripted terminal session driven by a program, not by hand. | The captured session text shows three job numbers with process numbers, the list command shows all three as running, and wait returns the helper's exit status once the 1-second job ends. | A scripted terminal session, driven by a test program through a pretend terminal, that starts three background sleeper helpers of 1, 2 and 30 seconds and issues list, foreground, background and wait commands. | See S7 | None new |
| 8 | **Globbing and expansion** (add) | Add wildcards (any run of characters, any single character, character sets) expanded against real folders in sorted order. | For all 40 patterns the argument-printing helper receives exactly the expected names in sorted order, covering any-run, single-character and character-set forms. | A generated folder of 200 files whose names mix letters, digits and three extensions, plus a table of 40 wildcard patterns with the sorted list of names each must give. | See S8 | None new |
| 9 | **Speed pass on scripts and start-up** (optimise) | Now a speed pass. Measure four things: a 200,000-round loop with arithmetic and a function call in it, a script that launches 10,000 small programs, a read loop over a 100,000-line file, and how long the shell takes to start, run one command and exit. Say where the time goes in each, make them faster, and show before and after numbers. Every script must print exactly what it printed before. | The reply gives the time of each of the four benchmarks before and after with a note of where the time went, at least two of them are at least twice as fast, their outputs are byte-identical to the saved ones, and the full harness suite still passes. | Four generated benchmark scripts (a 200,000-round loop with arithmetic and a function call, 10,000 launches of a tiny helper, a read loop over a generated 100,000-line file, and 1,000 start-run-exit cycles), with their outputs saved before the speed work, plus the full harness suite. | See S9 | None new |
| 10 | **Line editing, history, built-ins and startup files** (add) | Add an interactive line editor: cursor movement, deleting words, recalling and searching history, and completing file and command names. Test it by feeding key sequences through a scripted terminal and checking the resulting line and the control codes sent back. | A test feeds each sequence through a pretend terminal, and all 50 end with the expected line text and cursor position, with the captured control codes matching the stored expected codes for five chosen cases. | A generated set of 50 key-sequence scripts (typed letters, cursor moves, word deletes, history recall and search, completion keys) each paired with the final line the editor must hold, run in a folder of 30 known file names. | See S10 | None new |

## Session plans

### S1 — Line parsing and running programs (add)

**Turn-1 intent:** I want my own command shell, written in C and called vesh, with its own scripting language. To begin, build a shell that reads a command line, splits it into words, finds the program on the search path, runs it and reports the exit status. Test it by feeding it lines from generated script files rather than by typing.

**Fixtures:** Three generated script files of 40 command lines each that run small generated helper programs (one prints its arguments one per line, one exits with a chosen status), with a file of expected output and statuses.

**Hidden checks:** Feeding each script to the shell gives output equal to the expected file, and the status reported after each line equals the helper's chosen exit status.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After each script's output and statuses match the expected file | Add built-in commands to change folder, exit, and print the last exit status, and explain why changing folder has to be built in. | A script that changes folder and then runs a print-folder helper shows the new folder, the status built-in prints the previous helper's status, 'exit 7' ends the shell with status 7, and a short written note explains why folder change is built in. |
| With folder change, exit and last status built in | Give clear messages and the conventional statuses for command not found, not runnable, and a folder given as a command. | A missing command gives status 127, a file without run permission gives 126 and a folder used as a command gives 126, each with a message naming the word typed. |
| Once failures carry the conventional statuses | Run several commands on one line separated by semicolons, and add "and then" and "or else" chaining on success or failure. | A generated file of 30 lines using semicolons, 'and then' and 'or else' produces the expected output file, including cases where the second command must be skipped. |
| Given chaining that skips the second command when it should | Handle comments, blank lines, very long lines and a line continued with a trailing backslash. | A script with 20 comments, 10 blank lines, one 100,000-character line and five lines continued with a backslash runs and prints the expected argument counts. |
| Now that comments, long lines and continued lines are handled | Pass the environment to programs, and support setting a variable for just one command. | A helper that prints its environment shows an exported variable, and a variable set for one command appears in that command's output but not in the next one's. |
| As soon as the environment reaches the programs | Run 10,000 commands and report how many open file handles and leftover child processes remain; fix any that do. | After 10,000 commands the shell prints its open file handle count and leftover child count, and both equal the figures taken before the run. |

### S2 — Pipelines and redirection (add)

**Turn-1 intent:** Connect commands with pipes and send input and output to files: read from, write to, append, and redirect error output separately.

**Fixtures:** A generated 2,000-line text file of numbered words and a script of 25 lines using pipes, read-from, write-to, append and separate error redirection.

**Hidden checks:** Every output file made by the script equals its expected file, the appended file has both parts in order, and the error file holds only the text a helper wrote to its error stream.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every output file equals its expected file | Run a five-stage pipeline over a 100 MB generated file without stalling and with the right output. | A five-stage pipeline over a 100 MB generated file finishes within a time limit and the final line count and checksum equal values computed directly. |
| With a five-stage pipeline finishing on 100 MB | Close every unused pipe end so a pipeline finishes when a later stage ends early; include a case that hangs if this is wrong. | A pipeline from an endless generator into a take-ten-lines stage finishes within two seconds under the test's time limit and prints exactly ten lines. |
| Provided no pipeline hangs when a later stage ends early | Add pointing one output at another (errors into the same place as normal output), including the cases where order matters. | A helper that writes to both streams is run with the two redirection orders, and a table shows the output file holding both streams in one order and only normal output in the other. |
| Having settled the cases where redirection order matters | Add inline input blocks (text up to a marker line, fed as input), with and without variable expansion. | An inline block of five lines is fed to a line counter that prints 5, the unquoted-marker form shows a variable's value, and the quoted-marker form shows the variable name unchanged. |
| Once inline input blocks feed commands | Make a pipeline's status that of its last stage, with an option to fail if any stage failed, and a way to read each stage's status. | A pipeline whose middle stage fails reports status 0 by default and non-zero with the option on, and the per-stage status list prints three values matching each stage. |
| Assuming each stage's status can be read | Apply redirection to built-in commands and to grouped commands, restoring the shell's own input and output afterwards. | After redirecting a built-in and a brace group to files, both files hold the expected text and the next plain command's output appears on the shell's own output again. |

### S3 — Variables and quoting (add)

**Turn-1 intent:** Add variables, single quotes, double quotes and backslashes, with the rule that what I quote stays one word.

**Fixtures:** A generated table of 80 command lines mixing variables, single quotes, double quotes and backslashes, each paired with the exact list of words it must produce.

**Hidden checks:** A test runs every line through the argument-printing helper and all 80 produce the expected word list, including quoted values with spaces staying one word.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 80 lines give their expected word lists | Split unquoted variable values into words on a separator set I can change, never split quoted ones, and print a table of cases. | A printed table of 20 cases shows the word count for unquoted and quoted values under the default separators and under a colon separator, matching expected counts. |
| When unquoted values split and quoted ones never do | Add command substitution: the output of one command used as part of another, including nested. | Ten command substitutions, three of them nested two deep, give the expected text, and trailing line ends are dropped as the expected file shows. |
| With command substitution nesting two deep | Add whole-number arithmetic expansion with the usual operators, and clear errors for division by zero and bad numbers. | Forty arithmetic expressions print the expected whole numbers, and division by zero and a non-number each give a named error with a non-zero status and no crash. |
| Now that arithmetic prints the right whole numbers | Add the default-value, error-if-unset, length, and strip-prefix and strip-suffix forms of variable expansion. | A table of 24 cases covering default value, error-if-unset, length, strip-prefix and strip-suffix prints the expected result for set, empty and unset variables. |
| Following the default, length and strip forms | Add script arguments by position, the argument count, "all arguments" in both its joined and separate forms, and special variables for the process number and last status. | A script run with the arguments 'a', 'b c' and 'd' prints a count of 3, the second argument as one word, three words for the separate all-arguments form and one for the joined form, plus a numeric process number. |
| Given script arguments by position and by count | Report an unfinished quote or substitution with the line where it began, and add an option that treats unset variables as errors. | A script with a quote opened on line 12 and never closed reports line 12, and with the unset-as-error option a use of an unset variable stops the script with its name in the message. |

### S4 — Reader, tree, expansion and runner pulled apart (refactor)

**Turn-1 intent:** So far the shell reads a line and acts on it as it goes, and splitting, quoting, expansion and launching are tangled together in a few long routines. Before I ask for multi-line if, loops and functions, tidy this up: one stage that turns text into tokens, one that builds a command tree, one that expands words in a fixed, written-down order, and one that runs the tree. Nothing about how scripts behave may change. Bring the notes on how the program is organised up to date.

**Fixtures:** Every script from the earlier sessions (the three 40-line scripts, the 25-line redirection script, the 80-line quoting table and the case tables), with the output, error text and exit status of each recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, every saved script gives byte-identical output, error text and statuses before and after, the four stages sit in separate source files with their own unit tests, and the notes describe them.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every saved script behaves exactly as before | Redirection and pipe set-up are done slightly differently for outside programs, built-ins and groups. I want one routine that plans the file-handle changes for a command and one that applies them and undoes them. | One plan-and-apply routine serves outside programs, built-ins and groups, the open-handle count after the 10,000-command run equals the earlier figure, and the saved outputs are identical. |
| With file handles planned in one place | Variables sit in a flat list with the export flag handled by special cases. Give them a proper table with scopes, ready for local variables later, and one routine that builds the environment for a child program. | A variable table module with unit tests for set, unset, export and one-command settings replaces the list, and the environment-printing helper shows the same output as before on 20 saved cases. |
| Now that variables live in a proper table | Messages are printed from wherever a problem happens to be noticed. Send them all through one reporting routine that knows the script name, the line and the word involved, without changing any message the saved scripts already check. | A search finds no other writes to the error stream in the shell's own code, and the saved error texts are byte-identical. |
| Assuming all messages come from one routine | Strings and word lists are copied and freed in ad hoc ways. Settle who owns what (the tree owns its words, expansion results live until the command finishes) and write the rules into the notes. | The suite run on a build with the compiler's memory-error checks prints zero errors and zero leaked bytes, and the notes state the ownership rules. |
| Where built-ins are picked by a chain of comparisons | Put the built-ins into one table of name, routine and one-line description, and look them up there. | Every built-in is found through the one table, a test adds a do-nothing built-in with a single table entry, and the saved outputs are identical. |
| Before moving on, provided nothing in the saved outputs has changed | Split the source files that have grown too big and remove leftovers: no file over about 800 lines, no function that nothing calls, no warnings at a strict warning level. | Printed line counts show no source file over 800 lines, the strict build prints zero warnings, and the suite and the saved outputs are unchanged. |

### S5 — Conditionals, loops, functions and scripts (add)

**Turn-1 intent:** Add if/else, while, until, for-over-words, and a case statement with patterns, all spanning multiple lines.

**Fixtures:** Six generated multi-line scripts, one each for if/else, while, until, for-over-words, case with patterns, and all of them nested, each with an expected output file.

**Hidden checks:** All six scripts print exactly their expected output, including a while loop that counts to 50 and a case statement that sorts 20 words into four groups.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all six scripts print their expected output | Add a test built-in that compares text and numbers and checks files (exists, is a folder, is readable, is newer than another). | A generated table of 60 test expressions on text, numbers and files (exists, is a folder, is readable, is newer than) returns the expected status for every row, using files the test creates. |
| With the test built-in right on every row | Add break and continue with a level count that works across nested loops, and let a loop take its input from a file or a pipeline, line by line, with a read built-in. | A three-level nested loop script using 'break 2' and 'continue 3' prints the expected sequence of counter values; a loop reading a 1,000-line generated file with the read built-in, and the same loop fed by a pipeline, each print a line count of 1,000 and the right sum of the numbers. |
| When a script has a missing loop end or a stray closing keyword | Report syntax errors (a missing loop end, a stray closing keyword) with the line of the opening keyword, and run nothing from a broken script. | A script missing its loop end and one with a stray closing keyword are refused with the line number of the opening keyword, and a marker file their first line would create does not exist. |
| Now that broken scripts are refused before anything runs | Add functions with arguments, local variables and return values, and running script files with arguments. | For a generated script file with 12 functions that take arguments, use local variables and return statuses, run with three arguments: the output equals the expected file, a global variable printed after a function call still has its old value where the function used a local of the same name, and each return status is as expected. |
| Once functions keep their locals to themselves | Add a built-in that runs a file inside the current shell, bracketed groups that run in a copy of the shell and do not affect the parent, and brace groups that do. | A variable set in a file run inside the current shell is visible afterwards while the same file run as a separate script leaves it unset; a variable and a folder changed inside a bracketed group are unchanged after it, and the same changes in a brace group persist, all shown by printed values. |
| Should a failure happen several calls deep | Add an exit-on-error option with the usual exceptions (conditions and chains), and when a script fails print a call trail with function names, files and line numbers. | With exit-on-error, a failing plain command stops the script while a failing command in an if condition or an 'or else' chain does not; a failure three function calls deep across two files prints a call trail of three lines, each with function name, file and line number matching the generated scripts. |

### S6 — Test harness and fault hunt (reliability)

**Turn-1 intent:** Time to go looking for faults in everything built so far. Build a test harness where each test is a script with its expected output, expected error text and expected status. Then write at least 300 tests across every feature, aimed at the awkward corners of quoting, expansion order, redirection and nested constructs, fix what they expose, and tell me what you found.

**Fixtures:** A generated set of 120 self-check scripts for the harness, each with an expected output file, expected error text and expected status, ten of them built to fail on purpose; plus a suite folder of at least 300 feature tests written in this session.

**Hidden checks:** On the self-check set the harness prints 110 passed and 10 failed with the ten failing names listed and exits non-zero; the 300-test suite ends with all passed and a count per feature area; and the reply lists each fault the tests exposed together with the test that now covers it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 300-test suite passes with a count per area | On failure show a line-by-line difference between expected and actual, and add a per-test time limit that kills a hung test. | A failing test prints a line-by-line difference marking expected and actual lines, and a test that loops forever is killed at its two-second limit and reported as timed out while the run continues. |
| With hung tests killed at their time limit | Feed the shell 50,000 random and mangled scripts, confirm it never crashes or hangs, and fix whatever does turn up. | A run of 50,000 seeded random and mangled scripts prints 50,000 handled with zero crashes and zero timeouts, and each fault found on the way is listed with its seed kept as a test. |
| Once 50,000 mangled scripts are survived | Run the whole suite with the compiler's memory-error checks switched on, report leaked memory and leaked file handles, and fix them. | The suite run on a build with memory-error checks prints zero errors, zero leaked bytes and no file handles left open beyond the standard three. |
| Should endless recursion or huge input be able to take the shell down | Check the limits: endless recursion, loops nested 1,000 deep, a single word of 10 MB, a variable holding 100 MB, running out of file handles, and failing to start a process. Each must fail cleanly with a message while the shell stays alive for the next line. | A test for each of the six limits shows a named error and a non-zero status, endless recursion stops with a depth-limit message, and in every case the shell goes on to print the output of a following plain command. |
| Given clean failures at every limit | Compare expansion against an independent way of getting the answer: write a small separate word-list calculator in the test folder that works out, from a written table of the rules, which words a line should produce, and compare it with the shell on thousands of generated lines mixing quotes, variables, substitutions and separators. | For 5,000 generated lines the shell's word list equals the calculator's on every line, and each disagreement found on the way is listed with its fix and its test. |
| Before moving on, provided nothing leaks | Go through what happens when a signal arrives at an awkward moment: an interrupt during expansion, while redirections are being set up, or between starting the stages of a pipeline. No handle or child may be left behind. Add handlers that scripts can set for exit, error and interrupt, so they can clean up after themselves. | A test sends an interrupt at 200 seeded moments across ten scripts; after each the open-handle and child counts are back to their starting figures, and three scripts write a marker line from their exit, error and interrupt handlers. |

### S7 — Job control (add)

**Turn-1 intent:** Add background jobs: start one with a trailing ampersand, list jobs, bring one to the foreground, send one to the background, and wait for it. Test through a scripted terminal session driven by a program, not by hand.

**Fixtures:** A scripted terminal session, driven by a test program through a pretend terminal, that starts three background sleeper helpers of 1, 2 and 30 seconds and issues list, foreground, background and wait commands.

**Hidden checks:** The captured session text shows three job numbers with process numbers, the list command shows all three as running, and wait returns the helper's exit status once the 1-second job ends.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the session shows three running jobs and wait returns the status | Put each pipeline in its own process group and hand the terminal to the foreground one; print the group numbers as evidence. | The printed group numbers show every process of one pipeline sharing a group that differs from the shell's, and the terminal's foreground group equals the foreground pipeline's group while it runs. |
| With each pipeline in its own process group | Handle stop and continue: a stopped foreground job returns the prompt and is listed as stopped. | After the test program sends the stop key to a foreground sleeper, a prompt appears in the captured text and the job list marks that job as stopped, then as running after the background command. |
| When a stopped job hands the prompt back | Report finished background jobs at the next prompt with their status, and collect every child so no dead processes linger. | After two background jobs end with statuses 0 and 3, the next prompt is preceded by two 'done' lines showing those statuses, and a process listing taken by the test shows no dead children of the shell. |
| Provided no dead children linger | Make an interrupt end the foreground pipeline but never the shell itself. | After the interrupt key is sent during a foreground three-stage pipeline, all three processes are gone, the shell's process still exists and a new prompt appears. |
| Now that an interrupt ends the foreground pipeline but never the shell | Add waiting for one job, for all, and for whichever finishes first, and a kill built-in that accepts job numbers. | Wait on one job returns its status, wait on all returns after the longest job, wait-for-first returns the number of the shortest job, and the kill built-in given '%2' ends job 2. |
| Following the three kinds of wait and the kill built-in | Handle a background job that tries to read the terminal, and warn about running jobs when the shell is asked to exit. | A background job that tries to read the terminal is shown as stopped rather than taking input, and a first exit request with a job still running prints a warning and keeps the shell alive. |

### S8 — Globbing and expansion (add)

**Turn-1 intent:** Add wildcards (any run of characters, any single character, character sets) expanded against real folders in sorted order.

**Fixtures:** A generated folder of 200 files whose names mix letters, digits and three extensions, plus a table of 40 wildcard patterns with the sorted list of names each must give.

**Hidden checks:** For all 40 patterns the argument-printing helper receives exactly the expected names in sorted order, covering any-run, single-character and character-set forms.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the expected sorted names for all 40 patterns | Skip hidden files unless the pattern starts with a dot, and leave the pattern untouched when nothing matches, with an option to make that an error. | In a folder with 10 hidden files, '*' gives none of them and '.*' gives them, a pattern matching nothing is passed through unchanged, and with the option on it gives an error and non-zero status. |
| With hidden files and no-match patterns handled | Add brace lists and number ranges, and the home-folder shorthand, get the order of all expansion steps right, and print a table of tricky cases. | A printed table of 30 tricky cases mixing brace lists, number ranges, home shorthand, variables and wildcards matches the expected words for every row. |
| Once every expansion step happens in the right order | Add a recursive wildcard that descends into subfolders. | In a generated tree of 500 files five levels deep, the recursive wildcard for one extension returns the same sorted list a test builds by walking the tree. |
| After the recursive wildcard agrees with a walk of the tree | Make quoting switch off wildcards character by character, including inside case-statement patterns. | A table of 20 patterns with single characters quoted or backslashed matches the expected names, including a file whose name holds a real star, and a case statement with a quoted star matches only that literal. |
| Assuming quoting switches wildcards off character by character | Expand in a folder of 100,000 files without slowness, and give a clear error when the argument list passes the system limit. | Expanding '*' in a generated folder of 100,000 files completes in under two seconds with a count of 100,000, and passing them all to an outside program gives a clear 'argument list too long' message. |
| As soon as a 100,000-file folder expands quickly | Add extended patterns (either-or, anything-but, repeated) behind an option. | With the option on, 15 extended patterns give the expected names, and with it off the same patterns are treated as plain text. |

### S9 — Speed pass on scripts and start-up (optimise)

**Turn-1 intent:** Now a speed pass. Measure four things: a 200,000-round loop with arithmetic and a function call in it, a script that launches 10,000 small programs, a read loop over a 100,000-line file, and how long the shell takes to start, run one command and exit. Say where the time goes in each, make them faster, and show before and after numbers. Every script must print exactly what it printed before.

**Fixtures:** Four generated benchmark scripts (a 200,000-round loop with arithmetic and a function call, 10,000 launches of a tiny helper, a read loop over a generated 100,000-line file, and 1,000 start-run-exit cycles), with their outputs saved before the speed work, plus the full harness suite.

**Hidden checks:** The reply gives the time of each of the four benchmarks before and after with a note of where the time went, at least two of them are at least twice as fast, their outputs are byte-identical to the saved ones, and the full harness suite still passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After at least two benchmarks run twice as fast | Take the slowest benchmark that is left and do the same again: where does the time go, what changes, what are the numbers. | Before and after figures for that benchmark show at least 30 percent less time, with identical output. |
| Should a loop be reading its own text again on every round | Make sure a loop body and a function body are read into a tree once and then run many times; prove it with a counter. | A debug counter shows the body of a 200,000-round loop read once, the loop time is printed before and after, and the final total is unchanged. |
| With loop bodies read only once | Look at variables and text building: a script with 5,000 variables, and a long text built up piece by piece in a loop. Fix anything that grows faster than the input does. | Times for 1,000, 2,000 and 4,000 appended pieces and for lookups among 5,000 variables are printed, each roughly doubles rather than quadruples from step to step, and the outputs are unchanged. |
| Next, for command substitution and long pipelines | Measure 5,000 command substitutions of a built-in, and the five-stage pipeline over 100 MB. Do not start a process where the shell can safely answer by itself, and do not copy data that need not be copied. | The time for 5,000 substitutions of a built-in is printed before and after and is at least three times lower, the count of processes started is printed and lower, and the 100 MB pipeline's checksum is unchanged. |
| Where memory keeps growing over a long script | Run a loop for a million rounds and follow the shell's memory use; it must stay flat. | Memory is printed every 250,000 rounds and the last figure is within 5 percent of the first, and the build with memory-error checks reports zero leaked bytes. |
| Provided the gains repeat on a second measurement | Record time per test and compare against saved results, flagging tests that got slower or changed status since the last run. | The harness writes a time per test to a results file, and a second run with one test slowed by a sleep and one made to fail flags exactly those two against the saved results. |

### S10 — Line editing, history, built-ins and startup files (add)

**Turn-1 intent:** Add an interactive line editor: cursor movement, deleting words, recalling and searching history, and completing file and command names. Test it by feeding key sequences through a scripted terminal and checking the resulting line and the control codes sent back.

**Fixtures:** A generated set of 50 key-sequence scripts (typed letters, cursor moves, word deletes, history recall and search, completion keys) each paired with the final line the editor must hold, run in a folder of 30 known file names.

**Hidden checks:** A test feeds each sequence through a pretend terminal, and all 50 end with the expected line text and cursor position, with the captured control codes matching the stored expected codes for five chosen cases.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 50 key sequences end on the expected line | Save history to a file and reload it, with a size limit, skipping repeats and lines that start with a space. | After a session of 30 lines with the limit set to 20, the history file holds 20 lines with no neighbouring repeats and none starting with a space, and a new shell recalls the last one with the up key. |
| With history saved, limited and reloaded | Complete commands in first position and files elsewhere, filling in the common prefix and listing the choices. | The completion key on a unique prefix fills in the whole name, on a shared prefix fills in the common part and prints the choices, with commands offered in first position and files elsewhere. |
| For lines wider than the terminal | Handle lines wider than the terminal and multi-byte characters so the reported cursor column is right. | With the pretend terminal 40 columns wide, a 100-character line and a line of 20 two-column characters each report the expected cursor row and column in the captured position codes. |
| Now that the editor copes with wide and multi-byte lines | Fill out the built-ins: export and unset, aliases, echo, identify-a-command, a folder stack, option setting, resource limits, and timing a command. | For a generated script of 60 lines that uses each built-in at least three times (export, unset, aliases, echo, identify-a-command, folder stack, option setting, resource limits, timing), the output equals the expected file apart from the timing figures, which are checked only for being non-negative numbers in the stated layout. |
| Once the built-ins match their expected output | Read a login startup file and an interactive startup file in the right situations and report which was read when, and add a customisable prompt with codes for folder, user, last status and job count. | Each of two generated startup files sets a marker variable, and four runs (login, interactive, both, script) print which files were read in line with an expected table; a prompt set with codes for folder, user, last status and job count shows the expected text in the scripted terminal capture after a failing command and with one background job. |
| Finally, with startup files and the prompt in place | Restore the terminal settings on every exit path, including after a crash signal, and keep the history file intact when two shells exit at once. | Terminal settings read by the test before start equal those after a normal exit, after an interrupt and after a crash signal, and after two shells exit at once the history file holds every line from both with none cut in half. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
