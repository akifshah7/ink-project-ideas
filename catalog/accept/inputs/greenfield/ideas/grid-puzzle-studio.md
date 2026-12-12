# grid-puzzle-studio — Grid puzzle studio

## Persona

Puzzle magazine editor who tests on realistic batches of puzzles and reports what came back, including any errors.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I edit a puzzle magazine and I need a steady supply of number and logic grid puzzles that are fair, graded and never repeated. I want one tool that makes puzzles, solves them the way a person would, tells me how hard they are, and lays out a whole issue as text. The hard parts are proving a puzzle has exactly one answer, solving by named human steps instead of blind guessing, making generated puzzles hit a chosen difficulty, and spotting two puzzles that are the same under rotation, mirroring or renaming of digits. The product needs a puzzle file format, a fast solver, a step-by-step solver, uniqueness checks, a generator, a grader, three puzzle families with variants, book assembly, and quality reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Puzzle definition format** (add) | I need a way to write puzzles down. Start with the classic digit-placement grid, nine by nine with each row, column and three-by-three box holding 1 to 9 once: define a text file format with the givens and some details like title and author, read a few sample puzzles you make, and print them as a neat grid. | Each printed grid shows 9 rows and 9 columns with box dividers, and the givens and details match the file in a test. | Five generated nine by nine puzzle files with 24 to 36 givens each, a title and an author field of invented names. | See S1 | None new |
| 2 | **Solver for the digit-placement family** (add) | Solve them. Write a solver that fills in any valid puzzle of the classic kind and prints the finished grid, the time taken and the number of guesses it had to make. | Each finished grid has every row, column and box holding 1 to 9 once and keeps all givens, and the output prints a time and a guess count per puzzle. | Twenty generated valid classic puzzles with 22 to 30 givens. | See S2 | None new |
| 3 | **Human-style solving steps** (add) | Readers do not guess; they reason. Add a solver that uses named steps a person would use, starting with a cell that has only one possible digit and a digit that has only one possible place in a row, column or box, and print each step in plain words. | Each puzzle prints a list of steps in plain words, every step places a digit that matches the fast solver's answer, and all ten end fully solved. | Ten generated easy puzzles that can be finished by single-candidate and single-place steps alone. | See S3 | None new |
| 4 | **Uniqueness checking** (add) | A puzzle with two answers is a printing disaster. Check that a puzzle has exactly one answer, and when it has more, show two of them and the cells where they differ. | The 8 are reported as having exactly one answer, and each of the 4 prints two full valid grids and the cells where they differ. | Twelve generated puzzles: 8 with one answer and 4 with a given removed so they have several. | See S4 | None new |
| 5 | **Generator** (add) | Now make new puzzles. Build a full valid grid at random, remove givens while the answer stays unique, and give me 50 fresh puzzles, each with a seed number so I can make the same one again. | The output holds 50 puzzles that each have exactly one answer, and running one seed again gives the same puzzle character for character. | Fifty seed numbers, 1 to 50, as the only input. | See S5 | None new |
| 6 | **Difficulty grading** (add) | Readers expect easy, medium, hard and fiendish to mean something. Grade a puzzle by which human-style steps it needs and how many times, give a score and a band, and print the reasoning. | Each puzzle prints a score, a band and the step counts behind it, and the average score rises across the four groups in order. | Forty generated puzzles: 10 needing only single steps, 10 needing pairs, 10 needing line-and-box steps and 10 needing harder patterns. | See S6 | None new |
| 7 | **Second and third puzzle families** (add) | One kind of puzzle is not a magazine. Add a cage-sum family, where groups of cells must add up to a printed total with no repeats, and an inequality family, where signs between neighbouring cells say which is larger; each needs its file format, solver and checker. | Each puzzle reads from its file and solves to a grid the family's checker accepts, with every cage total and every sign satisfied. | Six generated puzzles: three cage-sum grids of six by six with 14 to 18 cages, and three inequality grids of five by five with 12 to 20 signs. | See S7 | None new |
| 8 | **Variant rules** (add) | Editors love a twist. Add optional extra rules for the digit-placement family: the two long diagonals must also hold each digit once, and cells a chess knight's move apart must differ; solver, generator and grader should all respect them. | Every solved grid passes a checker for its extra rule, every generated puzzle is unique under it, and the grader prints a band for each. | Ten generated nine by nine puzzles: 5 with the diagonal rule and 5 with the knight's-move rule. | See S8 | None new |
| 9 | **Puzzle book assembly to text** (add) | Put an issue together. Take a plan such as 20 easy, 20 medium, 15 hard and 5 fiendish across the families, generate them, and lay out a text book with numbered puzzles, a set number per page, and the answers in a section at the back. | The text book has 60 numbered puzzles at the set number per page and 60 answers at the back, and each answer solves its puzzle. | A book plan of 20 easy, 20 medium, 15 hard and 5 fiendish puzzles across three families, with a seed number. | See S9 | None new |
| 10 | **Quality and duplication reports** (add) | I must never print the same puzzle twice. Give each puzzle a fingerprint that stays the same when the grid is turned, mirrored, has its rows or columns swapped within bands, or has its digits renamed, and check a stock of 5000 puzzles for repeats. | The check reports exactly the 40 planted repeats, each paired with its original, and no other pairs. | A generated stock of 5,000 puzzles with 40 planted repeats made by turning, mirroring, swapping rows within bands or renaming digits. | See S10 | None new |

