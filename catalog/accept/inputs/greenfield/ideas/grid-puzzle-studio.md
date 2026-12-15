# grid-puzzle-studio — Grid puzzle studio

## Persona

Puzzle magazine editor who tests on realistic batches of puzzles and reports what came back, including any errors.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests/ folder for unittest. src/main.py is the entry point of the gridsmith command, and its first smoke check prints the project name and a built-in four by four puzzle drawn with its box dividers and its count of givens. Use only the Python standard library, with no network access. Generated puzzles, stock files and books go in scratch/, which is not kept in the repository.

## Product thinking

I edit a puzzle magazine and I need a steady supply of number and logic grid puzzles that are fair, graded and never repeated. I want one tool that makes puzzles, solves them the way a person would, tells me how hard they are, and lays out a whole issue as text. The hard parts are proving a puzzle has exactly one answer, solving by named human steps instead of blind guessing, making generated puzzles hit a chosen difficulty, and spotting two puzzles that are the same under rotation, mirroring or renaming of digits. The product needs a puzzle file format, a fast solver, a step-by-step solver, uniqueness checks, a generator, a grader, three puzzle families with variants, book assembly, and quality reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Puzzle definition format** (add) | gridsmith will be a grid puzzle studio in Python: one tool that makes number and logic grid puzzles, solves them the way a person would, grades how hard they are and lays them out as text. First I need a way to write puzzles down. Start with the classic digit-placement grid, nine by nine with each row, column and three-by-three box holding 1 to 9 once: define a text file format with the givens and some details like title and author, read a few sample puzzles you make, and print them as a neat grid. | Each printed grid shows 9 rows and 9 columns with box dividers, and the givens and details match the file in a test. | Five generated nine by nine puzzle files with 24 to 36 givens each, a title and an author field of invented names. | See S1 | None new |
| 2 | **Fast solver and uniqueness checking** (add) | Solve them. Write a solver that fills in any valid puzzle of the classic kind and prints the finished grid, the time taken and the number of guesses it had to make. A puzzle with two answers is a printing disaster, so also check that a puzzle has exactly one answer, and when it has more, show two of them and the cells where they differ. | Each finished grid has every row, column and box holding 1 to 9 once and keeps all givens, and the output prints a time and a guess count per puzzle. The 8 are reported as having exactly one answer, and each of the 4 prints two full valid grids and the cells where they differ. | Twenty generated valid classic puzzles with 22 to 30 givens. Plus twelve generated puzzles for the answer count: 8 with one answer and 4 with a given removed so they have several. | See S2 | None new |
| 3 | **Human-style solving steps** (add) | Readers do not guess; they reason. Add a solver that uses named steps a person would use, starting with a cell that has only one possible digit and a digit that has only one possible place in a row, column or box, and print each step in plain words. | Each puzzle prints a list of steps in plain words, every step places a digit that matches the fast solver's answer, and all ten end fully solved. | Ten generated easy puzzles that can be finished by single-candidate and single-place steps alone. | See S3 | None new |
| 4 | **Generator and difficulty grading** (add) | Now make new puzzles. Build a full valid grid at random, remove givens while the answer stays unique, and give me 50 fresh puzzles, each with a seed number so I can make the same one again. Then grade them: readers expect easy, medium, hard and fiendish to mean something, so grade a puzzle by which human-style steps it needs and how many times, give a score and a band, and print the reasoning. | The output holds 50 puzzles that each have exactly one answer, and running one seed again gives the same puzzle character for character. Each of the forty graded puzzles prints a score, a band and the step counts behind it, and the average score rises across the four groups in order. | Fifty seed numbers, 1 to 50, as the only input to the generator. Plus forty generated puzzles for grading: 10 needing only single steps, 10 needing pairs, 10 needing line-and-box steps and 10 needing harder patterns. | See S4 | None new |
| 5 | **Hardening round on files, solvers and the generator** (reliability) | Before more kinds of puzzle go in, go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Start with puzzle files: every way a file can be malformed, in the full form, the one-line form and the many-puzzle form, with odd sizes, irregular regions that do not cover the grid, stray characters, blank lines, cut-off endings and odd line endings. Each must give a clear message with the line or the row and column, never a crash and never a puzzle quietly read wrong. Tell me what you found. | Every malformed file gives a message naming the line or the row and column with no crash, the output lists each fault found next to the test added for it, and the sample puzzles still read and save back identical. | A generated folder in scratch/ of at least 80 malformed puzzle files from a fixed seed, across the three file forms and all grid sizes, each broken in one named way with the message expected. | See S5 | None new |
| 6 | **Tidy-up so the rules are described once** (refactor) | The rules of the classic grid, each row, column and box holds every digit once, are now written out separately in the reader, the fast solver, the step solver, the answer counter, the generator and the grader, and the other sizes and irregular regions were bolted onto each of them. Next I want new puzzle families and extra rules, and I do not want to teach six places about each one. Tidy it so a puzzle carries a description of its regions and rules, and every part works from that description. Nothing may change in what comes out: save the outputs for a fixed set of puzzles and seeds first, then show the whole test suite passes and the same commands print identical output. Bring the notes on how the program is organised up to date. | The whole test suite passes, the solved grids, answer counts, step lists, grades and seeded puzzles are byte-identical before and after, and the output shows the row, column and box rule written in one place. | A fixed set saved in scratch/ before the tidy-up starts: 200 puzzles of all sizes and region shapes with their solved grids, answer counts, step lists and grades, and the puzzles generated from seeds 1 to 50. | See S6 | None new |
| 7 | **More puzzle families and variant rules** (add) | One kind of puzzle is not a magazine. Add a cage-sum family, where groups of cells must add up to a printed total with no repeats, and an inequality family, where signs between neighbouring cells say which is larger; each needs its file format, solver and checker. Then add optional extra rules for the digit-placement family: the two long diagonals must also hold each digit once, and cells a chess knight's move apart must differ; solver, generator and grader should all respect them. | Each cage-sum and inequality puzzle reads from its file and solves to a grid the family's checker accepts, with every cage total and every sign satisfied. Every solved variant grid passes a checker for its extra rule, every generated variant puzzle is unique under it, and the grader prints a band for each. | Six generated puzzles: three cage-sum grids of six by six with 14 to 18 cages, and three inequality grids of five by five with 12 to 20 signs. Plus ten generated nine by nine puzzles: 5 with the diagonal rule and 5 with the knight's-move rule. | See S7 | None new |
| 8 | **Puzzle book assembly to text** (add) | Put an issue together. Take a plan such as 20 easy, 20 medium, 15 hard and 5 fiendish across the families, generate them, and lay out a text book with numbered puzzles, a set number per page, and the answers in a section at the back. | The text book has 60 numbered puzzles at the set number per page and 60 answers at the back, and each answer solves its puzzle. | A book plan of 20 easy, 20 medium, 15 hard and 5 fiendish puzzles across three families, with a seed number. | See S8 | None new |
| 9 | **Speed pass on making and grading puzzles** (optimise) | Filling an issue means making and grading thousands of puzzles, so measure where the time goes before changing anything. Time generating 1,000 classic puzzles, 200 of each other family, 20 sixteen by sixteen grids and a full 200-puzzle book, and break each down: building the full grid, removing givens, counting answers, running the steps, grading and layout. Tell me which parts cost the most, speed up the worst, and report before and after numbers with the same seeds giving the same puzzles. | The output prints time by part before and after for each run, the totals after are lower, and every seed gives the same puzzle, grade and book text character for character as before. | Seed numbers 1 to 1,000 for the classic family, 1 to 200 for each other family and 1 to 20 for sixteen by sixteen grids, plus a 200-puzzle book plan with a seed; all output written to scratch/. | See S9 | None new |
| 10 | **Quality and duplication reports** (add) | I must never print the same puzzle twice. Give each puzzle a fingerprint that stays the same when the grid is turned, mirrored, has its rows or columns swapped within bands, or has its digits renamed, and check a stock of 5000 puzzles for repeats. | The check reports exactly the 40 planted repeats, each paired with its original, and no other pairs. | A generated stock of 5,000 puzzles with 40 planted repeats made by turning, mirroring, swapping rows within bands or renaming digits. | See S10 | None new |

