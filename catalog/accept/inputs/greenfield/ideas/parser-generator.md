# parser-generator — Parser generator

## Persona

Tools author who asks for each feature to be tried on realistic grammars for arithmetic, a data notation and a small programming language, and goes by what the replies say the tool printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests/ folder for unittest. The command is called gramgen, and its first smoke check loads a two-rule grammar held in the test and prints its rule and token counts. Use only the Python standard library, with no network access; the token pattern matcher is our own, and a generated parser must need nothing beyond the standard library either. Sample grammars live in grammars/; generated inputs, tables and parser files go under scratch/, which is not kept in the repository.

## Product thinking

I am a tools author and I need a parser generator: I write a grammar file, it builds parse tables and a working parser, and when the grammar is ambiguous it explains why in terms I can act on. The hard part is that table construction is subtle, conflicts are hard to explain without a concrete example input, and error recovery and tree building must work for any grammar, not just the easy ones. The product needs a grammar file format with its own checks, first and follow set calculation, table construction, a generated parser that runs without the generator, conflict reports with examples, precedence handling, error recovery, syntax tree building, grammar test corpora, and table size and speed tuning.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grammar file format** (add) | I'm building a parser generator in Python called gramgen: it takes a grammar file, builds parse tables and a working parser, and explains why when the grammar is ambiguous. To begin, design a grammar file format (rules with alternatives, token definitions by pattern, a start rule, comments) and a reader that loads it and prints a tidy listing. Write sample grammars for arithmetic, a nested data notation and a small programming language. | The reader loads all three and prints a listing whose rule, alternative and token counts match hand counts, and reading the printed listing back in gives the same listing. | Three generated grammar files, for arithmetic (about 10 rules), a nested data notation (about 15 rules) and a small programming language (about 60 rules), each with token definitions, a start rule and comments. | See S1 | None new |
| 2 | **First and follow sets and table construction** (add) | Compute which rules can be empty, and for each rule the set of tokens that can begin it and the set that can come right after it. Print them as tables. | The printed tables for the teaching grammar equal the hand-worked tables entry for entry, and the three can-be-empty rules are the ones marked. | The arithmetic grammar plus a generated 12-rule teaching grammar with three rules that can be empty, and hand-worked tables of its can-be-empty, begin and come-after sets. | See S2 | None new |
| 3 | **Generated parser runtime** (add) | Generate a parser as a single source file that works alone, with no need for the generator to be present. | The generated parser is one source file that, copied alone into an empty folder, runs and accepts the 20 valid inputs and rejects the 10 bad ones. | The nested data notation grammar and 30 generated inputs for it, 20 valid and 10 with one planted syntax mistake each. | See S3 | None new |
| 4 | **Conflict reports with examples, precedence and associativity** (add) | When a grammar has conflicts, show me for each one a shortest example input that reaches it and the two ways it could be read. | For each conflict the report prints a state, a token, a short example input and two readings, and feeding each example to the step-trace parser reaches the reported state. | Three generated conflicted grammars: if with optional else, arithmetic with no precedence, and one with two rules that can both be empty, having 1, 16 and 2 conflicts. | See S4 | None new |
| 5 | **Generator internals: one grammar model, one table builder, one parser writer** (refactor) | The generator has grown bit by bit: the grammar is passed around as raw nested lists, the three table constructions each carry their own copy of similar code, and the parser file is written by gluing pieces of text together all over the place. Before I ask for error recovery and tree building, which both change the generated parser, tidy this up: one grammar model with named parts, one table builder with the three constructions as variants, one description of the finished tables, and one writer that fills in a parser template. Generated files and every report must come out byte for byte the same. Bring the notes on how the program is organised up to date. | The whole test suite passes, all 70 saved outputs including the generated parser files are byte-identical before and after, the three constructions share one builder, and the notes describe the parts. | For the three sample grammars and six conflicted or teaching grammars: every listing, set table, state table, conflict report and generated parser file, saved before the tidy-up (about 70 files). | See S5 | None new |
| 6 | **Error recovery** (add) | One syntax error should not stop the parse. Add recovery so the generated parser reports several errors in one pass. | For each program the generated parser reports, in one pass, one error on every planted line and finishes without stopping at the first. | Twenty generated programs in the small programming language, each of about 100 lines with three to five planted syntax mistakes on known lines. | See S6 | None new |
| 7 | **Syntax tree building** (add) | Build syntax trees automatically without hand-written actions: a node per rule, with ways in the grammar to name fields, drop punctuation and flatten lists. | The trees for the 25 inputs equal the expected trees: one node per rule, named fields present, no punctuation nodes, and each list as one flat node with its items as direct children. | The nested data notation grammar marked up with field names, dropped punctuation and flattened lists, and 25 generated inputs with expected trees. | See S7 | None new |
| 8 | **Fault hunt across grammars, tables and generated parsers** (reliability) | Now go looking for faults yourself across everything so far. Generate hundreds of random grammars and thousands of sentences from them, and check the pieces against each other: the three table forms and the top-down parser must agree on every sentence, a generated parser must agree with the table-driven one, and a broken grammar file must always give a clear message. Fix what you find, add a test that would have caught each fault, and tell me what turned up. | The run prints the number of grammars and sentences checked and ends with zero disagreements between the parsers, every mangled grammar file gives a message with a line number and no crash trace, and the reply lists every fault found together with its new test. | A seeded generator of 300 random grammars of 5 to 80 rules (some conflicted, some with empty rules, some with left-edge self-reference), up to 100 generated sentences for each, and 500 mangled copies of the sample grammar files. | See S8 | None new |
| 9 | **Grammar test corpora** (add) | Add test files that live next to a grammar: inputs with expected trees, and inputs that must fail at an expected position, with a command that runs them all. | The run-all command prints 55 passed and exits 0, and after one expected tree and one expected failure position are changed by hand it prints 2 failed and exits non-zero. | A generated test folder beside the arithmetic grammar with 40 inputs paired with expected trees and 15 inputs that must fail at a stated line and column. | See S9 | None new |
| 10 | **Table size and speed tuning** (optimise) | Tables for the programming-language grammar are large and the generated parser is not quick. Measure first: table size in entries and bytes, parse speed in tokens per second on the timing set, and where the parse time goes (tokenizing, table lookups, tree building). Save that as a baseline file, then shrink the tables and speed up the parser, and show before and after numbers with every result unchanged. | The reply shows baseline and tuned figures side by side with a note of where the time went, the tuned table is smaller and the parse of the 2,000 sentences faster, every sentence is still accepted and its tree equals the saved one. | The small programming language grammar, grown to about 150 rules, and a generated set of 2,000 sentences of 50 to 500 tokens for timing, with the tree of each sentence saved before the tuning. | See S10 | None new |

