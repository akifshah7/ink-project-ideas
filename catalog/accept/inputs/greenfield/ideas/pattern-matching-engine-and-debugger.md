# pattern-matching-engine-and-debugger — Pattern matching engine and debugger

## Persona

Tools developer who tries each change on realistic patterns and text files and reports exactly what the command printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I build text tools for a living and I need my own pattern matching engine that can also show me why a pattern matched or failed. Text patterns look simple but hide hard problems: nested repetition that takes forever on the wrong input, greedy versus lazy choices, capture groups inside loops, and letters outside plain English that have several cases. The product needs a pattern reader with clear error messages, two matching methods that must agree with each other, a step-by-step explainer, a checker for dangerous patterns, search and replace over big files, and a way to keep suites of pattern tests with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Literal and class matching** (add) | I want to give the tool a pattern made of plain characters, the any-character dot and bracketed character sets, plus a line of text, and have it tell me where the first match starts and ends. | Running the tool on each of the 60 pairs prints the expected start and end offsets, and the pairs marked no-match print a no-match line. | A generated table of 60 pattern and text pairs using plain characters, dots and bracket sets, each with the expected start and end offset or a no-match mark. | See S1 | None new |
| 2 | **Repetition and alternation** (add) | Now I need repetition: star, plus, question mark and counted repeats in braces, and the bar for either-or choices. | The test run reports all 80 pairs matching their expected spans, including zero-length matches for star and question mark. | A generated list of 80 pattern and text pairs covering star, plus, question mark, brace counts and the bar, each with the expected match span. | See S2 | None new |
| 3 | **Groups and captures** (add) | I need parentheses that group and capture, so I can pull out pieces of a match such as the date and the level from a log line. | Running a pattern with two groups over the 500 lines prints the date and the level for every line, and these equal the expected list. | A generated file of 500 log lines, each with a date, a level word from a set of four and a message, plus a list of the expected date and level for each line. | See S3 | None new |
| 4 | **Compile to an automaton** (add) | I want a second way to run a pattern: turn it into a state machine that reads the text once from left to right and never goes back. | The state-machine mode returns the same span as the going-back matcher on all 100 pairs, and a step counter shows each text character was read once. | A generated set of 100 pattern and text pairs limited to features a state machine can handle, with the spans already known from the going-back matcher. | See S4 | None new |
| 5 | **Backtracking versus automaton modes** (add) | Let me choose between the two matching methods on the command line, and add a compare mode that runs both and tells me if they ever disagree. | A method option selects either matcher and prints which one ran, and the compare mode prints agree for the 170 shared pairs and skipped with a reason for the other 30. | A generated set of 200 pattern and text pairs, of which 30 use features only the going-back method supports. | See S5 | None new |
| 6 | **Unicode classes and case folding** (add) | My text is not only English. I need matching to work on whole characters rather than bytes, with letter and digit classes that cover other scripts, and a case-insensitive option. | Matches on the 150 planted words are reported at the expected character offsets, multi-script letter and digit classes match non-English characters, and the case-insensitive option finds the words in upper, lower and mixed case. | A generated text file of 1,000 lines mixing four scripts and accented letters, with a side list of the expected character offsets of 150 planted words. | See S6 | None new |
| 7 | **Match explainer trace** (add) | This is the part I care about most: given a pattern and a text, print a step-by-step account of what the engine tried, where it went back, and why the match succeeded or failed. | The trace for each pair prints numbered steps naming the pattern piece and text position tried, marks each going-back point, and ends with a line stating success with the span or failure. | A generated set of 25 pattern and text pairs, 15 that match and 10 that fail, each small enough that the full list of tried steps can be written out by hand. | See S7 | None new |
| 8 | **Catastrophic-pattern detection** (add) | Some patterns take forever on certain inputs. I want the tool to inspect a pattern and warn me before I ever run it. | The inspect command prints a warning for each of the 20 risky patterns and no warning for the 20 safe ones, without running any pattern on text. | A generated list of 40 patterns, 20 built with known blow-up shapes and 20 built to be safe, each labelled. | See S8 | None new |
| 9 | **Search and replace over large files** (add) | I need to search and replace across big files, with the replacement text able to use captured groups. | The replace command with a replacement that reorders three captured groups writes a file that is byte-for-byte equal to the expected result and reports 5,000 replacements. | A generated text file of 100,000 lines with 5,000 planted date strings in one layout, and a copy of the expected result with the dates rewritten to another layout. | See S9 | None new |
| 10 | **Pattern test suites and reports** (add) | I want to keep my patterns in a suite file with example texts that must match and must not match, and run the whole suite in one command. | One command runs the suite and prints 395 passes and 5 failures naming the five wrong cases, with a non-zero exit status. | A generated suite file of 50 patterns, each with four texts that must match and four that must not, with five cases made wrong on purpose. | See S10 | None new |