## Session plans

### S1 — Puzzle definition format (add)

**Turn-1 intent:** gridsmith will be a grid puzzle studio in Python: one tool that makes number and logic grid puzzles, solves them the way a person would, grades how hard they are and lays them out as text. First I need a way to write puzzles down. Start with the classic digit-placement grid, nine by nine with each row, column and three-by-three box holding 1 to 9 once: define a text file format with the givens and some details like title and author, read a few sample puzzles you make, and print them as a neat grid.

**Fixtures:** Five generated nine by nine puzzle files with 24 to 36 givens each, a title and an author field of invented names.

**Hidden checks:** Each printed grid shows 9 rows and 9 columns with box dividers, and the givens and details match the file in a test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check a puzzle on reading: wrong size, bad characters, the same digit twice in a row, column or box, each reported with its row and column. | Four planted bad files, one with 8 rows, one with a letter, and two with a repeated digit, each give an error with row and column. |
| Where the printed grid does not match the file | Make reading and writing exact so a saved puzzle reads back identical, with a check. | A check saves each puzzle and reads it again, and the files are identical. |
| With the read checks working | Allow other sizes such as four by four, six by six with two-by-three boxes, and sixteen by sixteen with letters after 9. | Generated four by four, six by six and sixteen by sixteen puzzles read and print with the right box shapes, with letters A to G used after 9. |
| Now that other sizes read | Read a compact one-line form and a file holding many puzzles, and convert between the forms. | A generated file of 100 puzzles converts to one-line form and back with identical content. |
| Should a file of 10000 one-line puzzles be slow to read and check | Speed it up and print the time. | The output prints the time to read and check 10,000 one-line puzzles before and after. |
| As soon as big files read quickly | Let the file describe the regions freely, so boxes can be irregular shapes, and check each region has the right number of cells. | A puzzle with 9 irregular regions of 9 cells reads cleanly, and one with regions of 8 and 10 cells is rejected naming both. |

