# pattern-matching-engine-and-debugger — Pattern matching engine and debugger

## Persona

Tools developer who wants each change tried on realistic patterns, on generated files with known answers and on the real book texts in samples/, and who wants to be told exactly what the command printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, patmatch, prints its name and runs a first smoke check that matches the pattern a.c against the text abc and prints the span 0..3. Use only the Rust standard library, no outside crates and no network. The folder samples/ already holds real data: samples/gutenberg/ has about a dozen public-domain book texts as plain text files. Generated sample files go under scratch/, which is not kept in the repository.

## Product thinking

I build text tools for a living and I need my own pattern matching engine that can also show me why a pattern matched or failed. Text patterns look simple but hide hard problems: nested repetition that takes forever on the wrong input, greedy versus lazy choices, capture groups inside loops, and letters outside plain English that have several cases. The product needs a pattern reader with clear error messages, two matching methods that must agree with each other, a step-by-step explainer, a checker for dangerous patterns, search and replace over big files, and a way to keep suites of pattern tests with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Literals, classes, repetition and alternation** (add) | I'd like a pattern matching engine and debugger in Rust called patmatch, which matches text patterns and can also show why a pattern matched or failed. To start, I want to give the tool a pattern and a line of text and have it tell me where the first match starts and ends. To begin with the pattern can use plain characters, the any-character dot, bracketed character sets, the repeats star, plus, question mark and counted repeats in braces, and the bar for either-or choices. | Running the tool on each of the 140 pairs prints the expected start and end offsets, including zero-length matches for star and question mark, and the pairs marked no-match print a no-match line. | A generated table of 140 pattern and text pairs: 60 using plain characters, dots and bracket sets and 80 covering star, plus, question mark, brace counts and the bar, each with the expected start and end offset or a no-match mark. For the file search, samples/gutenberg/: about a dozen real public-domain book texts as plain text files, plus a generated file of 3,000 lines with 120 planted matches for the exact position checks. | See S1 | None new |
| 2 | **Groups and captures** (add) | I need parentheses that group and capture, so I can pull out pieces of a match such as the date and the level from a log line. | Running a pattern with two groups over the 500 lines prints the date and the level for every line, and these equal the expected list. | A generated file of 500 log lines, each with a date, a level word from a set of four and a message, plus a list of the expected date and level for each line. | See S2 | None new |
| 3 | **One shared pattern tree before the second matcher** (refactor) | Before I ask for a second way of matching, tidy up what we have. The code that reads a pattern and the code that matches it have grown into each other: I gather the matcher still looks at pattern text in places. Pull them apart so reading a pattern produces one tree of pieces, with a position in the pattern for every piece, and matching works only from that tree. Nothing the tool prints may change. Afterwards adding a new kind of pattern piece, or a whole new matcher, should mean touching one place each. | The whole test suite passes, the 40 saved command runs give byte-identical output before and after the tidy-up, and the notes on how the program is organised describe the pattern tree and name the one place where a new pattern piece is added. | The 140 pairs and the 500 log lines from the earlier sessions, plus 40 saved command runs (matches, captures, table output, error messages for broken patterns) whose full output is stored before the tidy-up starts. | See S3 | None new |
| 4 | **Automaton matcher and compare mode** (add) | I want a second way to run a pattern: turn it into a state machine that reads the text once from left to right and never goes back. Let me choose between the two matching methods on the command line, and add a compare mode that runs both and tells me if they ever disagree. | A method option selects either matcher and prints which one ran; the state-machine mode returns the same span as the going-back matcher on the 170 shared pairs with a step counter showing each text character was read once, and the compare mode prints agree for those 170 and skipped with a reason for the other 30. | A generated set of 200 pattern and text pairs, of which 30 use features only the going-back method supports; the spans for all of them are already known from the going-back matcher. | See S4 | None new |
| 5 | **Unicode classes and case folding** (add) | My text is not only English. I need matching to work on whole characters rather than bytes, with letter and digit classes that cover other scripts, and a case-insensitive option. Try it on the real books in samples/gutenberg/ as well, since a few of them are not in English. | Matches on the 150 planted words are reported at the expected character offsets, multi-script letter and digit classes match non-English characters, and the case-insensitive option finds the words in upper, lower and mixed case; on one real non-English book, the number of matches of the letter class equals a count made by a separate short test program that walks the file character by character. | samples/gutenberg/: the real public-domain book texts, a few of them in languages with accented letters. Plus a generated text file of 1,000 lines mixing four scripts and accented letters, with a side list of the expected character offsets of 150 planted words, for the exact checks. | See S5 | None new |
| 6 | **Fault hunt across both matchers** (reliability) | Stop adding things for a session and go looking for faults yourself. Write a third, deliberately simple matcher inside the tests that works out the answer the slow obvious way, and compare both real matchers against it on many random patterns and on the real books in samples/gutenberg/. Then go through awkward input: empty patterns and empty text, very long lines, files with no final newline, text that is not valid. Fix everything you find, each with a test that would have caught it, and tell me what you found. | The reply lists each fault found with its cause; every fix has a new test that fails on the old code; the simple reference matcher, the going-back matcher and the state machine agree on all 20,000 seeded cases and on 30 patterns run over every real book; and no awkward file causes a crash. | samples/gutenberg/: the real book texts, used whole. Plus a seeded generator of 20,000 random small patterns and texts, and a generated folder of awkward files: empty, one line of two million characters, no final newline, mixed line endings, and one with invalid bytes. | See S6 | None new |
| 7 | **Match explainer and dangerous-pattern checker** (add) | This is the part I care about most: given a pattern and a text, print a step-by-step account of what the engine tried, where it went back, and why the match succeeded or failed. Alongside it I want an inspect command that looks at a pattern and warns me if it is the kind that takes forever on certain inputs, before I ever run it. | The trace for each pair prints numbered steps naming the pattern piece and text position tried, marks each going-back point, and ends with a line stating success with the span or failure; the inspect command prints a warning for each of the 20 risky patterns and none for the 20 safe ones, without running any pattern on text. | A generated set of 25 pattern and text pairs, 15 that match and 10 that fail, each small enough that the full list of tried steps can be written out by hand. Plus a generated list of 40 patterns, 20 built with known blow-up shapes and 20 built to be safe, each labelled. | See S7 | None new |
| 8 | **Search and replace over large files** (add) | I need to search and replace across big files, with the replacement text able to use captured groups. Try it on the real books in samples/gutenberg/ too, on copies, never on the originals. | The replace command with a replacement that reorders three captured groups writes a file that is byte-for-byte equal to the expected result and reports 5,000 replacements; on a copy of each real book, swapping two captured words and then swapping them back returns a file with the same checksum as the original. | samples/gutenberg/: the real book texts, copied into scratch/ before any change. Plus a generated text file of 100,000 lines with 5,000 planted date strings in one layout, and a copy of the expected result with the dates rewritten to another layout. | See S8 | None new |
| 9 | **Speed pass on search and replace** (optimise) | Now that big files are in, find out where the time goes. Join the real books in samples/gutenberg/ end to end, repeated until the file is about 500 megabytes, and time ten patterns of different kinds over it with each matching method: a plain word, a short alternation, a class with a repeat, a case-insensitive word, a pattern with captures. Tell me megabytes per second for each and where the time is spent, then make the slow ones faster. Match counts must not change. | A table gives megabytes per second for the ten patterns under each method before and after, the reply says where the time went for the slowest three, at least those three are measurably faster, and every match count equals the stored one. | samples/gutenberg/: the real book texts, joined and repeated into one file of about 500 megabytes under scratch/. Plus the stored match counts for the ten timing patterns taken before any change. | See S9 | None new |
| 10 | **Pattern test suites and reports** (add) | I want to keep my patterns in a suite file with example texts that must match and must not match, and run the whole suite in one command. | One command runs the suite and prints 395 passes and 5 failures naming the five wrong cases, with a non-zero exit status. | A generated suite file of 50 patterns, each with four texts that must match and four that must not, with five cases made wrong on purpose. | See S10 | None new |