## Session plans

### S1 — Literal and class matching (add)

**Turn-1 intent:** I want to give the tool a pattern made of plain characters, the any-character dot and bracketed character sets, plus a line of text, and have it tell me where the first match starts and ends.

**Fixtures:** A generated table of 60 pattern and text pairs using plain characters, dots and bracket sets, each with the expected start and end offset or a no-match mark.

**Hidden checks:** Running the tool on each of the 60 pairs prints the expected start and end offsets, and the pairs marked no-match print a no-match line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add ranges and negated sets inside brackets, such as a-f and not-a-digit, and the shorthand sets for digits, word characters and spaces. | Tests show a range like a-f, a negated digit set and the three shorthand sets each match the expected characters and reject the others on 20 generated lines. |
| If a bracket set is accepted | Add backslash escapes so I can match a literal dot, bracket or backslash, and tabs and newlines by name. | Tests show escaped dot, bracket and backslash match only those literal characters and that the tab and newline names match a generated text holding real tabs and newlines. |
| If a broken pattern is accepted silently or crashes | Report the mistake with the position in the pattern and a plain message, for example an unclosed bracket or a range that runs backwards. | Running five broken patterns, including an unclosed bracket and a backwards range, prints a message with the pattern position for each and a non-zero exit status with no crash. |
| Once single matches are reported correctly | Add start-of-line, end-of-line and word-boundary anchors, and a mode that finds every match in the text, not only the first. | Tests show the line-start, line-end and word-boundary anchors match at the expected offsets, and the all-matches mode prints every expected span on a line with seven known matches. |
| Once all matches are found on one line | Let me point the tool at a file and print each match with its line number and column; make a sample file of a few thousand lines to try it on. | Running the file search on a generated file of 3,000 lines with 120 planted matches prints 120 lines whose line and column numbers equal the planted positions. |
| If the file search works | Add a count-only mode and an option to print lines that do not match, and return a distinct exit status when nothing matched. | The count-only mode prints 120 for the same file, the inverted option prints the lines without a match, and a pattern with no match returns a different exit status from one that matched. |

### S2 — Repetition and alternation (add)

**Turn-1 intent:** Now I need repetition: star, plus, question mark and counted repeats in braces, and the bar for either-or choices.

**Fixtures:** A generated list of 80 pattern and text pairs covering star, plus, question mark, brace counts and the bar, each with the expected match span.

