# crossword-construction-studio — Crossword construction studio

## Persona

Puzzle setter who asks for each feature to be shown on generated grids and on real English word lists, and goes by what the reply says the command printed.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests folder of unittest cases for a command called `xword`. Its first smoke check makes a 5 by 5 grid with black corners and prints `xword: 5x5 grid, 4 black squares, 10 slots, half-turn symmetry ok`. Use only the Python standard library, with no network access. `samples/` already holds the real data: English word lists (the Moby lists and SCOWL). Generated grids, lists and puzzles go under `scratch/`, which is not kept in the repository.

## Product thinking

I set crosswords for a small magazine and need a terminal studio to build them from start to finish. Filling a grid is a hard search problem, since every letter sits in two words at once and one poor choice in a corner can make the rest impossible, and a fill that is technically complete but full of obscure words is worthless to me. I need a grid model with symmetry rules, scored word lists, an automatic filler, fill quality scoring, theme entry placement, a clue database, numbering and text layout, checks that the puzzle is fairly solvable, file formats for saving and exchange, and reports across a collection.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grid model and symmetry** (add) | I'm building a crossword construction studio in Python called xword, a terminal program for making crosswords from start to finish. Start with the grid. I want to create a grid of a given size, set black squares, and see it printed as text, with the usual rule that the pattern looks the same when turned upside down. | Each printed grid has the right number of rows and columns, and for every black square the square at the half-turn position is black too. | Five generated grids of size 5, 9, 13, 15 and 21 squares a side, each with a list of 4 to 40 black square positions to set. | See S1 | None new |
| 2 | **Word list management** (add) | I need word lists with a quality score for each word. Load lists from text files and look words up by pattern with unknown letters. The real English lists are in samples/: load those, and since they carry no scores, give each word a starting score from which list and size level it comes from. Also make a generated sample list with known contents for the exact checks. | The generated list loads with 60,000 entries reported, and 20 pattern lookups with unknown letters return exactly the words found by a plain scan of the file; each real list reports a number of lines read equal to an independent line count of the file, says how many entries remain after duplicates are removed, and gives the same 20-lookup agreement with a plain scan. | samples/wordlists/: the Moby single-word and common-word lists and the SCOWL English lists at their smaller size levels, as plain text with their real mix of capitals, hyphens, apostrophes and accented letters. Plus a generated word list of 60,000 made-up words of 3 to 15 letters, each with a score from 1 to 100, in a plain text file. | See S2 | None new |
| 3 | **Automatic filling** (add) | Now fill a grid for me. Given a grid and a word list, find words for every slot so that all the crossings agree. Use the real lists in samples/ as the dictionary, so the words are ones a solver would know. | Each grid is printed fully filled from the real lists and again from the generated list, every slot holds a word that a plain search finds in the list used, and every crossing square has one letter that agrees in both directions. | samples/wordlists/: the real English lists loaded in the last session, used as the filler's dictionary. Plus three generated open grids of 5 by 5, 9 by 9 and 13 by 13 and the 60,000-word generated list for repeatable step counts. | See S3 | None new |
| 4 | **Speeding up the filler** (optimise) | Filling is the slow part, and I work mostly at 15 by 15 with the odd 21 by 21. Measure fills of ten seeded 15 by 15 grids and three 21 by 21 grids with the real lists in samples/: time, steps tried and peak memory, and where the time goes. Then make it faster and report before and after numbers. Where a change only speeds up the same search, the same seed must give the same fill. | The reply says where the time went and holds a table of time, steps and peak memory before and after for all thirteen grids, the after times are lower, every fill is complete with every word found in the list by a plain search, and fills from changes that leave the search order alone are byte-identical to the recorded ones. | samples/wordlists/: the real English lists as the dictionary, since their size and letter patterns are what the filler will meet. Plus ten generated 15 by 15 patterns and three 21 by 21 patterns from fixed seeds, with the fills, step counts and times recorded before any change. | See S4 | None new |
| 5 | **Theme entries** (add) | My puzzles have a theme: a few long answers I choose first. Place my theme entries in a grid and build the pattern around them. | For a set that pairs up, the printed grid shows each theme answer in place with every answer mirrored by one of equal length across the centre. | Six generated sets of 3 to 5 theme answers of 9 to 15 letters, four sets that pair up by length and two that do not. | See S5 | None new |
| 6 | **Hardening grids, word lists and the filler** (reliability) | Before the clue work I want you to go looking for faults in what is there and fix what you find. Real word lists are messy, so use the ones in samples/ as the test bed: odd characters, capitals, apostrophes, repeated words, blank and very long lines. Then go through the grids and the filler: tiny and huge grids, patterns with no legal fill, every symmetry kind, letters entered beforehand that clash, a time limit of zero, and saves cut off partway. Each fault gets a fix and a test that would have caught it. Tell me what you found. | The reply lists each fault found with the test now covering it, every line of the real lists is either loaded or reported with its line number so that loaded plus reported equals an independent line count, all 60 awkward inputs give the expected message or result with no crash, and the full test suite passes. | samples/wordlists/: the real English lists exactly as staged, with all their irregular lines left in. Plus a generated set of 60 awkward inputs with the expected outcome beside each: word files with wrong encodings, missing scores, scores out of range and lines of several thousand characters; grids of 1 by 1, 3 by 3 and 45 by 45, grids that are all black or all white, and patterns that break symmetry or connection; pre-entered letters that fit no word; and grid and index files cut off at ten points. | See S6 | None new |
| 7 | **Clue database, numbering and text layout** (add) | Every answer needs a clue. Keep a database of clues I have written, with the answer, date, difficulty and where it was used, and attach clues to the entries in a puzzle. Then number the grid in the standard way and lay the whole puzzle out as text: the grid, then the across and down clues with their numbers and answer lengths. | A clue added to the database is found again by its answer, attaching clues leaves each chosen entry printing its clue, numbers run in reading order starting at 1, and every across and down slot has a clue line with its number and answer length, with the count of clue lines equal to the slot count. | A generated clue database of 5,000 clues for 2,000 answers with dates over three years, difficulty 1 to 5 and puzzle ids, plus two generated filled puzzles, 13 by 13 and 15 by 15, with several multi-word answers. | See S7 | None new |
| 8 | **Fill quality and fairness checks** (add) | A fill is only as good as its worst words, and a fair puzzle has exactly one solution with no square that depends on a single obscure word. Score a finished fill and make the filler prefer good words, then check a finished puzzle for a second solution and for unfair crossings. Use the real lists in samples/ here, since which words count as obscure only means something with real words. | Each fill gets a printed score, the fill planted with many low-score words scores lowest, a new fill made by the filler from the real lists scores higher than one made with scoring off, and the check passes the sound puzzle and reports the second solution and the weak square in the other two with their positions. | samples/wordlists/: the real English lists with the starting scores given by list and size level, plus tags for plurals and abbreviations. Plus generated puzzles with known answers: three finished 15 by 15 fills of differing quality, and three finished puzzles of which one is sound, one has a planted second solution and one has a square where two low-score words cross. | See S8 | None new |
| 9 | **One puzzle model** (refactor) | A puzzle is held in too many shapes now: the grid code has its squares, the filler its own slots and letters, the theme code its marks, the clue code a list keyed by answer, the numbering its own table, and the checks rebuild all of it again. Every change to a grid means each of them has to catch up. Before I ask for proper puzzle files, pull this into one puzzle model that holds grid, slots, fill, theme marks, clues and numbers together and keeps them in step, with the filler, layout and checks all working from it. Nothing printed may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the 40 saved runs give byte-identical output before and after, and the organisation notes describe the one puzzle model and list which parts read it and which may change it. | A saved set of 40 runs over generated puzzles (grids of each symmetry kind and barred grids, pattern lookups, seeded fills, theme layouts, scores, clue searches, numbered text layouts and fairness checks), each with its full printed output recorded before the tidy-up. | See S9 | None new |
| 10 | **Puzzle file formats and collection reports** (add) | I need to save a whole puzzle with its grid, fill, clues, theme marks and notes in one file, and exchange puzzles with my editor as plain text. And with a year's worth of puzzles to manage, give me reports across the whole collection and a difficulty rating for each puzzle. | The puzzle saves to one file and reopens with grid, fill, clues, theme marks and notes all equal to the original, the plain text export holds all of them, and the collection report lists 60 puzzles with date and size and a difficulty rating for each. | A generated complete puzzle of 15 by 15 with fill, 76 clues, 4 theme marks and a notes block, and a generated collection of 60 puzzles dated across one year, each with fill, clues and clue difficulty figures. | See S10 | None new |

