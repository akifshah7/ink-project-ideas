# source-code-formatter-and-style-checker fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A written grammar in the notes; a seeded generator of valid programs driven by that grammar (500 files of 50 to 3,000 lines) with a scrambler that re-spaces a file at random without touching its tokens; and a hand-written 30-line program whose tree is written out in a test. |
| 2 | The 800 generated files from the first session without comments, each with three scrambled twins (everything on one line, random indentation, a line break after every token); and a hand-written style sample of 60 lines that is already in house style. |
| 3 | The formatted outputs of all 800 generated files and their 2,400 scrambled twins, the 60-line style sample and the per-rule test files, stored with checksums before the rework. |
| 4 | A new generated set of 600 files with deep expressions, long calls, method chains of up to 15 links and nested literals, each with three scrambled twins; widths of 40, 80, 100 and 120 columns; and a hand-written file of 40 cases with expected output at width 80. |
| 5 | A comment-inserting generator that takes the 600 expression-heavy files and places 5 to 200 comments each at random legal positions, recording for each comment the token before and after it; three scrambled twins of each; and a hand-written file of 50 awkward placements with expected output. |
| 6 | One hundred thousand small generated programs with comments at seeded positions, each formatted at four widths; a mutation set of 30,000 files made by deleting, duplicating and swapping tokens and bytes in valid files; extreme inputs (a 500,000-line file, one line of 5 megabytes, nesting 5,000 deep, a 50,000-element literal, a width of 1 and of 10,000); and a shrinker that cuts a failing file down to a small one. |
| 7 | A defect-planting generator that takes clean generated files and inserts a recorded set of problems, 2,000 across 200 files and twelve rules, with file, line, column and rule noted for each; the same 200 files clean; and a settings file exercising every option. |
| 8 | The 200 defect-planted files, of which the generator marks 1,200 problems as safely fixable and records the fixed text; a generated project tree of 3,000 files in 150 folders, 400 of them not yet formatted; and hand-written difference listings for three small files. |
| 9 | A seeded generated tree of 8,000 files totalling 2,000,000 lines with comments, plus single files of 500 and 50,000 lines; the formatted output of every file and the full findings list stored with checksums before any change; timings from an optimised build. |
| 10 | Six hundred unformatted generated files with 5 seeded line ranges each; a breakage tool that plants one to three recorded syntax errors (a missing bracket, a stray token, an unfinished statement) into 500 files; and hand-written expected output for eight range cases and eight recovery cases. |