## Session plans

### S1 — Grammar file format (add)

**Turn-1 intent:** I'm building a parser generator in Python called gramgen: it takes a grammar file, builds parse tables and a working parser, and explains why when the grammar is ambiguous. To begin, design a grammar file format (rules with alternatives, token definitions by pattern, a start rule, comments) and a reader that loads it and prints a tidy listing. Write sample grammars for arithmetic, a nested data notation and a small programming language.

**Fixtures:** Three generated grammar files, for arithmetic (about 10 rules), a nested data notation (about 15 rules) and a small programming language (about 60 rules), each with token definitions, a start rule and comments.

**Hidden checks:** The reader loads all three and prints a listing whose rule, alternative and token counts match hand counts, and reading the printed listing back in gives the same listing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the printed listing reads back in to the same listing | Report grammar mistakes with line numbers: undefined rule, duplicate rule, unused rule, a rule that can never finish, a rule unreachable from the start. | A generated grammar with one each of an undefined rule, a duplicate rule, an unused rule, a rule that can never finish and a rule unreachable from the start gives five messages with the planted line numbers. |
| With grammar mistakes reported by line | Add shorthand for optional, repeated and grouped items, rewritten into plain rules, and print the rewritten form. | A grammar using optional, repeated and grouped shorthand prints a rewritten form with only plain rules, and the rule count of that form equals a hand-worked figure. |
| Once shorthand is rewritten into plain rules | Build the tokenizer from the token patterns with our own pattern matcher: longest match wins, keywords beat names, and spaces and comments are skipped. | Tokenizing a 200-line generated input gives a token list equal to the expected file, with a keyword winning over a name, 'ifx' read as one name, and no token for spaces or comments. |
| Given a token list equal to the expected file | Report token-level problems: a pattern that can match nothing at all, and a token that can never win because an earlier one always does. | A token pattern that can match nothing and a token listed after an identical earlier pattern are each reported with the token name and line. |
| Now that token-level problems are reported | Let a grammar include another file, and detect includes that loop. | A grammar split across three files through includes gives the same listing as the single-file version, and two files that include each other are rejected with both file names shown. |
| As soon as includes work and looping includes are refused | Tokenize a 5 MB generated input and report the speed; merge the patterns into one combined state machine if it is slow. | A 5 MB generated input is tokenized with megabytes per second printed, with before and after figures if the patterns were merged, and the token count is the same in both. |