**Hidden checks:** The test run reports all 80 pairs matching their expected spans, including zero-length matches for star and question mark.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add lazy versions of every repeat so I can ask for the shortest match instead of the longest. | Tests show each lazy repeat returns the shortest expected span while its greedy twin returns the longest on the same 15 texts. |
| If greedy and lazy both work | Make sure a repeat that can match nothing, like an empty choice inside a star, ends instead of looping forever, and add tests for it. | Tests with an empty choice inside a star and three similar patterns finish within a set time limit and report the expected span. |
| If counted repeats work | Reject bad counts such as a minimum above the maximum or a huge number, with the position and reason, and treat a lone brace as a plain character where that is the rule you choose; write the rule down in the help text. | Patterns with a minimum above the maximum or an oversized count print the position and reason, a lone brace matches as a plain character, and the help text states that rule. |
| Once alternation works | Show which alternative won for each match and confirm the leftmost alternative is preferred when several could match at the same place. | The output names the number of the winning alternative for each match, and tests confirm the leftmost one wins on ten texts where several could match. |
| If the leftmost rule holds | Add an option to prefer the longest overall match instead, and show three example patterns where the two rules give different answers. | With the longest-match option, three printed example patterns show a different span from the default rule, and tests fix both answers. |
| If a long input is slow | Time a few hundred repeats against a line of ten thousand characters and remove the worst slowdown you find. | A timing report lists the time for a few hundred repeats on a 10,000-character line before and after the change, and the worst case is measurably faster with the same match results. |

### S3 — Groups and captures (add)

**Turn-1 intent:** I need parentheses that group and capture, so I can pull out pieces of a match such as the date and the level from a log line.

**Fixtures:** A generated file of 500 log lines, each with a date, a level word from a set of four and a message, plus a list of the expected date and level for each line.

**Hidden checks:** Running a pattern with two groups over the 500 lines prints the date and the level for every line, and these equal the expected list.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add named groups and groups that only group without capturing, and print every capture with its number, name and position. | The output lists each capture with its number, name and start and end position, and a non-capturing group adds no entry to that list. |
| If a group sits inside a repeat | Define and test what a capture holds after the loop runs several times, and what it holds when the group never took part. | Tests fix what a group inside a repeat holds after three loop passes and show a group that never took part is reported as unset, not as empty text. |
| If named groups work | Add back-references by number and by name, so a pattern can require the same word twice. | Tests show a back-reference by number and by name matches a line with the same word twice and rejects a line with two different words. |
| Once back-references work | Explain clearly when a pattern refers to a group that does not exist or to a group that is still open, with the position. | A reference to a missing group and a reference to a still-open group each print a clear message with the position in the pattern and a non-zero exit status. |
| If captures print correctly | Add look-ahead checks, positive and negative, that test what follows without using it up. | Tests show positive and negative look-ahead accept and reject the expected texts and that the reported match end does not include the looked-at characters. |
| If look-ahead works | Add a table output mode that writes one row per match with one column per group, and try it on a generated file of two thousand log lines. | The table mode on a generated file of 2,000 log lines writes 2,000 rows with one column per group, and a row count and three spot-checked rows match the generator's values. |

### S4 — Compile to an automaton (add)

**Turn-1 intent:** I want a second way to run a pattern: turn it into a state machine that reads the text once from left to right and never goes back.

**Fixtures:** A generated set of 100 pattern and text pairs limited to features a state machine can handle, with the spans already known from the going-back matcher.

**Hidden checks:** The state-machine mode returns the same span as the going-back matcher on all 100 pairs, and a step counter shows each text character was read once.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the state machine as a readable list of states and moves, so I can check small patterns by hand. | Printing the machine for five small patterns gives a list of numbered states and moves that matches hand-written expected listings stored in the tests. |
| If the machine is printed | Build the faster form where each state has one move per character, created on demand as text is read, with a cap on how many states are kept. | The one-move-per-character form returns the same spans on the 100 pairs, and its report shows states created on demand and never more kept than the cap. |
| If the state cap is reached on a hard pattern | Fall back gracefully by dropping old states and continuing, and report how many times that happened. | With the cap set to a small number on a hard pattern, the run still returns the correct span and prints a count above zero of how many times states were dropped. |
| Once both machine forms give the same answers | Shrink the machine by merging states that behave the same and report the count before and after for five sample patterns. | A printed table shows state counts before and after merging for five sample patterns, with after never larger than before and all match results unchanged. |
| If captures are missing in machine mode | Carry group positions through the machine run so captures still come out right, without going back over the text. | Machine mode prints the same group positions as the going-back matcher on 40 generated patterns with captures, and the step counter still shows a single pass. |
| If a pattern uses back-references or look-ahead | Say plainly that the state machine cannot handle that pattern and name the feature that blocks it, rather than giving a wrong answer. | Running machine mode on a pattern with a back-reference or look-ahead prints a message naming the blocking feature and exits with an error status instead of a match result. |

