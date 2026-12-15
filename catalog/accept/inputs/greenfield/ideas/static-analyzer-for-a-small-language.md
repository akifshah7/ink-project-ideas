# static-analyzer-for-a-small-language — Static analyzer for a small language

## Persona

Team lead responsible for script quality who asks for each check to be proven on realistic generated sample scripts and goes by exactly what the written replies report.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests/ folder for unittest. The command is called scriptcheck, and its first smoke check reads a three-line script written inside the test and prints how many statements it found. Use only the Python standard library, with no network access. Generated sample scripts and their answer files go under scratch/, which is not kept in the repository; small expected-output files for the tests live in tests/data/.

## Product thinking

I lead a small team that writes hundreds of automation scripts in our own small in-house scripting language, and I need a tool that reads those scripts and reports real defects with the evidence behind each one. The hard part is being right: a checker that cries wolf gets switched off, so it has to follow values through branches, loops and calls across files, and keep going on half-broken scripts. The product needs a parser with good error messages, name and type checks, flow analysis for unreachable code, unset variables, missing values and out-of-range numbers, cross-file call tracking, configurable rules with suppressions, suggested fixes, and baselines with trend reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Parser and syntax tree** (add) | I want to build a static analyzer in Python called scriptcheck that reads scripts written in a small scripting language and reports real defects with the evidence behind each one. To begin, define the small scripting language itself (variables, numbers, text, lists, if, while, functions) and build a reader that turns a script into a tree I can print. Write a handful of sample scripts of 200 lines or more to try it on. | The tree-print command exits 0 on all five scripts and prints one node per statement, and the printed tree for the 20-line script matches the hand-written expected tree file exactly. | Five generated sample scripts of 200 to 400 lines each that together use variables, numbers, text, lists, if, while and functions, plus a 20-line script whose expected tree is written out by hand. | See S1 | None new |
| 2 | **Name and type checks** (add) | Now find names that are used but never defined, and names that are defined but never used, each with its line. | The name check reports exactly the 12 undefined and 15 unused names with line numbers equal to the answer file, and reports nothing on a clean 200-line script. | A generated 300-line script with 12 planted used-but-never-defined names and 15 planted defined-but-never-used names, with an answer file listing each name and its line. | See S2 | None new |
| 3 | **Flow map, unreachable code and unset variables** (add) | Build a map of how control moves through each function, as blocks of straight-line code and the jumps between them, and print it as text. | The printed map for each of the eight functions has the same number of blocks and the same list of jumps between block numbers as the expected file. | Eight generated functions with hand-counted flow maps: two straight-line, three with if/else and three with nested if, plus an expected block and jump list for each. | See S3 | None new |
| 4 | **Hardening against broken and odd scripts** (reliability) | Before we go further I want you to go hunting for faults in what exists so far. Throw half-written, damaged and odd scripts at the reader and at every check: files cut off mid-line, unbalanced brackets, stray bytes, empty files, one enormous line. Nothing may crash or hang; each case must give a clear message and the findings from the healthy parts must still come out. Fix what you find, add a test that would have caught each fault, and tell me what turned up. | A run over all 320 files ends with no crash trace and no file taking longer than 10 seconds; every file gives either findings or a message with file and line; the reply lists each fault found, and each one has a named new test in the suite that now passes. | A generated set of 300 damaged scripts made by cutting, shuffling and corrupting the sample scripts at seeded points, plus 20 hand-made odd cases (empty file, comments only, a 100,000-character line, brackets nested 500 deep, bytes that are not text). | See S4 | None new |
| 5 | **Data-flow for null and range errors** (add) | Track where a "nothing" value can reach a place that needs a real value, and where a number can go out of range: a list position past the end, or a division by zero. | The run reports the 8 nothing-value, 6 out-of-range and 5 division findings at the answer-file lines, each naming the variable involved. | A generated 350-line script with eight planted places where a 'nothing' value reaches arithmetic or a call, six list positions past the end and five divisions by zero, with an answer file. | See S5 | None new |
| 6 | **Call graph across files** (add) | Our scripts import each other. Analyse a whole folder: resolve imports, build a who-calls-whom map, and carry the checks across files. | The printed who-calls-whom list equals the answer file's pairs, every import resolves to a file in the folder, and the four planted cross-file findings are reported with the right file and line. | A generated folder of 25 script files with 120 functions and 60 imports between them, plus an answer file of every caller-callee pair and four planted cross-file mistakes. | See S6 | None new |
| 7 | **Speed and memory pass on large projects** (optimise) | Three hundred files is our size today and more is coming. Generate a 1,000-file project of about 300,000 lines, measure a full run stage by stage (reading, names, kinds, flow, data-flow, cross-file) along with peak memory, tell me where the time goes, and make the slowest parts faster. The findings must stay exactly the same; give me before and after numbers. | The reply shows a per-stage time table and peak memory before and after, the full run is at least twice as fast as before, and the findings list after the work is identical line for line to the saved one. | A generated 1,000-file project of about 300,000 lines made from a fixed seed, with its full findings list saved before the speed work starts, plus the earlier 300-file project. | See S7 | None new |
| 8 | **Tidy the checks into one rule framework** (refactor) | The checks have grown up one at a time and each reports its findings in its own way. Before I ask for settings per rule, tidy this up: every check becomes a rule of one common shape (an id, a seriousness, a message, positions, the evidence lines), registered in one place, with one finding record and one printer. Nothing the tool prints may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, all 60 saved outputs are byte-identical before and after, a list command shows every rule coming from the one registry, and the notes on organisation describe the new layout. | The output of every command on all sample scripts and on the 300-file project, saved to files before the tidy-up starts (about 60 saved outputs). | See S8 | None new |
| 9 | **Rule settings, suppressions and baselines** (add) | Different teams want different rules. Add a settings file that turns rules on or off and sets how serious each one is, plus in-script comments that silence one finding. | With the settings file the run prints no findings from the two rules turned off, shows the changed seriousness on the other two, and the total is lower by exactly the off-rule findings plus the five silenced ones. | A generated project of 12 scripts that trigger 40 findings across eight rules, a settings file that turns two rules off and changes the seriousness of two more, and five in-script silencing comments. | See S9 | None new |
| 10 | **Auto-fix suggestions** (add) | For findings with an obvious repair, propose the change as a before/after difference, and apply it only when I ask. | The propose command prints 30 before/after differences and leaves every file's checksum unchanged, and after the apply command the files change and a new run reports none of those 30 findings. | A generated folder of ten scripts with 30 planted findings that have an obvious repair, and a second copy of the folder kept untouched for comparison. | See S10 | None new |

