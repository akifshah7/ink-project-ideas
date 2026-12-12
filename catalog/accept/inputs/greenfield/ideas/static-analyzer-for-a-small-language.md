# static-analyzer-for-a-small-language — Static analyzer for a small language

## Persona

Team lead responsible for script quality who tries each check on realistic sample scripts and reports exactly what came back.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I lead a small team that writes hundreds of automation scripts in our own small in-house scripting language, and I need a tool that reads those scripts and reports real defects with the evidence behind each one. The hard part is being right: a checker that cries wolf gets switched off, so it has to follow values through branches, loops and calls across files, and keep going on half-broken scripts. The product needs a parser with good error messages, name and type checks, flow analysis for unreachable code, unset variables, missing values and out-of-range numbers, cross-file call tracking, configurable rules with suppressions, suggested fixes, and baselines with trend reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Parser and syntax tree** (add) | I need a small scripting language of our own defined (variables, numbers, text, lists, if, while, functions) and a reader that turns a script into a tree I can print. Write a handful of sample scripts of 200 lines or more to try it on. | The tree-print command exits 0 on all five scripts and prints one node per statement, and the printed tree for the 20-line script matches the hand-written expected tree file exactly. | Five generated sample scripts of 200 to 400 lines each that together use variables, numbers, text, lists, if, while and functions, plus a 20-line script whose expected tree is written out by hand. | See S1 | None new |
| 2 | **Scope and unused-name checks** (add) | Now find names that are used but never defined, and names that are defined but never used, each with its line. | The name check reports exactly the 12 undefined and 15 unused names with line numbers equal to the answer file, and reports nothing on a clean 200-line script. | A generated 300-line script with 12 planted used-but-never-defined names and 15 planted defined-but-never-used names, with an answer file listing each name and its line. | See S2 | None new |
| 3 | **Type inference** (add) | Work out the kind of value each variable and expression holds (number, text, true/false, list, nothing) without me writing any annotations, and report mismatches like adding text to a number. | The kind check reports exactly the 10 planted mismatches at the listed lines, each naming the two kinds involved, and reports none on a script with no mismatches. | A generated 250-line script with 60 variables of known kinds and 10 planted mismatches such as adding text to a number, plus an answer file of mismatch lines. | See S3 | None new |
| 4 | **Control-flow graph** (add) | Build a map of how control moves through each function, as blocks of straight-line code and the jumps between them, and print it as text. | The printed map for each of the eight functions has the same number of blocks and the same list of jumps between block numbers as the expected file. | Eight generated functions with hand-counted flow maps: two straight-line, three with if/else and three with nested if, plus an expected block and jump list for each. | See S4 | None new |
| 5 | **Unreachable and uninitialised use** (add) | Using that flow map, report code that can never run and variables that may be read before they have a value on some path. | The run lists exactly the nine unreachable lines and the seven possible-unset reads at the answer-file lines, and a clean script gives no findings of either kind. | A generated 400-line script with nine planted never-run statements (after return or break) and seven planted reads of a variable with no value on some path, with an answer file. | See S5 | None new |
| 6 | **Data-flow for null and range errors** (add) | Track where a "nothing" value can reach a place that needs a real value, and where a number can go out of range: a list position past the end, or a division by zero. | The run reports the 8 nothing-value, 6 out-of-range and 5 division findings at the answer-file lines, each naming the variable involved. | A generated 350-line script with eight planted places where a 'nothing' value reaches arithmetic or a call, six list positions past the end and five divisions by zero, with an answer file. | See S6 | None new |
| 7 | **Call graph across files** (add) | Our scripts import each other. Analyse a whole folder: resolve imports, build a who-calls-whom map, and carry the checks across files. | The printed who-calls-whom list equals the answer file's pairs, every import resolves to a file in the folder, and the four planted cross-file findings are reported with the right file and line. | A generated folder of 25 script files with 120 functions and 60 imports between them, plus an answer file of every caller-callee pair and four planted cross-file mistakes. | See S7 | None new |
| 8 | **Rule configuration and suppressions** (add) | Different teams want different rules. Add a settings file that turns rules on or off and sets how serious each one is, plus in-script comments that silence one finding. | With the settings file the run prints no findings from the two rules turned off, shows the changed seriousness on the other two, and the total is lower by exactly the off-rule findings plus the five silenced ones. | A generated project of 12 scripts that trigger 40 findings across eight rules, a settings file that turns two rules off and changes the seriousness of two more, and five in-script silencing comments. | See S8 | None new |
| 9 | **Auto-fix suggestions** (add) | For findings with an obvious repair, propose the change as a before/after difference, and apply it only when I ask. | The propose command prints 30 before/after differences and leaves every file's checksum unchanged, and after the apply command the files change and a new run reports none of those 30 findings. | A generated folder of ten scripts with 30 planted findings that have an obvious repair, and a second copy of the folder kept untouched for comparison. | See S9 | None new |
| 10 | **Baselines and trend reports** (add) | We cannot fix thousands of old findings at once. Record today's findings as a baseline so only new ones fail the check, and track the numbers over time. | After the baseline is recorded, the check on the first version exits 0 with zero new findings, and on the second version it exits non-zero and lists exactly the 12 added findings. | A generated project of 40 scripts with 1,500 old findings, and a second version of it with 12 added findings and none removed. | See S10 | None new |