### S2 — First and follow sets and table construction (add)

**Turn-1 intent:** Compute which rules can be empty, and for each rule the set of tokens that can begin it and the set that can come right after it. Print them as tables.

**Fixtures:** The arithmetic grammar plus a generated 12-rule teaching grammar with three rules that can be empty, and hand-worked tables of its can-be-empty, begin and come-after sets.

**Hidden checks:** The printed tables for the teaching grammar equal the hand-worked tables entry for entry, and the three can-be-empty rules are the ones marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the tables equal the hand-worked ones entry for entry | For any table entry, show why it is there: the chain of rules that puts that token in that set. | For ten chosen table entries the 'why' command prints a chain of rules ending in the token, and a test confirms each step of the chain is a real alternative in the grammar. |
| With a chain of rules behind any table entry | Detect rules that refer to themselves at the left edge, directly or through other rules, and list each cycle; then check whether the grammar suits simple top-down parsing with one token of lookahead, and list each clash with the two alternatives involved. | A grammar with one direct and two indirect left-edge self-references prints three cycles, each as an ordered list of rule names; the arithmetic grammar in its left-edge form is reported unsuitable with each clash naming the rule, the token and the two alternatives, and a rewritten form is reported suitable with zero clashes. |
| For a grammar that passes the suitability check | Build a top-down table parser from a suitable grammar and parse the sample inputs with it. | The top-down table parser accepts 50 valid generated sample inputs and rejects 20 invalid ones at the expected token position. |
| Now that the top-down parser handles the samples | Build bottom-up parse tables: the sets of partly matched rules, the moves between them, and the table of shift, reduce and goto actions, in the simplest form first. | For a generated 6-rule textbook-style grammar whose item sets, moves and action table have been worked out by hand, the tool reports the hand-worked number of states and its printed shift, reduce and goto table equals the expected table cell for cell. |
| Once the simplest tables match the hand-worked ones | Add the more precise construction with lookahead per item, and the merged compact form, and let me choose which to use. | An option picks each of the three constructions by name, and for the arithmetic grammar the merged form has the same state count as the simplest form while the precise form has at least as many. |
| Given all three constructions to choose from | Run a table-driven parser straight from the tables on sample inputs, printing every step on request. | The table-driven parser accepts 40 sample inputs, and with the trace option prints one line per step with the stack, next token and action, ending in 'accept'. |

### S3 — Generated parser runtime (add)

**Turn-1 intent:** Generate a parser as a single source file that works alone, with no need for the generator to be present.

**Fixtures:** The nested data notation grammar and 30 generated inputs for it, 20 valid and 10 with one planted syntax mistake each.

