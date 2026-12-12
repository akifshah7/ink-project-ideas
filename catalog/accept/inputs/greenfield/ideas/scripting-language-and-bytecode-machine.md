# scripting-language-and-bytecode-machine — Scripting language and bytecode machine

## Persona

Language hobbyist who writes realistic test scripts for every feature and reports the exact output and error messages.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I design small languages as a hobby and this time I want a complete one of my own: a scripting language that is compiled to compact instructions and run by a virtual machine. The difficult parts are the ones that separate a toy from a real language: functions that remember the variables around them, reclaiming memory while the program is still running, clear error messages with line numbers, and keeping it fast enough for real scripts. The product needs a reader for source text, a compiler, the virtual machine, automatic memory management, tables and strings, classes, error handling, modules with file access, and a step debugger with a profiler.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Expressions and variables** (add) | I want to type a script with numbers, text, true and false, arithmetic, comparisons, and variables, and have a print statement show the results; it should run a script file or take lines typed at a prompt. | Running each of the 12 script files prints exactly its expected lines, and feeding the same lines to the prompt through standard input gives the same output. | A generated set of 12 script files of about 20 lines each using numbers, text, true and false, arithmetic, comparisons and variables, each with a file of the expected printed lines. | See S1 | None new |
| 2 | **Control flow** (add) | Add if and else, while loops, counting for loops, and the and/or operators that stop early. | All 15 scripts print their expected output, and in the five stop-early scripts the right-hand side's print line is absent. | A generated set of 15 scripts using if and else, while loops, counting loops and the and/or operators, each with expected output, including five where the right-hand side of and/or would print if it ran. | See S2 | None new |
| 3 | **Functions and closures** (add) | Add functions with parameters and return values, recursion, and functions that can be stored in variables and passed around. | All 20 scripts print their expected output, including the right values from recursion to depth 20 and from a function stored in a variable and called later. | A generated set of 20 scripts with functions, including recursive factorial and sequence functions and functions passed as arguments, with expected output files. | See S3 | None new |
| 4 | **Bytecode compiler and disassembler** (add) | I want to see what my scripts compile to: a command that prints the compiled instructions of a script in readable form, with line numbers and constants. | The listing command prints, for each script, instructions with offsets, source line numbers and constant values equal to the expected listings, and running the scripts still gives the same output. | A generated set of 10 short scripts of 5 to 30 lines with hand-written expected instruction listings. | See S4 | None new |
| 5 | **Garbage collection** (add) | Scripts that run for a while use more and more memory. Add automatic clean-up that finds values no longer reachable and frees them while the script runs. | The script finishes with the expected total, and reported peak memory stays under a fixed limit that the same script passes many times over with clean-up switched off. | A generated script that builds and throws away a list of 1,000 text values in a loop of 100,000 turns, keeping only a running total. | See S5 | None new |
| 6 | **Tables and strings library** (add) | Add the two workhorse data types: ordered lists and key-value tables, with literal syntax, indexing, and loops over their contents, plus a proper set of text functions. | The script prints the right lengths, values at chosen indexes and keys, loop totals over the list and table, and results of the basic text functions, all equal to the expected file. | A generated script that builds a list of 500 numbers and a table of 200 word-to-count pairs from literals, plus an expected output file. | See S6 | None new |
| 7 | **Classes and methods** (add) | Add classes: a class with a constructor, fields and methods, objects made from it, and a way for a method to refer to its own object. | The script's output equals the expected file, showing constructors set fields, methods read and change their own object's fields, and two objects of one class keep separate values. | A generated script defining three classes, such as a point, an account and a queue, creating 50 objects and calling their methods, with an expected output file. | See S7 | None new |
| 8 | **Error handling and stack traces** (add) | When a script fails at run time I want a real stack trace: the message, then each function call with its file and line. And scripts need a way to catch errors and carry on. | The failing run prints the message and then four call lines with function name, file and line equal to the expected trace, and a second script catches the same error and prints a line afterwards. | A generated pair of script files where a function four calls deep divides by zero, plus the expected trace text. | See S8 | None new |
| 9 | **Modules and a file library** (add) | Scripts are getting big. Let one script import another by name, with each file having its own names and choosing what to share. | The main script prints values from the shared names of each module, and a use of a private name from outside fails with an error naming the module and the name. | A generated folder of 6 script files where a main script imports three others and each module has two shared and two private names. | See S9 | None new |
| 10 | **Step debugger and profiler** (add) | I want a debugger driven by typed commands: set a breakpoint at a file and line, run, step to the next line, step into and out of functions, and print variables and the call stack. | With the commands piped in, the output shows a stop at the breakpoint's file and line, the expected next line after each step, entry and exit of the called function, and the right variable values and call stack. | A generated two-file script of about 80 lines with three nested function calls, plus a list of debugger commands to feed through standard input. | See S10 | None new |