## Session plans

### S1 — Parser and syntax tree (add)

**Turn-1 intent:** I need a small scripting language of our own defined (variables, numbers, text, lists, if, while, functions) and a reader that turns a script into a tree I can print. Write a handful of sample scripts of 200 lines or more to try it on.

**Fixtures:** Five generated sample scripts of 200 to 400 lines each that together use variables, numbers, text, lists, if, while and functions, plus a 20-line script whose expected tree is written out by hand.

**Hidden checks:** The tree-print command exits 0 on all five scripts and prints one node per statement, and the printed tree for the 20-line script matches the hand-written expected tree file exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report syntax mistakes with file, line, column and a short marker line showing the exact spot, and try it on ten deliberately broken scripts. | Each of ten generated broken scripts yields an error line holding the file name, line and column that match a stored answer list, followed by the source line and a caret line whose caret sits at that column. |
| If a broken script stops at the first mistake | Keep reading after an error so one run lists every syntax mistake in the file, without a flood of follow-on errors from the same spot. | A script with five separate planted mistakes gives exactly five errors in one run, at the five planted lines, with no second error reported for the same spot. |
| Once errors carry positions | Add operator precedence and bracketed nested expressions, and print the tree back as formatted source that gives the same tree when read again. | A test reads 200 generated nested expressions, checks the tree shape of 'a + b * c' and bracketed forms against expected trees, and confirms that formatting and re-reading gives an identical tree for every sample script. |
| If the round trip holds | Keep comments and blank lines attached to the tree so the formatted output does not lose them. | A script with 50 comments and 30 blank lines is formatted and a count of comment lines and blank lines in the output equals 50 and 30, with each comment still next to the same statement. |
| Once comments survive | Save the tree to a file and reload it, and refuse a damaged or older-version tree file with a clear message. | Saving and reloading each sample tree gives an equal tree, while a file with one flipped byte and a file with an older version number are each refused with a message that names the cause and a non-zero exit. |
| If saved trees reload | Generate a 20,000-line script and tell me how long reading takes; speed it up if it is more than a couple of seconds. | A generated 20,000-line script is read and the printed time is under two seconds, with the before and after timings shown if a speed-up was needed. |

### S2 — Scope and unused-name checks (add)

**Turn-1 intent:** Now find names that are used but never defined, and names that are defined but never used, each with its line.

**Fixtures:** A generated 300-line script with 12 planted used-but-never-defined names and 15 planted defined-but-never-used names, with an answer file listing each name and its line.

