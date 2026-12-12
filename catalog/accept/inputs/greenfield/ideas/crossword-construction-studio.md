# crossword-construction-studio — Crossword construction studio

## Persona

Puzzle setter who tries each feature on generated grids and word lists and reports what the command printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I set crosswords for a small magazine and need a terminal studio to build them from start to finish. Filling a grid is a hard search problem, since every letter sits in two words at once and one poor choice in a corner can make the rest impossible, and a fill that is technically complete but full of obscure words is worthless to me. I need a grid model with symmetry rules, scored word lists, an automatic filler, fill quality scoring, theme entry placement, a clue database, numbering and text layout, checks that the puzzle is fairly solvable, file formats for saving and exchange, and reports across a collection.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grid model and symmetry** (add) | Start with the grid. I want to create a grid of a given size, set black squares, and see it printed as text, with the usual rule that the pattern looks the same when turned upside down. | Each printed grid has the right number of rows and columns, and for every black square the square at the half-turn position is black too. | Five generated grids of size 5, 9, 13, 15 and 21 squares a side, each with a list of 4 to 40 black square positions to set. | See S1 | None new |
| 2 | **Word list management** (add) | I need word lists with a quality score for each word. Load lists from text files, look words up by pattern with unknown letters, and make a generated sample list large enough to fill grids. | The list loads with 60,000 entries reported, and 20 pattern lookups with unknown letters return exactly the words found by a plain scan of the file. | A generated word list of 60,000 made-up words of 3 to 15 letters, each with a score from 1 to 100, in a plain text file. | See S2 | None new |
| 3 | **Automatic filling** (add) | Now fill a grid for me. Given a grid and a word list, find words for every slot so that all the crossings agree. | Each grid is printed fully filled, every slot holds a word from the list, and every crossing square has one letter that agrees in both directions. | Three generated open grids of 5 by 5, 9 by 9 and 13 by 13 and the 60,000-word generated list. | See S3 | None new |
| 4 | **Fill quality scoring** (add) | A fill is only as good as its worst words. Score a finished fill and make the filler prefer good words. | Each fill gets a printed score, the fill planted with many low-score words scores lowest, and a new fill made by the filler scores higher than one made with scoring off. | Three finished generated 15 by 15 fills of differing quality, and the scored word list with tags for plurals and abbreviations. | See S4 | None new |
| 5 | **Theme entries** (add) | My puzzles have a theme: a few long answers I choose first. Place my theme entries in a grid and build the pattern around them. | For a set that pairs up, the printed grid shows each theme answer in place with every answer mirrored by one of equal length across the centre. | Six generated sets of 3 to 5 theme answers of 9 to 15 letters, four sets that pair up by length and two that do not. | See S5 | None new |
| 6 | **Clue database** (add) | Every answer needs a clue. Keep a database of clues I have written, with the answer, date, difficulty and where it was used, and attach clues to the entries in a puzzle. | A clue added to the database is found again by its answer, and attaching clues to the puzzle leaves each chosen entry printing its clue. | A generated clue database of 5,000 clues for 2,000 answers with dates over three years, difficulty 1 to 5 and puzzle ids, plus one filled 15 by 15 puzzle. | See S6 | None new |
| 7 | **Numbering and layout to text** (add) | Number the grid in the standard way and lay the whole puzzle out as text: the grid, then the across and down clues with their numbers and answer lengths. | Numbers run in reading order starting at 1, every across and down slot has a clue line with its number and answer length, and the count of clue lines equals the slot count. | Two generated filled puzzles, 13 by 13 and 15 by 15, with a clue for every entry and several multi-word answers. | See S7 | None new |
| 8 | **Solvability and uniqueness checks** (add) | A fair puzzle has exactly one solution and no square that depends on a single obscure word. Check my finished puzzle for both. | The check passes the sound puzzle and reports the second solution and the weak square in the other two with their positions. | Three generated finished puzzles with the word list: one sound, one with a planted second solution, and one with a square where two low-score words cross. | See S8 | None new |
| 9 | **Puzzle file formats** (add) | I need to save a whole puzzle with its grid, fill, clues, theme marks and notes in one file, and exchange puzzles with my editor as plain text. | The puzzle saves to one file and reopens with grid, fill, clues, theme marks and notes all equal to the original, and the plain text export holds all of them. | A generated complete puzzle of 15 by 15 with fill, 76 clues, 4 theme marks and a notes block. | See S9 | None new |
| 10 | **Collection and difficulty reports** (add) | I have a year's worth of puzzles to manage. Give me reports across the whole collection, and a difficulty rating for each puzzle. | The collection report lists 60 puzzles with date and size, and each has a difficulty rating printed. | A generated collection of 60 puzzles dated across one year, each with fill, clues and clue difficulty figures. | See S10 | None new |