## Session plans

### S1 — Puzzle definition format (add)

**Turn-1 intent:** I need a way to write puzzles down. Start with the classic digit-placement grid, nine by nine with each row, column and three-by-three box holding 1 to 9 once: define a text file format with the givens and some details like title and author, read a few sample puzzles you make, and print them as a neat grid.

**Fixtures:** Five generated nine by nine puzzle files with 24 to 36 givens each, a title and an author field of invented names.

**Hidden checks:** Each printed grid shows 9 rows and 9 columns with box dividers, and the givens and details match the file in a test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check a puzzle on reading: wrong size, bad characters, the same digit twice in a row, column or box, each reported with its row and column. | Four planted bad files, one with 8 rows, one with a letter, and two with a repeated digit, each give an error with row and column. |
| If the printed grid does not match the file | Make reading and writing exact so a saved puzzle reads back identical, with a check. | A check saves each puzzle and reads it again, and the files are identical. |
| Once the read checks work | Allow other sizes such as four by four, six by six with two-by-three boxes, and sixteen by sixteen with letters after 9. | Generated four by four, six by six and sixteen by sixteen puzzles read and print with the right box shapes, with letters A to G used after 9. |
| Once other sizes read | Read a compact one-line form and a file holding many puzzles, and convert between the forms. | A generated file of 100 puzzles converts to one-line form and back with identical content. |
| If a file of 10000 one-line puzzles is slow to read and check | Speed it up and print the time. | The output prints the time to read and check 10,000 one-line puzzles before and after. |
| Once big files read quickly | Let the file describe the regions freely, so boxes can be irregular shapes, and check each region has the right number of cells. | A puzzle with 9 irregular regions of 9 cells reads cleanly, and one with regions of 8 and 10 cells is rejected naming both. |

### S2 — Solver for the digit-placement family (add)

**Turn-1 intent:** Solve them. Write a solver that fills in any valid puzzle of the classic kind and prints the finished grid, the time taken and the number of guesses it had to make.

**Fixtures:** Twenty generated valid classic puzzles with 22 to 30 givens.

**Hidden checks:** Each finished grid has every row, column and box holding 1 to 9 once and keeps all givens, and the output prints a time and a guess count per puzzle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Before guessing, narrow down the possible digits in each cell from the rules, and always guess on the cell with the fewest choices; show the drop in guesses. | The output prints guess counts before and after for the 20 puzzles, with the total lower after. |
| If some hard puzzle takes more than a second | Find out where the time goes and speed up the solver, and print before and after for a set of 500 puzzles. | The output prints before and after times for a generated set of 500 puzzles, with the slowest under a second. |
| Once guessing is rare | Say clearly when a puzzle has no answer, and point to a cell or region that shows why. | A puzzle made unsolvable by one changed given is reported as having no answer, naming a cell or region with no possible digit. |
| Once dead puzzles are explained | Solve the other sizes and the irregular-region puzzles with the same solver. | Generated four by four, six by six and irregular-region puzzles solve to grids that pass the rule check. |
| If a sixteen by sixteen puzzle is very slow | Use a tighter way to hold the possible digits and print the time. | The output prints the solve time for 5 generated sixteen by sixteen puzzles before and after. |
| Once large grids solve | Add a checker that takes a filled grid from a reader and reports whether it is right, and if not, the first cells that break a rule. | A correct filled grid is reported right, and one with 2 swapped digits is reported wrong with the first rule-breaking cells named. |

### S3 — Human-style solving steps (add)

**Turn-1 intent:** Readers do not guess; they reason. Add a solver that uses named steps a person would use, starting with a cell that has only one possible digit and a digit that has only one possible place in a row, column or box, and print each step in plain words.

**Fixtures:** Ten generated easy puzzles that can be finished by single-candidate and single-place steps alone.