## Session plans

### S1 — Grid model and symmetry (add)

**Turn-1 intent:** I'm building a crossword construction studio in Python called xword, a terminal program for making crosswords from start to finish. Start with the grid. I want to create a grid of a given size, set black squares, and see it printed as text, with the usual rule that the pattern looks the same when turned upside down.

**Fixtures:** Five generated grids of size 5, 9, 13, 15 and 21 squares a side, each with a list of 4 to 40 black square positions to set.

**Hidden checks:** Each printed grid has the right number of rows and columns, and for every black square the square at the half-turn position is black too.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Offer the symmetry kinds: half-turn, quarter-turn, mirror left-right, mirror up-down and none, and place the matching squares automatically when I set one. | Under each of the five symmetry kinds, setting one square produces the expected set of matching squares, checked by comparing coordinates in tests. |
| Where a grid with a cut-off region is accepted | Check that all white squares connect, and report the regions when they do not. | A grid planted with a walled-off corner is refused and the output lists two regions with their sizes. |
| With connection checked | Find all the word slots across and down, enforce a minimum word length, and flag squares that sit in only one word. | The slot list for a hand-worked 9 by 9 grid matches the expected across and down slots, a planted two-letter slot is flagged, and squares in only one word are listed. |
| Now that slots are found | Report grid figures: word count, black square count and share, average word length, and the number of each word length. | The figures for word count, black count and share, average length and the per-length tally match hand-worked values for the same grid. |
| For a setter with no pattern in mind | Generate valid black-square patterns for a size and symmetry within limits on word count and longest word, repeatable from a seed. | Twenty patterns generated from seeds each pass the symmetry, connection and minimum-length checks within the set limits, and the same seed gives the same pattern. |
| As soon as patterns are generated | Support barred grids, where thick bars between squares end words instead of black squares, and save and reopen both kinds of grid. | A barred grid and a blocked grid each save and reopen to identical printed output, and the barred grid's slots end at the bars. |