## Session plans

### S1 — Parser and syntax tree (add)

**Turn-1 intent:** I want to build a static analyzer in Python called scriptcheck that reads scripts written in a small scripting language and reports real defects with the evidence behind each one. To begin, define the small scripting language itself (variables, numbers, text, lists, if, while, functions) and build a reader that turns a script into a tree I can print. Write a handful of sample scripts of 200 lines or more to try it on.

**Fixtures:** Five generated sample scripts of 200 to 400 lines each that together use variables, numbers, text, lists, if, while and functions, plus a 20-line script whose expected tree is written out by hand.

**Hidden checks:** The tree-print command exits 0 on all five scripts and prints one node per statement, and the printed tree for the 20-line script matches the hand-written expected tree file exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the tree for the 20-line script matches the hand-written one | Report syntax mistakes with file, line, column and a short marker line showing the exact spot, and try it on ten deliberately broken scripts. | Each of ten generated broken scripts yields an error line holding the file name, line and column that match a stored answer list, followed by the source line and a caret line whose caret sits at that column. |
| When a broken script stops at its first mistake | Keep reading after an error so one run lists every syntax mistake in the file, without a flood of follow-on errors from the same spot. | A script with five separate planted mistakes gives exactly five errors in one run, at the five planted lines, with no second error reported for the same spot. |
| With every error carrying a position | Add operator precedence and bracketed nested expressions, and print the tree back as formatted source that gives the same tree when read again. | A test reads 200 generated nested expressions, checks the tree shape of 'a + b * c' and bracketed forms against expected trees, and confirms that formatting and re-reading gives an identical tree for every sample script. |
| Provided formatting and re-reading gives the same tree | Keep comments and blank lines attached to the tree so the formatted output does not lose them. | A script with 50 comments and 30 blank lines is formatted and a count of comment lines and blank lines in the output equals 50 and 30, with each comment still next to the same statement. |
| Now that comments survive formatting | Save the tree to a file and reload it, and refuse a damaged or older-version tree file with a clear message. | Saving and reloading each sample tree gives an equal tree, while a file with one flipped byte and a file with an older version number are each refused with a message that names the cause and a non-zero exit. |
| As soon as saved trees reload equal | Generate a 20,000-line script and tell me how long reading takes; speed it up if it is more than a couple of seconds. | A generated 20,000-line script is read and the printed time is under two seconds, with the before and after timings shown if a speed-up was needed. |