**Hidden checks:** The name check reports exactly the 12 undefined and 15 unused names with line numbers equal to the answer file, and reports nothing on a clean 200-line script.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle nested functions and blocks so an inner name that hides an outer one is reported as shadowing, not as unused. | A script with eight inner names that hide outer ones, three levels of nesting deep, reports eight shadowing findings naming both lines and no unused finding for those names. |
| If shadowing is reported | Flag a name used before the line that defines it in the same block, and tell that apart from a name that never exists. | A script with six names used above their defining line and four names that never exist reports six 'used before defined' findings and four 'undefined' findings, each kind on the right lines. |
| Once use-before-define works | Report unused function parameters and unused functions separately, and leave alone names that start with an underscore. | A script with five unused parameters, four unused functions and six unused names starting with an underscore prints five and four findings under two separate kinds and none for the underscore names. |
| If a misspelled name is reported as undefined | Suggest the closest defined name when one is within a couple of letters. | Ten misspelled names within two letters of a defined name each get the expected suggestion in the message, and five names far from any defined name get no suggestion. |
| Once suggestions appear | Report a name assigned twice with no read in between, pointing at both lines. | A script with seven double assignments with no read between them reports seven findings that each give both line numbers, and a script that reads the name between the two assignments reports none. |
| If all name checks pass on the samples | Run them on a generated script with 2,000 functions and report the count per finding kind and the time taken. | A run on a generated 2,000-function script with a known number of planted findings prints a count per finding kind equal to the planted counts and a time-taken line. |

### S3 — Type inference (add)

**Turn-1 intent:** Work out the kind of value each variable and expression holds (number, text, true/false, list, nothing) without me writing any annotations, and report mismatches like adding text to a number.

**Fixtures:** A generated 250-line script with 60 variables of known kinds and 10 planted mismatches such as adding text to a number, plus an answer file of mismatch lines.

**Hidden checks:** The kind check reports exactly the 10 planted mismatches at the listed lines, each naming the two kinds involved, and reports none on a script with no mismatches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Infer what each function takes and returns from its body, and flag calls that pass the wrong kind or the wrong number of arguments. | A script of 30 functions prints the inferred argument and return kinds matching an expected list, and flags six calls with a wrong kind and four with a wrong argument count at the planted lines. |
| If function kinds are inferred | Handle a variable that holds different kinds on different branches by tracking "number or text", and only complain where a use cannot work for one of them. | A script where a variable is a number on one branch and text on the other prints its kind as 'number or text' and flags only the three uses that cannot work for one of the kinds, not the five that work for both. |
| Once mixed kinds are tracked | Infer the kind of the items inside lists and flag a list that mixes kinds where a later loop does arithmetic on the items. | A script with 12 lists prints the item kind of each, and flags the three mixed lists that a later loop does arithmetic on while leaving the two mixed lists that are only printed. |
| If list items are tracked | Handle functions that call themselves or each other without looping forever, and say when a kind cannot be determined rather than guessing. | A script with four self-calling functions and two pairs that call each other finishes within five seconds, prints the expected kinds for five of them and 'cannot be determined' for the one with no base case. |
| Once recursion settles | Add a command that prints the inferred kind of every name in a script as a table I can save to a file. | The table command writes a file with one row per name, 60 rows for the sample script, and each row's kind matches the answer file. |
| If the table is saved | Make each mismatch message show the chain of lines that led to the inferred kind, so I can see why the tool thinks so. | Each of the 10 mismatch messages includes a list of at least two earlier line numbers, and those lines are the planted assignments that set the kind. |

### S4 — Control-flow graph (add)

**Turn-1 intent:** Build a map of how control moves through each function, as blocks of straight-line code and the jumps between them, and print it as text.

**Fixtures:** Eight generated functions with hand-counted flow maps: two straight-line, three with if/else and three with nested if, plus an expected block and jump list for each.

