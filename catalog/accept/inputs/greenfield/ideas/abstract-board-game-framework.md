# abstract-board-game-framework — Abstract board game framework

## Persona

Board game inventor who tries each change on a few original sample games and reports what happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I invent abstract board games and I need a tool where I describe a game's rules in a text file and can then play it, face a strong computer opponent and get an analysis of the game. The hard part is that one description language has to cover very different games (placing pieces, sliding, jumping captures, surrounding, connecting sides) and still be fast enough for deep search. I need a rules language, strict rule checking, play in a terminal, a search opponent with a tunable evaluation, opening and endgame tables, game records, comparison of rule variants, self-play tournaments and written analysis reports. The whole point is to learn whether a new game is fair, deep and free of dead-end draws before I show it to anyone.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Board and move description language** (add) | I want to describe a game in a text file: the board shape, the piece kinds, how each piece moves and the starting setup. Start with square boards and pieces that step, slide and jump, and write three small original sample games to prove the language. | Each file loads and prints its board size, piece kinds with move rules and the starting setup, and the piece counts on the board match the file. | Three generated game description files on square boards of 5 by 5, 6 by 6 and 8 by 8, each with 2 to 4 piece kinds that step, slide or jump. | See S1 | None new |
| 2 | **Rule checking** (add) | Now enforce the rules. From any position list every legal move, apply a move, and refuse anything not on the list with the reason. | The move list for all 30 positions equals the expected list, applying a listed move gives the expected next position, and a move not on the list is refused with a reason. | A generated set of 30 test positions, 10 for each sample game, each with a hand-written list of expected legal moves. | See S2 | None new |
| 3 | **Terminal play** (add) | Let me play a game by typing moves. Print the board as text after each move, accept a move in the game's own square names, and also accept a whole game from a file of moves so tests can drive it. | Feeding each move file prints one text board per move and ends at the expected final board and result; the same moves piped in as typed input give identical output. | Three generated move files of 20 to 40 moves, one complete game for each sample game, in each game's own square names. | See S3 | None new |
| 4 | **Search opponent** (add) | Give me a computer opponent that looks ahead. It should work for any game in the language, search deeper the longer it is given, and tell me the line of play it expects. | The opponent finds the known best move in all 12 positions, prints the line of play it expects, and reports a greater depth with a 2-second limit than with 0.2 seconds. | A generated set of 12 test positions, 4 for each sample game, each with a known best move findable within 3 moves ahead. | See S4 | None new |
| 5 | **Evaluation tuning** (add) | The opponent needs to judge positions it cannot search to the end. Let the game file name features (piece counts, mobility, how far pieces have advanced, control of chosen squares, longest line) with weights, and use them. | The judge command prints each feature's value and weighted total for all 20 positions, matching the hand-worked values, and changing one weight changes the opponent's move in a chosen position. | A generated game file naming 5 features with weights, and 20 test positions with hand-worked feature values. | See S5 | None new |
| 6 | **Opening and endgame tables** (add) | Add book knowledge. Build an opening table from self-play games and an endgame table that knows the exact result of every position with few pieces. | An opening table file and an endgame table file are written, the opening table's move counts for the start position sum to 200, and a known won 3-piece position is reported as a win with its move count. | A generated batch of 200 self-play games of the smallest sample game from seed 9, and all its positions with 3 or fewer pieces. | See S6 | None new |
| 7 | **Game records** (add) | I want every game written down. Define a record file with the game name, players, date, result, the moves in the game's notation and optional comments, and read it back to replay the game. | Reading each record back and replaying it reaches the same final position and result as the original game, and writing it out again gives an identical file. | A generated set of 10 finished games, written as record files with game name, player labels, date, result, moves and two comments each. | See S7 | None new |
| 8 | **Rule variants comparison** (add) | This is what I need most as an inventor. Let me write a variant as a small file of changes on top of a base game (bigger board, one piece moves differently, capture not compulsory) and compare the variants by self-play. | Each variant loads as base plus changes, a printout shows exactly the changed rules, and the comparison lists a result count per variant that sums to 100. | A generated base game file and three variant files of 3 to 6 lines each (larger board, changed piece move, capture not compulsory), with 100 self-play games per variant. | See S8 | None new |
| 9 | **Self-play tournaments** (add) | Run proper tournaments between opponent settings. Each entrant is a search kind, a time setting and a weight file; everyone plays everyone with both colours and I get a table. | The table has a row per entrant, 60 games in total, and each entrant's wins, draws and losses sum to 30 with equal games as each colour. | A generated entrant list of 4 settings (two search kinds, two time limits, two weight files) playing 10 games per pairing with both colours. | See S9 | None new |
| 10 | **Analysis reports** (add) | Finish with a report I can hand to playtesters. For one game file, produce a text report on fairness, length, depth, common openings, typical endings and any rule problems found. | A text report file is written with the six named sections, each non-empty, and its first-player win rate and average length equal the figures worked from the 300 games. | A generated batch of 300 self-play games of one sample game from seed 13, used as the base for the report. | See S10 | None new |