### S2 — Word list management (add)

**Turn-1 intent:** I need word lists with a quality score for each word. Load lists from text files and look words up by pattern with unknown letters. The real English lists are in samples/: load those, and since they carry no scores, give each word a starting score from which list and size level it comes from. Also make a generated sample list with known contents for the exact checks.

**Fixtures:** samples/wordlists/: the Moby single-word and common-word lists and the SCOWL English lists at their smaller size levels, as plain text with their real mix of capitals, hyphens, apostrophes and accented letters. Plus a generated word list of 60,000 made-up words of 3 to 15 letters, each with a score from 1 to 100, in a plain text file.

**Hidden checks:** The generated list loads with 60,000 entries reported, and 20 pattern lookups with unknown letters return exactly the words found by a plain scan of the file; each real list reports a number of lines read equal to an independent line count of the file, says how many entries remain after duplicates are removed, and gives the same 20-lookup agreement with a plain scan.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Normalise entries by stripping spaces, hyphens and accents for the grid form while keeping the original spelling for display. | Entries holding spaces, hyphens and accents are stored in grid form as plain letters, and lookups print the original spelling. |
| Whenever pattern lookup scans the whole list every time | Build an index by length and by letter at position so pattern lookups on a 200,000-word list are near instant, with timings. | On a 200,000-word list the output prints lookup time before and after indexing, with the indexed figure far lower and the results identical. |
| With lookups fast | Combine several lists with a priority order, a personal list of additions, and a block list of words I never want. | With three lists, a personal list and a block list, a word in the block list is never returned and a personal word always is. |
| Following the combined lists | Save the index to a file that reopens quickly and rebuilds itself when a source list has changed. | The saved index reopens faster than a rebuild with times printed, and after a source list is edited the next load reports a rebuild. |
| Should the same word appear with different scores | Resolve by the priority order and report the conflicts. | For 300 planted words with differing scores, the score kept is the one from the higher-priority list and the conflict report has 300 rows. |
| Once conflicts resolve | Add word tools: anagrams, words hidden inside a phrase, words that contain a given set of letters, and words that stay words with one letter changed. | Each word tool returns results that match a brute-force search in the tests for anagrams, hidden words, contained letters and one-letter changes. |