## Session plans

### S1 — Grid model and symmetry (add)

**Turn-1 intent:** Start with the grid. I want to create a grid of a given size, set black squares, and see it printed as text, with the usual rule that the pattern looks the same when turned upside down.

**Fixtures:** Five generated grids of size 5, 9, 13, 15 and 21 squares a side, each with a list of 4 to 40 black square positions to set.

**Hidden checks:** Each printed grid has the right number of rows and columns, and for every black square the square at the half-turn position is black too.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Offer the symmetry kinds: half-turn, quarter-turn, mirror left-right, mirror up-down and none, and place the matching squares automatically when I set one. | Under each of the five symmetry kinds, setting one square produces the expected set of matching squares, checked by comparing coordinates in tests. |
| If a grid with a cut-off region is accepted | Check that all white squares connect, and report the regions when they do not. | A grid planted with a walled-off corner is refused and the output lists two regions with their sizes. |
| Once connection is checked | Find all the word slots across and down, enforce a minimum word length, and flag squares that sit in only one word. | The slot list for a hand-worked 9 by 9 grid matches the expected across and down slots, a planted two-letter slot is flagged, and squares in only one word are listed. |
| Once slots are found | Report grid figures: word count, black square count and share, average word length, and the number of each word length. | The figures for word count, black count and share, average length and the per-length tally match hand-worked values for the same grid. |
| If I have no pattern in mind | Generate valid black-square patterns for a size and symmetry within limits on word count and longest word, repeatable from a seed. | Twenty patterns generated from seeds each pass the symmetry, connection and minimum-length checks within the set limits, and the same seed gives the same pattern. |
| Once patterns are generated | Support barred grids, where thick bars between squares end words instead of black squares, and save and reopen both kinds of grid. | A barred grid and a blocked grid each save and reopen to identical printed output, and the barred grid's slots end at the bars. |

### S2 — Word list management (add)

**Turn-1 intent:** I need word lists with a quality score for each word. Load lists from text files, look words up by pattern with unknown letters, and make a generated sample list large enough to fill grids.

**Fixtures:** A generated word list of 60,000 made-up words of 3 to 15 letters, each with a score from 1 to 100, in a plain text file.

**Hidden checks:** The list loads with 60,000 entries reported, and 20 pattern lookups with unknown letters return exactly the words found by a plain scan of the file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Normalise entries by stripping spaces, hyphens and accents for the grid form while keeping the original spelling for display. | Entries holding spaces, hyphens and accents are stored in grid form as plain letters, and lookups print the original spelling. |
| If pattern lookup scans the whole list every time | Build an index by length and by letter at position so pattern lookups on a 200,000-word list are near instant, with timings. | On a 200,000-word list the output prints lookup time before and after indexing, with the indexed figure far lower and the results identical. |
| Once lookups are fast | Combine several lists with a priority order, a personal list of additions, and a block list of words I never want. | With three lists, a personal list and a block list, a word in the block list is never returned and a personal word always is. |
| Once lists combine | Save the index to a file that reopens quickly and rebuilds itself when a source list has changed. | The saved index reopens faster than a rebuild with times printed, and after a source list is edited the next load reports a rebuild. |
| If the same word appears with different scores | Resolve by the priority order and report the conflicts. | For 300 planted words with differing scores, the score kept is the one from the higher-priority list and the conflict report has 300 rows. |
| Once conflicts resolve | Add word tools: anagrams, words hidden inside a phrase, words that contain a given set of letters, and words that stay words with one letter changed. | Each word tool returns results that match a brute-force search in the tests for anagrams, hidden words, contained letters and one-letter changes. |

### S3 — Automatic filling (add)

**Turn-1 intent:** Now fill a grid for me. Given a grid and a word list, find words for every slot so that all the crossings agree.

**Fixtures:** Three generated open grids of 5 by 5, 9 by 9 and 13 by 13 and the 60,000-word generated list.