### S2 — Name and type checks (add)

**Turn-1 intent:** Now find names that are used but never defined, and names that are defined but never used, each with its line.

**Fixtures:** A generated 300-line script with 12 planted used-but-never-defined names and 15 planted defined-but-never-used names, with an answer file listing each name and its line.

**Hidden checks:** The name check reports exactly the 12 undefined and 15 unused names with line numbers equal to the answer file, and reports nothing on a clean 200-line script.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given exactly 12 undefined and 15 unused names in the report | Handle nested functions and blocks so an inner name that hides an outer one is reported as shadowing, not as unused. | A script with eight inner names that hide outer ones, three levels of nesting deep, reports eight shadowing findings naming both lines and no unused finding for those names. |
| With shadowing told apart from unused names | Flag a name used before the line that defines it in the same block, and tell that apart from a name that never exists. | A script with six names used above their defining line and four names that never exist reports six 'used before defined' findings and four 'undefined' findings, each kind on the right lines. |
| Where a misspelled name is reported as undefined | Suggest the closest defined name when one is within a couple of letters. | Ten misspelled names within two letters of a defined name each get the expected suggestion in the message, and five names far from any defined name get no suggestion. |
| Now that the name checks are right on the samples | Work out the kind of value each variable and expression holds (number, text, true/false, list, nothing) without me writing any annotations, and report mismatches like adding text to a number. | On a generated 250-line script with 60 variables of known kinds and 10 planted mismatches, the kind check reports exactly the 10 mismatches at the answer-file lines, each naming the two kinds involved, and reports none on a script with no mismatches. |
| Following a kind check that finds only the planted mismatches | Infer what each function takes and returns from its body, and flag calls that pass the wrong kind or the wrong number of arguments. | A script of 30 functions prints the inferred argument and return kinds matching an expected list, and flags six calls with a wrong kind and four with a wrong argument count at the planted lines. |
| Should a variable hold different kinds on different branches | Handle a variable that holds different kinds on different branches by tracking "number or text", only complain where a use cannot work for one of them, and make each mismatch message show the chain of lines that led to the inferred kind. | A script where a variable is a number on one branch and text on the other prints its kind as 'number or text' and flags only the three uses that cannot work for one of the kinds, not the five that work for both; each mismatch message lists at least two earlier line numbers, and those are the planted assignments that set the kind. |

### S3 — Flow map, unreachable code and unset variables (add)

**Turn-1 intent:** Build a map of how control moves through each function, as blocks of straight-line code and the jumps between them, and print it as text.

**Fixtures:** Eight generated functions with hand-counted flow maps: two straight-line, three with if/else and three with nested if, plus an expected block and jump list for each.

**Hidden checks:** The printed map for each of the eight functions has the same number of blocks and the same list of jumps between block numbers as the expected file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all eight maps match their expected jump lists | Cover while loops with break and continue, and early return, and mark the jumps that go back to a loop start. | For six functions with while loops, break, continue and early return, the printed jumps match the expected lists and every jump to a loop start carries a 'back' mark, with the count of back marks equal to the hand count. |
| With loops mapped and back jumps marked | Split "and"/"or" conditions so each part of a condition gets its own branch in the map. | A function with the condition 'a and b or c' prints three separate condition blocks with the expected true and false jumps, where before it printed one. |
| Now that conditions split into their own branches | Using that flow map, report code that can never run and variables that may be read before they have a value on some path. | On a generated 400-line script with nine planted never-run statements (after return or break) and seven planted reads of a variable with no value on some path, the run lists exactly those nine lines and seven reads at the answer-file lines, and a clean script gives no findings of either kind. |
| Provided the planted unreachable lines and unset reads are all found | Report a variable set on only one side of an if and read after it, and show the path on which it is unset. | Five variables set on only one side of an if and read after it are each flagged with a printed path of line numbers that passes through the side that does not set them. |
| For loops that may run zero times | Handle loops that may run zero times: a variable set only inside the loop and read after it should be flagged. | Four variables set only inside a while loop and read after it are flagged, and two that are also set before the loop are not. |
| Next, assuming unset reads show the path they come from | Report functions where some paths return a value and others fall off the end. | A script with eight functions where some paths return a value and others fall off the end reports those eight by name with the line of the path that lacks a return, and none of twelve complete functions. |