### S3 — Automatic filling (add)

**Turn-1 intent:** Now fill a grid for me. Given a grid and a word list, find words for every slot so that all the crossings agree. Use the real lists in samples/ as the dictionary, so the words are ones a solver would know.

**Fixtures:** samples/wordlists/: the real English lists loaded in the last session, used as the filler's dictionary. Plus three generated open grids of 5 by 5, 9 by 9 and 13 by 13 and the 60,000-word generated list for repeatable step counts.

**Hidden checks:** Each grid is printed fully filled from the real lists and again from the generated list, every slot holds a word that a plain search finds in the list used, and every crossing square has one letter that agrees in both directions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Report time taken and steps tried, make the result repeatable from a seed, and never use the same word twice in a grid. | The output prints time and steps tried, two runs with one seed give the same fill, and no word occurs twice in a grid. |
| Should a 15 by 15 grid not finish | Choose the most constrained slot first and, after each placement, cut down the candidate lists of crossing slots, backing up as soon as any slot has none left. | A generated 15 by 15 grid finishes within the time limit, and the step log shows the slot with the fewest candidates was chosen at each step. |
| With the 15 by 15 filling | When stuck, jump back to the choice that actually caused the dead end rather than the most recent one, and show the saving in steps. | The step count with back-jumping is printed beside the count without it on the same grid and seed, and is lower. |
| Having seen back-jumping save steps | Keep letters I have already entered and fill around them, and fill only a selected region of the grid on request. | Ten letters entered beforehand are unchanged in the result, and a region-only fill leaves all squares outside the region as they were. |
| When the fill cannot be completed | Say which region is impossible and which letters or black squares cause it, rather than just failing. | On a grid planted with an impossible corner the output names the region and the letters or black squares that cause it. |
| Now that failures are explained | Give me several different fills of the same grid to choose from, and time a 21 by 21 grid with a time limit that returns the best partial fill. | Five fills of one grid are printed and no two are the same, and a 21 by 21 run stops at the time limit and reports the number of slots filled. |

### S4 — Speeding up the filler (optimise)

**Turn-1 intent:** Filling is the slow part, and I work mostly at 15 by 15 with the odd 21 by 21. Measure fills of ten seeded 15 by 15 grids and three 21 by 21 grids with the real lists in samples/: time, steps tried and peak memory, and where the time goes. Then make it faster and report before and after numbers. Where a change only speeds up the same search, the same seed must give the same fill.

**Fixtures:** samples/wordlists/: the real English lists as the dictionary, since their size and letter patterns are what the filler will meet. Plus ten generated 15 by 15 patterns and three 21 by 21 patterns from fixed seeds, with the fills, step counts and times recorded before any change.

