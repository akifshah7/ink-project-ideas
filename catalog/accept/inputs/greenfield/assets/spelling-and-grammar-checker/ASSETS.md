# spelling-and-grammar-checker fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | samples/wordlists/: real English word lists from SCOWL at several size levels, one word per line. Plus a hand-written dictionary of 1,500 base words with flags, a rules file of 30 ending and prefix rules, a test list of 600 forms marked right or wrong, and a sample chapter of 2,000 words with 25 planted misspellings listed in an answer file. |
| 2 | samples/wordlists/: the real word lists, with the size level at which a word first appears used as its frequency number, since the smaller lists hold the commoner words. Plus a list of 60 unknown words with their intended words. |
| 3 | samples/wordlists/: the largest of the real word lists, loaded whole. Plus a generated 300,000-entry dictionary, a generated 200,000-word text and the written list of 500 misspellings with known answers, with findings and suggestion lists saved before any change. |
| 4 | samples/books/: several public-domain book texts from Project Gutenberg as plain text, with their dialogue, abbreviations, old-fashioned punctuation and the notice at the start and end of each file. Plus a generated manuscript chapter of 3,000 words with a known count of 180 sentences, an abbreviation list of 50 entries, 300 hand-tagged sentences written for the test, and a generated 200,000-word manuscript. |
| 5 | A rule file with 3 starter rules, a test text of 200 sentences holding 15 doubled words, 12 wrong uses of a or an and 10 agreement mistakes, and a generated set of 500 rules for timing. |
| 6 | samples/books/: the real public-domain book texts, used as the folder of plain text for learning counts of word pairs and triples. Plus a written set of 400 sentences using the five confusion sets, half right and half wrong with an answer file. |
| 7 | A saved set of 40 texts (the sample chapters, the 200-sentence grammar test, the 400 confusion sentences and 20 pages cut from generated manuscripts), with the full printed findings for each saved before the tidy-up. |
| 8 | A style file with 40 preferred spellings, 25 banned words and phrases and 15 fixed terms, and a generated chapter of 4,000 words holding 60 planted breaches; plus a generated novel chapter of 5,000 words with 30 invented names and places used 400 times in all and 12 planted near-variants of those names. |
| 9 | A generated manuscript folder of 40 chapter files totalling about 200,000 words with 800 planted errors of 6 kinds recorded in an answer file; and a generated folder of 5 chapter files of 3,000 words each with 150 findings, 20 of them on shared lines, with fingerprints of the original files. |
| 10 | samples/books/: the real public-domain book texts, checked whole, with samples/wordlists/ as the dictionary. Plus generated broken inputs: a file that is not valid text, an empty file, a single line of five million characters and a file cut off in the middle of a character. |