**Hidden checks:** The printed map for each of the eight functions has the same number of blocks and the same list of jumps between block numbers as the expected file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Cover while loops with break and continue, and early return, and mark the jumps that go back to a loop start. | For six functions with while loops, break, continue and early return, the printed jumps match the expected lists and every jump to a loop start carries a 'back' mark, with the count of back marks equal to the hand count. |
| If loops are mapped correctly | Split "and"/"or" conditions so each part of a condition gets its own branch in the map. | A function with the condition 'a and b or c' prints three separate condition blocks with the expected true and false jumps, where before it printed one. |
| Once conditions split | Write the map to a plain-text graph description file, one per function, plus a summary with block and jump counts. | After the export command the output folder holds one graph description file per function, 14 in total, and the summary file's block and jump counts equal the counts of node and edge lines in each file. |
| If the files are written | Work out for each block which blocks must always run before it, and list every loop with its entry block and body blocks. | For five functions the printed 'must run before' list of every block matches a hand-worked answer file, and the loop list gives the expected entry block and body blocks for each of seven loops. |
| Once loops are listed | Report a complexity number per function (count of independent paths) and flag functions over a limit I can set. | The complexity numbers for ten functions equal the hand-counted values (jumps minus blocks plus two), and with the limit set to 8 exactly the three functions above it are flagged. |
| If complexity is reported | Add an attempt/handler construct to the language (a block that can fail and a block that handles the failure) and show the extra jumps it creates. | A function with an attempt block of three calls and a handler block prints three extra jumps from the attempt blocks to the handler, and a test reads a script using the new construct without errors. |

### S5 — Unreachable and uninitialised use (add)

**Turn-1 intent:** Using that flow map, report code that can never run and variables that may be read before they have a value on some path.

**Fixtures:** A generated 400-line script with nine planted never-run statements (after return or break) and seven planted reads of a variable with no value on some path, with an answer file.

**Hidden checks:** The run lists exactly the nine unreachable lines and the seven possible-unset reads at the answer-file lines, and a clean script gives no findings of either kind.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Treat conditions that are always true or always false as dead branches and report the code behind them. | A script with six conditions that are always true or always false, such as 'if 1 > 2', reports the code behind each dead branch at the six planted line ranges. |
| If constant conditions are caught | Report a variable set on only one side of an if and read after it, and show the path on which it is unset. | Five variables set on only one side of an if and read after it are each flagged with a printed path of line numbers that passes through the side that does not set them. |
| Once paths are shown | Handle loops that may run zero times: a variable set only inside the loop and read after it should be flagged. | Four variables set only inside a while loop and read after it are flagged, and two that are also set before the loop are not. |
| If loop cases are flagged | Report functions where some paths return a value and others fall off the end. | A script with eight functions where some paths return a value and others fall off the end reports those eight by name with the line of the path that lacks a return, and none of twelve complete functions. |
| Once missing returns are found | Report values that are assigned and then overwritten or never read on every path, as a separate finding from unused names. | Ten planted overwritten-or-never-read assignments are reported under a 'wasted assignment' kind that is counted separately from the unused-name kind in the summary. |
| If wasted assignments are reported | Mark code after an endless loop, or after a call to a function that never returns, as unreachable too. | Statements placed after three endless loops and after two calls to a function that never returns are reported as unreachable at the five planted lines. |

### S6 — Data-flow for null and range errors (add)

**Turn-1 intent:** Track where a "nothing" value can reach a place that needs a real value, and where a number can go out of range: a list position past the end, or a division by zero.

**Fixtures:** A generated 350-line script with eight planted places where a 'nothing' value reaches arithmetic or a call, six list positions past the end and five divisions by zero, with an answer file.

**Hidden checks:** The run reports the 8 nothing-value, 6 out-of-range and 5 division findings at the answer-file lines, each naming the variable involved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let a guard like "if x is not nothing" clear the warning inside that branch only. | In a script with ten 'if x is not nothing' guards, uses inside the guarded branch give no warning while the ten matching uses after or outside the branch are still reported. |
| If guards narrow correctly | Track number ranges through arithmetic and comparisons so a position proven to be inside the list length is not flagged. | Twelve list accesses whose position is proven inside the length by a comparison or arithmetic are not flagged, and four accesses that can exceed the length still are. |
| Once ranges are tracked | Handle loop counters: a loop from 0 up to the length is safe, one that includes the length itself should be flagged with the offending value. | A loop counting from 0 while below the length gives no finding, and a loop that runs while at or below the length is flagged with the offending value printed as the length itself. |
| If loop ranges settle | Report possible division by zero together with an example input value that triggers it. | Each of seven possible division-by-zero findings prints an example input value, and a test that runs the function with that value hits a division by zero. |
| Once examples are shown | Give each finding a confidence level (certain or possible) and let me hide the possible ones. | Every finding line carries 'certain' or 'possible' matching the answer file, and the hide option lowers the output count by exactly the number of possible findings. |
| If confidence levels work | Check the analysis finishes on a 5,000-line deeply nested script in reasonable time, and report where the time goes if it does not. | A generated 5,000-line script nested 40 levels deep is analysed in under 30 seconds with the time printed, or the run prints a per-stage time breakdown that sums to the total. |