**Hidden checks:** Each puzzle prints a list of steps in plain words, every step places a digit that matches the fast solver's answer, and all ten end fully solved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add steps for pairs and triples: two cells in a region that can only hold the same two digits, so those digits leave the other cells, and the hidden form of the same idea. | A puzzle built to need a pair is solved with a pair step in the printed list, and each removed digit is absent from the true answer for its cell. |
| If the step solver gets stuck on a puzzle the fast solver finishes | Report where it stopped, with the possible digits left in every cell. | For a hard generated puzzle the output says where it stopped and prints 81 cells of remaining digits, each still containing the true answer. |
| Once pairs and triples work | Add steps where a digit confined to one line within a box clears the rest of that line, and the reverse. | A puzzle built to need the line-in-box step shows that step in the list, and it finishes. |
| Once the line-and-box steps work | Add harder patterns: a digit limited to two places in each of two rows lining up in the same columns, and the three-row form. | Puzzles built around the two-row and three-row patterns show those named steps, and no removed digit is part of the true answer. |
| If the explanations are hard to follow | Word each step so it names the cells, the digits and the reason, and add a hint command that gives only the next step for a part-solved grid. | Every printed step holds cell names, digits and a reason word, and the hint command prints exactly one step for a part-solved grid. |
| Once hints work | Add short chains of if-this-then-that reasoning as the last resort, with the chain printed link by link. | A puzzle needing a chain prints the chain link by link, and the cell it settles matches the fast solver's answer. |

### S4 — Uniqueness checking (add)

**Turn-1 intent:** A puzzle with two answers is a printing disaster. Check that a puzzle has exactly one answer, and when it has more, show two of them and the cells where they differ.

**Fixtures:** Twelve generated puzzles: 8 with one answer and 4 with a given removed so they have several.

**Hidden checks:** The 8 are reported as having exactly one answer, and each of the 4 prints two full valid grids and the cells where they differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Count answers up to a limit I choose, and stop early once the limit is reached. | With a limit of 5 a puzzle with many answers reports 5 and stops, and a puzzle with exactly 2 reports 2. |
| If checking a puzzle with very few givens takes too long | Speed up the counting and report the time for 1000 puzzles. | The output prints the time to check 1000 generated puzzles with 17 to 20 givens, before and after. |
| Once counting is quick | Find givens that are not needed: those that can be removed with the answer still unique. | For a puzzle with 2 added spare givens the output lists them as removable, and removing each one alone leaves one answer. |
| Once the spare givens are found | For a puzzle with several answers, suggest the fewest extra givens that make it unique. | The suggested extra givens make the puzzle unique when added, and on a 2-answer puzzle the suggestion is a single cell. |
| If a puzzle is unique but cannot be finished by the human-style steps | Flag it as needing guesswork, and say at which point. | A unique puzzle built to need guessing is flagged with the step number where the human-style steps ran out. |
| Once guesswork puzzles are flagged | Check a whole file of puzzles and write a report listing each as unique, multiple, none or needs guessing. | The report for a generated file of 200 puzzles lists each as unique, multiple, none or needs guessing, with totals matching the planted mix. |

### S5 — Generator (add)

**Turn-1 intent:** Now make new puzzles. Build a full valid grid at random, remove givens while the answer stays unique, and give me 50 fresh puzzles, each with a seed number so I can make the same one again.

**Fixtures:** Fifty seed numbers, 1 to 50, as the only input.

**Hidden checks:** The output holds 50 puzzles that each have exactly one answer, and running one seed again gives the same puzzle character for character.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make the givens pattern symmetric, with a choice of half-turn, mirror or none. | Each puzzle's givens pattern is unchanged by a half-turn or a mirror flip as chosen, in a test over 20 puzzles. |
| If the full grids all look alike | Show a measure of how varied they are across 1000 grids, and fix any bias. | The output prints a variety measure over 1000 full grids, such as how often each digit lands in each cell, with every count near one ninth. |
| Once symmetric puzzles come out | Let me ask for a number of givens, and get as close as possible while staying unique. | Asking for 28 givens gives puzzles with 28 or within 2 of it, each still unique. |
| Once the givens count can be chosen | Let me supply a pattern of where the givens go, such as a shape for a themed issue, and fill it if possible or explain if not. | A supplied heart-shaped pattern of 30 cells gives a unique puzzle with givens only in those cells, and a 10-cell pattern gets an explanation. |
| If making 1000 puzzles takes more than a few minutes | Speed it up and print the rate per second. | The output prints puzzles per second for 1000 puzzles, with total time under a few minutes. |
| Once generation is quick | Generate for the other sizes and the irregular regions, including making the region shapes at random. | Generated six by six, sixteen by sixteen and random-region puzzles each pass the uniqueness check, and every random region has the right cell count. |