### S2 — Fast solver and uniqueness checking (add)

**Turn-1 intent:** Solve them. Write a solver that fills in any valid puzzle of the classic kind and prints the finished grid, the time taken and the number of guesses it had to make. A puzzle with two answers is a printing disaster, so also check that a puzzle has exactly one answer, and when it has more, show two of them and the cells where they differ.

**Fixtures:** Twenty generated valid classic puzzles with 22 to 30 givens. Plus twelve generated puzzles for the answer count: 8 with one answer and 4 with a given removed so they have several.

**Hidden checks:** Each finished grid has every row, column and box holding 1 to 9 once and keeps all givens, and the output prints a time and a guess count per puzzle. The 8 are reported as having exactly one answer, and each of the 4 prints two full valid grids and the cells where they differ.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Before guessing, narrow down the possible digits in each cell from the rules, and always guess on the cell with the fewest choices; show the drop in guesses. | The output prints guess counts before and after for the 20 puzzles, with the total lower after. |
| With guessing made rare | Say clearly when a puzzle has no answer, and point to a cell or region that shows why. | A puzzle made unsolvable by one changed given is reported as having no answer, naming a cell or region with no possible digit. |
| Having explained dead puzzles | Solve the other sizes and the irregular-region puzzles with the same solver. | Generated four by four, six by six and irregular-region puzzles solve to grids that pass the rule check. |
| Next, for counting answers | Count answers up to a limit I choose, and stop early once the limit is reached. | With a limit of 5 a puzzle with many answers reports 5 and stops, and a puzzle with exactly 2 reports 2. |
| As soon as counting stops at the limit | Find givens that are not needed: those that can be removed with the answer still unique. | For a puzzle with 2 added spare givens the output lists them as removable, and removing each one alone leaves one answer. |
| Now that spare givens are found | For a puzzle with several answers, suggest the fewest extra givens that make it unique. | The suggested extra givens make the puzzle unique when added, and on a 2-answer puzzle the suggestion is a single cell. |

### S3 — Human-style solving steps (add)

**Turn-1 intent:** Readers do not guess; they reason. Add a solver that uses named steps a person would use, starting with a cell that has only one possible digit and a digit that has only one possible place in a row, column or box, and print each step in plain words.

**Fixtures:** Ten generated easy puzzles that can be finished by single-candidate and single-place steps alone.