### S4 — Hardening against broken and odd scripts (reliability)

**Turn-1 intent:** Before we go further I want you to go hunting for faults in what exists so far. Throw half-written, damaged and odd scripts at the reader and at every check: files cut off mid-line, unbalanced brackets, stray bytes, empty files, one enormous line. Nothing may crash or hang; each case must give a clear message and the findings from the healthy parts must still come out. Fix what you find, add a test that would have caught each fault, and tell me what turned up.

**Fixtures:** A generated set of 300 damaged scripts made by cutting, shuffling and corrupting the sample scripts at seeded points, plus 20 hand-made odd cases (empty file, comments only, a 100,000-character line, brackets nested 500 deep, bytes that are not text).

**Hidden checks:** A run over all 320 files ends with no crash trace and no file taking longer than 10 seconds; every file gives either findings or a message with file and line; the reply lists each fault found, and each one has a named new test in the suite that now passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the damaged-script run comes back with no crash | Now check the findings against an independent way of getting the answer: write a small, slow interpreter for the language that runs a script and records which lines ran and which reads met a variable with no value, and compare that with what the analyser claims on generated scripts. | For 200 generated scripts that run to the end, no line the interpreter ran is reported as unreachable and every read the interpreter saw with no value was flagged as possibly unset; any disagreement is listed in the reply with its fix and its test. |
| Where functions call themselves or each other | Make sure kind inference and the flow checks always finish: self-calling functions, pairs that call each other, loops nested forty deep. The tool should say a kind cannot be determined rather than guess or spin. | A script with four self-calling functions and two pairs that call each other finishes within five seconds, prints the expected kinds for five of them and 'cannot be determined' for the one with no base case, and a 40-deep nested loop script also finishes within five seconds. |
| With the analysis shown to finish every time | Go through the files the tool writes, starting with saved trees: interrupt the write at every point and make sure the old file is still whole or the new one is complete, never half of each. | A test stops the save after every 512 bytes of a sample tree; after each stop the file on disk loads as either the full old tree or the full new one, and leftover temporary files are cleared on the next run. |
| Should any message still lack a file and line | Review every error and finding message for file, line, column and a plain reason, and settle the exit statuses: 0 for clean, 1 for findings, 2 when the input could not be read. Make them consistent everywhere and write them into the help text. | A test runs 40 cases, matches each message against a file:line:column pattern and checks the exit status against a table, and the help text lists the three statuses. |
| Given consistent messages and exit statuses | Check the awkward corners of the language itself: very large numbers, text with quotes and escapes inside it, names that differ only in letter case, Windows-style line endings, tabs mixed with spaces. Positions must still be right in all of them. | For 30 such scripts the reported line and column of each planted mistake equal a stored answer list, with the same answers for the Unix and Windows line-ending copies of each file. |
| Before moving on, provided the whole suite is green | Add a standing random test: build valid scripts from the language rules with a seed, format and re-read them, and run every check on them, so new faults show up early. Run a few thousand now and fix what turns up. | The random test runs 5,000 seeded scripts with no crash, every format-and-reread gives an identical tree, a failing seed is printed so it can be replayed, and the reply lists any faults found with their tests. |

### S5 — Data-flow for null and range errors (add)

**Turn-1 intent:** Track where a "nothing" value can reach a place that needs a real value, and where a number can go out of range: a list position past the end, or a division by zero.

**Fixtures:** A generated 350-line script with eight planted places where a 'nothing' value reaches arithmetic or a call, six list positions past the end and five divisions by zero, with an answer file.

