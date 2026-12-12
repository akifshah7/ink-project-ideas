# parser-generator — Parser generator

## Persona

Tools author who tries each feature on realistic grammars for arithmetic, a data notation and a small programming language, and reports what the tool printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a tools author and I need a parser generator: I write a grammar file, it builds parse tables and a working parser, and when the grammar is ambiguous it explains why in terms I can act on. The hard part is that table construction is subtle, conflicts are hard to explain without a concrete example input, and error recovery and tree building must work for any grammar, not just the easy ones. The product needs a grammar file format with its own checks, first and follow set calculation, table construction, a generated parser that runs without the generator, conflict reports with examples, precedence handling, error recovery, syntax tree building, grammar test corpora, and table size and speed tuning.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grammar file format** (add) | Design a grammar file format (rules with alternatives, token definitions by pattern, a start rule, comments) and a reader that loads it and prints a tidy listing. Write sample grammars for arithmetic, a nested data notation and a small programming language. | The reader loads all three and prints a listing whose rule, alternative and token counts match hand counts, and reading the printed listing back in gives the same listing. | Three generated grammar files, for arithmetic (about 10 rules), a nested data notation (about 15 rules) and a small programming language (about 60 rules), each with token definitions, a start rule and comments. | See S1 | None new |
| 2 | **First and follow sets** (add) | Compute which rules can be empty, and for each rule the set of tokens that can begin it and the set that can come right after it. Print them as tables. | The printed tables for the teaching grammar equal the hand-worked tables entry for entry, and the three can-be-empty rules are the ones marked. | The arithmetic grammar plus a generated 12-rule teaching grammar with three rules that can be empty, and hand-worked tables of its can-be-empty, begin and come-after sets. | See S2 | None new |
| 3 | **Table construction** (add) | Build bottom-up parse tables: the sets of partly matched rules, the moves between them, and the table of shift, reduce and goto actions, in the simplest form first. | For the 6-rule grammar the tool reports the hand-worked number of states and its printed shift, reduce and goto table equals the expected table cell for cell. | The arithmetic grammar and a generated 6-rule textbook-style grammar whose item sets, moves and action table have been worked out by hand. | See S3 | None new |
| 4 | **Generated parser runtime** (add) | Generate a parser as a single source file that works alone, with no need for the generator to be present. | The generated parser is one source file that, copied alone into an empty folder, runs and accepts the 20 valid inputs and rejects the 10 bad ones. | The nested data notation grammar and 30 generated inputs for it, 20 valid and 10 with one planted syntax mistake each. | See S4 | None new |
| 5 | **Conflict reports with examples** (add) | When a grammar has conflicts, show me for each one a shortest example input that reaches it and the two ways it could be read. | For each conflict the report prints a state, a token, a short example input and two readings, and feeding each example to the step-trace parser reaches the reported state. | Three generated conflicted grammars: if with optional else, arithmetic with no precedence, and one with two rules that can both be empty, having 1, 16 and 2 conflicts. | See S5 | None new |
| 6 | **Precedence and associativity** (add) | Let me declare operator precedence and left, right or no associativity in the grammar, and use that to settle conflicts. | The build reports zero conflicts left, and the parsed tree of each of the 100 expressions equals the expected tree, with the times sign binding tighter than plus and the power sign grouping to the right. | The no-precedence arithmetic grammar with added declarations for five operators on three levels (two left, two left, one right), plus 100 generated expressions with their expected trees. | See S6 | None new |
| 7 | **Error recovery** (add) | One syntax error should not stop the parse. Add recovery so the generated parser reports several errors in one pass. | For each program the generated parser reports, in one pass, one error on every planted line and finishes without stopping at the first. | Twenty generated programs in the small programming language, each of about 100 lines with three to five planted syntax mistakes on known lines. | See S7 | None new |
| 8 | **Syntax tree building** (add) | Build syntax trees automatically without hand-written actions: a node per rule, with ways in the grammar to name fields, drop punctuation and flatten lists. | The trees for the 25 inputs equal the expected trees: one node per rule, named fields present, no punctuation nodes, and each list as one flat node with its items as direct children. | The nested data notation grammar marked up with field names, dropped punctuation and flattened lists, and 25 generated inputs with expected trees. | See S8 | None new |
| 9 | **Grammar test corpora** (add) | Add test files that live next to a grammar: inputs with expected trees, and inputs that must fail at an expected position, with a command that runs them all. | The run-all command prints 55 passed and exits 0, and after one expected tree and one expected failure position are changed by hand it prints 2 failed and exits non-zero. | A generated test folder beside the arithmetic grammar with 40 inputs paired with expected trees and 15 inputs that must fail at a stated line and column. | See S9 | None new |
| 10 | **Table size and speed tuning** (add) | Tables for the programming-language grammar are large. Shrink them and speed up the generated parser, with measurements. | The tuned build's table is smaller than the starting one and its parse of the 2,000 sentences is faster, with both pairs of figures printed and every sentence still accepted. | The small programming language grammar, grown to about 150 rules, and a generated set of 2,000 sentences of 50 to 500 tokens for timing. | See S10 | None new |