**Hidden checks:** The generated parser is one source file that, copied alone into an empty folder, runs and accepts the 20 valid inputs and rejects the 10 bad ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the single file runs alone and tells good inputs from bad | Make the generated parser read from a file or from text and report the position of a syntax error with the tokens it expected. | The parser gives the same result from a file path and from a text argument, and each of the 10 bad inputs reports the planted line and column with a list of expected tokens that holds the missing one. |
| With syntax errors listing the tokens that were expected | Add rule actions: small code snippets in the grammar that run when a rule is recognised and compute a value, so the arithmetic grammar evaluates expressions. | The arithmetic parser with actions prints the right value for 200 generated expressions, checked against values computed when the expressions were generated. |
| Once the arithmetic grammar evaluates through rule actions | Check actions at generation time: a reference to an item position that does not exist is an error naming the grammar line. | A grammar whose action on line 14 refers to item 5 of a three-item rule fails at generation time with a message naming line 14 and the bad position. |
| Given bad action references caught at generation time | Let input be fed in pieces, so partial input can be parsed as it arrives. | Feeding a 1 MB input in pieces of 1, 7 and 4,096 bytes gives the same result as feeding it whole, and results for finished parts are available before the last piece arrives. |
| Now that input can arrive in pieces | Make the generated file identical across runs for the same grammar, with a header stating the grammar fingerprint and options. | Generating twice from the same grammar gives byte-identical files, and the header's grammar fingerprint changes when one rule is edited and when an option is changed. |
| As soon as two runs give byte-identical files | Parse a 10 MB generated input with the generated parser and report tokens per second. | The generated parser reads a 10 MB generated input, accepts it, and prints a tokens-per-second figure. |

### S4 — Conflict reports with examples, precedence and associativity (add)

**Turn-1 intent:** When a grammar has conflicts, show me for each one a shortest example input that reaches it and the two ways it could be read.

**Fixtures:** Three generated conflicted grammars: if with optional else, arithmetic with no precedence, and one with two rules that can both be empty, having 1, 16 and 2 conflicts.

**Hidden checks:** For each conflict the report prints a state, a token, a short example input and two readings, and feeding each example to the step-trace parser reaches the reported state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After each example input reaches its reported state | Print the two readings as indented trees side by side. | Each conflict's two readings are printed as indented trees in two columns, and the trees differ in at least one line. |
| With the two readings side by side as trees | Tell true ambiguity (one input with two complete readings; show the whole sentence) apart from a conflict that only needs more lookahead. | Conflicts in the else and arithmetic grammars are labelled true ambiguity with a whole sentence shown, and a generated grammar that only needs two tokens of lookahead is labelled as needing more lookahead. |
| Where many conflicts come from one cause | Name the common patterns (the dangling "else", an operator with no precedence, an empty-rule clash) and suggest a fix for each, and group conflicts that share one cause, so forty conflicts from one missing precedence show as one item. | The three conflict patterns are each named in the report for the matching grammar, with a suggested fix line beside the name, and the 16 conflicts of the no-precedence arithmetic grammar are shown as one group with a count of 16. |
| Now that conflicts are named and grouped | Let me declare operator precedence and left, right or no associativity in the grammar, and use that to settle conflicts. | With declarations added to the no-precedence arithmetic grammar for five operators on three levels (two left, two left, one right), the build reports zero conflicts left, and the parsed tree of each of 100 generated expressions equals its expected tree, with the times sign binding tighter than plus and the power sign grouping to the right. |
| Once declarations settle every operator conflict | Add a per-rule precedence override for cases like a leading minus sign, and make non-associative operators give a syntax error on chains such as a < b < c. | With a per-rule override on the leading minus rule, '-2 ^ 2' and '- a * b' parse to the expected trees given in a test; with the comparison operator declared non-associative, 'a < b' is accepted and 'a < b < c' gives a syntax error at the second '<'. |
| Provided overrides and non-associative operators behave | Generate random expressions over 12 precedence levels and check the parsed results against a simple independent evaluator. | For 5,000 random expressions over 12 precedence levels, the value from the parsed tree equals the value from a simple separate evaluator in every case. |

### S5 — Generator internals: one grammar model, one table builder, one parser writer (refactor)

**Turn-1 intent:** The generator has grown bit by bit: the grammar is passed around as raw nested lists, the three table constructions each carry their own copy of similar code, and the parser file is written by gluing pieces of text together all over the place. Before I ask for error recovery and tree building, which both change the generated parser, tidy this up: one grammar model with named parts, one table builder with the three constructions as variants, one description of the finished tables, and one writer that fills in a parser template. Generated files and every report must come out byte for byte the same. Bring the notes on how the program is organised up to date.

**Fixtures:** For the three sample grammars and six conflicted or teaching grammars: every listing, set table, state table, conflict report and generated parser file, saved before the tidy-up (about 70 files).