**Hidden checks:** The reply says where the time went and holds a table of time, steps and peak memory before and after for all thirteen grids, the after times are lower, every fill is complete with every word found in the list by a plain search, and fills from changes that leave the search order alone are byte-identical to the recorded ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before and after table is printed | Candidate lists are rebuilt from the word index after every placement. Keep each slot's candidates as a compact set of word numbers and narrow them by letter and position with set operations, undoing cheaply on back-up. | Ten seeded 15 by 15 fills are byte-identical to the recorded ones, and the printed time per step is lower than before. |
| Should most steps be spent in corners already shown to be impossible | Remember small dead-end letter patterns once they are proved impossible so the search does not walk into them again, and report how many repeats were avoided. | The step counts on the three 21 by 21 grids are printed before and after and are lower, the number of remembered dead ends used is printed, and each fill is complete and valid. |
| With dead ends remembered | Measure peak memory with the full real lists loaded and say what holds the most. Bring it down, and bring down the time to load the saved index as well. | Peak memory and index load time are printed before and after and both are lower, and 50 saved pattern lookups return the same words. |
| When one seed takes many times longer than the rest | Some seeds get unlucky. Add restarts with a growing step budget so a bad start is abandoned, and show the spread of fill times over 50 seeds before and after. | Over 50 seeds on one 15 by 15 grid the slowest fill time is printed before and after and is lower, every run completes, and the same seed still gives the same fill twice. |
| Given steadier fill times | Use several processor cores: try different seeds or regions side by side and take the first complete fill, with a rule that makes the result repeatable. | With 1, 2 and 8 workers the same seed gives the same fill, and the printed time falls as workers are added on the 21 by 21 grids. |
| Before moving on, provided fills are still valid | Keep the timing run as a command with its figures saved to a dated file, and add a test that fails if a 9 by 9 fill gets more than twice as slow as its saved figure. | The timing command writes one line per grid to a dated file, and a test with a deliberately slowed candidate lookup fails naming the grid while the normal run passes. |

### S5 — Theme entries (add)

**Turn-1 intent:** My puzzles have a theme: a few long answers I choose first. Place my theme entries in a grid and build the pattern around them.

**Fixtures:** Six generated sets of 3 to 5 theme answers of 9 to 15 letters, four sets that pair up by length and two that do not.

**Hidden checks:** For a set that pairs up, the printed grid shows each theme answer in place with every answer mirrored by one of equal length across the centre.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Place a set of theme answers in symmetric slots, pairing answers of equal length, and tell me when the set cannot be placed symmetrically. | The four pairable sets are placed in symmetric slots, and the two others are refused with the unpaired lengths named. |
| Where the theme answers are placed but the grid cannot be filled | Test each candidate layout with a quick fill of the crossing areas and rank layouts by how fillable they are. | Layouts are printed in rank order with a fillability figure, and the top one completes a full fill where the bottom one does not. |
| With layouts ranked | Design black squares around fixed theme entries automatically, within my limits on word count and black squares. | The designed pattern keeps every theme letter, passes the symmetry and connection checks, and stays within the word and black square limits. |
| Following the designed pattern | Support a revealer entry and themes where marked squares spell a hidden word across several answers, checking the marked squares. | The revealer sits in its slot, and the marked squares read in order spell the planted hidden word, with a wrong marking reported. |
| In case a theme answer has an awkward length | Suggest alternative grid sizes or a centre placement, and find from the word list other phrases of the needed length that match a pattern I give. | For a 14-letter answer the output suggests a wider grid or centre placement, and the pattern search returns only phrases of the asked length that match. |
| Once alternatives are suggested | Add squares that hold more than one letter, with the filler, numbering and scoring all coping with them. | A grid with three multi-letter squares fills, numbers and scores without error, and each such square holds the same letters in both crossing words. |

### S6 — Hardening grids, word lists and the filler (reliability)

**Turn-1 intent:** Before the clue work I want you to go looking for faults in what is there and fix what you find. Real word lists are messy, so use the ones in samples/ as the test bed: odd characters, capitals, apostrophes, repeated words, blank and very long lines. Then go through the grids and the filler: tiny and huge grids, patterns with no legal fill, every symmetry kind, letters entered beforehand that clash, a time limit of zero, and saves cut off partway. Each fault gets a fix and a test that would have caught it. Tell me what you found.