## Session plans

### S1 — Literals, classes, repetition and alternation (add)

**Turn-1 intent:** I'd like a pattern matching engine and debugger in Rust called patmatch, which matches text patterns and can also show why a pattern matched or failed. To start, I want to give the tool a pattern and a line of text and have it tell me where the first match starts and ends. To begin with the pattern can use plain characters, the any-character dot, bracketed character sets, the repeats star, plus, question mark and counted repeats in braces, and the bar for either-or choices.

**Fixtures:** A generated table of 140 pattern and text pairs: 60 using plain characters, dots and bracket sets and 80 covering star, plus, question mark, brace counts and the bar, each with the expected start and end offset or a no-match mark. For the file search, samples/gutenberg/: about a dozen real public-domain book texts as plain text files, plus a generated file of 3,000 lines with 120 planted matches for the exact position checks.

**Hidden checks:** Running the tool on each of the 140 pairs prints the expected start and end offsets, including zero-length matches for star and question mark, and the pairs marked no-match print a no-match line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add ranges and negated sets inside brackets, such as a-f and not-a-digit, the shorthand sets for digits, word characters and spaces, and backslash escapes so I can match a literal dot, bracket or backslash, and tabs and newlines by name. | Tests show a range like a-f, a negated digit set and the three shorthand sets each match the expected characters and reject the others on 20 generated lines, and that escaped dot, bracket and backslash match only those literal characters. |
| When a broken pattern gets through silently or stops the program | Report the mistake with the position in the pattern and a plain message, for example an unclosed bracket, a range that runs backwards, or a repeat count whose minimum is above its maximum. Treat a lone brace as a plain character where that is the rule you choose, and write the rule down in the help text. | Running seven broken patterns, including an unclosed bracket, a backwards range and a minimum above the maximum, prints a message with the pattern position for each and a non-zero exit status with no crash; a lone brace matches as a plain character and the help text states that rule. |
| With single matches reported correctly | Add start-of-line, end-of-line and word-boundary anchors, and a mode that finds every match in the text, not only the first. | Tests show the line-start, line-end and word-boundary anchors match at the expected offsets, and the all-matches mode prints every expected span on a line with seven known matches. |
| Now that every match on a line is found | Let me point the tool at a file and print each match with its line number and column, with a count-only mode and a distinct exit status when nothing matched. Try it on the planted sample file and on one of the real books in samples/gutenberg/. | Running the file search on the generated file of 3,000 lines with 120 planted matches prints 120 lines whose line and column numbers equal the planted positions and the count-only mode prints 120; on one real book the count of lines holding a plain word equals the count the system's own line-search command gives for the same word. |
| Next, for repeats that should stop early | Add lazy versions of every repeat so I can ask for the shortest match instead of the longest, and make sure a repeat that can match nothing, like an empty choice inside a star, ends instead of looping forever. | Tests show each lazy repeat returns the shortest expected span while its greedy twin returns the longest on the same 15 texts, and an empty choice inside a star and three similar patterns finish within a set time limit with the expected span. |
| Where several alternatives could match at the same place | Show which alternative won for each match and confirm the leftmost alternative is preferred when several could match at the same place. | The output names the number of the winning alternative for each match, and tests confirm the leftmost one wins on ten texts where several could match. |

