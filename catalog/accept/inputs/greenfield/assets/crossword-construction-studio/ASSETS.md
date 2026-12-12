# crossword-construction-studio fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Five generated grids of size 5, 9, 13, 15 and 21 squares a side, each with a list of 4 to 40 black square positions to set. |
| 2 | samples/wordlists/: the Moby single-word and common-word lists and the SCOWL English lists at their smaller size levels, as plain text with their real mix of capitals, hyphens, apostrophes and accented letters. Plus a generated word list of 60,000 made-up words of 3 to 15 letters, each with a score from 1 to 100, in a plain text file. |
| 3 | samples/wordlists/: the real English lists loaded in the last session, used as the filler's dictionary. Plus three generated open grids of 5 by 5, 9 by 9 and 13 by 13 and the 60,000-word generated list for repeatable step counts. |
| 4 | samples/wordlists/: the real English lists as the dictionary, since their size and letter patterns are what the filler will meet. Plus ten generated 15 by 15 patterns and three 21 by 21 patterns from fixed seeds, with the fills, step counts and times recorded before any change. |
| 5 | Six generated sets of 3 to 5 theme answers of 9 to 15 letters, four sets that pair up by length and two that do not. |
| 6 | samples/wordlists/: the real English lists exactly as staged, with all their irregular lines left in. Plus a generated set of 60 awkward inputs with the expected outcome beside each: word files with wrong encodings, missing scores, scores out of range and lines of several thousand characters; grids of 1 by 1, 3 by 3 and 45 by 45, grids that are all black or all white, and patterns that break symmetry or connection; pre-entered letters that fit no word; and grid and index files cut off at ten points. |
| 7 | A generated clue database of 5,000 clues for 2,000 answers with dates over three years, difficulty 1 to 5 and puzzle ids, plus two generated filled puzzles, 13 by 13 and 15 by 15, with several multi-word answers. |
| 8 | samples/wordlists/: the real English lists with the starting scores given by list and size level, plus tags for plurals and abbreviations. Plus generated puzzles with known answers: three finished 15 by 15 fills of differing quality, and three finished puzzles of which one is sound, one has a planted second solution and one has a square where two low-score words cross. |
| 9 | A saved set of 40 runs over generated puzzles (grids of each symmetry kind and barred grids, pattern lookups, seeded fills, theme layouts, scores, clue searches, numbered text layouts and fairness checks), each with its full printed output recorded before the tidy-up. |
| 10 | A generated complete puzzle of 15 by 15 with fill, 76 clues, 4 theme marks and a notes block, and a generated collection of 60 puzzles dated across one year, each with fill, clues and clue difficulty figures. |