**Hidden checks:** Each puzzle prints a list of steps in plain words, every step places a digit that matches the fast solver's answer, and all ten end fully solved.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Add steps for pairs and triples: two cells in a region that can only hold the same two digits, so those digits leave the other cells, and the hidden form of the same idea. | A puzzle built to need a pair is solved with a pair step in the printed list, and each removed digit is absent from the true answer for its cell. |
| Whenever the step solver gets stuck on a puzzle the fast solver finishes | Report where it stopped, with the possible digits left in every cell. | For a hard generated puzzle the output says where it stopped and prints 81 cells of remaining digits, each still containing the true answer. |
| With pairs and triples working | Add steps where a digit confined to one line within a box clears the rest of that line, and the reverse. | A puzzle built to need the line-in-box step shows that step in the list, and it finishes. |
| Following the line-and-box steps | Add harder patterns: a digit limited to two places in each of two rows lining up in the same columns, and the three-row form. | Puzzles built around the two-row and three-row patterns show those named steps, and no removed digit is part of the true answer. |
| Unless every explanation already names the cells, the digits and the reason | Word each step so it names the cells, the digits and the reason, and add a hint command that gives only the next step for a part-solved grid. | Every printed step holds cell names, digits and a reason word, and the hint command prints exactly one step for a part-solved grid. |
| Now that hints work | Add short chains of if-this-then-that reasoning as the last resort, with the chain printed link by link. | A puzzle needing a chain prints the chain link by link, and the cell it settles matches the fast solver's answer. |

### S4 — Generator and difficulty grading (add)

**Turn-1 intent:** Now make new puzzles. Build a full valid grid at random, remove givens while the answer stays unique, and give me 50 fresh puzzles, each with a seed number so I can make the same one again. Then grade them: readers expect easy, medium, hard and fiendish to mean something, so grade a puzzle by which human-style steps it needs and how many times, give a score and a band, and print the reasoning.

**Fixtures:** Fifty seed numbers, 1 to 50, as the only input to the generator. Plus forty generated puzzles for grading: 10 needing only single steps, 10 needing pairs, 10 needing line-and-box steps and 10 needing harder patterns.

**Hidden checks:** The output holds 50 puzzles that each have exactly one answer, and running one seed again gives the same puzzle character for character. Each of the forty graded puzzles prints a score, a band and the step counts behind it, and the average score rises across the four groups in order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make the givens pattern symmetric, with a choice of half-turn, mirror or none. | Each puzzle's givens pattern is unchanged by a half-turn or a mirror flip as chosen, in a test over 20 puzzles. |
| With symmetric puzzles coming out | Let me ask for a number of givens, and get as close as possible while staying unique. | Asking for 28 givens gives puzzles with 28 or within 2 of it, each still unique. |
| For a puzzle that is unique but cannot be finished by the human-style steps | Flag it as needing guesswork, and say at which point. | A unique puzzle built to need guessing is flagged with the step number where the human-style steps ran out. |
| Next, on the grading side | Take into account how many openings there are at each stage: a puzzle with only one possible next move is harder than one with many. | Two puzzles needing the same steps, one with a single possible next move at some stage, get different scores with the narrow one higher. |
| Now that the count of openings is in the score | Let the weights and band limits live in a settings file I can adjust, and show how 500 puzzles spread across the bands. | The printed spread of 500 puzzles across bands sums to 500, and it shifts when a band limit in the settings file is changed. |
| Provided the bands can be adjusted | Have the generator aim for a band: keep making and adjusting until the puzzle grades as asked, and report how many tries it took. | Asking for each band gives a puzzle the grader places in that band, with the number of tries printed. |

### S5 — Hardening round on files, solvers and the generator (reliability)

**Turn-1 intent:** Before more kinds of puzzle go in, go looking for faults yourself in what exists and fix what you find, each with a test that would have caught it. Start with puzzle files: every way a file can be malformed, in the full form, the one-line form and the many-puzzle form, with odd sizes, irregular regions that do not cover the grid, stray characters, blank lines, cut-off endings and odd line endings. Each must give a clear message with the line or the row and column, never a crash and never a puzzle quietly read wrong. Tell me what you found.

**Fixtures:** A generated folder in scratch/ of at least 80 malformed puzzle files from a fixed seed, across the three file forms and all grid sizes, each broken in one named way with the message expected.