**Hidden checks:** The run reports the 8 nothing-value, 6 out-of-range and 5 division findings at the answer-file lines, each naming the variable involved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 8, 6 and 5 planted findings come out at the right lines | Let a guard like "if x is not nothing" clear the warning inside that branch only. | In a script with ten 'if x is not nothing' guards, uses inside the guarded branch give no warning while the ten matching uses after or outside the branch are still reported. |
| With guards clearing the warning only inside their own branch | Track number ranges through arithmetic and comparisons so a position proven to be inside the list length is not flagged. | Twelve list accesses whose position is proven inside the length by a comparison or arithmetic are not flagged, and four accesses that can exceed the length still are. |
| Once ranges follow arithmetic and comparisons | Handle loop counters: a loop from 0 up to the length is safe, one that includes the length itself should be flagged with the offending value. | A loop counting from 0 while below the length gives no finding, and a loop that runs while at or below the length is flagged with the offending value printed as the length itself. |
| Assuming loop counters are judged correctly | Report possible division by zero together with an example input value that triggers it. | Each of seven possible division-by-zero findings prints an example input value, and a test that runs the function with that value hits a division by zero. |
| Having seen an example value for each division finding | Give each finding a confidence level (certain or possible) and let me hide the possible ones. | Every finding line carries 'certain' or 'possible' matching the answer file, and the hide option lowers the output count by exactly the number of possible findings. |
| In case every finding now carries a confidence level | Check the analysis finishes on a 5,000-line deeply nested script in reasonable time, and report where the time goes if it does not. | A generated 5,000-line script nested 40 levels deep is analysed in under 30 seconds with the time printed, or the run prints a per-stage time breakdown that sums to the total. |

### S6 — Call graph across files (add)

**Turn-1 intent:** Our scripts import each other. Analyse a whole folder: resolve imports, build a who-calls-whom map, and carry the checks across files.

**Fixtures:** A generated folder of 25 script files with 120 functions and 60 imports between them, plus an answer file of every caller-callee pair and four planted cross-file mistakes.

**Hidden checks:** The printed who-calls-whom list equals the answer file's pairs, every import resolves to a file in the folder, and the four planted cross-file findings are reported with the right file and line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a who-calls-whom list equal to the answer file | Report imports of files or names that do not exist, and import cycles with the full loop of files. | A folder with three imports of missing files, four imports of missing names and two import cycles reports all seven missing imports and prints each cycle as the full ordered loop of file names. |
| Now that missing imports and import cycles are reported | Carry "can return nothing" and inferred kinds across files so a bad call in one file to a function in another is caught. | Six calls in one file that use the possibly-nothing result or wrong kind of a function defined in another file are reported at the planted lines, naming both files. |
| When cross-file findings name both files | Given a list of entry scripts, list the functions that are never called from any of them. | Given a list of three entry scripts, the uncalled-function list equals the 18 planted unreachable functions in the answer file and includes none that an entry script reaches. |
| Following a correct list of uncalled functions | Detect direct and indirect recursion and print each cycle of calls. | Three directly recursive functions and two indirect cycles spanning two and three functions are each printed once as an ordered chain of function names. |
| With recursion chains printed once each | Keep per-file results so a second run after changing one file only re-analyses that file and the files that depend on it; report what was reused. | After editing one file that two others import, the second run reports three files re-analysed and 22 reused, and its findings equal those of a full run from scratch. |
| As soon as a second run reuses earlier results | Generate a 300-file project and report full-run and one-file-changed timings. | A generated 300-file project prints a full-run time and a one-file-changed time, with the second smaller than the first and both findings lists identical. |

### S7 — Speed and memory pass on large projects (optimise)

**Turn-1 intent:** Three hundred files is our size today and more is coming. Generate a 1,000-file project of about 300,000 lines, measure a full run stage by stage (reading, names, kinds, flow, data-flow, cross-file) along with peak memory, tell me where the time goes, and make the slowest parts faster. The findings must stay exactly the same; give me before and after numbers.

**Fixtures:** A generated 1,000-file project of about 300,000 lines made from a fixed seed, with its full findings list saved before the speed work starts, plus the earlier 300-file project.