## Session plans

### S1 — Grammar file format (add)

**Turn-1 intent:** Design a grammar file format (rules with alternatives, token definitions by pattern, a start rule, comments) and a reader that loads it and prints a tidy listing. Write sample grammars for arithmetic, a nested data notation and a small programming language.

**Fixtures:** Three generated grammar files, for arithmetic (about 10 rules), a nested data notation (about 15 rules) and a small programming language (about 60 rules), each with token definitions, a start rule and comments.

**Hidden checks:** The reader loads all three and prints a listing whose rule, alternative and token counts match hand counts, and reading the printed listing back in gives the same listing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report grammar mistakes with line numbers: undefined rule, duplicate rule, unused rule, a rule that can never finish, a rule unreachable from the start. | A generated grammar with one each of an undefined rule, a duplicate rule, an unused rule, a rule that can never finish and a rule unreachable from the start gives five messages with the planted line numbers. |
| If mistakes are reported | Add shorthand for optional, repeated and grouped items, rewritten into plain rules, and print the rewritten form. | A grammar using optional, repeated and grouped shorthand prints a rewritten form with only plain rules, and the rule count of that form equals a hand-worked figure. |
| Once shorthand expands | Build the tokenizer from the token patterns with our own pattern matcher: longest match wins, keywords beat names, and spaces and comments are skipped. | Tokenizing a 200-line generated input gives a token list equal to the expected file, with a keyword winning over a name, 'ifx' read as one name, and no token for spaces or comments. |
| If tokenizing works | Report token-level problems: a pattern that can match nothing at all, and a token that can never win because an earlier one always does. | A token pattern that can match nothing and a token listed after an identical earlier pattern are each reported with the token name and line. |
| Once token problems are reported | Let a grammar include another file, and detect includes that loop. | A grammar split across three files through includes gives the same listing as the single-file version, and two files that include each other are rejected with both file names shown. |
| If includes work | Tokenize a 5 MB generated input and report the speed; merge the patterns into one combined state machine if it is slow. | A 5 MB generated input is tokenized with megabytes per second printed, with before and after figures if the patterns were merged, and the token count is the same in both. |

### S2 — First and follow sets (add)

**Turn-1 intent:** Compute which rules can be empty, and for each rule the set of tokens that can begin it and the set that can come right after it. Print them as tables.

**Fixtures:** The arithmetic grammar plus a generated 12-rule teaching grammar with three rules that can be empty, and hand-worked tables of its can-be-empty, begin and come-after sets.