**Hidden checks:** Each grid is printed fully filled, every slot holds a word from the list, and every crossing square has one letter that agrees in both directions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report time taken and steps tried, make the result repeatable from a seed, and never use the same word twice in a grid. | The output prints time and steps tried, two runs with one seed give the same fill, and no word occurs twice in a grid. |
| If a 15 by 15 grid does not finish | Choose the most constrained slot first and, after each placement, cut down the candidate lists of crossing slots, backing up as soon as any slot has none left. | A generated 15 by 15 grid finishes within the time limit, and the step log shows the slot with the fewest candidates was chosen at each step. |
| Once the 15 by 15 fills | When stuck, jump back to the choice that actually caused the dead end rather than the most recent one, and show the saving in steps. | The step count with back-jumping is printed beside the count without it on the same grid and seed, and is lower. |
| Once back-jumping works | Keep letters I have already entered and fill around them, and fill only a selected region of the grid on request. | Ten letters entered beforehand are unchanged in the result, and a region-only fill leaves all squares outside the region as they were. |
| If the fill cannot be completed | Say which region is impossible and which letters or black squares cause it, rather than just failing. | On a grid planted with an impossible corner the output names the region and the letters or black squares that cause it. |
| Once failures are explained | Give me several different fills of the same grid to choose from, and time a 21 by 21 grid with a time limit that returns the best partial fill. | Five fills of one grid are printed and no two are the same, and a 21 by 21 run stops at the time limit and reports the number of slots filled. |

### S4 — Fill quality scoring (add)

**Turn-1 intent:** A fill is only as good as its worst words. Score a finished fill and make the filler prefer good words.

**Fixtures:** Three finished generated 15 by 15 fills of differing quality, and the scored word list with tags for plurals and abbreviations.

**Hidden checks:** Each fill gets a printed score, the fill planted with many low-score words scores lowest, and a new fill made by the filler scores higher than one made with scoring off.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Score by word scores with extra weight on the weakest entries, and list the ten worst words with their positions. | The ten worst words are listed with slot positions in order of score, and lowering one weak word's score lowers the total by more than lowering a strong word's by the same amount. |
| If the filler just takes the first fill it finds | Try higher-scoring words first and keep searching within a time limit for a better overall fill, printing each improvement. | The improvement log prints a rising sequence of scores and stops at the time limit. |
| Once better fills are found | Add penalties for partial repeats such as the same root twice, too many plurals, too many abbreviations, and many short words, with the tag for each kept in the word list. | Fills planted with a repeated root, many plurals, many abbreviations and many short words each show the matching penalty line with a count. |
| Once penalties work | Check letter balance across the grid against normal letter frequency, and offer a mode that tries to use every letter of the alphabet. | The letter balance table sums to the number of white squares, and the all-letters mode yields a fill using all 26 letters. |
| If one bad corner drags down a good grid | Refill only the weakest region while holding the rest, repeated until the score stops improving. | After regional refill the squares outside the weak region are unchanged and the score is no lower than before, with each pass printed. |
| Once regional refill works | Compare three fills side by side on every measure in a table and save the scoring settings in a file I can tune. | The comparison table has one column per fill and one row per measure, and changing a weight in the settings file changes the printed scores. |

### S5 — Theme entries (add)

**Turn-1 intent:** My puzzles have a theme: a few long answers I choose first. Place my theme entries in a grid and build the pattern around them.

**Fixtures:** Six generated sets of 3 to 5 theme answers of 9 to 15 letters, four sets that pair up by length and two that do not.

**Hidden checks:** For a set that pairs up, the printed grid shows each theme answer in place with every answer mirrored by one of equal length across the centre.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Place a set of theme answers in symmetric slots, pairing answers of equal length, and tell me when the set cannot be placed symmetrically. | The four pairable sets are placed in symmetric slots, and the two others are refused with the unpaired lengths named. |
| If the theme answers are placed but the grid cannot be filled | Test each candidate layout with a quick fill of the crossing areas and rank layouts by how fillable they are. | Layouts are printed in rank order with a fillability figure, and the top one completes a full fill where the bottom one does not. |
| Once layouts are ranked | Design black squares around fixed theme entries automatically, within my limits on word count and black squares. | The designed pattern keeps every theme letter, passes the symmetry and connection checks, and stays within the word and black square limits. |
| Once the pattern is designed | Support a revealer entry and themes where marked squares spell a hidden word across several answers, checking the marked squares. | The revealer sits in its slot, and the marked squares read in order spell the planted hidden word, with a wrong marking reported. |
| If a theme answer has an awkward length | Suggest alternative grid sizes or a centre placement, and find from the word list other phrases of the needed length that match a pattern I give. | For a 14-letter answer the output suggests a wider grid or centre placement, and the pattern search returns only phrases of the asked length that match. |
| Once alternatives are suggested | Add squares that hold more than one letter, with the filler, numbering and scoring all coping with them. | A grid with three multi-letter squares fills, numbers and scores without error, and each such square holds the same letters in both crossing words. |