**Hidden checks:** The reply shows a per-stage time table and peak memory before and after, the full run is at least twice as fast as before, and the findings list after the work is identical line for line to the saved one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before-and-after table shows a real gain | Take the stage that is now the slowest in that table and do the same again: say why it is slow, change it, show the numbers. | The new per-stage table shows that stage at least 30 percent faster than in the previous table, with identical findings on both generated projects. |
| Should peak memory grow in step with project size | Bring memory down: do not hold every file's full tree at once when other files only need its summary. | Peak memory on the 1,000-file project is at most half the earlier figure and is printed for 250, 500 and 1,000 files, with findings unchanged. |
| With single-process speed settled | Analyse independent files side by side in several worker processes, with a setting for how many, and the same output order every time. | Runs with 1, 2 and 4 workers print their times, the 4-worker run is faster than the 1-worker run, and all three findings lists are byte-identical. |
| Next, for the case where one file changed | Speed up the rerun after a small edit: measure it on the 1,000-file project, find what gets recomputed without need, and cut that out. | After editing one file that five others import, the rerun reports six files re-analysed, takes under a tenth of the full-run time, and its findings equal those of a run from scratch. |
| Where one huge function dominates a run | Look at the worst cases inside a single file: a 5,000-line function nested 40 deep, and a function with 2,000 variables. Find whatever grows faster than the input and fix it. | Timings for generated functions of 1,000, 2,000 and 4,000 lines are printed and roughly double at each step rather than quadruple, with findings unchanged. |
| Provided the numbers hold on a repeat measurement | Stop these gains from slipping later: add a timing command that runs the generated projects and compares each stage against stored figures, and note the figures in the project notes. | The timing command prints each stage beside its stored figure and exits non-zero when a stage is more than 50 percent slower, shown by a test that slows one stage on purpose. |

### S8 — Tidy the checks into one rule framework (refactor)

**Turn-1 intent:** The checks have grown up one at a time and each reports its findings in its own way. Before I ask for settings per rule, tidy this up: every check becomes a rule of one common shape (an id, a seriousness, a message, positions, the evidence lines), registered in one place, with one finding record and one printer. Nothing the tool prints may change. Bring the notes on how the program is organised up to date.

**Fixtures:** The output of every command on all sample scripts and on the 300-file project, saved to files before the tidy-up starts (about 60 saved outputs).

**Hidden checks:** The whole test suite passes, all 60 saved outputs are byte-identical before and after, a list command shows every rule coming from the one registry, and the notes on organisation describe the new layout.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved outputs match byte for byte | The unreachable-code, unset-variable and nothing-and-range checks each walk the flow map in their own way. Pull out one shared walk-until-settled engine that all three use. | The three analyses call one shared engine that the notes name, the separate copies are gone, the suite passes and the 60 saved outputs are still byte-identical. |
| With one walking engine shared by the flow checks | Tidy the command line next: the commands were added one at a time, each with its own option handling. I want one table of commands and options, and one help text built from it. | Help output lists every command from the one table, and a test of 40 saved command lines gives identical output and exit status before and after. |
| Now that commands come from one table | Split up the biggest source files: anything over about 600 lines gets broken into parts with one job each, with no circular imports between them. | A printed line count per source file shows none over 600 lines, a small script confirms there are no import cycles among the modules, and the suite and saved outputs are unchanged. |
| Assuming no source file is oversized any more | The tests have grown repetitive too. Put the sample-script generators and the comparison against planted answers into one shared helper, so a test for a rule is short. | The number of tests is the same as before or higher and all pass, every rule's tests use the shared helper, and the reply gives the test line count before and after. |
| Whenever a rule still reaches into another rule's insides | Make each rule depend only on the shared facts (tree, names, kinds, flow map, call map) and never on another rule, so any one can be left out without breaking the rest. | A test runs the sample project once per rule with that rule left out of the registry, and every run finishes with the other rules' findings identical to the full run. |
| Before moving on, provided everything still matches | Clear out what the earlier sessions left behind: functions nothing calls, duplicate helpers, options that no longer do anything. Tell me what went. | The reply lists each removed function, duplicate helper and dead option with the lines saved, the suite passes and the 60 saved outputs are still byte-identical. |

### S9 — Rule settings, suppressions and baselines (add)

**Turn-1 intent:** Different teams want different rules. Add a settings file that turns rules on or off and sets how serious each one is, plus in-script comments that silence one finding.

