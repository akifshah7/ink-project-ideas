# pattern-matching-engine-and-debugger fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated table of 140 pattern and text pairs: 60 using plain characters, dots and bracket sets and 80 covering star, plus, question mark, brace counts and the bar, each with the expected start and end offset or a no-match mark. For the file search, samples/gutenberg/: about a dozen real public-domain book texts as plain text files, plus a generated file of 3,000 lines with 120 planted matches for the exact position checks. |
| 2 | A generated file of 500 log lines, each with a date, a level word from a set of four and a message, plus a list of the expected date and level for each line. |
| 3 | The 140 pairs and the 500 log lines from the earlier sessions, plus 40 saved command runs (matches, captures, table output, error messages for broken patterns) whose full output is stored before the tidy-up starts. |
| 4 | A generated set of 200 pattern and text pairs, of which 30 use features only the going-back method supports; the spans for all of them are already known from the going-back matcher. |
| 5 | samples/gutenberg/: the real public-domain book texts, a few of them in languages with accented letters. Plus a generated text file of 1,000 lines mixing four scripts and accented letters, with a side list of the expected character offsets of 150 planted words, for the exact checks. |
| 6 | samples/gutenberg/: the real book texts, used whole. Plus a seeded generator of 20,000 random small patterns and texts, and a generated folder of awkward files: empty, one line of two million characters, no final newline, mixed line endings, and one with invalid bytes. |
| 7 | A generated set of 25 pattern and text pairs, 15 that match and 10 that fail, each small enough that the full list of tried steps can be written out by hand. Plus a generated list of 40 patterns, 20 built with known blow-up shapes and 20 built to be safe, each labelled. |
| 8 | samples/gutenberg/: the real book texts, copied into scratch/ before any change. Plus a generated text file of 100,000 lines with 5,000 planted date strings in one layout, and a copy of the expected result with the dates rewritten to another layout. |
| 9 | samples/gutenberg/: the real book texts, joined and repeated into one file of about 500 megabytes under scratch/. Plus the stored match counts for the ten timing patterns taken before any change. |
| 10 | A generated suite file of 50 patterns, each with four texts that must match and four that must not, with five cases made wrong on purpose. |