**Hidden checks:** Every malformed file gives a message naming the line or the row and column with no crash, the output lists each fault found next to the test added for it, and the sample puzzles still read and save back identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the file reading holds up | Check the fast solver and the answer counter against an independent way of getting the same result. Write a second, very plain solver in the tests that shares no code with the real one and simply tries every digit, and compare answers and answer counts on small and well-filled puzzles, including ones with no answer, two answers and many. | On 300 generated puzzles, four by four, six by six and well-filled nine by nine, the solved grids and answer counts equal the plain test solver's, and any puzzle that differed before the fixes is kept as a test. |
| Next, for the step solver | Run every named step over a couple of thousand generated puzzles and check each one against the true answer: no step may place a wrong digit or remove the right one, and wherever the steps run out the digits left in every cell must still include the truth. | Over 2,000 generated puzzles the check reports zero steps that place a wrong digit or remove the true one, and the output names the steps that failed before the fixes. |
| Whenever the same seed could give two different puzzles | Look for anything that could make a seed give a different puzzle from one run to the next or depending on what was generated before it, fix it, and add a check that generates the same seeds twice in a different order. | Seeds 1 to 200 generated in rising order and again in falling order in a separate run give the same 200 puzzles character for character. |
| With seeds proven repeatable | Check the grader against itself: a puzzle turned, mirrored or with digits renamed must get the same grade, over 200 puzzles. | A check over 200 puzzles, each turned, mirrored and with digits renamed, reports the same grade for every changed copy. |
| Should a save be cut off partway | Make sure a half-written puzzle file or settings file never replaces a good one: write under a temporary name and swap it in when complete. Prove it by stopping the save at several points in a test. | A test stops the save of a 100-puzzle file at 5 different points, and each time the old file is still complete and reads back, with no half-written file left under the final name. |
| For requests that cannot be met | Ask the generator for the impossible and the nearly impossible: 5 givens, 81 givens, a pattern of 10 cells, a band the settings file makes unreachable. Each must end within a stated time with a clear explanation, never run on without end. | A test of 12 such requests gets a puzzle or a clear explanation for each within the stated time, and the explanation names the request that could not be met. |

### S6 — Tidy-up so the rules are described once (refactor)

**Turn-1 intent:** The rules of the classic grid, each row, column and box holds every digit once, are now written out separately in the reader, the fast solver, the step solver, the answer counter, the generator and the grader, and the other sizes and irregular regions were bolted onto each of them. Next I want new puzzle families and extra rules, and I do not want to teach six places about each one. Tidy it so a puzzle carries a description of its regions and rules, and every part works from that description. Nothing may change in what comes out: save the outputs for a fixed set of puzzles and seeds first, then show the whole test suite passes and the same commands print identical output. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set saved in scratch/ before the tidy-up starts: 200 puzzles of all sizes and region shapes with their solved grids, answer counts, step lists and grades, and the puzzles generated from seeds 1 to 50.

**Hidden checks:** The whole test suite passes, the solved grids, answer counts, step lists, grades and seeded puzzles are byte-identical before and after, and the output shows the row, column and box rule written in one place.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical output after the first pass | Tidy the step solver next: the named steps live inside one long routine. Make each step its own piece with a name, a way to find it and a wording, kept in one ordered list that the grader weights by name. | The output lists every named step from one list, the step lists and grades for the 200 saved puzzles are byte-identical, and the test suite passes. |
| With the steps in one list | Show the shape holds: the six by six, sixteen by sixteen and irregular-region puzzles should be nothing more than different rule descriptions, with no code left that names a grid size or a box shape. | A search printed in the output finds no code naming a grid size or box shape outside the rule descriptions, and the saved outputs are byte-identical. |
| Where the fast solver and the answer counter are two copies of one search | Make them one search with a setting for how many answers to look for, and show the guess counts have not moved. | The printed guess counts and answer counts for the 200 saved puzzles are identical before and after, and one search routine serves both commands. |
| Now that every part reads the same description | The command options have grown by copying. Read the common ones, input file, output file, seed and settings file, in one place. The printed help must not change. | The printed help text and the output of every command over the saved set are identical before and after. |
| Before moving on, provided the outputs still match | Hunt for code that is no longer used and helpers that do the same job twice, remove them, and tell me how many lines went and from where. | The output lists the removed routines with line counts, the test suite passes, and the saved outputs are byte-identical. |
| Following the clean-up | Do the same for the tests: many build the same puzzles and repeat the same rule checks. Move that into shared helpers without dropping any test, and print the test count before and after. | The printed test count after is no lower than before, every test passes, and the output names the shared helpers that replaced the repeated code. |