**Fixtures:** samples/wordlists/: the real English lists exactly as staged, with all their irregular lines left in. Plus a generated set of 60 awkward inputs with the expected outcome beside each: word files with wrong encodings, missing scores, scores out of range and lines of several thousand characters; grids of 1 by 1, 3 by 3 and 45 by 45, grids that are all black or all white, and patterns that break symmetry or connection; pre-entered letters that fit no word; and grid and index files cut off at ten points.

**Hidden checks:** The reply lists each fault found with the test now covering it, every line of the real lists is either loaded or reported with its line number so that loaded plus reported equals an independent line count, all 60 awkward inputs give the expected message or result with no crash, and the full test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the list of faults comes back with a test for each | Now check the filler's answers an independent way: write a small, separate checker that takes a filled grid and the word files and confirms slots, crossings, no repeated word and symmetry from scratch, then run it over a few hundred seeded fills. | A test makes 300 seeded fills of grids from 5 to 15 squares a side and the separate checker passes every one, with any failure found on the way listed beside its fix. |
| Whenever the filler says a grid cannot be filled | Make sure a no is really a no: on small grids compare the filler's verdict with a slow search that tries every combination, including grids planted to have exactly one fill. | On 200 small generated grids the filler and the exhaustive search agree on fillable or not, and on 20 grids planted with exactly one fill the filler finds that fill. |
| With verdicts agreeing | Test the index against the lists: after any mix of adding, blocking and rescoring words and editing a source file, lookups must equal a plain scan, and a damaged or stale index must be noticed and rebuilt. | A test applies 500 random list changes from a fixed seed and after each one 20 pattern lookups equal a plain scan, and an index cut short or older than its source is reported and rebuilt. |
| For theme sets that push the limits | Go through awkward theme input: answers longer than the grid, a single answer, two answers that must cross, the same answer twice, answers with spaces and hyphens, and limits on black squares that cannot be met. | Each of 15 awkward theme sets is either placed correctly or refused with a message naming the answer and the reason, and none leaves a half-built grid. |
| Should a time limit be able to stop the search mid-step | Stop the filler at random moments, by time limit and by interrupt, and make sure what comes back is always a consistent partial fill with no half-placed word, and that a saved grid is never left half-written. | A test stops 200 fills at random points and every returned grid passes the crossing check for the squares filled, and after each interrupted save the earlier file still opens. |
| Now that interrupted runs are safe | Push the sizes: a 45 by 45 grid, a list of two million words, a slot of 45 letters and a pattern with no black squares at all. Each should finish or stop at its limit with a clear report and reasonable memory. | For each of the four extreme cases the output prints either a result with time and peak memory or a stated limit reached, and none crashes. |

### S7 — Clue database, numbering and text layout (add)

**Turn-1 intent:** Every answer needs a clue. Keep a database of clues I have written, with the answer, date, difficulty and where it was used, and attach clues to the entries in a puzzle. Then number the grid in the standard way and lay the whole puzzle out as text: the grid, then the across and down clues with their numbers and answer lengths.

**Fixtures:** A generated clue database of 5,000 clues for 2,000 answers with dates over three years, difficulty 1 to 5 and puzzle ids, plus two generated filled puzzles, 13 by 13 and 15 by 15, with several multi-word answers.