## Session plans

### S1 — Expressions and variables (add)

**Turn-1 intent:** I want to type a script with numbers, text, true and false, arithmetic, comparisons, and variables, and have a print statement show the results; it should run a script file or take lines typed at a prompt.

**Fixtures:** A generated set of 12 script files of about 20 lines each using numbers, text, true and false, arithmetic, comparisons and variables, each with a file of the expected printed lines.

**Hidden checks:** Running each of the 12 script files prints exactly its expected lines, and feeding the same lines to the prompt through standard input gives the same output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Get operator precedence and grouping right for all operators, including power, remainder, unary minus and not, and add a test file of at least a hundred expressions with expected results. | A test file of at least 100 expressions with expected results runs with every result matching, including cases for power, remainder, unary minus and not. |
| If arithmetic works | Keep whole numbers and decimal numbers as separate kinds, define what mixing them gives, and handle division by zero and overflow with a clear message. | Tests show whole and decimal numbers print as different kinds, mixed arithmetic gives the documented kind, and division by zero and overflow each print a clear message instead of a wrong number. |
| If a script has a mistake in it | Report the line and column with the offending line shown and a marker under the spot, and go on to report later mistakes in the same file. | A script with three planted mistakes prints three reports, each with line, column, the source line and a marker under the right column. |
| Once variables work | Add block scopes with local variables that shadow outer ones, and make using a name that was never declared an error found before the script runs. | Tests show an inner variable hides an outer one only inside its block, and a script using an undeclared name on its last line prints the error with none of its earlier print lines appearing. |
| If text values work | Add joining, comparison, escapes inside text, and values placed inside text with a marker syntax. | Tests show joined text, text comparison, escapes and values placed inside text all print the expected lines. |
| If the prompt mode works | Let an unfinished statement continue on the next line, and show the value of a bare expression without needing print. | Piped prompt input with a statement split across two lines runs as one statement, and a bare expression line prints its value. |

### S2 — Control flow (add)

**Turn-1 intent:** Add if and else, while loops, counting for loops, and the and/or operators that stop early.

**Fixtures:** A generated set of 15 scripts using if and else, while loops, counting loops and the and/or operators, each with expected output, including five where the right-hand side of and/or would print if it ran.

**Hidden checks:** All 15 scripts print their expected output, and in the five stop-early scripts the right-hand side's print line is absent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add break and continue, including inside nested loops, and reject them outside a loop before the script runs. | Tests show break and continue affect only the innermost loop in nested cases, and a script with break outside a loop is rejected before any line of it prints. |
| If loops work | Add a multi-way choice statement that matches a value against several cases, with ranges and a default. | Tests show the multi-way choice picks the right case for single values, ranges and the default on 20 input values. |
| If the for loop works | Make each turn of the loop get its own copy of the loop variable, and document the rule with a test. | A test that stores the loop variable on each turn and reads the values back later prints a different value per turn, and the documented rule says so. |
| Once control flow passes its tests | Write three realistic sample scripts, such as listing primes below ten thousand, a text-based sort and a number-guessing simulation with fixed inputs, and make their output part of the tests. | The three sample scripts print output equal to stored files, including 1,229 primes below ten thousand and a sorted list equal to the generator's. |
| If a loop of a million turns is slow | Measure it and speed up the main run loop, reporting the time before and after. | A printed timing for a loop of a million turns shows a lower time after the change with the same script output. |
| If a condition is not true or false | Define which values count as true, and decide whether comparing different kinds is an error or simply false; apply it everywhere. | Tests fix which values count as true and what comparing different kinds gives, and the same rule holds in if, while and the and/or operators. |

### S3 — Functions and closures (add)

**Turn-1 intent:** Add functions with parameters and return values, recursion, and functions that can be stored in variables and passed around.

**Fixtures:** A generated set of 20 scripts with functions, including recursive factorial and sequence functions and functions passed as arguments, with expected output files.