## Session plans

### S1 — Board and move description language (add)

**Turn-1 intent:** I want to describe a game in a text file: the board shape, the piece kinds, how each piece moves and the starting setup. Start with square boards and pieces that step, slide and jump, and write three small original sample games to prove the language.

**Fixtures:** Three generated game description files on square boards of 5 by 5, 6 by 6 and 8 by 8, each with 2 to 4 piece kinds that step, slide or jump.

**Hidden checks:** Each file loads and prints its board size, piece kinds with move rules and the starting setup, and the piece counts on the board match the file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report description mistakes with line and column: an unknown piece, a start square off the board, a move direction that does not exist on this board. | Three faulty files (unknown piece, start square off the board, direction not on this board) each give a message with line and column. |
| If the three samples load | Add hex boards and boards with holes or odd outlines, with a square naming scheme for each, and print any board as text. | A hex board, a board with four holes and an L-shaped board each print as text, and the number of named squares equals the expected cell count. |
| Once hex boards print | Add placement games where pieces are dropped from a reserve, and moves that capture by jumping over, by landing on, or by trapping between two pieces. | A placement game loads with a reserve count per side, and test positions show the right captured squares for jump-over, landing-on and trapping. |
| If captures can be described | Add moves made of several steps in one turn, such as a chain of jumps, and moves that depend on the piece's side and direction. | A test position gives a triple jump as a single move, and a forward-only piece lists moves in opposite directions for the two sides. |
| Once chained moves are described | Add piece changes: promotion on reaching a zone, flipping to the other side, and stacking pieces on one square. | Test positions show a piece promoted on reaching the zone, a piece flipped to the other side, and a square holding a stack of three with its order kept. |
| If stacks and promotion load | Add a command that prints a plain-language summary of any game file so I can check it says what I meant. | The summary command prints plain sentences for each sample file that cover the board, every piece kind and every special rule in it. |

### S2 — Rule checking (add)

**Turn-1 intent:** Now enforce the rules. From any position list every legal move, apply a move, and refuse anything not on the list with the reason.

**Fixtures:** A generated set of 30 test positions, 10 for each sample game, each with a hand-written list of expected legal moves.

**Hidden checks:** The move list for all 30 positions equals the expected list, applying a listed move gives the expected next position, and a move not on the list is refused with a reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add winning and drawing conditions to the language: line up a number in a row, capture everything, reach the far side, connect two edges, have no moves left, a turn limit. | Six test positions, one per condition, are each reported as won or drawn with the condition named. |
| If win conditions are detected | Add rules that restrict moves: capture is compulsory, a position may not be repeated, a move may not leave my own key piece under attack. | With compulsory capture on, only captures are listed when one exists, a repeating move is absent from the list, and moves exposing the key piece are absent. |
| Once restrictions are enforced | Add a counting check: the number of positions reachable at depth one to five for each sample game, compared against a slow, obviously correct second method. | Position counts at depths one to five for each sample game are printed by both methods and agree at every depth. |
| If the counts agree | Add passing, turn orders where a player moves twice, and games for three or four players. | A script with a pass, a move-twice turn order and a four-player game prints the player to move after each move as expected. |
| Once multi-player turn order works | Add scoring games where the winner is decided by points at the end, with the score rules in the file. | A scoring game played from a script ends with printed points per player that match a hand count, and the higher score is named winner. |
| If generating moves is slower than a million positions a second on a small game | Speed it up, with the counts unchanged, and report the rate before and after. | The rate in positions per second is printed before and after, the later higher, with the depth-five counts unchanged. |

### S3 — Terminal play (add)

**Turn-1 intent:** Let me play a game by typing moves. Print the board as text after each move, accept a move in the game's own square names, and also accept a whole game from a file of moves so tests can drive it.

**Fixtures:** Three generated move files of 20 to 40 moves, one complete game for each sample game, in each game's own square names.