### S6 — Clue database (add)

**Turn-1 intent:** Every answer needs a clue. Keep a database of clues I have written, with the answer, date, difficulty and where it was used, and attach clues to the entries in a puzzle.

**Fixtures:** A generated clue database of 5,000 clues for 2,000 answers with dates over three years, difficulty 1 to 5 and puzzle ids, plus one filled 15 by 15 puzzle.

**Hidden checks:** A clue added to the database is found again by its answer, and attaching clues to the puzzle leaves each chosen entry printing its clue.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Search clues by answer, by words in the clue, by difficulty and by date, and show past clues for each answer in the current puzzle. | Searches by answer, clue word, difficulty and date range return the same ids as a plain scan, and each puzzle answer lists its past clues. |
| If I can reuse a clue from last month without noticing | Warn when a clue or answer was used within a set number of recent puzzles. | A clue used two puzzles ago triggers a warning with the puzzle and date, and one used beyond the set window does not. |
| Once reuse warnings work | Check clue style: the answer or part of it must not appear in the clue, plural and tense markers should agree, and an abbreviation answer needs a signal in the clue. | Planted clues that contain their answer, mismatch plural or tense, or lack an abbreviation signal are each flagged with the rule name. |
| Once style checks work | List the answers in the puzzle that still have no clue, hardest to clue first by how few past clues exist. | The unclued list holds exactly the entries with no clue attached, ordered with the fewest past clues first. |
| If two clues in one puzzle share a key word | Flag repeated words across the clues and the answers of the same puzzle. | Two clues planted with the same key word and a clue word that is also an answer in the puzzle are both flagged. |
| Once repeats are flagged | Import and export the database as delimited text, merge two databases without duplicating clues, and test search on 300,000 generated clues for speed. | Export then import gives the same clue count, merging two overlapping databases creates no duplicate, and search times on 300,000 generated clues are printed. |

### S7 — Numbering and layout to text (add)

**Turn-1 intent:** Number the grid in the standard way and lay the whole puzzle out as text: the grid, then the across and down clues with their numbers and answer lengths.

**Fixtures:** Two generated filled puzzles, 13 by 13 and 15 by 15, with a clue for every entry and several multi-word answers.

**Hidden checks:** Numbers run in reading order starting at 1, every across and down slot has a clue line with its number and answer length, and the count of clue lines equals the slot count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the empty numbered grid and the filled solution grid with box-drawing lines at a fixed width, plus a plain version using only basic characters. | Every line of the box-drawn grids has the same character width, the plain version uses only basic characters, and the solution grid letters match the fill. |
| If multi-word answers show only a total length | Show word lengths and hyphens in the enumeration after each clue, taken from the original spelling of the entry. | A two-word answer of 3 and 5 letters prints as 3,5 and a hyphenated one as 4-4, matching the original spelling. |
| Once enumerations are right | Lay the clues out in balanced columns for a set page width, wrapping long clues with a hanging indent. | No output line goes over the set page width, column heights differ by at most one line, and wrapped clue lines start at the hanging indent. |
| Once columns balance | Renumber automatically after any grid change and keep clues attached to their answers, reporting clues orphaned by the change. | After a black square is added the numbers are reassigned, unchanged answers keep their clues, and the clues of removed slots are listed as orphaned. |
| If a barred grid or a multi-letter square prints wrongly | Draw bars and wide squares correctly in both grid versions. | The barred grid's printed lines show a bar at each planted bar position, and a multi-letter square is wider with all its letters shown. |
| Once all grid kinds print | Support linked clues that refer to another entry by number, and keep those references correct after renumbering. | A clue that refers to another entry shows the new number after renumbering, and a reference to a removed entry is reported. |

### S8 — Solvability and uniqueness checks (add)

**Turn-1 intent:** A fair puzzle has exactly one solution and no square that depends on a single obscure word. Check my finished puzzle for both.

**Fixtures:** Three generated finished puzzles with the word list: one sound, one with a planted second solution, and one with a square where two low-score words cross.