**Hidden checks:** All 20 scripts print their expected output, including the right values from recursion to depth 20 and from a function stored in a variable and called later.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let an inner function use and change variables of the function around it, and keep them alive after the outer function has returned. | A counter-maker script prints 1, 2, 3 from one returned function and starts again at 1 from a second, showing the inner variable outlives the outer call. |
| If closures work | Test the hard case: two closures sharing one variable, and closures made in a loop each keeping their own value. | Tests show two closures sharing a variable see each other's changes, and five closures made in a loop print five different values. |
| If a function is called with the wrong number of arguments | Report it with the function name and line; then add default values and a rest parameter that collects extra arguments. | A call with the wrong number of arguments prints the function name and line, and tests show default values fill missing arguments and the rest parameter collects extras as a list. |
| Once recursion works | Stop runaway recursion with a clear stack-overflow message at a settable depth, rather than crashing the program. | A runaway recursion prints a stack-overflow message at the set depth and the program exits with an error status, not a crash signal. |
| If deep recursion is handled | Reuse the current frame when a function ends by calling another, and show a loop written as recursion running a million deep. | A recursive loop one million deep written with a final call finishes with the right result and no stack-overflow message. |
| If functions are values | Add short unnamed functions, and built-in functions written in C that scripts call the same way, starting with clock, number-to-text and text length. | Tests show unnamed functions work as arguments, text length and number-to-text return the expected values, and clock returns a number that does not go down between two calls. |

### S4 — Bytecode compiler and disassembler (add)

**Turn-1 intent:** I want to see what my scripts compile to: a command that prints the compiled instructions of a script in readable form, with line numbers and constants.

**Fixtures:** A generated set of 10 short scripts of 5 to 30 lines with hand-written expected instruction listings.

**Hidden checks:** The listing command prints, for each script, instructions with offsets, source line numbers and constant values equal to the expected listings, and running the scripts still gives the same output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Document every instruction in one table, with its operands and effect on the stack, and generate that table from the same definition the machine uses. | The generated instruction table has one row per instruction with operands and stack effect, and a test confirms the row count equals the number of instructions the machine defines. |
| If the listing is readable | Fold constant arithmetic at compile time, remove jumps to jumps and code that can never run, and show before and after listings for five scripts. | Before and after listings for five scripts show fewer instructions after, with folded constants and no jump-to-jump or unreachable code, and identical script output. |
| If scripts have more than 256 constants or long jumps | Add wide forms of the affected instructions and test with a generated script of several thousand lines. | A generated script of 4,000 lines with over 256 constants and long jumps compiles using the wide forms and prints the expected result. |
| Once the compiler output is stable | Save compiled code to a file and run it later without the source, with a version stamp and a check that rejects damaged or mismatched files. | A saved compiled file runs with the source removed and prints the same output, and a file with a changed byte or wrong version stamp is rejected with a message. |
| If the saved file reopens and runs | Add a checker that inspects compiled code before running it: jump targets in range, stack never going below empty, constants that exist. | The checker passes all test scripts and rejects three hand-damaged compiled files, naming a bad jump target, a stack going below empty and a missing constant. |
| If the checker passes on all test scripts | Add a trace mode that prints each instruction as it runs with the stack contents, limited to a chosen function or line range. | The trace mode limited to one function prints one line per instruction run there with the stack contents, and no lines from other functions. |

### S5 — Garbage collection (add)

**Turn-1 intent:** Scripts that run for a while use more and more memory. Add automatic clean-up that finds values no longer reachable and frees them while the script runs.

**Fixtures:** A generated script that builds and throws away a list of 1,000 text values in a loop of 100,000 turns, keeping only a running total.

**Hidden checks:** The script finishes with the expected total, and reported peak memory stays under a fixed limit that the same script passes many times over with clean-up switched off.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a stress mode that runs the clean-up at every allocation, and run every existing test under it to flush out values freed too early. | The whole existing test set passes with the stress option on, with a printed count of clean-up runs far above the normal run. |
| If stress mode finds a crash | Fix it and add the smallest script that reproduced it to the tests. | The smallest reproducing script is in the tests and passes under stress mode after the fix. |
| If stress mode is clean | Trigger clean-up based on how much has been allocated since the last one, with a growth factor I can set, and print statistics: runs, bytes freed, longest pause. | The statistics line prints runs, bytes freed and longest pause, and a larger growth factor gives fewer runs on the same script. |
| If pauses are long on a big heap | Do the work in small steps spread between instructions, and show the longest pause before and after on a script holding a million live values. | On a script holding a million live values, the printed longest pause is lower with stepped clean-up than before and the output is unchanged. |
| Once memory stays bounded | Store identical text values once, and make sure that shared table lets unused text be freed. | A test shows two equal text values share one stored copy, and after 100,000 unique throwaway texts the shared table's size drops back near its starting size. |
| If memory statistics are printed | Add a script-level function that returns current memory use, and a test that runs a churn loop ten million times and checks memory stays under a limit. | The memory function returns a number inside a script, and the churn test of ten million turns passes with memory under the limit. |