### S7 — More puzzle families and variant rules (add)

**Turn-1 intent:** One kind of puzzle is not a magazine. Add a cage-sum family, where groups of cells must add up to a printed total with no repeats, and an inequality family, where signs between neighbouring cells say which is larger; each needs its file format, solver and checker. Then add optional extra rules for the digit-placement family: the two long diagonals must also hold each digit once, and cells a chess knight's move apart must differ; solver, generator and grader should all respect them.

**Fixtures:** Six generated puzzles: three cage-sum grids of six by six with 14 to 18 cages, and three inequality grids of five by five with 12 to 20 signs. Plus ten generated nine by nine puzzles: 5 with the diagonal rule and 5 with the knight's-move rule.

**Hidden checks:** Each cage-sum and inequality puzzle reads from its file and solves to a grid the family's checker accepts, with every cage total and every sign satisfied. Every solved variant grid passes a checker for its extra rule, every generated variant puzzle is unique under it, and the grader prints a band for each.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Add human-style steps for both: the possible digit sets for a cage total, and chains of larger-than signs that force high or low digits. | Step lists for both families include a cage digit-set step and a sign-chain step, and every placed digit matches the solver's answer. |
| With step solvers for both new families | Add generators for both families with unique answers, including drawing the cages at random with sensible sizes. | Twenty generated puzzles per family each have exactly one answer, and cage sizes fall between 1 and 5 cells. |
| As soon as both families generate | Grade them with the same score scale, so that medium means about the same effort in every family. | Graded sets of 100 per family print the band spread and the average steps per band, with the medium averages within a stated range of each other. |
| Next, for more twists | Add an odd-even variant where marked cells must be odd or even, and a variant where neighbouring cells may not hold consecutive digits. | Solved odd-even puzzles have the right kind of digit in each marked cell, and no neighbouring cells in the other variant differ by exactly 1. |
| Now that four variants work | Let variants be combined freely in one puzzle, and reject combinations that cannot have any answer. | A puzzle with three variants combined solves and passes all three checkers, and a combination with no possible answer is rejected with a message. |
| In case the step explanations ignore the extra rules | Add named steps for each variant so the hints make sense. | Step lists for variant puzzles include steps named for the diagonal and knight's-move rules. |

### S8 — Puzzle book assembly to text (add)

**Turn-1 intent:** Put an issue together. Take a plan such as 20 easy, 20 medium, 15 hard and 5 fiendish across the families, generate them, and lay out a text book with numbered puzzles, a set number per page, and the answers in a section at the back.

**Fixtures:** A book plan of 20 easy, 20 medium, 15 hard and 5 fiendish puzzles across three families, with a seed number.

**Hidden checks:** The text book has 60 numbered puzzles at the set number per page and 60 answers at the back, and each answer solves its puzzle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Draw the grids with box lines made of text characters, thicker lines for regions, cage totals in corners and inequality signs between cells, at a fixed page width. | A check finds every line of the book at or under the page width, and cage totals and inequality signs appear in the drawn grids at the right cells in 5 sampled puzzles. |
| Where any grid is wider than the page or columns do not line up | Fix the layout and add a check on every line's width. | The line-width check reports zero lines over the page width and every row of a grid the same length. |
| With every grid fitting the page | Add a hints section between puzzles and answers, giving the first two steps for each puzzle in words. | The hints section has 60 entries of two steps each, and each first step is valid for its puzzle. |
| Having added the hints section | Order the puzzles so difficulty rises through the book and families alternate, and add a contents page with page numbers. | Puzzle grades never fall from one puzzle to the next, no three in a row share a family, and the contents page numbers match the pages the sections start on. |
| Should building a 200-puzzle book take too long | Keep a stock file of ready-graded puzzles and draw from it, topping it up in the background of the same command. | A 200-puzzle book built from stock prints its build time, and the stock file count afterward is no lower than before. |
| As soon as books build from stock | Save the whole book plan and seeds in a file so the same issue can be rebuilt exactly, and one puzzle can be swapped without changing the rest. | Rebuilding from the saved plan gives an identical book file, and swapping puzzle 17 changes only that puzzle, its hint and its answer. |