### S2 — Groups and captures (add)

**Turn-1 intent:** I need parentheses that group and capture, so I can pull out pieces of a match such as the date and the level from a log line.

**Fixtures:** A generated file of 500 log lines, each with a date, a level word from a set of four and a message, plus a list of the expected date and level for each line.

**Hidden checks:** Running a pattern with two groups over the 500 lines prints the date and the level for every line, and these equal the expected list.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean run on the 500 log lines | Add named groups and groups that only group without capturing, and print every capture with its number, name and position. | The output lists each capture with its number, name and start and end position, and a non-capturing group adds no entry to that list. |
| Where a group sits inside a repeat | Define and test what a capture holds after the loop runs several times, and what it holds when the group never took part. | Tests fix what a group inside a repeat holds after three loop passes and show a group that never took part is reported as unset, not as empty text. |
| With named groups in place | Add back-references by number and by name, so a pattern can require the same word twice. | Tests show a back-reference by number and by name matches a line with the same word twice and rejects a line with two different words. |
| As soon as back-references match | Explain clearly when a pattern refers to a group that does not exist or to a group that is still open, with the position. | A reference to a missing group and a reference to a still-open group each print a clear message with the position in the pattern and a non-zero exit status. |
| Provided captures print correctly | Add look-ahead checks, positive and negative, that test what follows without using it up. | Tests show positive and negative look-ahead accept and reject the expected texts and that the reported match end does not include the looked-at characters. |
| Following look-ahead, before moving on | Add a table output mode that writes one row per match with one column per group, and try it on a generated file of two thousand log lines. | The table mode on a generated file of 2,000 log lines writes 2,000 rows with one column per group, and a row count and three spot-checked rows match the generator's values. |