**Fixtures:** A generated project of 12 scripts that trigger 40 findings across eight rules, a settings file that turns two rules off and changes the seriousness of two more, and five in-script silencing comments.

**Hidden checks:** With the settings file the run prints no findings from the two rules turned off, shows the changed seriousness on the other two, and the total is lower by exactly the off-rule findings plus the five silenced ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given silence from the two rules that were switched off | Give every rule a stable id and a one-paragraph explanation I can print with an "explain" command. | A list command prints one fixed id per rule, the ids are unchanged between two runs, and 'explain' with each id prints a paragraph of at least two sentences while an unknown id gives an error. |
| With a stable id on every rule | Support silencing for one line, for a block and for a whole file, and report silencing comments that no longer silence anything. | Three one-line, two block and one whole-file silencing comments remove exactly the findings they cover, and four planted silencing comments that match nothing are reported with their lines. |
| Once stale silencing comments are reported | Make the exit status reflect the most serious finding against a threshold I can set, and add a one-line-per-finding output form that other tools can read. | Runs with the threshold at 'warning' and at 'error' on the same findings give the expected different exit statuses, and the one-line form prints one line per finding with file, line, rule id and seriousness in fixed columns. |
| Now that settings and exit status behave | We cannot fix thousands of old findings at once. Record today's findings as a baseline so only new ones fail the check, and track the numbers over time. | On a generated project of 40 scripts with 1,500 old findings and a second version with 12 added findings and none removed: after the baseline is recorded, the check on the first version exits 0 with zero new findings, and on the second version it exits non-zero and lists exactly the 12 added findings. |
| Should findings show as new merely because lines moved | Match findings to the baseline even after lines move, by using the surrounding code rather than line numbers. | After 200 blank lines are inserted at the tops of ten files so every finding moves, the check still reports zero new findings against the same baseline. |
| As soon as moved code still matches the baseline | Append each run's counts per rule and per folder to a history file, print a trend table across the last twenty runs, and write a text report listing the worst files and the rules that grew the most. | After 25 generated runs the history file holds 25 records with counts per rule and per folder, the trend table prints 20 rows whose totals equal the last 20 records, and the rules the report lists as growing the most match the difference between the first and last history records. |

### S10 — Auto-fix suggestions (add)

**Turn-1 intent:** For findings with an obvious repair, propose the change as a before/after difference, and apply it only when I ask.

**Fixtures:** A generated folder of ten scripts with 30 planted findings that have an obvious repair, and a second copy of the folder kept untouched for comparison.

**Hidden checks:** The propose command prints 30 before/after differences and leaves every file's checksum unchanged, and after the apply command the files change and a new run reports none of those 30 findings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After 30 differences print and no file's checksum has changed | Cover removing unused variables and imports, deleting unreachable code, and correcting a misspelled name, each as its own fix. | A script with five unused variables, three unused imports, four unreachable blocks and three misspelled names yields 15 separate fixes labelled by kind, and applying each alone removes only its own finding. |
| With each kind of fix applying on its own | When two fixes touch overlapping lines, apply one, analyse again, and say which was held back. | Where four pairs of fixes touch overlapping lines, the run applies one of each pair, analyses again, and prints the four held-back fixes by rule and line. |
| Having settled what happens when two fixes overlap | Keep comments and layout outside the changed lines exactly as they were, and show a byte-for-byte check on the untouched parts. | After applying fixes to a file with 40 comments and uneven spacing, the printed byte-for-byte check reports zero differing bytes outside the changed line ranges. |
| Provided nothing outside the changed lines moved by a byte | Mark fixes as safe or risky (removing an assignment whose right side calls a function is risky) and apply only safe ones by default. | Of 20 fixes the six that remove an assignment whose right side calls a function are marked risky, a default apply changes only the 14 safe ones, and an extra option applies all 20. |
| Given a safe or risky mark on every fix | Add a trial mode that writes one patch file for the whole folder, and an undo that restores the originals from a backup. | Trial mode writes one patch file covering all ten scripts with no script changed, and after an apply followed by undo every file's checksum equals that of the untouched copy. |
| Finally, when undo brings every checksum back | After applying fixes, analyse again and report any new finding the fixes introduced. | A run after applying fixes prints a 'new findings' section that lists the two planted cases where a fix creates a fresh finding, and prints an empty section when there are none. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