### S6 — Tables and strings library (add)

**Turn-1 intent:** Add the two workhorse data types: ordered lists and key-value tables, with literal syntax, indexing, and loops over their contents, plus a proper set of text functions.

**Fixtures:** A generated script that builds a list of 500 numbers and a table of 200 word-to-count pairs from literals, plus an expected output file.

**Hidden checks:** The script prints the right lengths, values at chosen indexes and keys, loop totals over the list and table, and results of the basic text functions, all equal to the expected file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write the table as your own hash structure with growth and deletion, and test it with a hundred thousand inserts and removals. | A test of 100,000 inserts and removals against the table ends with the expected size and every remaining key returning its value. |
| If lists work | Add push, pop, insert, remove, slice, join, reverse, find, and a stable sort that takes a comparison function. | Tests cover each list function, and the sort test shows items with equal keys keep their original order under a given comparison function. |
| If text functions exist | Add split, trim, find, replace, pad, repeat, upper and lower, number formatting with width and decimals, and character codes. | Tests cover each text function with expected results, including number formatting to a width and decimals and character codes in both directions. |
| If a script reads outside a list or uses a missing key | Define and test the behaviour, with a clear message including the index and length where it is an error. | Reading past the end of a list prints a message with the index and length, and a missing key gives the documented result. |
| Once sorting takes a function | Add map, filter, reduce and a for-each loop form over lists, tables and text characters, and make changing a table during a loop over it a reported error. | Tests show map, filter and reduce results over lists, the for-each form over tables and text characters, and an error when a table is changed during a loop over it. |
| If a table contains itself | Make printing and equality cope with that without looping forever, and show nested values with indentation. | Printing a table that contains itself ends with a marker for the repeat, equality on it returns, and nested values print with one more indent level per depth. |

### S7 — Classes and methods (add)

**Turn-1 intent:** Add classes: a class with a constructor, fields and methods, objects made from it, and a way for a method to refer to its own object.

**Fixtures:** A generated script defining three classes, such as a point, an account and a queue, creating 50 objects and calling their methods, with an expected output file.

**Hidden checks:** The script's output equals the expected file, showing constructors set fields, methods read and change their own object's fields, and two objects of one class keep separate values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add inheritance from one parent, calling the parent's version of a method, and a check for whether an object belongs to a class. | Tests show a child class uses inherited methods, an overriding method can call the parent's version, and the belongs-to check is true for the class and its parent and false for others. |
| If methods work | Let a method taken off an object and stored in a variable still remember its object when called later. | A method stored in a variable and called later changes the field of the object it came from, as the printed field shows. |
| If inheritance works | Let classes define how their objects respond to operators, printing, comparison, indexing and being looped over. | Tests show class-defined plus, printing, comparison, indexing and looping each produce the expected output. |
| If a missing field or method is used | Report the class name and the nearest similar name as a hint. | Using a misspelled field or method prints the class name and a hint naming the nearest real name. |
| Once operators can be defined | Add class-level functions and constants, and getter and setter properties computed on access. | Tests show class-level functions and constants are reached through the class, and a getter and setter run their code on read and write. |
| If method calls are slow | Measure a loop of five million method calls and speed up method lookup, for example by remembering the last result at each call site; report before and after. | A printed timing for a loop of five million method calls is lower after the change, with the same result printed. |

### S8 — Error handling and stack traces (add)

**Turn-1 intent:** When a script fails at run time I want a real stack trace: the message, then each function call with its file and line. And scripts need a way to catch errors and carry on.

**Fixtures:** A generated pair of script files where a function four calls deep divides by zero, plus the expected trace text.