**Hidden checks:** The printed tables for the teaching grammar equal the hand-worked tables entry for entry, and the three can-be-empty rules are the ones marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For any table entry, show why it is there: the chain of rules that puts that token in that set. | For ten chosen table entries the 'why' command prints a chain of rules ending in the token, and a test confirms each step of the chain is a real alternative in the grammar. |
| If the chains print | Detect rules that refer to themselves at the left edge, directly or through other rules, and list each cycle. | A grammar with one direct and two indirect left-edge self-references prints three cycles, each as an ordered list of rule names. |
| Once cycles are listed | Check whether the grammar suits simple top-down parsing with one token of lookahead, and list each clash with the two alternatives involved. | The arithmetic grammar in its left-edge form is reported unsuitable with each clash naming the rule, the token and the two alternatives, and a rewritten form is reported suitable with zero clashes. |
| If clashes are listed | Offer automatic rewrites that remove left-edge self-reference and pull out common beginnings, and print the new grammar. | The automatic rewrite prints a new grammar that passes the suitability check, and 500 generated sentences are accepted by both the old and the new grammar. |
| Once rewrites print | Build a top-down table parser from a suitable grammar and parse the sample inputs with it. | The top-down table parser accepts 50 valid generated sample inputs and rejects 20 invalid ones at the expected token position. |
| If the top-down parser works | Run the set calculation on a generated grammar with 2,000 rules and report the time. | The set calculation on a generated 2,000-rule grammar finishes with the time printed and under ten seconds. |

### S3 — Table construction (add)

**Turn-1 intent:** Build bottom-up parse tables: the sets of partly matched rules, the moves between them, and the table of shift, reduce and goto actions, in the simplest form first.

**Fixtures:** The arithmetic grammar and a generated 6-rule textbook-style grammar whose item sets, moves and action table have been worked out by hand.

**Hidden checks:** For the 6-rule grammar the tool reports the hand-worked number of states and its printed shift, reduce and goto table equals the expected table cell for cell.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the state machine readably: each state with its partly matched rules and its moves. | The state listing prints each state number with its partly matched rules, dot position shown, and its outgoing moves, matching an expected text file for the 6-rule grammar. |
| If states print | Add the more precise construction with lookahead per item, and the merged compact form, and let me choose which to use. | An option picks each of the three constructions by name, and for the arithmetic grammar the merged form has the same state count as the simplest form while the precise form has at least as many. |
| Once all three exist | Show one grammar that conflicts in the simplest form but not in the precise one, and one that conflicts only after merging. | One generated grammar prints conflicts above zero in the simplest form and zero in the precise form, and a second prints zero in the precise form and above zero after merging. |
| If those examples behave | Run a table-driven parser straight from the tables on sample inputs, printing every step on request. | The table-driven parser accepts 40 sample inputs, and with the trace option prints one line per step with the stack, next token and action, ending in 'accept'. |
| Once the step trace prints | Save tables to a file and reload them, refusing if the grammar has changed since. | Tables saved and reloaded parse the samples the same way, and reloading after one rule in the grammar is edited is refused with a 'grammar changed' message. |
| If tables reload | Report state counts and build times for the three sample grammars in all three forms, and speed up the precise form if it takes more than a few seconds. | A table of nine rows, three grammars by three forms, prints state counts and build times, with every build time under a few seconds. |

### S4 — Generated parser runtime (add)

**Turn-1 intent:** Generate a parser as a single source file that works alone, with no need for the generator to be present.

**Fixtures:** The nested data notation grammar and 30 generated inputs for it, 20 valid and 10 with one planted syntax mistake each.