### S3 — One shared pattern tree before the second matcher (refactor)

**Turn-1 intent:** Before I ask for a second way of matching, tidy up what we have. The code that reads a pattern and the code that matches it have grown into each other: I gather the matcher still looks at pattern text in places. Pull them apart so reading a pattern produces one tree of pieces, with a position in the pattern for every piece, and matching works only from that tree. Nothing the tool prints may change. Afterwards adding a new kind of pattern piece, or a whole new matcher, should mean touching one place each.

**Fixtures:** The 140 pairs and the 500 log lines from the earlier sessions, plus 40 saved command runs (matches, captures, table output, error messages for broken patterns) whose full output is stored before the tidy-up starts.

**Hidden checks:** The whole test suite passes, the 40 saved command runs give byte-identical output before and after the tidy-up, and the notes on how the program is organised describe the pattern tree and name the one place where a new pattern piece is added.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the saved outputs still identical | Move every error message about a broken pattern into the pattern reader, so no matcher code ever reports a pattern mistake, and give all of them the same layout: position, the piece of the pattern, the reason. | A search of the matcher code shows no pattern-error text left there, the stored error outputs for the broken patterns are unchanged, and a test lists every error kind with its position. |
| Next, on the command-line side | The option handling has grown one flag at a time. Put the options in one table that also produces the help text, so a new option is one entry and cannot be missing from the help. | The help text is produced from the option table, every option in the table appears in it, and the saved command runs still give identical output. |
| Should the same loop over repeats turn up in more than one place | Greedy, lazy and counted repeats each have their own copy of nearly the same code. Fold them into one piece of code driven by minimum, maximum and greedy-or-lazy, with no change in results. | The repeat tests and the 140 pairs pass unchanged, and the reply states how many near-copies were folded into one and where the single version lives. |
| Once the tree is the only thing the matcher reads | Add a hidden check, used by the tests, that prints the tree for a pattern and reads it back into the same pattern text, so a mistake in the tree shows up straight away. | For every pattern in the 140 pairs and the log-line tests, printing the tree back as pattern text and reading it again gives an equal tree. |
| Before moving on, provided nothing in the output moved | Split the single large source file into modules by job: reading patterns, the tree, matching, captures, output and the command line. Keep the public commands exactly as they are. | The build and the whole test suite pass, the saved command runs are byte-identical, and the notes list each module with one line on what it holds. |
| Assuming the modules now read cleanly | Bring the tests in line with the new layout: one test file per module, shared sample-building helpers in one place, and no test that reaches into another module's insides. | The test count is the same or higher than before the tidy-up, all pass, and the reply lists the test files with the number of tests in each. |

### S4 — Automaton matcher and compare mode (add)

**Turn-1 intent:** I want a second way to run a pattern: turn it into a state machine that reads the text once from left to right and never goes back. Let me choose between the two matching methods on the command line, and add a compare mode that runs both and tells me if they ever disagree.

**Fixtures:** A generated set of 200 pattern and text pairs, of which 30 use features only the going-back method supports; the spans for all of them are already known from the going-back matcher.