### S5 — Backtracking versus automaton modes (add)

**Turn-1 intent:** Let me choose between the two matching methods on the command line, and add a compare mode that runs both and tells me if they ever disagree.

**Fixtures:** A generated set of 200 pattern and text pairs, of which 30 use features only the going-back method supports.

**Hidden checks:** A method option selects either matcher and prints which one ran, and the compare mode prints agree for the 170 shared pairs and skipped with a reason for the other 30.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a generator that makes a few thousand random small patterns and texts and checks both methods agree on match position and captures. | The generator run with a fixed seed prints the number of random cases tried, at least 3,000, and a count of disagreements on position and captures. |
| If the generator finds a disagreement | Shrink the failing case to the smallest pattern and text that still disagree, print it, and fix the cause. | For a disagreement, the tool prints a shrunk pattern and text that still differ, and after the fix the same seed reports zero disagreements with a new test covering the case. |
| If the two methods agree on the generated cases | Add an automatic mode that picks the method from the pattern's features and says which one it chose and why. | The automatic mode prints the chosen method and a reason for each of ten patterns, choosing the going-back method for every pattern with a back-reference or look-ahead. |
| Once automatic choice works | Report time and number of steps for each method on the same input, on a set of ten patterns against a file of fifty thousand lines. | A report lists time and step count per method for ten patterns against a generated file of 50,000 lines, giving twenty rows with matching match counts per pattern. |
| If one method is much slower on plain words | Add a fast path that jumps to the first place a required literal piece appears before starting the full match. | The timing report shows fewer steps for plain-word patterns with the fast path on than off, with the same match list in both runs. |
| If the fast path helps | Add a step limit for the going-back method that stops with a clear message instead of hanging, with the limit settable. | Running a slow pattern with a low step limit stops with a message naming the limit and a distinct exit status, and raising the limit by option lets the same run finish. |

### S6 — Unicode classes and case folding (add)

**Turn-1 intent:** My text is not only English. I need matching to work on whole characters rather than bytes, with letter and digit classes that cover other scripts, and a case-insensitive option.

**Fixtures:** A generated text file of 1,000 lines mixing four scripts and accented letters, with a side list of the expected character offsets of 150 planted words.

**Hidden checks:** Matches on the 150 planted words are reported at the expected character offsets, multi-script letter and digit classes match non-English characters, and the case-insensitive option finds the words in upper, lower and mixed case.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add named character classes for general kinds such as letter, uppercase letter, digit, punctuation and a handful of scripts, built from tables you include in the program. | Tests show each named class, such as letter, uppercase letter, digit, punctuation and the listed scripts, accepts ten sample characters that belong and rejects ten that do not. |
| If case-insensitive matching works for English only | Handle letters with unusual case rules, such as one that has two lowercase forms and one whose uppercase is two characters, and state which you support. | Tests show the letter with two lowercase forms and the letter whose uppercase is two characters match as documented, and the help text lists which unusual cases are supported. |
| If the input contains bytes that are not valid text | Do not crash; offer a strict mode that reports the byte position and a lenient mode that skips or matches them as single unknown characters. | On a generated file with 12 invalid bytes, strict mode prints the byte position of the first bad byte and stops with an error status, and lenient mode finishes and reports the documented handling. |
| Once whole-character matching works | Make the dot, the bracket sets and reported columns count characters, and add an option to report byte positions instead. | Tests show dot and bracket sets consume one whole character each, columns count characters, and the byte-position option prints the larger expected byte offsets for the same matches. |
| If class tables make the state machine huge | Store classes as ranges and split them only where patterns need it, and report state counts before and after. | A printed report shows state counts before and after the range-based storage for five patterns with large classes, with after lower than before and match results the same. |
| If case folding works in both methods | Add switches inside the pattern that turn case-insensitive or multi-line behaviour on for only part of it. | Tests show an in-pattern switch makes only the marked part case-insensitive or multi-line, accepting and rejecting the expected texts under both matching methods. |