**Hidden checks:** The generated parser is one source file that, copied alone into an empty folder, runs and accepts the 20 valid inputs and rejects the 10 bad ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make the generated parser read from a file or from text and report the position of a syntax error with the tokens it expected. | The parser gives the same result from a file path and from a text argument, and each of the 10 bad inputs reports the planted line and column with a list of expected tokens that holds the missing one. |
| If errors list expected tokens | Add rule actions: small code snippets in the grammar that run when a rule is recognised and compute a value, so the arithmetic grammar evaluates expressions. | The arithmetic parser with actions prints the right value for 200 generated expressions, checked against values computed when the expressions were generated. |
| Once actions run | Check actions at generation time: a reference to an item position that does not exist is an error naming the grammar line. | A grammar whose action on line 14 refers to item 5 of a three-item rule fails at generation time with a message naming line 14 and the bad position. |
| If bad actions are caught | Let input be fed in pieces, so partial input can be parsed as it arrives. | Feeding a 1 MB input in pieces of 1, 7 and 4,096 bytes gives the same result as feeding it whole, and results for finished parts are available before the last piece arrives. |
| Once piecewise input works | Make the generated file identical across runs for the same grammar, with a header stating the grammar fingerprint and options. | Generating twice from the same grammar gives byte-identical files, and the header's grammar fingerprint changes when one rule is edited and when an option is changed. |
| If output is stable | Parse a 10 MB generated input with the generated parser and report tokens per second. | The generated parser reads a 10 MB generated input, accepts it, and prints a tokens-per-second figure. |

### S5 — Conflict reports with examples (add)

**Turn-1 intent:** When a grammar has conflicts, show me for each one a shortest example input that reaches it and the two ways it could be read.

**Fixtures:** Three generated conflicted grammars: if with optional else, arithmetic with no precedence, and one with two rules that can both be empty, having 1, 16 and 2 conflicts.

**Hidden checks:** For each conflict the report prints a state, a token, a short example input and two readings, and feeding each example to the step-trace parser reaches the reported state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the two readings as indented trees side by side. | Each conflict's two readings are printed as indented trees in two columns, and the trees differ in at least one line. |
| If the trees print | Tell true ambiguity (one input with two complete readings; show the whole sentence) apart from a conflict that only needs more lookahead. | Conflicts in the else and arithmetic grammars are labelled true ambiguity with a whole sentence shown, and a generated grammar that only needs two tokens of lookahead is labelled as needing more lookahead. |
| Once those are told apart | Name the common patterns (the dangling "else", an operator with no precedence, an empty-rule clash) and suggest a fix for each. | The three conflict patterns are each named in the report for the matching grammar, with a suggested fix line beside the name. |
| If suggestions appear | Group conflicts that share one cause, so forty conflicts from one missing precedence show as one item. | The 16 conflicts of the no-precedence arithmetic grammar are shown as one group with a count of 16. |
| Once conflicts are grouped | Add an "expect this many conflicts" declaration that fails the build when the count changes. | With 'expect 1' declared the else grammar builds with exit 0, and after a rule is added that makes a second conflict the build fails stating expected 1 and found 2. |
| If the declaration works | Put a time limit on the example search for a large conflicted grammar, and say when it gave up. | On a generated grammar with 300 rules and many conflicts under a five-second search limit, the run ends within about that time and marks each conflict lacking an example as 'gave up'. |

### S6 — Precedence and associativity (add)

**Turn-1 intent:** Let me declare operator precedence and left, right or no associativity in the grammar, and use that to settle conflicts.

**Fixtures:** The no-precedence arithmetic grammar with added declarations for five operators on three levels (two left, two left, one right), plus 100 generated expressions with their expected trees.

