# pattern-matching-engine-and-debugger fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated table of 60 pattern and text pairs using plain characters, dots and bracket sets, each with the expected start and end offset or a no-match mark. |
| 2 | A generated list of 80 pattern and text pairs covering star, plus, question mark, brace counts and the bar, each with the expected match span. |
| 3 | A generated file of 500 log lines, each with a date, a level word from a set of four and a message, plus a list of the expected date and level for each line. |
| 4 | A generated set of 100 pattern and text pairs limited to features a state machine can handle, with the spans already known from the going-back matcher. |
| 5 | A generated set of 200 pattern and text pairs, of which 30 use features only the going-back method supports. |
| 6 | A generated text file of 1,000 lines mixing four scripts and accented letters, with a side list of the expected character offsets of 150 planted words. |
| 7 | A generated set of 25 pattern and text pairs, 15 that match and 10 that fail, each small enough that the full list of tried steps can be written out by hand. |
| 8 | A generated list of 40 patterns, 20 built with known blow-up shapes and 20 built to be safe, each labelled. |
| 9 | A generated text file of 100,000 lines with 5,000 planted date strings in one layout, and a copy of the expected result with the dates rewritten to another layout. |
| 10 | A generated suite file of 50 patterns, each with four texts that must match and four that must not, with five cases made wrong on purpose. |
