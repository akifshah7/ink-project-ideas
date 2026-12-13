# robot-programming-puzzle-game fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Six small grids written by hand as text; 25 short programs with the expected final position, facing, carried crate and step count for each; and 10 programs with a mistake at a known line. |
| 2 | Twenty hand-designed level files from a straight corridor to a room needing nested repeats, each with a model solution, a known-failing program, and star thresholds; plus five faulty level files. |
| 3 | A generator of hostile programs (repeats nested 200 deep, repeat counts of nine thousand million, 10-megabyte files, a single line of 100,000 commands, stray control characters, files that are not valid text); a generator of random valid programs and levels from seeds; a deliberately simple second interpreter kept in the tests; and malformed level files cut off at every line. |
| 4 | Forty programs exercising each new feature with expected results; a wall-following program that must solve five different mazes; a recursive program that walks a corridor of unknown length and returns; and 20 faulty programs with the expected message for each. |
| 5 | Every program and level from earlier sessions with stored outputs: result lines, full traces, stepped sessions with back steps, warnings and error messages, line-count tables, and the scores of all model solutions in the pack. |
| 6 | The twenty-level pack; ten constructed levels with the fewest moves worked out by hand; five levels built to be impossible in different ways; and eight small levels where the shortest program has been found by hand to need a loop. |
| 7 | Twelve hand-made multi-robot levels with model solutions, including one needing a robot to hold a door for another, one needing a hand-over of a crate, and one where a naive pair of programs blocks itself; plus hand-written expectations for conveyor and door timing. |
| 8 | Eight large generated crate levels of 12 by 12 with 4 to 6 crates, with stored best move counts for the four the present solver can finish; a generated set of 10,000 pupil programs for the 32 levels made by altering model solutions, with stored verdicts and scores; timings from an optimised build. |
| 9 | An editing script of 40 commands that builds a level from empty; requests for 50 generated levels for each of four ideas (repeat, nested repeat, while with a sensor, procedures) at three difficulty bands, from seeds. |
| 10 | A generated class of 30 pupils with 12 levels each: programs made from model solutions by seeded alterations (correct but long, off-by-one loops, missing turn, never-ending, syntax errors, unfinished), four planted pairs of copied work with renamed procedures and shuffled comments, and the planted truth for every file. |