**Hidden checks:** The build reports zero conflicts left, and the parsed tree of each of the 100 expressions equals the expected tree, with the times sign binding tighter than plus and the power sign grouping to the right.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report which conflicts were settled by which declaration, and which remain. | The report lists each settled conflict with the declaration line that settled it, and a grammar with one conflict unrelated to operators lists that one as remaining. |
| If settled conflicts are listed | Add a per-rule precedence override for cases like a leading minus sign. | With a per-rule override on the leading minus rule, '-2 ^ 2' and '- a * b' parse to the expected trees given in a test. |
| Once overrides work | Make non-associative operators give a syntax error on chains such as a < b < c, and show it. | With the comparison operator declared non-associative, 'a < b' is accepted and 'a < b < c' gives a syntax error at the second '<'. |
| If chains are rejected | Warn about precedence declarations that are never used, and about ones that hide a real ambiguity unrelated to operators. | A declaration for an operator used in no rule gives an 'unused' warning with its line, and a grammar where a declaration silences a non-operator ambiguity gives a 'hides ambiguity' warning. |
| Once warnings exist | As an alternative, rewrite the grammar into layered rules automatically and show both approaches give the same trees on 1,000 random expressions. | The automatically layered grammar builds with zero conflicts and no declarations, and 1,000 seeded random expressions give identical trees under both approaches. |
| If both agree | Generate random expressions over 12 precedence levels and check the parsed results against a simple independent evaluator. | For 5,000 random expressions over 12 precedence levels, the value from the parsed tree equals the value from a simple separate evaluator in every case. |

### S7 — Error recovery (add)

**Turn-1 intent:** One syntax error should not stop the parse. Add recovery so the generated parser reports several errors in one pass.

**Fixtures:** Twenty generated programs in the small programming language, each of about 100 lines with three to five planted syntax mistakes on known lines.

**Hidden checks:** For each program the generated parser reports, in one pass, one error on every planted line and finishes without stopping at the first.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add error rules in the grammar that mark places to resume, such as skipping to the end of a statement. | With an error rule that skips to the end of a statement, a statement following each broken one is present in the parse result, shown by the count of statements recognised. |
| If resume points work | When no error rule applies, try inserting, deleting or replacing a nearby token, choose the cheapest repair, and report it as a hint. | For 30 inputs with one missing, extra or wrong token, the hint names the repair (insert, delete or replace with which token) and matches the planted change in at least 25 of them. |
| Once repairs are suggested | Hold back follow-on errors for a few tokens after a recovery. | An input where one mistake used to give four errors now gives one, and a second planted mistake ten tokens later is still reported. |
| If noise is held back | Let the grammar file attach custom messages to error situations by giving example bad inputs. | A grammar that attaches the message 'missing closing bracket' to an example bad input prints that message for three other inputs that fail in the same state. |
| Once custom messages work | Measure recovery quality: break valid inputs in 1,000 random ways and report how often exactly one error is reported at the right spot. | The quality run breaks valid inputs in 1,000 seeded ways and prints the share with exactly one error at the right spot, and the same seed gives the same figure twice. |
| If quality is measured | Guarantee recovery always finishes, including at end of input and on endless garbage. | The parser returns within a time limit on input ending mid-statement, on an empty input and on 1 MB of random bytes, reporting a bounded number of errors each time. |

### S8 — Syntax tree building (add)

**Turn-1 intent:** Build syntax trees automatically without hand-written actions: a node per rule, with ways in the grammar to name fields, drop punctuation and flatten lists.

**Fixtures:** The nested data notation grammar marked up with field names, dropped punctuation and flattened lists, and 25 generated inputs with expected trees.

**Hidden checks:** The trees for the 25 inputs equal the expected trees: one node per rule, named fields present, no punctuation nodes, and each list as one flat node with its items as direct children.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Record the source range on every node, and print trees indented and as a data file. | Every node in the indented print and in the data file carries a start and end position, and the source text cut at those positions re-parses to the same node kind in a test. |
| If ranges are right | Generate node type definitions and a tree-walker skeleton into the output file. | The generated output file holds one node type definition per rule and a walker skeleton, and a test that walks a tree visits every node exactly once. |
| Once the walker exists | Add a lossless mode that keeps spaces and comments so the tree prints back to the exact original text. | In lossless mode, printing the tree of each of 25 inputs with irregular spaces and comments gives text byte-identical to the input. |
| If the text round-trips | Produce partial trees with error nodes when the input has mistakes. | An input with two mistakes yields a tree with two error nodes covering the bad ranges, while the nodes for the correct parts are the same as in the tree of the repaired input. |
| Once error nodes appear | Add a tree query from the command line: find nodes by rule name and field path. | A command-line query by rule name returns the count of such nodes a test computes, and a query by field path prints the expected five values. |
| If queries work | After a small edit, parse again reusing unchanged subtrees, and report how much was reused on a 1 MB input. | After a one-character edit in a 1 MB input, the second parse prints a reused share above 90 percent and gives a tree equal to a fresh full parse. |