### S6 — Difficulty grading (add)

**Turn-1 intent:** Readers expect easy, medium, hard and fiendish to mean something. Grade a puzzle by which human-style steps it needs and how many times, give a score and a band, and print the reasoning.

**Fixtures:** Forty generated puzzles: 10 needing only single steps, 10 needing pairs, 10 needing line-and-box steps and 10 needing harder patterns.

**Hidden checks:** Each puzzle prints a score, a band and the step counts behind it, and the average score rises across the four groups in order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Take into account how many openings there are at each stage: a puzzle with only one possible next move is harder than one with many. | Two puzzles needing the same steps, one with a single possible next move at some stage, get different scores with the narrow one higher. |
| If two puzzles that need the same steps get very different scores | Explain the difference in the output or fix the scoring. | The output shows the score parts for two same-step puzzles side by side so the difference adds up. |
| Once the count of openings is in the score | Let the weights and band limits live in a settings file I can adjust, and show how 500 puzzles spread across the bands. | The printed spread of 500 puzzles across bands sums to 500, and it shifts when a band limit in the settings file is changed. |
| Once the bands can be adjusted | Have the generator aim for a band: keep making and adjusting until the puzzle grades as asked, and report how many tries it took. | Asking for each band gives a puzzle the grader places in that band, with the number of tries printed. |
| If fiendish puzzles take very long to produce | Find a smarter way, such as starting from hard puzzles and altering them, and print the rate. | The output prints fiendish puzzles per minute before and after, higher after. |
| Once every band can be produced on demand | Check the grader against itself: a puzzle turned, mirrored or with digits renamed must get the same grade, over 200 puzzles. | A check over 200 puzzles, each turned, mirrored and with digits renamed, reports the same grade for every changed copy. |

### S7 — Second and third puzzle families (add)

**Turn-1 intent:** One kind of puzzle is not a magazine. Add a cage-sum family, where groups of cells must add up to a printed total with no repeats, and an inequality family, where signs between neighbouring cells say which is larger; each needs its file format, solver and checker.

**Fixtures:** Six generated puzzles: three cage-sum grids of six by six with 14 to 18 cages, and three inequality grids of five by five with 12 to 20 signs.

**Hidden checks:** Each puzzle reads from its file and solves to a grid the family's checker accepts, with every cage total and every sign satisfied.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add human-style steps for both: the possible digit sets for a cage total, and chains of larger-than signs that force high or low digits. | Step lists for both families include a cage digit-set step and a sign-chain step, and every placed digit matches the solver's answer. |
| If either family solves much more slowly than the first | Narrow the choices harder using the totals and signs, and print the times. | The output prints solve times for both families before and after, on 50 generated puzzles each. |
| Once both have step solvers | Add generators for both families with unique answers, including drawing the cages at random with sensible sizes. | Twenty generated puzzles per family each have exactly one answer, and cage sizes fall between 1 and 5 cells. |
| Once both families generate | Grade them with the same score scale, so that medium means about the same effort in every family. | Graded sets of 100 per family print the band spread and the average steps per band, with the medium averages within a stated range of each other. |
| If the cage puzzle format is awkward to write by hand | Offer a simpler way to mark cages and report errors like a cell in two cages or in none. | The simpler cage marking reads to the same puzzle as the long form, and files with a cell in two cages or in none report that cell. |
| Once cage files are easy to write | Restructure so that a new family only needs its rules described once, and prove it by adding a small fourth family with a shading rule. | A fourth shading-rule family is added with a rules file and no change to the solver core, and 5 of its generated puzzles solve and check. |

### S8 — Variant rules (add)

**Turn-1 intent:** Editors love a twist. Add optional extra rules for the digit-placement family: the two long diagonals must also hold each digit once, and cells a chess knight's move apart must differ; solver, generator and grader should all respect them.

**Fixtures:** Ten generated nine by nine puzzles: 5 with the diagonal rule and 5 with the knight's-move rule.