**Hidden checks:** Feeding each move file prints one text board per move and ends at the expected final board and result; the same moves piped in as typed input give identical output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add helpful refusals: when a typed move is illegal say why, and when it is unclear list the moves it could mean. | An illegal typed move prints the rule that forbids it, and an unclear one prints the two or more moves it could mean. |
| If refusals are clear | Add take back, redo, a list of legal moves, setting up a position by hand, and saving and reopening a game in progress. | A script using take back, redo, list, hand setup, save and reopen ends at a board equal to the expected one in a test. |
| Once a saved game reopens | Add a position text format, one line per position, that can be pasted in to set the board, with mistakes in it explained. | A position line written from any board and pasted back gives the same board, and a line with a bad piece letter or wrong row length is explained. |
| If positions load from a line | Add clocks: time per move or per game, counted in the session and recorded, with a loss on time. | A scripted game with a 5-unit clock per move records time used after each move, and a move given 6 units ends the game as a loss on time. |
| Once clocks are recorded | Let each game file choose how pieces and squares are shown, and print boards neatly up to 19 by 19 and for hex layouts. | A 19 by 19 board and a hex board print with every row the same width, using the piece and square symbols named in the game file. |
| If large boards print neatly | Add a hint command that names a legal move and explains in a sentence which rule makes it possible. | The hint command prints a move that is in the legal list and a sentence naming the rule behind it. |

### S4 — Search opponent (add)

**Turn-1 intent:** Give me a computer opponent that looks ahead. It should work for any game in the language, search deeper the longer it is given, and tell me the line of play it expects.

**Fixtures:** A generated set of 12 test positions, 4 for each sample game, each with a known best move findable within 3 moves ahead.

**Hidden checks:** The opponent finds the known best move in all 12 positions, prints the line of play it expects, and reports a greater depth with a 2-second limit than with 0.2 seconds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add pruning of lines that cannot matter and searching one level deeper at a time until the time is up, and report depth, positions looked at and time for a test position. | For one test position the output prints depth reached, positions looked at and time, and positions looked at at a fixed depth is lower with pruning than without while the move is the same. |
| If depth and positions are reported | Add a memory of positions already searched so the same position reached by a different move order is not searched twice, with a size limit. | With the position memory on, the count of positions searched at a fixed depth drops, the reuse count is printed, and the stored entries never exceed the size limit. |
| Once repeated positions are reused | Try the most promising moves first (captures, moves that were good in sibling positions, the best move from the shallower search) and show how many fewer positions are searched. | The output prints positions searched with and without move ordering at the same depth, with the ordered count lower and the same best move. |
| If move ordering cuts the search | Keep searching past the depth limit while captures are still going on, so the opponent does not stop in the middle of an exchange. | In a test position with a capture exchange at the depth limit, the opponent's score matches the result after the exchange ends rather than the mid-exchange count. |
| Once exchanges are searched out | Add a second kind of opponent for games where judging a position is hard: play many random games from each move and pick the move that wins most, with the same time setting. | The random-playout opponent accepts the same time setting, prints a playout count and win share per move, and picks the move with the highest share. |
| If both opponents play | Check the search against solved small positions (forced wins in two, three and four moves in each sample game) and report any it misses. | A report over forced wins in two, three and four moves for each sample game lists each as found or missed, with none missed. |

### S5 — Evaluation tuning (add)

**Turn-1 intent:** The opponent needs to judge positions it cannot search to the end. Let the game file name features (piece counts, mobility, how far pieces have advanced, control of chosen squares, longest line) with weights, and use them.

**Fixtures:** A generated game file naming 5 features with weights, and 20 test positions with hand-worked feature values.

**Hidden checks:** The judge command prints each feature's value and weighted total for all 20 positions, matching the hand-worked values, and changing one weight changes the opponent's move in a chosen position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add more feature kinds: connected groups, distance to goal, pieces under attack, pattern counts for small shapes I describe in the file. | Test positions with known answers give the expected counts for connected groups, distance to goal, pieces under attack and a described 2 by 2 pattern. |
| If patterns are counted | Tune the weights automatically from self-play: adjust them so the judgement of a position predicts who went on to win, and print the weights before and after. | The tuning run prints weights before and after and a prediction error that is lower after tuning than before. |
| Once tuned weights print | Prove the tuning helped: 400 games of the tuned opponent against the untuned one, with the win rate and a margin of error. | A 400-game match prints the tuned opponent's win rate with a margin of error, and the same seed gives the same figures. |
| If the tuned opponent wins more | Guard against tuning to a quirk: hold back a fifth of the games, report the prediction error on those, and warn when it is much worse. | The output prints prediction error on the training games and on the held-back fifth, and a deliberately over-fitted run triggers the warning. |
| Once the held-back error is reported | Allow different weights for the early, middle and late game, blended smoothly, and tune them together. | A weight file with early, middle and late sets loads, and the blended weight printed for a mid-stage position lies between the neighbouring stage values. |
| If working out features slows the search a lot | Update features step by step as moves are made instead of recounting from scratch, and report positions per second before and after. | Positions per second is printed before and after, the later higher, and a test confirms step-by-step feature values equal a full recount over 1,000 random moves. |