**Hidden checks:** The whole test suite passes, all 70 saved outputs including the generated parser files are byte-identical before and after, the three constructions share one builder, and the notes describe the parts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 70 saved outputs match | The run-time part that every generated parser carries (the token loop, the stack handling, the error reporting) is written as text inside the generator. Keep it as a real source file that is tested by itself and copied into the output. | The run-time part is its own source file with unit tests that run without the generator, the generated files are still byte-identical, and each still runs alone in an empty folder. |
| With the run-time part tested by itself | Items, states and lookahead sets are bare tuples and loose sets where you have to remember which position means what. Give them small named types, printed in one place. | Named types replace positional tuples in the builder and the reply lists them, all state listings are byte-identical, and build times for the sample grammars are within 10 percent of before. |
| Now that states and items have names | Messages about grammar mistakes, token problems and conflicts are formatted in many places. Send them through one reporting module that holds position, kind and text. | All messages come through the one module, the saved messages for the five-mistake grammar and the conflicted grammars are identical, and a command lists every message kind with an id. |
| Assuming all messages come through one place | Command-line options were added feature by feature with repeated handling. Make one table of commands and options and build the help text from it. | Help lists every command from the one table, and 40 saved command lines give identical output and exit status before and after. |
| Where tests rebuild the same grammars again and again | Tidy the tests: build the shared sample grammars and tables once per run, and put the compare-with-saved-output steps in one helper. | The number of tests is the same or higher and all pass, the suite's run time printed before and after is lower, and the reply gives the test line count before and after. |
| Before moving on, provided outputs are still identical | Clear out leftovers: code nothing calls, duplicate helpers, source files over about 700 lines, imports that go round in a circle. | Printed line counts show no source file over 700 lines, a small script finds no import cycles, the reply lists the removed code, and the suite and the 70 saved outputs are unchanged. |

### S6 — Error recovery (add)

**Turn-1 intent:** One syntax error should not stop the parse. Add recovery so the generated parser reports several errors in one pass.

**Fixtures:** Twenty generated programs in the small programming language, each of about 100 lines with three to five planted syntax mistakes on known lines.

**Hidden checks:** For each program the generated parser reports, in one pass, one error on every planted line and finishes without stopping at the first.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every planted line gets its error in a single pass | Add error rules in the grammar that mark places to resume, such as skipping to the end of a statement. | With an error rule that skips to the end of a statement, a statement following each broken one is present in the parse result, shown by the count of statements recognised. |
| With error rules marking where to resume | When no error rule applies, try inserting, deleting or replacing a nearby token, choose the cheapest repair, and report it as a hint. | For 30 inputs with one missing, extra or wrong token, the hint names the repair (insert, delete or replace with which token) and matches the planted change in at least 25 of them. |
| Once the cheapest repair is offered as a hint | Hold back follow-on errors for a few tokens after a recovery. | An input where one mistake used to give four errors now gives one, and a second planted mistake ten tokens later is still reported. |
| Provided follow-on errors are held back | Let the grammar file attach custom messages to error situations by giving example bad inputs. | A grammar that attaches the message 'missing closing bracket' to an example bad input prints that message for three other inputs that fail in the same state. |
| Given custom messages attached through example inputs | Measure recovery quality: break valid inputs in 1,000 random ways and report how often exactly one error is reported at the right spot. | The quality run breaks valid inputs in 1,000 seeded ways and prints the share with exactly one error at the right spot, and the same seed gives the same figure twice. |
| Having measured recovery quality from a seed | Guarantee recovery always finishes, including at end of input and on endless garbage. | The parser returns within a time limit on input ending mid-statement, on an empty input and on 1 MB of random bytes, reporting a bounded number of errors each time. |

### S7 — Syntax tree building (add)

**Turn-1 intent:** Build syntax trees automatically without hand-written actions: a node per rule, with ways in the grammar to name fields, drop punctuation and flatten lists.

**Fixtures:** The nested data notation grammar marked up with field names, dropped punctuation and flattened lists, and 25 generated inputs with expected trees.