### S7 — Call graph across files (add)

**Turn-1 intent:** Our scripts import each other. Analyse a whole folder: resolve imports, build a who-calls-whom map, and carry the checks across files.

**Fixtures:** A generated folder of 25 script files with 120 functions and 60 imports between them, plus an answer file of every caller-callee pair and four planted cross-file mistakes.

**Hidden checks:** The printed who-calls-whom list equals the answer file's pairs, every import resolves to a file in the folder, and the four planted cross-file findings are reported with the right file and line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report imports of files or names that do not exist, and import cycles with the full loop of files. | A folder with three imports of missing files, four imports of missing names and two import cycles reports all seven missing imports and prints each cycle as the full ordered loop of file names. |
| If cycles are reported | Carry "can return nothing" and inferred kinds across files so a bad call in one file to a function in another is caught. | Six calls in one file that use the possibly-nothing result or wrong kind of a function defined in another file are reported at the planted lines, naming both files. |
| Once cross-file findings appear | Given a list of entry scripts, list the functions that are never called from any of them. | Given a list of three entry scripts, the uncalled-function list equals the 18 planted unreachable functions in the answer file and includes none that an entry script reaches. |
| If uncalled functions are listed | Detect direct and indirect recursion and print each cycle of calls. | Three directly recursive functions and two indirect cycles spanning two and three functions are each printed once as an ordered chain of function names. |
| Once recursion is listed | Keep per-file results so a second run after changing one file only re-analyses that file and the files that depend on it; report what was reused. | After editing one file that two others import, the second run reports three files re-analysed and 22 reused, and its findings equal those of a full run from scratch. |
| If results are reused | Generate a 300-file project and report full-run and one-file-changed timings. | A generated 300-file project prints a full-run time and a one-file-changed time, with the second smaller than the first and both findings lists identical. |

### S8 — Rule configuration and suppressions (add)

**Turn-1 intent:** Different teams want different rules. Add a settings file that turns rules on or off and sets how serious each one is, plus in-script comments that silence one finding.

**Fixtures:** A generated project of 12 scripts that trigger 40 findings across eight rules, a settings file that turns two rules off and changes the seriousness of two more, and five in-script silencing comments.

**Hidden checks:** With the settings file the run prints no findings from the two rules turned off, shows the changed seriousness on the other two, and the total is lower by exactly the off-rule findings plus the five silenced ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give every rule a stable id and a one-paragraph explanation I can print with an "explain" command. | A list command prints one fixed id per rule, the ids are unchanged between two runs, and 'explain' with each id prints a paragraph of at least two sentences while an unknown id gives an error. |
| If rule ids exist | Support silencing for one line, for a block and for a whole file, and report silencing comments that no longer silence anything. | Three one-line, two block and one whole-file silencing comments remove exactly the findings they cover, and four planted silencing comments that match nothing are reported with their lines. |
| Once stale comments are reported | Allow per-folder settings that override the project settings, and show which settings file decided each rule. | With a folder settings file that turns one rule back on, findings for that rule appear only in that folder, and a show-settings command prints for each rule the path of the settings file that decided it. |
| If overrides resolve | Reject a settings file with an unknown rule id or a bad value, naming the line and the nearest valid name. | A settings file with an unknown rule id on line 7 and a bad seriousness value on line 12 is rejected with both line numbers and, for the id, the nearest valid rule name. |
| Once bad settings are explained | Add rule options (complexity limit, naming pattern for variables and functions) and a naming rule that uses them. | With the complexity limit set to 5 and a lowercase-with-underscores naming pattern, the run flags the expected four functions and nine planted badly named variables and functions, and changing the options changes those counts as predicted. |
| If options work | Make the exit status reflect the most serious finding against a threshold I can set, and add a one-line-per-finding output form that other tools can read. | Runs with the threshold at 'warning' and at 'error' on the same findings give the expected different exit statuses, and the one-line form prints one line per finding with file, line, rule id and seriousness in fixed columns. |