**Hidden checks:** A method option selects either matcher and prints which one ran; the state-machine mode returns the same span as the going-back matcher on the 170 shared pairs with a step counter showing each text character was read once, and the compare mode prints agree for those 170 and skipped with a reason for the other 30.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given both methods agreeing on the shared pairs | Print the state machine as a readable list of states and moves, so I can check small patterns by hand. | Printing the machine for five small patterns gives a list of numbered states and moves that matches hand-written expected listings stored in the tests. |
| Having seen the machine printed | Build the faster form where each state has one move per character, created on demand as text is read, with a cap on how many states are kept. | The one-move-per-character form returns the same spans on the 100 pairs, and its report shows states created on demand and never more kept than the cap. |
| For patterns with captures, back-references or look-ahead | Carry group positions through the machine run so captures still come out right without going back over the text; and where a pattern uses a back-reference or look-ahead, say plainly that the state machine cannot handle it and name the feature that blocks it, rather than giving a wrong answer. | Machine mode prints the same group positions as the going-back matcher on 40 generated patterns with captures with the step counter still showing a single pass, and a pattern with a back-reference or look-ahead prints a message naming the blocking feature and exits with an error status. |
| As soon as compare mode reports its counts | Build a generator that makes a few thousand random small patterns and texts and checks both methods agree on match position and captures. | The generator run with a fixed seed prints the number of random cases tried, at least 3,000, and a count of disagreements on position and captures. |
| With the two methods agreeing on the random cases | Add an automatic mode that picks the method from the pattern's features and says which one it chose and why. | The automatic mode prints the chosen method and a reason for each of ten patterns, choosing the going-back method for every pattern with a back-reference or look-ahead. |
| In case a going-back run could hang on a hard pattern | Add a step limit for the going-back method that stops with a clear message instead of hanging, with the limit settable. | Running a slow pattern with a low step limit stops with a message naming the limit and a distinct exit status, and raising the limit by option lets the same run finish. |

### S5 — Unicode classes and case folding (add)

**Turn-1 intent:** My text is not only English. I need matching to work on whole characters rather than bytes, with letter and digit classes that cover other scripts, and a case-insensitive option. Try it on the real books in samples/gutenberg/ as well, since a few of them are not in English.

**Fixtures:** samples/gutenberg/: the real public-domain book texts, a few of them in languages with accented letters. Plus a generated text file of 1,000 lines mixing four scripts and accented letters, with a side list of the expected character offsets of 150 planted words, for the exact checks.

**Hidden checks:** Matches on the 150 planted words are reported at the expected character offsets, multi-script letter and digit classes match non-English characters, and the case-insensitive option finds the words in upper, lower and mixed case; on one real non-English book, the number of matches of the letter class equals a count made by a separate short test program that walks the file character by character.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the planted words come out at the right offsets | Add named character classes for general kinds such as letter, uppercase letter, digit, punctuation and a handful of scripts, built from tables you include in the program. | Tests show each named class, such as letter, uppercase letter, digit, punctuation and the listed scripts, accepts ten sample characters that belong and rejects ten that do not. |
| Where case-insensitive matching only covers English letters | Handle letters with unusual case rules, such as one that has two lowercase forms and one whose uppercase is two characters, and state which you support. | Tests show the letter with two lowercase forms and the letter whose uppercase is two characters match as documented, and the help text lists which unusual cases are supported. |
| For inputs that hold bytes which are not valid text | Do not crash; offer a strict mode that reports the byte position and a lenient mode that skips or matches them as single unknown characters. | On a generated file with 12 invalid bytes, strict mode prints the byte position of the first bad byte and stops with an error status, and lenient mode finishes and reports the documented handling. |
| With whole-character matching working | Make the dot, the bracket sets and reported columns count characters, and add an option to report byte positions instead. | Tests show dot and bracket sets consume one whole character each, columns count characters, and the byte-position option prints the larger expected byte offsets for the same matches. |
| Should the class tables make the state machine huge | Store classes as ranges and split them only where patterns need it, and report state counts before and after. | A printed report shows state counts before and after the range-based storage for five patterns with large classes, with after lower than before and match results the same. |
| Now that case folding works in both methods | Add switches inside the pattern that turn case-insensitive or multi-line behaviour on for only part of it. | Tests show an in-pattern switch makes only the marked part case-insensitive or multi-line, accepting and rejecting the expected texts under both matching methods. |