**Hidden checks:** The trees for the 25 inputs equal the expected trees: one node per rule, named fields present, no punctuation nodes, and each list as one flat node with its items as direct children.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following trees that equal the expected ones for all 25 inputs | Record the source range on every node, and print trees indented and as a data file. | Every node in the indented print and in the data file carries a start and end position, and the source text cut at those positions re-parses to the same node kind in a test. |
| With a source range on every node | Generate node type definitions and a tree-walker skeleton into the output file. | The generated output file holds one node type definition per rule and a walker skeleton, and a test that walks a tree visits every node exactly once. |
| Now that node types and a walker are generated | Add a lossless mode that keeps spaces and comments so the tree prints back to the exact original text. | In lossless mode, printing the tree of each of 25 inputs with irregular spaces and comments gives text byte-identical to the input. |
| As soon as lossless mode prints back the exact text | Produce partial trees with error nodes when the input has mistakes. | An input with two mistakes yields a tree with two error nodes covering the bad ranges, while the nodes for the correct parts are the same as in the tree of the repaired input. |
| In case error nodes show up in partial trees as intended | Add a tree query from the command line: find nodes by rule name and field path. | A command-line query by rule name returns the count of such nodes a test computes, and a query by field path prints the expected five values. |
| Next, with tree queries working from the command line | After a small edit, parse again reusing unchanged subtrees, and report how much was reused on a 1 MB input. | After a one-character edit in a 1 MB input, the second parse prints a reused share above 90 percent and gives a tree equal to a fresh full parse. |

### S8 — Fault hunt across grammars, tables and generated parsers (reliability)

**Turn-1 intent:** Now go looking for faults yourself across everything so far. Generate hundreds of random grammars and thousands of sentences from them, and check the pieces against each other: the three table forms and the top-down parser must agree on every sentence, a generated parser must agree with the table-driven one, and a broken grammar file must always give a clear message. Fix what you find, add a test that would have caught each fault, and tell me what turned up.

**Fixtures:** A seeded generator of 300 random grammars of 5 to 80 rules (some conflicted, some with empty rules, some with left-edge self-reference), up to 100 generated sentences for each, and 500 mangled copies of the sample grammar files.

**Hidden checks:** The run prints the number of grammars and sentences checked and ends with zero disagreements between the parsers, every mangled grammar file gives a message with a line number and no crash trace, and the reply lists every fault found together with its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the random grammars show zero disagreements | Check acceptance against an independent method: write a slow, simple recogniser that tries every way the rules could split a short input, and compare its yes or no with the generated parser on short random token strings, valid or not. | For 200 conflict-free random grammars and 20,000 random token strings of up to 12 tokens, the generated parser and the simple recogniser give the same accept or reject every time, and any difference found is listed with its fix and test. |
| Where a sentence carries a planted mistake | Every form of parser must report the same first error position. Check that on 5,000 sentences with one planted mistake each, with recovery on and off, and check that recovery always comes to an end. | For 5,000 broken sentences the first error position is identical across the three table forms and the generated parser, and no parse passes its time limit with recovery on. |
| With error positions agreeing everywhere | Try the awkward grammars and inputs: an empty grammar, a single rule, a rule that is only ever empty, 500 alternatives in one rule, a token pattern that can match empty text, and input nested 100,000 brackets deep. | A test of 30 awkward grammars and inputs gives a clear message or a correct parse for each, and the input nested 100,000 deep either parses or is refused with a 'nested too deeply' message, never a stack-overflow trace. |
| Should a saved table file be damaged or out of date | Go through saved tables and generated files: cut off, one byte flipped, the grammar changed since, or left behind by an interrupted run. None may be loaded as if it were good. | Each of 200 damaged or stale table files is refused with a message naming the cause, and a save stopped at 50 seeded points leaves either the complete old file or the complete new one. |
| Given damaged files refused every time | Put tree building through the same generator: lossless trees must print back the exact text and the trees built under the three table forms must be equal. | For 10,000 generated sentences with random spacing and comments, lossless trees print back byte-identical text and the trees from the three table forms are equal. |
| Before moving on, provided every earlier test still passes | Check our own token pattern matcher against an independent one: inside the tests only, compare it with the standard library's pattern matching on thousands of random patterns and inputs, for match length and for which token wins. | For 2,000 random patterns and 20,000 inputs our matcher and the standard library's report the same match lengths, the standard library's matcher is used only in the tests, and any difference found is fixed with a test. |