### S6 — Opening and endgame tables (add)

**Turn-1 intent:** Add book knowledge. Build an opening table from self-play games and an endgame table that knows the exact result of every position with few pieces.

**Fixtures:** A generated batch of 200 self-play games of the smallest sample game from seed 9, and all its positions with 3 or fewer pieces.

**Hidden checks:** An opening table file and an endgame table file are written, the opening table's move counts for the start position sum to 200, and a known won 3-piece position is reported as a win with its move count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build the opening table from 2,000 self-play games: for each early position the moves tried, how often, and how they scored, saved to a file that reopens. | The table built from 2,000 games reopens from its file with the same entry count and the same figures for the start position. |
| If the opening table reopens | Make the opponent use it with some variety, never play a move the table shows as clearly losing, and leave the table cleanly when the position is not in it. | Over 100 games the opponent plays at least two different first moves, never a move marked clearly losing, and the log marks the move where it left the table. |
| Once the opponent leaves the table cleanly | Build endgame tables by working backward from finished positions: for every position with up to a set number of pieces, win, loss or draw and the number of moves. | The endgame build prints counts of win, loss and draw positions that sum to the total number of positions for the piece limit. |
| If the endgame table is built | Check the table against the search on 1,000 random positions from it, and report the longest forced win found with its line of play. | All 1,000 sampled positions agree between table and search, and the longest forced win is printed with a line of play that replays to a win in that many moves. |
| Once the longest win is shown | Use symmetry of the board to shrink both tables, and report the size before and after. | Both table file sizes are printed before and after using symmetry, the later smaller, and lookups of 100 mirrored positions return the same results. |
| If building a table runs out of memory or takes too long | Build it in pieces on disk with progress reports and a way to resume after stopping. | A build stopped partway and resumed finishes with a table file identical to an uninterrupted build, with progress lines printed along the way. |

### S7 — Game records (add)

**Turn-1 intent:** I want every game written down. Define a record file with the game name, players, date, result, the moves in the game's notation and optional comments, and read it back to replay the game.

**Fixtures:** A generated set of 10 finished games, written as record files with game name, player labels, date, result, moves and two comments each.

**Hidden checks:** Reading each record back and replaying it reaches the same final position and result as the original game, and writing it out again gives an identical file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check records on reading: report the first illegal move with its number, a result that does not match the final position, and a record for a different version of the rules. | Three faulty records (illegal move at move 12, wrong result, different rules version) each get a message naming the move number or the mismatch. |
| If bad records are reported | Allow side lines and notes in a record so one file can hold a main game and alternatives, and replay any line. | A record with two side lines and notes loads, and replaying each line by name reaches its own expected final position. |
| Once side lines replay | Add a collection file holding thousands of games with a search: by player, result, length, or games that pass through a given position. | A collection of 3,000 generated games answers searches by player, result, length and position with counts that equal a slow full scan. |
| If position search works | Recognise the same position reached by different move orders and by mirror or rotation, and count it as one in the search. | A position search also returns games that reach it by a different move order or as a mirror or rotation, and counts each such game once. |
| Once mirrored positions are matched | Add automatic notes: mark each move where the search says the result changed, with the better move and the line. | For a game with a planted losing move, the notes mark that move number with the better move and a line that the search confirms. |
| If writing notes for 500 games is slow | Share search results between games and report the time before and after. | Writing notes for 500 games prints times before and after sharing results, the later lower, with identical notes. |

### S8 — Rule variants comparison (add)

**Turn-1 intent:** This is what I need most as an inventor. Let me write a variant as a small file of changes on top of a base game (bigger board, one piece moves differently, capture not compulsory) and compare the variants by self-play.

**Fixtures:** A generated base game file and three variant files of 3 to 6 lines each (larger board, changed piece move, capture not compulsory), with 100 self-play games per variant.