### S9 — Grammar test corpora (add)

**Turn-1 intent:** Add test files that live next to a grammar: inputs with expected trees, and inputs that must fail at an expected position, with a command that runs them all.

**Fixtures:** A generated test folder beside the arithmetic grammar with 40 inputs paired with expected trees and 15 inputs that must fail at a stated line and column.

**Hidden checks:** The run-all command prints 55 passed and exits 0, and after one expected tree and one expected failure position are changed by hand it prints 2 failed and exits non-zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show a tree difference on failure, and add an update mode that rewrites expectations after I review them. | The failing tree test prints a difference marking the changed node on both sides, and update mode rewrites the expectation file so the next run passes. |
| If differences show | Generate random valid sentences from a grammar, with control over size, as extra test input. | The generator writes 200 random sentences within the requested size limits from a seed, the same seed gives the same sentences, and the parser accepts all 200. |
| Once generation works | Report grammar coverage: which rules and alternatives the test inputs never exercise. | The coverage report lists the planted three alternatives that no test input uses, and lists none after inputs for them are added. |
| If coverage reports | Generate a smallest set of sentences that covers every alternative. | The smallest-set command prints a set of sentences whose coverage report shows every alternative used, with no more sentences than the number of alternatives. |
| Once the smallest set exists | Compare two versions of a grammar and find inputs accepted by one and not the other, within a search limit. | Comparing the grammar against a copy with one alternative removed prints at least one input accepted by the first only, and comparing it with itself prints none within the limit. |
| If the comparison finds differences | Cross-check the three table forms and the top-down parser on 10,000 generated sentences; all must agree. | The cross-check runs 10,000 generated sentences through the three table forms and the top-down parser and prints zero disagreements. |

### S10 — Table size and speed tuning (add)

**Turn-1 intent:** Tables for the programming-language grammar are large. Shrink them and speed up the generated parser, with measurements.

**Fixtures:** The small programming language grammar, grown to about 150 rules, and a generated set of 2,000 sentences of 50 to 500 tokens for timing.

**Hidden checks:** The tuned build's table is smaller than the starting one and its parse of the 2,000 sentences is faster, with both pairs of figures printed and every sentence still accepted.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report table size in entries and bytes, and parse speed, and save that as a baseline file. | The report prints table size in entries and bytes and parse speed in tokens per second, and a baseline file holding those same figures is written. |
| If the baseline is saved | Compress the tables with default actions, merged identical rows and a packed layout, and report the size after each step. | A table prints the size after default actions, after merging identical rows and after packing, and each figure is no larger than the one before. |
| Once tables shrink | Prove compressed and uncompressed tables parse 10,000 generated sentences identically, including error positions. | A test parses 10,000 generated sentences, 2,000 of them with a planted mistake, with compressed and uncompressed tables and prints zero differences in results and error positions. |
| If they agree | Speed up generation itself by reusing earlier work, and report build time on a grammar with 1,500 rules. | On a generated 1,500-rule grammar the build time is printed for a first build and for a rebuild after a one-rule change, and the rebuild is faster. |
| Once generation is faster | Offer tables as a separate data file loaded at start, or built into the parser file, and compare start-up time. | Both table forms parse the samples identically, the separate data file exists only in the first form, and start-up times for both are printed side by side. |
| If both forms work | Write a final report against the saved baseline and flag anything that is slower or larger than before. | The final report lists each measure beside its baseline value with the percent change, and a run against a baseline edited by hand to look better flags the affected rows as worse. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
