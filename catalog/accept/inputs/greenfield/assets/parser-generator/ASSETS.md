# parser-generator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three generated grammar files, for arithmetic (about 10 rules), a nested data notation (about 15 rules) and a small programming language (about 60 rules), each with token definitions, a start rule and comments. |
| 2 | The arithmetic grammar plus a generated 12-rule teaching grammar with three rules that can be empty, and hand-worked tables of its can-be-empty, begin and come-after sets. |
| 3 | The arithmetic grammar and a generated 6-rule textbook-style grammar whose item sets, moves and action table have been worked out by hand. |
| 4 | The nested data notation grammar and 30 generated inputs for it, 20 valid and 10 with one planted syntax mistake each. |
| 5 | Three generated conflicted grammars: if with optional else, arithmetic with no precedence, and one with two rules that can both be empty, having 1, 16 and 2 conflicts. |
| 6 | The no-precedence arithmetic grammar with added declarations for five operators on three levels (two left, two left, one right), plus 100 generated expressions with their expected trees. |
| 7 | Twenty generated programs in the small programming language, each of about 100 lines with three to five planted syntax mistakes on known lines. |
| 8 | The nested data notation grammar marked up with field names, dropped punctuation and flattened lists, and 25 generated inputs with expected trees. |
| 9 | A generated test folder beside the arithmetic grammar with 40 inputs paired with expected trees and 15 inputs that must fail at a stated line and column. |
| 10 | The small programming language grammar, grown to about 150 rules, and a generated set of 2,000 sentences of 50 to 500 tokens for timing. |