**Hidden checks:** Each variant loads as base plus changes, a printout shows exactly the changed rules, and the comparison lists a result count per variant that sums to 100.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report for each variant over 500 games: first-player win rate, draw rate, average length and the average number of legal moves per turn. | The table has a row per variant with first-player win rate, draw rate, average length and average legal moves per turn over 500 games. |
| If the variant table prints | Add margins of error and a plain statement of which differences between variants are real and which could be chance. | Each rate carries a margin of error, and a sentence per pair of variants says 'real' or 'could be chance' in line with whether the ranges overlap. |
| Once chance is separated out | Measure depth: play stronger against weaker settings of the opponent and report how much extra thinking time helps in each variant. | The depth table shows, per variant, the win rate of a longer-thinking opponent over a shorter one at three time ratios. |
| If the depth measure is reported | Measure drama: how often the lead changes, how late the result is decided, and how often the side that is behind comes back. | The drama table prints lead changes per game, the average move at which the result was settled and the comeback rate for each variant. |
| Once drama numbers print | Detect broken variants: a forced win for the first player in a few moves, an opening move that always wins, or games that never end, each with a sample line. | Three planted broken variants are each flagged (short forced win, always-winning first move, endless game) with a sample line of moves. |
| If broken variants are caught | Search over a rule setting automatically, for example board size from 5 to 11 or a compensation rule for the second player, and report the fairest value. | A sweep of board size from 5 to 11 prints first-player win rate at each size and names the size closest to 50 percent. |

### S9 — Self-play tournaments (add)

**Turn-1 intent:** Run proper tournaments between opponent settings. Each entrant is a search kind, a time setting and a weight file; everyone plays everyone with both colours and I get a table.

**Fixtures:** A generated entrant list of 4 settings (two search kinds, two time limits, two weight files) playing 10 games per pairing with both colours.

**Hidden checks:** The table has a row per entrant, 60 games in total, and each entrant's wins, draws and losses sum to 30 with equal games as each colour.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add ratings worked out from all the results together, with error bars, and explain the method in the output. | Ratings print with error bars and a method note, and an entrant with more points against the same field never has a lower rating. |
| If ratings print | Start games from a varied set of opening positions, each played twice with colours swapped, so the same game is not repeated. | The game list shows each opening position used exactly twice per pairing with colours swapped, and no two games in a pairing have the same move list. |
| Once openings vary | Make the tournament stoppable and resumable from a results file, with the same final table as an uninterrupted run. | A tournament stopped after 25 games and resumed from the results file gives a final table identical to an uninterrupted run. |
| If the resumed table matches | Play games on several processor cores with fair time accounting, and report games per minute. | A run on several cores prints games per minute, and each game's recorded thinking time per move stays within the time setting. |
| Once games run side by side | Add early stopping: end a match between two entrants once the result is clear to a stated confidence, and say how many games were saved. | With early stopping on, a lopsided pairing ends before its full game count, and the output states the confidence used and the number of games saved. |
| If early stopping saves games | Add a ladder mode where a new weight file is accepted only when it beats the current best by a set margin, keeping a history file. | The ladder history file gains a line when a new weight file beats the best by the set margin and records a rejection when it does not. |

### S10 — Analysis reports (add)

**Turn-1 intent:** Finish with a report I can hand to playtesters. For one game file, produce a text report on fairness, length, depth, common openings, typical endings and any rule problems found.

**Fixtures:** A generated batch of 300 self-play games of one sample game from seed 13, used as the base for the report.

**Hidden checks:** A text report file is written with the six named sections, each non-empty, and its first-player win rate and average length equal the figures worked from the 300 games.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add an opening section: the best first moves with scores and the main lines to depth six, written in the game's notation. | The opening section lists first moves with scores in descending order and main lines of six moves that replay as legal in the game's notation. |
| If the opening section is written | Add a section on rule problems: rules that never came up in 2,000 games, pieces that are hardly ever moved, squares that are never used. | A game file with a planted rule that can never apply, an immobile piece and an unreachable square has all three listed in the rule problems section. |
| Once unused rules are listed | Add a piece value section: an estimated value of each piece kind from self-play, and how the value shifts from early to late game. | The piece value section prints an early and a late value per piece kind, and a piece kind with more moves has a higher value in the test game. |
| If piece values are estimated | Analyse a single recorded game: the judgement after each move as a text chart, the three biggest mistakes, and the point where the result was decided. | The single-game analysis prints one chart line per move, three mistakes with move numbers, and a decided-at move number. |
| Once a single game is analysed | Add a side-by-side report for two or three variants using the same sections, with the differences called out. | The side-by-side report has the same section headings for each variant and a differences list naming figures that differ beyond their margins. |
| If the side-by-side report is written | Make the whole report repeatable from one command and a seed, and report how long the full run takes for each sample game. | Two runs of the one command with the same seed write identical report files, and the run time for each sample game is printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