### S7 — Match explainer trace (add)

**Turn-1 intent:** This is the part I care about most: given a pattern and a text, print a step-by-step account of what the engine tried, where it went back, and why the match succeeded or failed.

**Fixtures:** A generated set of 25 pattern and text pairs, 15 that match and 10 that fail, each small enough that the full list of tried steps can be written out by hand.

**Hidden checks:** The trace for each pair prints numbered steps naming the pattern piece and text position tried, marks each going-back point, and ends with a line stating success with the span or failure.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For a failed match, report the furthest point reached in the text and which part of the pattern could not go on there. | For each of the 10 failing pairs the output gives the furthest text position reached and the pattern piece that stopped there, matching the hand-worked answers in the tests. |
| If the trace is very long | Add summary levels: full steps, only the going-back points, or a per-pattern-piece count of attempts. | The three summary levels print different outputs for the same input: all steps, only the going-back points, and a per-piece attempt count whose sum equals the full step count. |
| If the trace names pattern pieces | Print the pattern as an indented outline with a number for each piece, and use the same numbers in the trace. | The outline prints one indented numbered line per pattern piece, and every piece number in the trace appears in the outline. |
| Once the outline and trace line up | Save a trace to a file and add a command that reopens it and answers questions such as how often piece 4 was tried and at which text positions. | A saved trace file reopens, and the query command returns the number of tries and the text positions for piece 4 equal to a count taken from the full trace text. |
| If the saved trace reopens | Explain the state-machine run too: the set of live states after each character, and the character at which the set became empty. | The machine explainer prints the set of live states after each character, and for a failing text names the character index at which the set became empty. |
| If both explainers work | Add a describe command that turns a pattern into plain sentences piece by piece, and check it on twenty sample patterns. | The describe command prints one plain sentence per piece for twenty sample patterns, and tests compare each against a stored expected description. |

### S8 — Catastrophic-pattern detection (add)

**Turn-1 intent:** Some patterns take forever on certain inputs. I want the tool to inspect a pattern and warn me before I ever run it.

**Fixtures:** A generated list of 40 patterns, 20 built with known blow-up shapes and 20 built to be safe, each labelled.

**Hidden checks:** The inspect command prints a warning for each of the 20 risky patterns and no warning for the 20 safe ones, without running any pattern on text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect nested repeats and overlapping alternatives inside a repeat, and point at the exact pieces of the pattern involved. | For nested repeats and overlapping alternatives inside a repeat, the warning prints the start and end positions of the pieces involved, matching the expected positions in the tests. |
| If a risky pattern is flagged | Produce an example text that actually triggers the blow-up, and show step counts at lengths 10, 20 and 30 to prove it. | For a flagged pattern the tool prints an example text and step counts at lengths 10, 20 and 30 that grow far faster than the length does. |
| If the example text proves the problem | Classify the growth as doubling-type or power-type from the state machine, and say roughly which power. | The report labels each risky pattern as doubling-type or power-type with a rough power, and the measured step counts fit the stated label. |
| If a safe pattern is flagged by mistake | Tighten the check, and add a list of at least thirty patterns marked safe or risky that the checker must get right. | A list file of at least thirty patterns marked safe or risky runs as a test and the checker gets every one right. |
| Once the checker passes its list | Suggest a rewritten pattern that matches the same texts without the risk, when you can, and verify the two agree on generated inputs. | For patterns with a suggested rewrite, a generated-input run of 2,000 texts reports zero differences between the original and the rewrite, and the checker no longer warns on the rewrite. |
| If rewrites are offered | Add a lint command that reads a file of several hundred patterns and writes a report sorted by how serious each finding is. | The lint command on a generated file of 400 patterns writes a report whose findings are in descending order of seriousness, with a total that equals the number of planted risky patterns. |