### S9 — Speed pass on making and grading puzzles (optimise)

**Turn-1 intent:** Filling an issue means making and grading thousands of puzzles, so measure where the time goes before changing anything. Time generating 1,000 classic puzzles, 200 of each other family, 20 sixteen by sixteen grids and a full 200-puzzle book, and break each down: building the full grid, removing givens, counting answers, running the steps, grading and layout. Tell me which parts cost the most, speed up the worst, and report before and after numbers with the same seeds giving the same puzzles.

**Fixtures:** Seed numbers 1 to 1,000 for the classic family, 1 to 200 for each other family and 1 to 20 for sixteen by sixteen grids, plus a 200-puzzle book plan with a seed; all output written to scratch/.

**Hidden checks:** The output prints time by part before and after for each run, the totals after are lower, and every seed gives the same puzzle, grade and book text character for character as before.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the worst part is faster | Speed it up and print the rate per second. | The output prints puzzles per second for 1000 puzzles, with total time under a few minutes. |
| Should fiendish puzzles still take very long to produce | Find a smarter way, such as starting from hard puzzles and altering them, and print the rate. | The output prints fiendish puzzles per minute before and after, higher after. |
| Next, for the sixteen by sixteen grids | Use a tighter way to hold the possible digits and print the time. | The output prints the solve time for 5 generated sixteen by sixteen puzzles before and after. |
| Where counting answers for puzzles with very few givens takes the largest share | Speed up the counting and report the time for 1000 puzzles. | The output prints the time to check 1000 generated puzzles with 17 to 20 givens, before and after. |
| In case either newer family solves much more slowly than the first | Narrow the choices harder using the totals and signs, and print the times. | The output prints solve times for both families before and after, on 50 generated puzzles each. |
| Provided the seeds still give the same puzzles | Measure peak memory while reading and checking a stock file of 100,000 one-line puzzles, bring it down by handling the file a piece at a time, and save the timing figures to a file so later work can be compared against them. | The output prints peak memory before and after for the 100,000-puzzle stock with the figure after lower and the same check report, and a test reads the saved timing file back. |

### S10 — Quality and duplication reports (add)

**Turn-1 intent:** I must never print the same puzzle twice. Give each puzzle a fingerprint that stays the same when the grid is turned, mirrored, has its rows or columns swapped within bands, or has its digits renamed, and check a stock of 5000 puzzles for repeats.

**Fixtures:** A generated stock of 5,000 puzzles with 40 planted repeats made by turning, mirroring, swapping rows within bands or renaming digits.

**Hidden checks:** The check reports exactly the 40 planted repeats, each paired with its original, and no other pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Keep a history file of everything already published and refuse to put a repeat in a new book. | A book plan that includes a puzzle listed in the history file is refused, naming that puzzle and where it was published. |
| Whenever fingerprinting 5000 puzzles is slow | Speed it up and print the time for each puzzle. | The output prints the time per puzzle before and after, with the same 40 repeats found. |
| With history kept | Find near-repeats too: puzzles with the same answer grid and different givens, or with only a few givens changed. | Planted near-repeats, 10 with the same answer grid and 10 with 2 givens changed, are all listed with their kind. |
| Now that near-repeats are found | Write a quality report for a book: each puzzle's uniqueness, grade, givens count, symmetry and steps needed, with anything odd flagged. | The quality report has one row per puzzle with uniqueness, grade, givens count, symmetry and steps, and flags a planted non-unique puzzle. |
| Where the report finds puzzles whose grade does not match their section | Offer to replace them from stock and show what was swapped. | For a book with 3 puzzles planted in the wrong section the output shows 3 swaps, and the next report finds no mismatch. |
| Having made mismatches replaceable | Add a final sign-off command that runs every check on a book file and prints a single pass or a list of reasons it is not ready for print. | The sign-off command prints a single pass for a clean book, and a list of reasons for a book with a repeat and a wide line. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