**Hidden checks:** Every solved grid passes a checker for its extra rule, every generated puzzle is unique under it, and the grader prints a band for each.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add an odd-even variant where marked cells must be odd or even, and a variant where neighbouring cells may not hold consecutive digits. | Solved odd-even puzzles have the right kind of digit in each marked cell, and no neighbouring cells in the other variant differ by exactly 1. |
| If a variant makes the generator fail to find puzzles | Report why and how often, and adjust its approach. | The output prints how many generation tries failed and why, and the adjusted generator returns 20 puzzles. |
| Once four variants work | Let variants be combined freely in one puzzle, and reject combinations that cannot have any answer. | A puzzle with three variants combined solves and passes all three checkers, and a combination with no possible answer is rejected with a message. |
| Once variants combine | Add a twin-grid puzzle where two grids overlap in one box and must be solved together. | A twin-grid puzzle solves to two grids that agree in all 9 cells of the overlapping box and each pass the normal rules. |
| If the step explanations ignore the extra rules | Add named steps for each variant so the hints make sense. | Step lists for variant puzzles include steps named for the diagonal and knight's-move rules. |
| Once variant steps are explained | Add a variant with extra shaded regions that must also hold each digit once, with the regions given in the file. | A file with 4 extra shaded regions reads, and the solved grid has each digit once in each shaded region. |

### S9 — Puzzle book assembly to text (add)

**Turn-1 intent:** Put an issue together. Take a plan such as 20 easy, 20 medium, 15 hard and 5 fiendish across the families, generate them, and lay out a text book with numbered puzzles, a set number per page, and the answers in a section at the back.

**Fixtures:** A book plan of 20 easy, 20 medium, 15 hard and 5 fiendish puzzles across three families, with a seed number.

**Hidden checks:** The text book has 60 numbered puzzles at the set number per page and 60 answers at the back, and each answer solves its puzzle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Draw the grids with box lines made of text characters, thicker lines for regions, cage totals in corners and inequality signs between cells, at a fixed page width. | A check finds every line of the book at or under the page width, and cage totals and inequality signs appear in the drawn grids at the right cells in 5 sampled puzzles. |
| If any grid is wider than the page or columns do not line up | Fix the layout and add a check on every line's width. | The line-width check reports zero lines over the page width and every row of a grid the same length. |
| Once every grid fits the page | Add a hints section between puzzles and answers, giving the first two steps for each puzzle in words. | The hints section has 60 entries of two steps each, and each first step is valid for its puzzle. |
| Once the hints section exists | Order the puzzles so difficulty rises through the book and families alternate, and add a contents page with page numbers. | Puzzle grades never fall from one puzzle to the next, no three in a row share a family, and the contents page numbers match the pages the sections start on. |
| If building a 200-puzzle book takes too long | Keep a stock file of ready-graded puzzles and draw from it, topping it up in the background of the same command. | A 200-puzzle book built from stock prints its build time, and the stock file count afterward is no lower than before. |
| Once books build from stock | Save the whole book plan and seeds in a file so the same issue can be rebuilt exactly, and one puzzle can be swapped without changing the rest. | Rebuilding from the saved plan gives an identical book file, and swapping puzzle 17 changes only that puzzle, its hint and its answer. |

### S10 — Quality and duplication reports (add)

**Turn-1 intent:** I must never print the same puzzle twice. Give each puzzle a fingerprint that stays the same when the grid is turned, mirrored, has its rows or columns swapped within bands, or has its digits renamed, and check a stock of 5000 puzzles for repeats.

**Fixtures:** A generated stock of 5,000 puzzles with 40 planted repeats made by turning, mirroring, swapping rows within bands or renaming digits.

**Hidden checks:** The check reports exactly the 40 planted repeats, each paired with its original, and no other pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep a history file of everything already published and refuse to put a repeat in a new book. | A book plan that includes a puzzle listed in the history file is refused, naming that puzzle and where it was published. |
| If fingerprinting 5000 puzzles is slow | Speed it up and print the time for each puzzle. | The output prints the time per puzzle before and after, with the same 40 repeats found. |
| Once history is kept | Find near-repeats too: puzzles with the same answer grid and different givens, or with only a few givens changed. | Planted near-repeats, 10 with the same answer grid and 10 with 2 givens changed, are all listed with their kind. |
| Once near-repeats are found | Write a quality report for a book: each puzzle's uniqueness, grade, givens count, symmetry and steps needed, with anything odd flagged. | The quality report has one row per puzzle with uniqueness, grade, givens count, symmetry and steps, and flags a planted non-unique puzzle. |
| If the report finds puzzles whose grade does not match their section | Offer to replace them from stock and show what was swapped. | For a book with 3 puzzles planted in the wrong section the output shows 3 swaps, and the next report finds no mismatch. |
| Once mismatches can be replaced | Add a final sign-off command that runs every check on a book file and prints a single pass or a list of reasons it is not ready for print. | The sign-off command prints a single pass for a clean book, and a list of reasons for a book with a repeat and a wide line. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