### S9 — Auto-fix suggestions (add)

**Turn-1 intent:** For findings with an obvious repair, propose the change as a before/after difference, and apply it only when I ask.

**Fixtures:** A generated folder of ten scripts with 30 planted findings that have an obvious repair, and a second copy of the folder kept untouched for comparison.

**Hidden checks:** The propose command prints 30 before/after differences and leaves every file's checksum unchanged, and after the apply command the files change and a new run reports none of those 30 findings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Cover removing unused variables and imports, deleting unreachable code, and correcting a misspelled name, each as its own fix. | A script with five unused variables, three unused imports, four unreachable blocks and three misspelled names yields 15 separate fixes labelled by kind, and applying each alone removes only its own finding. |
| If fixes apply cleanly | When two fixes touch overlapping lines, apply one, analyse again, and say which was held back. | Where four pairs of fixes touch overlapping lines, the run applies one of each pair, analyses again, and prints the four held-back fixes by rule and line. |
| Once overlaps are handled | Keep comments and layout outside the changed lines exactly as they were, and show a byte-for-byte check on the untouched parts. | After applying fixes to a file with 40 comments and uneven spacing, the printed byte-for-byte check reports zero differing bytes outside the changed line ranges. |
| If layout is preserved | Mark fixes as safe or risky (removing an assignment whose right side calls a function is risky) and apply only safe ones by default. | Of 20 fixes the six that remove an assignment whose right side calls a function are marked risky, a default apply changes only the 14 safe ones, and an extra option applies all 20. |
| Once risk levels exist | Add a trial mode that writes one patch file for the whole folder, and an undo that restores the originals from a backup. | Trial mode writes one patch file covering all ten scripts with no script changed, and after an apply followed by undo every file's checksum equals that of the untouched copy. |
| If undo restores everything | After applying fixes, analyse again and report any new finding the fixes introduced. | A run after applying fixes prints a 'new findings' section that lists the two planted cases where a fix creates a fresh finding, and prints an empty section when there are none. |

### S10 — Baselines and trend reports (add)

**Turn-1 intent:** We cannot fix thousands of old findings at once. Record today's findings as a baseline so only new ones fail the check, and track the numbers over time.

**Fixtures:** A generated project of 40 scripts with 1,500 old findings, and a second version of it with 12 added findings and none removed.

**Hidden checks:** After the baseline is recorded, the check on the first version exits 0 with zero new findings, and on the second version it exits non-zero and lists exactly the 12 added findings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Match findings to the baseline even after lines move, by using the surrounding code rather than line numbers. | After 200 blank lines are inserted at the tops of ten files so every finding moves, the check still reports zero new findings against the same baseline. |
| If moved code still matches | Report findings that were in the baseline and are now fixed, and let me shrink the baseline to drop them. | After 25 old findings are repaired in the scripts, the run lists those 25 as fixed, and the shrink command leaves a baseline of 1,475 entries. |
| Once the baseline shrinks | Append each run's counts per rule and per folder to a history file, and print a trend table across the last twenty runs. | After 25 generated runs the history file holds 25 records with counts per rule and per folder, and the trend table prints 20 rows whose totals equal the last 20 records. |
| If the trend prints | Write a text report and a comma-separated report listing the worst files and the rules that grew the most. | The text report and the comma-separated report name the same ten worst files in the same order, and the rules listed as growing the most match the difference between the first and last history records. |
| Once reports are written | Handle a renamed file so its old findings carry over rather than all showing as new. | After three files are renamed with no content change, the check reports zero new findings and the baseline entries for those files show the new paths. |
| If renames carry over | Refuse a damaged or wrong-version baseline or history file with a clear message, and offer to rebuild it from the last good run. | A baseline cut in half, a history file with a wrong version number and one with a flipped byte are each refused with a message naming the file and cause, and the rebuild option writes a file that passes the next check. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