**Hidden checks:** A clue added to the database is found again by its answer, attaching clues leaves each chosen entry printing its clue, numbers run in reading order starting at 1, and every across and down slot has a clue line with its number and answer length, with the count of clue lines equal to the slot count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Search clues by answer, by words in the clue, by difficulty and by date, and show past clues for each answer in the current puzzle. | Searches by answer, clue word, difficulty and date range return the same ids as a plain scan, and each puzzle answer lists its past clues. |
| Where a clue from last month can be reused without notice | Warn when a clue or answer was used within a set number of recent puzzles. | A clue used two puzzles ago triggers a warning with the puzzle and date, and one used beyond the set window does not. |
| With reuse warnings working | Check clue style: the answer or part of it must not appear in the clue, plural and tense markers should agree, and an abbreviation answer needs a signal in the clue. | Planted clues that contain their answer, mismatch plural or tense, or lack an abbreviation signal are each flagged with the rule name. |
| Next, provided the style checks flag the planted clues | Print the empty numbered grid and the filled solution grid with box-drawing lines at a fixed width, plus a plain version using only basic characters. | Every line of the box-drawn grids has the same character width, the plain version uses only basic characters, and the solution grid letters match the fill. |
| Should multi-word answers show only a total length | Show word lengths and hyphens in the enumeration after each clue, taken from the original spelling of the entry. | A two-word answer of 3 and 5 letters prints as 3,5 and a hyphenated one as 4-4, matching the original spelling. |
| Now that enumerations are right | Renumber automatically after any grid change and keep clues attached to their answers, reporting clues orphaned by the change. | After a black square is added the numbers are reassigned, unchanged answers keep their clues, and the clues of removed slots are listed as orphaned. |

### S8 — Fill quality and fairness checks (add)

**Turn-1 intent:** A fill is only as good as its worst words, and a fair puzzle has exactly one solution with no square that depends on a single obscure word. Score a finished fill and make the filler prefer good words, then check a finished puzzle for a second solution and for unfair crossings. Use the real lists in samples/ here, since which words count as obscure only means something with real words.

**Fixtures:** samples/wordlists/: the real English lists with the starting scores given by list and size level, plus tags for plurals and abbreviations. Plus generated puzzles with known answers: three finished 15 by 15 fills of differing quality, and three finished puzzles of which one is sound, one has a planted second solution and one has a square where two low-score words cross.

**Hidden checks:** Each fill gets a printed score, the fill planted with many low-score words scores lowest, a new fill made by the filler from the real lists scores higher than one made with scoring off, and the check passes the sound puzzle and reports the second solution and the weak square in the other two with their positions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Score by word scores with extra weight on the weakest entries, and list the ten worst words with their positions. | The ten worst words are listed with slot positions in order of score, and lowering one weak word's score lowers the total by more than lowering a strong word's by the same amount. |
| Where the filler just takes the first fill it finds | Try higher-scoring words first and keep searching within a time limit for a better overall fill, printing each improvement. | The improvement log prints a rising sequence of scores and stops at the time limit. |
| With better fills being found | Add penalties for partial repeats such as the same root twice, too many plurals, too many abbreviations, and many short words, with the tag for each kept in the word list. | Fills planted with a repeated root, many plurals, many abbreviations and many short words each show the matching penalty line with a count. |
| Next, provided each penalty line shows its count | Search for any other complete fill that fits the same grid using the word list, and show the differing squares when one exists. | For the second puzzle the other complete fill is printed and the differing squares are listed by row and column. |
| As soon as a second complete fill is shown square by square | Flag hard crossings, where two low-score or little-known entries meet at a square, and list them worst first. | The hard-crossing list is ordered worst first by the combined scores of the two entries, with the planted square at the top. |
| Now that hard crossings are flagged | Simulate a solver: given a set of answers assumed known from their clue difficulty, fill in what follows from crossings and report which squares are never reached. | With a given set of known answers the simulation prints the squares filled in each pass and the squares never reached, matching a hand-worked small case. |

### S9 — One puzzle model (refactor)