### S6 — Fault hunt across both matchers (reliability)

**Turn-1 intent:** Stop adding things for a session and go looking for faults yourself. Write a third, deliberately simple matcher inside the tests that works out the answer the slow obvious way, and compare both real matchers against it on many random patterns and on the real books in samples/gutenberg/. Then go through awkward input: empty patterns and empty text, very long lines, files with no final newline, text that is not valid. Fix everything you find, each with a test that would have caught it, and tell me what you found.

**Fixtures:** samples/gutenberg/: the real book texts, used whole. Plus a seeded generator of 20,000 random small patterns and texts, and a generated folder of awkward files: empty, one line of two million characters, no final newline, mixed line endings, and one with invalid bytes.

**Hidden checks:** The reply lists each fault found with its cause; every fix has a new test that fails on the old code; the simple reference matcher, the going-back matcher and the state machine agree on all 20,000 seeded cases and on 30 patterns run over every real book; and no awkward file causes a crash.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the three-way comparison reports zero disagreements | Go through every way a pattern can be malformed, working from the list of pattern pieces rather than from guesses: each opener without its closer, each escape at the very end, each count form half written. Make sure each gives a clear message with a position. | A table in the tests lists at least 60 malformed patterns with the expected message and position for each, all pass, and the reply says how many of them gave a poor message or a crash before. |
| Whenever a line is far longer than usual | Check deep nesting and long input for running out of stack: a pattern with a thousand nested groups, and a two-million-character line under the going-back method. Replace any deep recursion with an explicit stack or a clear limit message. | A pattern with 1,000 nested groups and a two-million-character line both finish or stop with a limit message naming the limit, with no crash, and tests cover both. |
| Next, for captures specifically | Extend the simple reference matcher to captures and compare group positions, not only the overall span, across the random cases: groups in repeats, unset groups, groups inside alternatives. | The seeded run of 20,000 cases reports zero differences in group positions between the reference and both matchers, and any difference found on the way is listed with its shrunk pattern and its new test. |
| Given clean results on the English books | Do the same hunt on the non-English books with the case-insensitive option and the letter classes on, comparing against the reference matcher, and look hard at the letters with unusual case rules. | For 20 patterns over the non-English books, match counts with and without case folding agree between the reference and both matchers, and the reply names any letter whose handling had to be corrected. |
| In case an output file or the terminal goes away mid-run | Make every command behave when its output cannot be written: a full disk imitated by a tiny size limit, a closed output, a folder where a file was expected. No panic text, a plain message and a non-zero exit status. | Tests that close the output early, point the output at a folder and impose a size limit each end with a one-line message and a non-zero status, and no test prints a panic. |
| Before the next feature, assuming the hunt has gone quiet | Keep the hunt alive: add a command for the test suite that runs the three-way comparison for a given number of seconds with a fresh seed each time, prints the seed, and saves any failing case into a folder of permanent regression cases. | Running the command for ten seconds prints the seed and the number of cases tried, a planted fault is caught and saved as a regression case, and the saved case is run by the normal test command. |

### S7 — Match explainer and dangerous-pattern checker (add)

**Turn-1 intent:** This is the part I care about most: given a pattern and a text, print a step-by-step account of what the engine tried, where it went back, and why the match succeeded or failed. Alongside it I want an inspect command that looks at a pattern and warns me if it is the kind that takes forever on certain inputs, before I ever run it.

**Fixtures:** A generated set of 25 pattern and text pairs, 15 that match and 10 that fail, each small enough that the full list of tried steps can be written out by hand. Plus a generated list of 40 patterns, 20 built with known blow-up shapes and 20 built to be safe, each labelled.