**Hidden checks:** The check passes the sound puzzle and reports the second solution and the weak square in the other two with their positions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Search for any other complete fill that fits the same grid using the word list, and show the differing squares when one exists. | For the second puzzle the other complete fill is printed and the differing squares are listed by row and column. |
| If the uniqueness check only looks at whole-grid refills | Find small local alternatives: one or two squares where another letter makes valid words both ways. | A planted square where a different letter makes list words both ways is reported with both pairs of words. |
| Once local alternatives are found | Flag hard crossings, where two low-score or little-known entries meet at a square, and list them worst first. | The hard-crossing list is ordered worst first by the combined scores of the two entries, with the planted square at the top. |
| Once hard crossings are flagged | Simulate a solver: given a set of answers assumed known from their clue difficulty, fill in what follows from crossings and report which squares are never reached. | With a given set of known answers the simulation prints the squares filled in each pass and the squares never reached, matching a hand-worked small case. |
| If the simulation gives one fixed answer | Run it many times with random sets of known answers weighted by difficulty and report the share of runs that finish and the squares that most often block. | Over 500 seeded runs the output gives the share that finish and a table of the squares that block most often, identical for the same seed. |
| Once the blocking squares are reported | Suggest the smallest change to fix each problem, such as an easier clue, a changed entry or a regional refill, and apply one on request. | Each reported problem has a suggested change, and applying one makes that problem disappear from the next check. |

### S9 — Puzzle file formats (add)

**Turn-1 intent:** I need to save a whole puzzle with its grid, fill, clues, theme marks and notes in one file, and exchange puzzles with my editor as plain text.

**Fixtures:** A generated complete puzzle of 15 by 15 with fill, 76 clues, 4 theme marks and a notes block.

**Hidden checks:** The puzzle saves to one file and reopens with grid, fill, clues, theme marks and notes all equal to the original, and the plain text export holds all of them.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define a project file that holds everything, with a version number, and prove that saving and reopening gives back exactly the same puzzle. | The project file carries a version number, and save, reopen and save again produces byte-identical files. |
| If a damaged or hand-edited file crashes on open | Check the file fully and report the first problem with its line, including clues without entries and letters that disagree at crossings. | Files planted with a clue without an entry, a crossing disagreement and a cut-off line are each refused with the line number of the first problem. |
| Once checking works | Add a compact one-file text exchange format with a documented layout, and convert both ways without loss. | Converting to the exchange text format and back gives a puzzle equal to the original, and the layout document's field order matches the file. |
| Once the text format works | Add a compact binary format with a checksum, and detect a file that has been cut short or altered. | The binary file is smaller than the text one, reads back equal, and a copy cut short or with one byte flipped is rejected by the checksum. |
| If a file from an older version is opened | Upgrade it step by step and keep the original untouched. | A version 1 file opens after stepwise upgrade with the steps printed, and the original file's checksum is unchanged. |
| Once upgrades work | Add a solver's copy that leaves out the solution, with the solution scrambled under a key in a separate section, and a diff command that lists the differences between two versions of a puzzle. | The solver's copy has no solution letters in plain form, unscrambling with the key gives the solution, and diff lists the three planted changes between two versions. |

### S10 — Collection and difficulty reports (add)

**Turn-1 intent:** I have a year's worth of puzzles to manage. Give me reports across the whole collection, and a difficulty rating for each puzzle.

**Fixtures:** A generated collection of 60 puzzles dated across one year, each with fill, clues and clue difficulty figures.

**Hidden checks:** The collection report lists 60 puzzles with date and size, and each has a difficulty rating printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Generate a collection of 200 puzzles with the earlier tools and index them by date, size, theme and status. | The 200 generated puzzles are indexed, and filtering by date, size, theme and status gives counts that match the generator's record. |
| If difficulty is just the average clue difficulty | Rate difficulty from clue ratings, word familiarity, hard crossings and the solver simulation together, and show the parts behind each rating. | Each rating is printed with its four parts, and the parts combine to the rating by the stated weights. |
| Once ratings are explained | Report answers and clues repeated across the collection, the most overused short words, and how fill quality has moved over time. | The repeat report counts match planted repeats, the overused short word list is ordered by count, and fill quality is printed by month. |
| Once repeats are reported | Plan a publication schedule that rises in difficulty through the week and keeps repeated answers a set number of days apart, explaining any puzzle it cannot place. | The schedule's difficulty rises through each week, repeated answers are at least the set number of days apart, and unplaced puzzles are listed with a reason. |
| If collection reports are slow | Keep a summary record per puzzle that updates when the puzzle changes, and prove it matches a full recalculation. | After one puzzle is edited only its summary record changes, and all report figures from summaries equal a full recalculation. |
| Once summaries are fast | Write an editor's pack for a chosen month: each puzzle and solution as text, a contents list, the difficulty table and every open warning, in a dated folder. | The dated folder for a month holds a puzzle and solution text file for each puzzle, a contents list, the difficulty table and the open warnings. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