**Hidden checks:** The failing run prints the message and then four call lines with function name, file and line equal to the expected trace, and a second script catches the same error and prints a line afterwards.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add try, catch and a clean-up block that always runs, and a throw statement that can raise any value. | Tests show a thrown number, text and table are each caught with the same value, and the clean-up block's print line appears both with and without an error. |
| If thrown values are caught | Add built-in error classes for the common failures, such as wrong kind of value, missing key, and division by zero, that scripts can extend and catch by class. | Tests show a wrong-kind, missing-key and division-by-zero failure are each caught by their class, by the base class, and by a script-defined child class where thrown. |
| If the clean-up block exists | Get the awkward cases right: return, break or a second error inside try or the clean-up block, and nested tries; add a test for each. | One test each for return, break and a second error inside try and inside the clean-up block, and for nested tries, prints the documented order of lines. |
| If a trace is very deep | Collapse repeated recursive frames into a count and keep the first and last ten. | A trace from recursion 5,000 deep prints the first ten frames, one line with the collapsed count and the last ten frames. |
| Once errors carry traces | Let a caught error be rethrown with its original trace kept, and let one error record another as its cause. | A rethrown error prints its original trace lines, and an error with a cause prints both messages with a caused-by line. |
| If an error escapes to the top | Exit with a distinct status code, print to the error stream, and add an assert statement that reports the failed expression text. | An escaped error gives a distinct exit status with the trace on the error stream and nothing on standard output, and a failed assert prints the expression text. |

### S9 — Modules and a file library (add)

**Turn-1 intent:** Scripts are getting big. Let one script import another by name, with each file having its own names and choosing what to share.

**Fixtures:** A generated folder of 6 script files where a main script imports three others and each module has two shared and two private names.

**Hidden checks:** The main script prints values from the shared names of each module, and a use of a private name from outside fails with an error naming the module and the name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Load each module once even when imported from several places, and handle two modules importing each other with a clear rule or a clear error. | A module imported from three places prints its top-level line once, and two modules importing each other follow the documented rule or print a clear error naming both. |
| If imports work | Search for modules relative to the importing file and then along a path list, and say which locations were tried when nothing is found. | A module is found next to the importing file and then on the path list, and a missing one prints every location tried. |
| If modules load | Add a file library: read and write whole files and line by line, append, check existence, list a folder, remove and rename, all raising catchable errors with the system's reason. | Tests in a temporary folder cover each file function, and a read of a missing file raises a catchable error with the system's reason. |
| Once files can be read | Add modules for maths functions, seeded random numbers, time and dates, and command-line arguments and environment variables. | Tests show maths functions return known values, the same seed gives the same random sequence, date functions convert a fixed moment correctly, and arguments and environment variables are read. |
| If the standard modules exist | Write a realistic multi-file sample program, such as a word-frequency report over a generated 50,000-line text, and add it to the tests with its expected output. | The word-frequency program over a generated 50,000-line text prints a report equal to the expected file stored with the tests. |
| If the sample program runs | Add a built-in test module with expectations and a runner that finds test files in a folder and prints passed and failed counts. | The runner on a folder of 8 test files with 3 planted failures prints the passed and failed counts that match and exits non-zero. |

### S10 — Step debugger and profiler (add)

**Turn-1 intent:** I want a debugger driven by typed commands: set a breakpoint at a file and line, run, step to the next line, step into and out of functions, and print variables and the call stack.

**Fixtures:** A generated two-file script of about 80 lines with three nested function calls, plus a list of debugger commands to feed through standard input.

**Hidden checks:** With the commands piped in, the output shows a stop at the breakpoint's file and line, the expected next line after each step, entry and exit of the called function, and the right variable values and call stack.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let the debugger read its commands from a file and write a transcript, so a whole session can be replayed and compared in tests. | Running the debugger with a command file writes a transcript, and two runs give byte-identical transcripts that a test compares to a stored copy. |
| If breakpoints work | Add breakpoints with a condition, breakpoints on function entry, stop-on-error, and watches that stop when a variable changes. | The transcript shows a conditional breakpoint stopping only on the turn where the condition holds, a stop on function entry, a stop on an error, and a watch stop printing old and new values. |
| If variables can be printed | Let me evaluate any expression in the paused frame, change a variable, and move up and down the call stack. | The transcript shows an expression evaluated in the paused frame, a changed variable altering later output, and different local values after moving up and down the stack. |
| Once the debugger is usable | Add a profiler that reports calls and time per function, own time versus time including callees, sorted, for the word-frequency program. | The profile for the word-frequency program lists each function's calls, own time and total time in sorted order, with call counts equal to the known counts. |
| If the function profile works | Add per-line counts, an instruction-kind histogram, and an allocation count per source line. | The per-line counts sum to the total lines run, the instruction-kind counts sum to the total instructions, and allocation counts are listed per source line. |
| If the profile shows a hot spot | Use it to find and fix the biggest slowdown in the machine on three benchmark scripts, and add a benchmark command that prints times for all three. | The benchmark command prints times for three scripts, and a before and after table shows the fixed hot spot made at least one of them faster with outputs unchanged. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