**Hidden checks:** The trace for each pair prints numbered steps naming the pattern piece and text position tried, marks each going-back point, and ends with a line stating success with the span or failure; the inspect command prints a warning for each of the 20 risky patterns and none for the 20 safe ones, without running any pattern on text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| For a match that fails | For a failed match, report the furthest point reached in the text and which part of the pattern could not go on there. | For each of the 10 failing pairs the output gives the furthest text position reached and the pattern piece that stopped there, matching the hand-worked answers in the tests. |
| Should the trace run to thousands of lines | Add summary levels: full steps, only the going-back points, or a per-pattern-piece count of attempts. Print the pattern as an indented outline with a number for each piece, and use the same numbers in the trace. | The three summary levels print different outputs for the same input, with the per-piece attempt counts adding up to the full step count, and every piece number in the trace appears in the printed outline. |
| With the going-back trace reading well | Explain the state-machine run too: the set of live states after each character, and the character at which the set became empty. | The machine explainer prints the set of live states after each character, and for a failing text names the character index at which the set became empty. |
| Where the inspect command warns about a pattern | Detect nested repeats and overlapping alternatives inside a repeat, and point at the exact pieces of the pattern involved. | For nested repeats and overlapping alternatives inside a repeat, the warning prints the start and end positions of the pieces involved, matching the expected positions in the tests. |
| Having seen which pieces are to blame | Produce an example text that actually triggers the blow-up, and show step counts at lengths 10, 20 and 30 to prove it. | For a flagged pattern the tool prints an example text and step counts at lengths 10, 20 and 30 that grow far faster than the length does. |
| Unless the checker still gets a labelled pattern wrong | Suggest a rewritten pattern that matches the same texts without the risk, when you can, and verify the two agree on generated inputs. | For patterns with a suggested rewrite, a generated-input run of 2,000 texts reports zero differences between the original and the rewrite, and the checker no longer warns on the rewrite. |

### S8 — Search and replace over large files (add)

**Turn-1 intent:** I need to search and replace across big files, with the replacement text able to use captured groups. Try it on the real books in samples/gutenberg/ too, on copies, never on the originals.

**Fixtures:** samples/gutenberg/: the real book texts, copied into scratch/ before any change. Plus a generated text file of 100,000 lines with 5,000 planted date strings in one layout, and a copy of the expected result with the dates rewritten to another layout.

**Hidden checks:** The replace command with a replacement that reorders three captured groups writes a file that is byte-for-byte equal to the expected result and reports 5,000 replacements; on a copy of each real book, swapping two captured words and then swapping them back returns a file with the same checksum as the original.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the rewritten dates come out byte for byte | Read the file in pieces so a file of several hundred megabytes does not have to fit in memory, and get matches that straddle two pieces right. | With a small piece size set by option, a run on a generated file with matches planted across piece edges gives the same output as a whole-file run, and peak memory stays far below the file size. |
| With replacement working | Add case changes in the replacement, such as upper-casing a captured group, and a literal mode where nothing in the replacement is special. | Tests show the upper-casing form changes a captured group to capitals in the output, and literal mode writes the group marker characters unchanged. |
| Should a large file take noticeably long | Measure megabytes per second on a generated 200 megabyte file for five patterns and speed up the slowest case. | A timing table lists megabytes per second for five patterns on a generated 200 megabyte file before and after the change, with the slowest case improved and outputs unchanged. |
| Next, before any real file is changed | Add a dry-run mode that prints each change as before and after lines with a total count, and change nothing. | The dry run prints before and after lines and a total count equal to the real run's count, and the file's checksum is the same before and after the dry run. |
| Provided the dry run reads right | Write changes safely: write to a new file and swap it in only at the end, keep a backup on request, and leave the original untouched if anything fails midway. | A test that forces a failure midway leaves the original file with an unchanged checksum and no leftover temporary file, and the backup option leaves a copy equal to the original. |
| As soon as single-file replace is safe | Walk a folder tree with include and exclude name rules, skip files that are not text, and print a per-file summary. | On a generated tree of 300 files with 20 binary ones, the per-file summary lists only files passing the include and exclude rules, marks the 20 as skipped, and the totals add up. |

### S9 — Speed pass on search and replace (optimise)