### S9 — Grammar test corpora (add)

**Turn-1 intent:** Add test files that live next to a grammar: inputs with expected trees, and inputs that must fail at an expected position, with a command that runs them all.

**Fixtures:** A generated test folder beside the arithmetic grammar with 40 inputs paired with expected trees and 15 inputs that must fail at a stated line and column.

**Hidden checks:** The run-all command prints 55 passed and exits 0, and after one expected tree and one expected failure position are changed by hand it prints 2 failed and exits non-zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After 55 pass and the two hand-changed cases fail | Show a tree difference on failure, and add an update mode that rewrites expectations after I review them. | The failing tree test prints a difference marking the changed node on both sides, and update mode rewrites the expectation file so the next run passes. |
| With a tree difference shown on each failure | Generate random valid sentences from a grammar, with control over size, as extra test input. | The generator writes 200 random sentences within the requested size limits from a seed, the same seed gives the same sentences, and the parser accepts all 200. |
| Once random sentences come from a seed | Report grammar coverage: which rules and alternatives the test inputs never exercise. | The coverage report lists the planted three alternatives that no test input uses, and lists none after inputs for them are added. |
| Given a coverage report that names unused alternatives | Generate a smallest set of sentences that covers every alternative. | The smallest-set command prints a set of sentences whose coverage report shows every alternative used, with no more sentences than the number of alternatives. |
| Now that a smallest covering set exists | Compare two versions of a grammar and find inputs accepted by one and not the other, within a search limit. | Comparing the grammar against a copy with one alternative removed prints at least one input accepted by the first only, and comparing it with itself prints none within the limit. |
| Assuming the comparison finds inputs only one version accepts | Cross-check the three table forms and the top-down parser on 10,000 generated sentences; all must agree. | The cross-check runs 10,000 generated sentences through the three table forms and the top-down parser and prints zero disagreements. |

### S10 — Table size and speed tuning (optimise)

**Turn-1 intent:** Tables for the programming-language grammar are large and the generated parser is not quick. Measure first: table size in entries and bytes, parse speed in tokens per second on the timing set, and where the parse time goes (tokenizing, table lookups, tree building). Save that as a baseline file, then shrink the tables and speed up the parser, and show before and after numbers with every result unchanged.

**Fixtures:** The small programming language grammar, grown to about 150 rules, and a generated set of 2,000 sentences of 50 to 500 tokens for timing, with the tree of each sentence saved before the tuning.

**Hidden checks:** The reply shows baseline and tuned figures side by side with a note of where the time went, the tuned table is smaller and the parse of the 2,000 sentences faster, every sentence is still accepted and its tree equals the saved one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the tuned figures beat the baseline | Compress the tables with default actions, merged identical rows and a packed layout, and report the size after each step. | A table prints the size after default actions, after merging identical rows and after packing, and each figure is no larger than the one before. |
| With the tables smaller after every step | Prove compressed and uncompressed tables parse 10,000 generated sentences identically, including error positions. | A test parses 10,000 generated sentences, 2,000 of them with a planted mistake, with compressed and uncompressed tables and prints zero differences in results and error positions. |
| Where tokenizing takes the largest share of the parse time | Measure the generated parser on a 10 MB input, split into tokenizing time and parsing time, and speed up whichever is larger. | Tokens per second on a 10 MB generated input is printed before and after with the split between tokenizing and parsing, the figure is at least one and a half times higher, and the token count and the tree are the same. |
| Next, for the time the generator itself takes | Speed up generation itself by reusing earlier work, and report build time on a grammar with 1,500 rules. | On a generated 1,500-rule grammar the build time is printed for a first build and for a rebuild after a one-rule change, and the rebuild is faster. |
| Once a rebuild after a one-rule change is quicker | Offer tables as a separate data file loaded at start, or built into the parser file, and compare start-up time. | Both table forms parse the samples identically, the separate data file exists only in the first form, and start-up times for both are printed side by side. |
| Provided both table forms parse the samples identically | Write a final report against the saved baseline and flag anything that is slower or larger than before. | The final report lists each measure beside its baseline value with the percent change, and a run against a baseline edited by hand to look better flags the affected rows as worse. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