### S9 — Search and replace over large files (add)

**Turn-1 intent:** I need to search and replace across big files, with the replacement text able to use captured groups.

**Fixtures:** A generated text file of 100,000 lines with 5,000 planted date strings in one layout, and a copy of the expected result with the dates rewritten to another layout.

**Hidden checks:** The replace command with a replacement that reorders three captured groups writes a file that is byte-for-byte equal to the expected result and reports 5,000 replacements.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read the file in pieces so a file of several hundred megabytes does not have to fit in memory, and get matches that straddle two pieces right. | With a small piece size set by option, a run on a generated file with matches planted across piece edges gives the same output as a whole-file run, and peak memory stays far below the file size. |
| If replacement works | Add case changes in the replacement, such as upper-casing a captured group, and a literal mode where nothing in the replacement is special. | Tests show the upper-casing form changes a captured group to capitals in the output, and literal mode writes the group marker characters unchanged. |
| If a large file is slow | Measure megabytes per second on a generated 200 megabyte file for five patterns and speed up the slowest case. | A timing table lists megabytes per second for five patterns on a generated 200 megabyte file before and after the change, with the slowest case improved and outputs unchanged. |
| Once speed is acceptable | Add a dry-run mode that prints each change as before and after lines with a total count, and change nothing. | The dry run prints before and after lines and a total count equal to the real run's count, and the file's checksum is the same before and after the dry run. |
| If the dry run looks right | Write changes safely: write to a new file and swap it in only at the end, keep a backup on request, and leave the original untouched if anything fails midway. | A test that forces a failure midway leaves the original file with an unchanged checksum and no leftover temporary file, and the backup option leaves a copy equal to the original. |
| If single-file replace is safe | Walk a folder tree with include and exclude name rules, skip files that are not text, and print a per-file summary. | On a generated tree of 300 files with 20 binary ones, the per-file summary lists only files passing the include and exclude rules, marks the 20 as skipped, and the totals add up. |

### S10 — Pattern test suites and reports (add)

**Turn-1 intent:** I want to keep my patterns in a suite file with example texts that must match and must not match, and run the whole suite in one command.

**Fixtures:** A generated suite file of 50 patterns, each with four texts that must match and four that must not, with five cases made wrong on purpose.

**Hidden checks:** One command runs the suite and prints 395 passes and 5 failures naming the five wrong cases, with a non-zero exit status.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let each case state the expected captures as well, and show a clear difference when the result is not what was expected. | A case with expected captures that differ from the result prints the expected and actual values side by side for the group that differs. |
| If a suite runs | Run every case under both matching methods and flag any case where they differ or where the danger checker warns. | The run prints a result per method for every case and flags the planted cases where the two differ or the danger checker warns. |
| If a suite file has a mistake | Report the line and what is wrong, keep going with the other cases, and count the broken ones separately. | A suite file with three broken lines prints each line number and problem, still runs the other cases, and shows the broken count separately from failures. |
| Once suites run under both methods | Write a report file with pass and fail counts, the slowest cases, and for each failure the short explainer trace. | The report file holds pass and fail counts equal to the printed ones, a slowest-cases list in descending time order, and a short trace under each failure. |
| If the report file is written | Save the results of a run and add a compare command that shows which cases changed between two saved runs. | After saving two runs with three cases changed between them, the compare command lists exactly those three cases with their old and new results. |
| If run comparison works | Generate a suite of a thousand cases covering every feature built so far and get the full run under a few seconds, saying what you changed to get there. | A generated suite of 1,000 cases covering each feature finishes in the printed time of under a few seconds, and the output states what was changed to reach it. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