**Turn-1 intent:** Now that big files are in, find out where the time goes. Join the real books in samples/gutenberg/ end to end, repeated until the file is about 500 megabytes, and time ten patterns of different kinds over it with each matching method: a plain word, a short alternation, a class with a repeat, a case-insensitive word, a pattern with captures. Tell me megabytes per second for each and where the time is spent, then make the slow ones faster. Match counts must not change.

**Fixtures:** samples/gutenberg/: the real book texts, joined and repeated into one file of about 500 megabytes under scratch/. Plus the stored match counts for the ten timing patterns taken before any change.

**Hidden checks:** A table gives megabytes per second for the ten patterns under each method before and after, the reply says where the time went for the slowest three, at least those three are measurably faster, and every match count equals the stored one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Take the plain-word and required-literal cases: jump straight to the next place the required literal piece can appear instead of trying a match at every position, for both methods. | The timing table shows the plain-word patterns faster with the jump on than off on the 500 megabyte file, with the same match counts in both runs. |
| Where the state machine spends its time building states | Measure how often states are created, dropped and rebuilt on the big file, and tune the cap and the way old states are dropped so hard patterns stop rebuilding the same states. | A report shows states created, dropped and rebuilt per pattern before and after, with fewer rebuilds after, the same matches, and memory still under the stated cap. |
| Next, on the memory side | Measure peak memory for search, replace and the table output on the 500 megabyte file and remove any place that holds the whole file or all matches at once. | Peak memory before and after is printed for the three commands, each after figure is far below the file size, and outputs have the same checksums as before. |
| Should case-insensitive matching be several times slower than plain | Find out why and close the gap, for example by folding the pattern once rather than folding text at each step. | The case-insensitive rows of the timing table come within a stated factor of the plain rows after the change, with match counts unchanged on the English and the non-English books. |
| With single files fast enough | Time the folder walk on a generated tree of 20,000 small files and cut the per-file overhead: reuse the prepared pattern and buffers across files rather than building them again. | Files per second on the 20,000-file tree is printed before and after, the after figure is higher, and the per-file summary totals are the same. |
| Before leaving speed, given the gains hold | Keep the numbers from slipping back: add a timing command that runs the ten patterns on a smaller fixed file, writes the results to a file, and compares against the last saved run with a stated tolerance. | The timing command writes a results file, a second run reports each pattern as within tolerance, and a planted slowdown in one path is reported as a regression naming the pattern. |

### S10 — Pattern test suites and reports (add)

**Turn-1 intent:** I want to keep my patterns in a suite file with example texts that must match and must not match, and run the whole suite in one command.

**Fixtures:** A generated suite file of 50 patterns, each with four texts that must match and four that must not, with five cases made wrong on purpose.

**Hidden checks:** One command runs the suite and prints 395 passes and 5 failures naming the five wrong cases, with a non-zero exit status.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the right pass and failure counts | Let each case state the expected captures as well, and show a clear difference when the result is not what was expected. | A case with expected captures that differ from the result prints the expected and actual values side by side for the group that differs. |
| With a suite running end to end | Run every case under both matching methods and flag any case where they differ or where the danger checker warns. | The run prints a result per method for every case and flags the planted cases where the two differ or the danger checker warns. |
| When a suite file has a mistake in it | Report the line and what is wrong, keep going with the other cases, and count the broken ones separately. | A suite file with three broken lines prints each line number and problem, still runs the other cases, and shows the broken count separately from failures. |
| Now that suites run under both methods | Write a report file with pass and fail counts, the slowest cases, and for each failure the short explainer trace. | The report file holds pass and fail counts equal to the printed ones, a slowest-cases list in descending time order, and a short trace under each failure. |
| Following the first written report | Save the results of a run and add a compare command that shows which cases changed between two saved runs. | After saving two runs with three cases changed between them, the compare command lists exactly those three cases with their old and new results. |
| As soon as two runs can be compared | Generate a suite of a thousand cases covering every feature built so far and get the full run under a few seconds, saying what you changed to get there. | A generated suite of 1,000 cases covering each feature finishes in the printed time of under a few seconds, and the output states what was changed to reach it. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