**Turn-1 intent:** A puzzle is held in too many shapes now: the grid code has its squares, the filler its own slots and letters, the theme code its marks, the clue code a list keyed by answer, the numbering its own table, and the checks rebuild all of it again. Every change to a grid means each of them has to catch up. Before I ask for proper puzzle files, pull this into one puzzle model that holds grid, slots, fill, theme marks, clues and numbers together and keeps them in step, with the filler, layout and checks all working from it. Nothing printed may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** A saved set of 40 runs over generated puzzles (grids of each symmetry kind and barred grids, pattern lookups, seeded fills, theme layouts, scores, clue searches, numbered text layouts and fairness checks), each with its full printed output recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 40 saved runs give byte-identical output before and after, and the organisation notes describe the one puzzle model and list which parts read it and which may change it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match byte for byte | The search code exists in several near copies: the main filler, the quick fill for ranking theme layouts, the regional fill, and the hunt for a second solution. Make them one search engine with the differences passed in as settings. | Seeded fills, layout rankings and second-solution reports in the saved runs are byte-identical, and the reply names the one engine and the four callers that lost their own copy. |
| With one search engine | Scoring is spread about: word scores, penalties, hard crossings and the fillability figure each work out similar things. Put every measure behind one scoring interface driven by the settings file. | Every score and penalty line in the saved runs is unchanged, and a test adds a throwaway measure in one place and sees it appear in the comparison table. |
| Where grid printing is repeated | The empty grid, the solution grid, the plain version and the barred and wide-square drawings each have their own printing code. Give them one grid printer with the style as a setting. | Every printed grid in the saved runs is byte-identical, and the reply lists the printing routines that were removed. |
| Given one grid printer | Word list handling mixes loading, normalising, indexing and the word tools in one long file. Split it into parts with one job each and one way in for the rest of the program. | The 20 saved pattern lookups and the word tool results are unchanged, the saved index file still opens, and the reply lists the parts with one line on each. |
| Before the file formats go in, provided nothing printed has changed | The tests set up grids and puzzles by hand all over. Give them one shared maker for grids, fills and clued puzzles from a seed. | The test suite passes with the same number of tests, and the reply names the test files that lost duplicated set-up code. |
| Having moved the tests over | Clear out what is left: functions nothing calls, the old per-part copies of the slot table, and options nothing reads. List what went. | The reply lists each removed function and option, and the test suite and the 40 saved runs still pass unchanged. |

### S10 — Puzzle file formats and collection reports (add)

**Turn-1 intent:** I need to save a whole puzzle with its grid, fill, clues, theme marks and notes in one file, and exchange puzzles with my editor as plain text. And with a year's worth of puzzles to manage, give me reports across the whole collection and a difficulty rating for each puzzle.

**Fixtures:** A generated complete puzzle of 15 by 15 with fill, 76 clues, 4 theme marks and a notes block, and a generated collection of 60 puzzles dated across one year, each with fill, clues and clue difficulty figures.

**Hidden checks:** The puzzle saves to one file and reopens with grid, fill, clues, theme marks and notes all equal to the original, the plain text export holds all of them, and the collection report lists 60 puzzles with date and size and a difficulty rating for each.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Define a project file that holds everything, with a version number, and prove that saving and reopening gives back exactly the same puzzle. | The project file carries a version number, and save, reopen and save again produces byte-identical files. |
| Whenever a damaged or hand-edited file could crash on open | Check the file fully and report the first problem with its line, including clues without entries and letters that disagree at crossings. | Files planted with a clue without an entry, a crossing disagreement and a cut-off line are each refused with the line number of the first problem. |
| With file checking in place | Add a compact one-file text exchange format with a documented layout, and convert both ways without loss. | Converting to the exchange text format and back gives a puzzle equal to the original, and the layout document's field order matches the file. |
| Where difficulty is just the average clue difficulty | Rate difficulty from clue ratings, word familiarity, hard crossings and the solver simulation together, and show the parts behind each rating. | Each rating is printed with its four parts, and the parts combine to the rating by the stated weights. |
| As soon as ratings show their four parts | Report answers and clues repeated across the collection, the most overused short words, and how fill quality has moved over time. | The repeat report counts match planted repeats, the overused short word list is ordered by count, and fill quality is printed by month. |
| Now that repeats are reported | Write an editor's pack for a chosen month: each puzzle and solution as text, a contents list, the difficulty table and every open warning, in a dated folder. | The dated folder for a month holds a puzzle and solution text file for each puzzle, a contents list, the difficulty table and the open warnings. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
