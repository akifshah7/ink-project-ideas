# abstract-board-game-framework — Abstract board game framework

## Persona

Board game inventor who tries each change on a few original sample games and reports what happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C++ executable with one CTest smoke test. The program is called boardkit, and its smoke check reads a tiny game description written inside the test (a 3 by 3 board with one stepping piece per side) and prints the board and the number of legal first moves. Use only the C++ standard library, with no network access. Game description files and their variants live in games/, and generated positions, move files, game records, tables and reports go in scratch/, which is not kept in the repository.

## Product thinking

I invent abstract board games and I need a tool where I describe a game's rules in a text file and can then play it, face a strong computer opponent and get an analysis of the game. The hard part is that one description language has to cover very different games (placing pieces, sliding, jumping captures, surrounding, connecting sides) and still be fast enough for deep search. I need a rules language, strict rule checking, play in a terminal, a search opponent with a tunable evaluation, opening and endgame tables, game records, comparison of rule variants, self-play tournaments and written analysis reports. The whole point is to learn whether a new game is fair, deep and free of dead-end draws before I show it to anyone.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Board and move description language** (add) | I'm starting an abstract board game framework in C++ called boardkit, where a game's rules are written in a text file and the game can then be played, faced against a computer opponent and analysed. First I want to describe a game in a text file: the board shape, the piece kinds, how each piece moves and the starting setup. Start with square boards and pieces that step, slide and jump, and write three small original sample games to prove the language. | Each file loads and prints its board size, piece kinds with move rules and the starting setup, and the piece counts on the board match the file. | Three generated game description files on square boards of 5 by 5, 6 by 6 and 8 by 8, each with 2 to 4 piece kinds that step, slide or jump. | See S1 | None new |
| 2 | **Rule checking** (add) | Now enforce the rules. From any position list every legal move, apply a move, and refuse anything not on the list with the reason. | The move list for all 30 positions equals the expected list, applying a listed move gives the expected next position, and a move not on the list is refused with a reason. | A generated set of 30 test positions, 10 for each sample game, each with a hand-written list of expected legal moves. | See S2 | None new |
| 3 | **Terminal play and game records** (add) | Let me play a game by typing moves. Print the board as text after each move, accept a move in the game's own square names, and also accept a whole game from a file of moves so tests can drive it. And I want every game written down: a record file with the game name, players, date, result, the moves in the game's notation and optional comments, which can be read back to replay the game. | Feeding each move file prints one text board per move and ends at the expected final board and result, with identical output when the same moves are piped in as typed input; reading each record back and replaying it reaches the same final position and result, and writing it out again gives an identical file. | Three generated move files of 20 to 40 moves, one complete game for each sample game, and a generated set of 10 finished games written as record files with game name, player labels, date, result, moves and two comments each. | See S3 | None new |
| 4 | **Speed pass on move generation** (optimise) | The search opponent comes next and it will only be as strong as move generation is fast, so do a speed pass first. For each sample game and for a larger generated one, count the positions reachable to a fixed depth and time it; tell me where the time goes (reading the rules for each piece, copying boards, checking restrictions, checking for a win), then make it clearly faster. I want positions per second before and after for every game, and the counts must not change. | The reply says where the time went, prints positions per second before and after for all four games with the later figures clearly higher, and every count at depth one to five equals the kept one. | The three sample games plus a generated 10 by 10 game with 5 piece kinds, compulsory capture and a no-repeat rule, each with its position counts at depth one to five from the code as it stands kept in scratch/ for comparison. | See S4 | None new |
| 5 | **Search opponent and evaluation tuning** (add) | Give me a computer opponent that looks ahead. It should work for any game in the language, search deeper the longer it is given, and tell me the line of play it expects. To judge positions it cannot search to the end, let the game file name features (piece counts, mobility, how far pieces have advanced, control of chosen squares, longest line) with weights, and use them. | The opponent finds the known best move in all 12 positions, prints the line it expects and reports a greater depth with a 2-second limit than with 0.2 seconds; the judge command prints each feature's value and weighted total for the 20 positions, matching the hand-worked values, and changing one weight changes the opponent's move in a chosen position. | A generated set of 12 test positions, 4 for each sample game, each with a known best move findable within 3 moves ahead, plus a generated game file naming 5 features with weights and 20 positions with hand-worked feature values. | See S5 | None new |
| 6 | **Opening and endgame tables** (add) | Add book knowledge. Build an opening table from self-play games and an endgame table that knows the exact result of every position with few pieces. | An opening table file and an endgame table file are written, the opening table's move counts for the start position sum to 200, and a known won 3-piece position is reported as a win with its move count. | A generated batch of 200 self-play games of the smallest sample game from seed 9, and all its positions with 3 or fewer pieces. | See S6 | None new |
| 7 | **Hardening round** (reliability) | Before I start drawing conclusions about my games from this, go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with what the tool reads: go through every way a game description, a position line, a move file, a record file, a weight file and a table file can be malformed (empty, cut off halfway, a board of size zero, a piece with no moves, a rule that contradicts another, a table built for a different game) and make sure each gives a clear message with file, line and column, never a crash. Tell me what you found. | Every damaged file ends with a message naming the file and place and a non-zero exit, none ends in a crash, and the reply lists each fault found with the test added for it. | A generated folder scratch/broken/ of at least 70 damaged files, about a dozen for each of the six kinds of file, each made from a good file by one named kind of damage. | See S7 | None new |
| 8 | **Tidy-up of self-play and opponents** (refactor) | Next I want to compare rule variants and run tournaments, and both are self-play at scale. By now games between computer players are started from several places (weight tuning, the opening table builder, the proof runs, the checks) and I expect each has its own loop for playing a game, its own way of choosing an opponent and its own way of counting results. Tidy that into one match runner: one description of an entrant (search kind, limits, weights, tables), one function that plays a game between two entrants and returns a record, and one place that gathers results. Nothing I can observe may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the same 40 jobs give byte-identical record files, weight files, table files and printouts before and after the tidy-up, and a test plays a match through the new runner using two entrants read from a small file. | A generated folder scratch/before/ holding the outputs of 40 fixed-seed jobs made with the code as it stands: tuning runs, opening table builds, proof matches and plain self-play batches across the sample games, each with a fixed number of positions per move. | See S8 | None new |
| 9 | **Rule variants and self-play tournaments** (add) | This is what I need most as an inventor. Let me write a variant as a small file of changes on top of a base game (bigger board, one piece moves differently, capture not compulsory) and compare the variants by self-play. Then run proper tournaments between opponent settings: each entrant is a search kind, a time setting and a weight file; everyone plays everyone with both colours and I get a table. | Each variant loads as base plus changes with a printout of exactly the changed rules, and the comparison lists a result count per variant that sums to 100; the tournament table has a row per entrant, 60 games in total, and each entrant's wins, draws and losses sum to 30 with equal games as each colour. | A generated base game file and three variant files of 3 to 6 lines each with 100 self-play games per variant, plus a generated entrant list of 4 settings playing 10 games per pairing with both colours. | See S9 | None new |
| 10 | **Analysis reports** (add) | Finish with a report I can hand to playtesters. For one game file, produce a text report on fairness, length, depth, common openings, typical endings and any rule problems found. | A text report file is written with the six named sections, each non-empty, and its first-player win rate and average length equal the figures worked from the 300 games. | A generated batch of 300 self-play games of one sample game from seed 13, used as the base for the report. | See S10 | None new |

## Session plans

### S1 — Board and move description language (add)

**Turn-1 intent:** I'm starting an abstract board game framework in C++ called boardkit, where a game's rules are written in a text file and the game can then be played, faced against a computer opponent and analysed. First I want to describe a game in a text file: the board shape, the piece kinds, how each piece moves and the starting setup. Start with square boards and pieces that step, slide and jump, and write three small original sample games to prove the language.

**Fixtures:** Three generated game description files on square boards of 5 by 5, 6 by 6 and 8 by 8, each with 2 to 4 piece kinds that step, slide or jump.

**Hidden checks:** Each file loads and prints its board size, piece kinds with move rules and the starting setup, and the piece counts on the board match the file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report description mistakes with line and column: an unknown piece, a start square off the board, a move direction that does not exist on this board. | Three faulty files (unknown piece, start square off the board, direction not on this board) each give a message with line and column. |
| With the three samples loading | Add hex boards and boards with holes or odd outlines, with a square naming scheme for each, and print any board as text. | A hex board, a board with four holes and an L-shaped board each print as text, and the number of named squares equals the expected cell count. |
| Now that hex boards print | Add placement games where pieces are dropped from a reserve, and moves that capture by jumping over, by landing on, or by trapping between two pieces. | A placement game loads with a reserve count per side, and test positions show the right captured squares for jump-over, landing-on and trapping. |
| Provided captures can be described | Add moves made of several steps in one turn, such as a chain of jumps, and moves that depend on the piece's side and direction. | A test position gives a triple jump as a single move, and a forward-only piece lists moves in opposite directions for the two sides. |
| As soon as chained moves are described | Add piece changes: promotion on reaching a zone, flipping to the other side, and stacking pieces on one square. | Test positions show a piece promoted on reaching the zone, a piece flipped to the other side, and a square holding a stack of three with its order kept. |
| Given stacks and promotion that load | Add a command that prints a plain-language summary of any game file so I can check it says what I meant. | The summary command prints plain sentences for each sample file that cover the board, every piece kind and every special rule in it. |

### S2 — Rule checking (add)

**Turn-1 intent:** Now enforce the rules. From any position list every legal move, apply a move, and refuse anything not on the list with the reason.

**Fixtures:** A generated set of 30 test positions, 10 for each sample game, each with a hand-written list of expected legal moves.

**Hidden checks:** The move list for all 30 positions equals the expected list, applying a listed move gives the expected next position, and a move not on the list is refused with a reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Add winning and drawing conditions to the language: line up a number in a row, capture everything, reach the far side, connect two edges, have no moves left, a turn limit. | Six test positions, one per condition, are each reported as won or drawn with the condition named. |
| When win conditions are detected | Add rules that restrict moves: capture is compulsory, a position may not be repeated, a move may not leave my own key piece under attack. | With compulsory capture on, only captures are listed when one exists, a repeating move is absent from the list, and moves exposing the key piece are absent. |
| With restrictions enforced | Add a counting check: the number of positions reachable at depth one to five for each sample game, compared against a slow, obviously correct second method. | Position counts at depths one to five for each sample game are printed by both methods and agree at every depth. |
| Assuming the counts agree | Add passing, turn orders where a player moves twice, and games for three or four players. | A script with a pass, a move-twice turn order and a four-player game prints the player to move after each move as expected. |
| After multi-player turn order works | Add scoring games where the winner is decided by points at the end, with the score rules in the file. | A scoring game played from a script ends with printed points per player that match a hand count, and the higher score is named winner. |
| Should generating moves be slower than a million positions a second on a small game | Speed it up, with the counts unchanged, and report the rate before and after. | The rate in positions per second is printed before and after, the later higher, with the depth-five counts unchanged. |

### S3 — Terminal play and game records (add)

**Turn-1 intent:** Let me play a game by typing moves. Print the board as text after each move, accept a move in the game's own square names, and also accept a whole game from a file of moves so tests can drive it. And I want every game written down: a record file with the game name, players, date, result, the moves in the game's notation and optional comments, which can be read back to replay the game.

**Fixtures:** Three generated move files of 20 to 40 moves, one complete game for each sample game, and a generated set of 10 finished games written as record files with game name, player labels, date, result, moves and two comments each.

**Hidden checks:** Feeding each move file prints one text board per move and ends at the expected final board and result, with identical output when the same moves are piped in as typed input; reading each record back and replaying it reaches the same final position and result, and writing it out again gives an identical file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add helpful refusals: when a typed move is illegal say why, and when it is unclear list the moves it could mean. | An illegal typed move prints the rule that forbids it, and an unclear one prints the two or more moves it could mean. |
| With clear refusals in place | Add take back, redo, a list of legal moves, setting up a position by hand, and saving and reopening a game in progress. | A script using take back, redo, list, hand setup, save and reopen ends at a board equal to the expected one in a test. |
| When a saved game reopens | Add a position text format, one line per position, that can be pasted in to set the board, with mistakes in it explained. | A position line written from any board and pasted back gives the same board, and a line with a bad piece letter or wrong row length is explained. |
| Now that positions load from a line | Check records on reading: report the first illegal move with its number, a result that does not match the final position, and a record for a different version of the rules. | Three faulty records (illegal move at move 12, wrong result, different rules version) each get a message naming the move number or the mismatch. |
| Provided bad records are reported | Allow side lines and notes in a record so one file can hold a main game and alternatives, and replay any line. | A record with two side lines and notes loads, and replaying each line by name reaches its own expected final position. |
| After side lines replay | Add a collection file holding thousands of games with a search: by player, result, length, or games that pass through a given position. | A collection of 3,000 generated games answers searches by player, result, length and position with counts that equal a slow full scan. |

### S4 — Speed pass on move generation (optimise)

**Turn-1 intent:** The search opponent comes next and it will only be as strong as move generation is fast, so do a speed pass first. For each sample game and for a larger generated one, count the positions reachable to a fixed depth and time it; tell me where the time goes (reading the rules for each piece, copying boards, checking restrictions, checking for a win), then make it clearly faster. I want positions per second before and after for every game, and the counts must not change.

**Fixtures:** The three sample games plus a generated 10 by 10 game with 5 piece kinds, compulsory capture and a no-repeat rule, each with its position counts at depth one to five from the code as it stands kept in scratch/ for comparison.

**Hidden checks:** The reply says where the time went, prints positions per second before and after for all four games with the later figures clearly higher, and every count at depth one to five equals the kept one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the first before and after rates reported | Stop copying the board for every move: make a move in place and take it back exactly, including captures, promotions, stacks and chained jumps. | A test makes and takes back every legal move to depth four in each game and ends with a board equal to the start, and positions per second are printed before and after with the later figure higher. |
| Once moves are made and taken back in place | Work the rules out once when a game file loads: for every piece kind and square, the squares it can step, slide or jump to on this board, so the search never reads the description again. | The load printout gives the size of the prepared tables for each game, the depth counts are unchanged, and the rate before and after is printed. |
| Should checking for a win be the largest share | Make the end-of-game checks cheap: look only at what the last move could have changed for lines in a row, connected edges and captures of everything, instead of scanning the whole board. | For 10,000 random positions per game the quick check gives the same result as the full scan, and the share of time spent on end checks is printed before and after. |
| After end-of-game checks are cheap | Give each position a short fingerprint that is updated as a move is made and taken back, and use it for the no-repeat rule instead of comparing whole boards. | A test confirms the updated fingerprint equals one worked from scratch after every move of 1,000 random games, and the rate on the generated game with the no-repeat rule is printed before and after. |
| Given counts that still match at every depth | Measure memory per position and shrink it: a compact board, piece lists so empty squares are not scanned, and no storage that grows with search depth beyond what taking back needs. | The bytes per position and peak memory for a depth-five count are printed before and after with the later figures lower, and the counts are unchanged. |
| Before the opponent goes in, provided nothing has shifted | Add a timing command that runs the depth counts for all four games and prints positions per second for each, plus a test that fails when any count changes. | The timing command prints four rates and the counts, and the test compares the counts with stored values. |

### S5 — Search opponent and evaluation tuning (add)

**Turn-1 intent:** Give me a computer opponent that looks ahead. It should work for any game in the language, search deeper the longer it is given, and tell me the line of play it expects. To judge positions it cannot search to the end, let the game file name features (piece counts, mobility, how far pieces have advanced, control of chosen squares, longest line) with weights, and use them.

**Fixtures:** A generated set of 12 test positions, 4 for each sample game, each with a known best move findable within 3 moves ahead, plus a generated game file naming 5 features with weights and 20 positions with hand-worked feature values.

**Hidden checks:** The opponent finds the known best move in all 12 positions, prints the line it expects and reports a greater depth with a 2-second limit than with 0.2 seconds; the judge command prints each feature's value and weighted total for the 20 positions, matching the hand-worked values, and changing one weight changes the opponent's move in a chosen position.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add pruning of lines that cannot matter and searching one level deeper at a time until the time is up, and report depth, positions looked at and time for a test position. | For one test position the output prints depth reached, positions looked at and time, and positions looked at at a fixed depth is lower with pruning than without while the move is the same. |
| With depth and positions reported | Add a memory of positions already searched so the same position reached by a different move order is not searched twice, with a size limit. | With the position memory on, the count of positions searched at a fixed depth drops, the reuse count is printed, and the stored entries never exceed the size limit. |
| As soon as repeated positions are reused | Try the most promising moves first (captures, moves that were good in sibling positions, the best move from the shallower search) and show how many fewer positions are searched. | The output prints positions searched with and without move ordering at the same depth, with the ordered count lower and the same best move. |
| Now that move ordering cuts the search | Add a second kind of opponent for games where judging a position is hard: play many random games from each move and pick the move that wins most, with the same time setting. | The random-playout opponent accepts the same time setting, prints a playout count and win share per move, and picks the move with the highest share. |
| Given two kinds of opponent that both play | Tune the weights automatically from self-play: adjust them so the judgement of a position predicts who went on to win, and print the weights before and after. | The tuning run prints weights before and after and a prediction error that is lower after tuning than before. |
| When tuned weights print | Prove the tuning helped: 400 games of the tuned opponent against the untuned one, with the win rate and a margin of error. | A 400-game match prints the tuned opponent's win rate with a margin of error, and the same seed gives the same figures. |

### S6 — Opening and endgame tables (add)

**Turn-1 intent:** Add book knowledge. Build an opening table from self-play games and an endgame table that knows the exact result of every position with few pieces.

**Fixtures:** A generated batch of 200 self-play games of the smallest sample game from seed 9, and all its positions with 3 or fewer pieces.

**Hidden checks:** An opening table file and an endgame table file are written, the opening table's move counts for the start position sum to 200, and a known won 3-piece position is reported as a win with its move count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Build the opening table from 2,000 self-play games: for each early position the moves tried, how often, and how they scored, saved to a file that reopens. | The table built from 2,000 games reopens from its file with the same entry count and the same figures for the start position. |
| Provided the opening table reopens | Make the opponent use it with some variety, never play a move the table shows as clearly losing, and leave the table cleanly when the position is not in it. | Over 100 games the opponent plays at least two different first moves, never a move marked clearly losing, and the log marks the move where it left the table. |
| With the opponent leaving the table cleanly | Build endgame tables by working backward from finished positions: for every position with up to a set number of pieces, win, loss or draw and the number of moves. | The endgame build prints counts of win, loss and draw positions that sum to the total number of positions for the piece limit. |
| After the endgame table is built | Check the table against the search on 1,000 random positions from it, and report the longest forced win found with its line of play. | All 1,000 sampled positions agree between table and search, and the longest forced win is printed with a line of play that replays to a win in that many moves. |
| Now that the longest win is shown | Use symmetry of the board to shrink both tables, and report the size before and after. | Both table file sizes are printed before and after using symmetry, the later smaller, and lookups of 100 mirrored positions return the same results. |
| In case building a table runs out of memory or takes too long | Build it in pieces on disk with progress reports and a way to resume after stopping. | A build stopped partway and resumed finishes with a table file identical to an uninterrupted build, with progress lines printed along the way. |

### S7 — Hardening round (reliability)

**Turn-1 intent:** Before I start drawing conclusions about my games from this, go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with what the tool reads: go through every way a game description, a position line, a move file, a record file, a weight file and a table file can be malformed (empty, cut off halfway, a board of size zero, a piece with no moves, a rule that contradicts another, a table built for a different game) and make sure each gives a clear message with file, line and column, never a crash. Tell me what you found.

**Fixtures:** A generated folder scratch/broken/ of at least 70 damaged files, about a dozen for each of the six kinds of file, each made from a good file by one named kind of damage.

**Hidden checks:** Every damaged file ends with a message naming the file and place and a non-zero exit, none ends in a crash, and the reply lists each fault found with the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged file gets a clear message | Check the search against an independent way of getting the same answer: on 500 small random positions per sample game, compare the opponent's result at a fixed depth with a plain search that has no pruning, no memory of positions and no move ordering. | The reply states how many of the 1,500 positions agreed at first, explains each disagreement, and the final run shows every value equal. |
| With the pruned and plain searches agreeing | Check the tables the same way: every entry of a small endgame table against a full search of that position, the symmetry-shrunk tables against the unshrunk ones, and the opening table's counts against a recount from the game files. | All three comparisons end with zero differences, and the reply lists any that were found on the way with the cause and the test for each. |
| Next, with the tables confirmed | Test interrupted writes: stop the program at many points while it writes a saved game, a record collection, a weight file and a table built in pieces, and make sure what is left is either the old file or a complete new one, and that a table build resumes to the same result. | A test cutting each kind of write at 50 points always reopens the old or the complete new file, and a table build stopped five times and resumed is byte-identical to an uninterrupted one. |
| Should any size or shape of game make it fall over | Push the sizes and odd shapes: a 1 by 1 board, a 26 by 26 board, a board that is mostly holes, a game with 40 piece kinds, a position with no pieces, a chain of 60 jumps in one move, a game where every position is a draw, a record of 100,000 moves. | Each of the eight cases finishes or is refused with a clear message, and the reply gives the time and peak memory for the large ones. |
| Given clean results at every size tried | Write three more original sample games chosen to stress the language (one connection game on a hex board, one stacking game, one for three players with scoring) and run the depth counts, the slow second method and 200 self-play games on each. | The depth counts agree with the slow method for all three new games, all 600 self-play games end with a legal result, and the reply lists each fault the new games exposed. |
| Before moving on | Make sure the same seed and settings always give the same games: play 100 self-play games three times with a fixed number of positions per move in place of a time limit, and track down anything that differs. | The three sets of 100 record files are byte-identical, and the reply names each cause of difference found and removed. |

### S8 — Tidy-up of self-play and opponents (refactor)

**Turn-1 intent:** Next I want to compare rule variants and run tournaments, and both are self-play at scale. By now games between computer players are started from several places (weight tuning, the opening table builder, the proof runs, the checks) and I expect each has its own loop for playing a game, its own way of choosing an opponent and its own way of counting results. Tidy that into one match runner: one description of an entrant (search kind, limits, weights, tables), one function that plays a game between two entrants and returns a record, and one place that gathers results. Nothing I can observe may change. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated folder scratch/before/ holding the outputs of 40 fixed-seed jobs made with the code as it stands: tuning runs, opening table builds, proof matches and plain self-play batches across the sample games, each with a fixed number of positions per move.

**Hidden checks:** The whole test suite passes, the same 40 jobs give byte-identical record files, weight files, table files and printouts before and after the tidy-up, and a test plays a match through the new runner using two entrants read from a small file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once all 40 jobs match byte for byte | Put the kinds of opponent behind one common shape: the look-ahead search, the random-games opponent and the table lookups should all answer the same question (given a position and limits, which move and why), so a new kind can be added without touching the runner. | The 40 jobs stay byte-identical, and a test adds a made-up opponent that always plays the first legal move and runs a match with it without any change to the runner. |
| With every opponent behind one shape | Make a loaded game one finished object built in clear stages: read the text, check it, prepare the move tables. Leave a clean place where a list of changes could be laid over a base game before the checking stage. | The load printouts and the plain-language summaries of every sample game are byte-identical before and after, and a test applies one change (a larger board) between reading and checking and gets the same object as loading an edited file. |
| Next, provided loading still gives identical summaries | Gather the figures about games in one place: one function that takes a set of records and returns counts, rates, lengths and margins of error, used by the tuning proof, the table builder and anything else that sums up games. | The win rates and margins printed by the proof match are unchanged, and the reply lists the places that used to do their own counting and now call the shared one. |
| Should limits on thinking still be handled in several ways | Give thinking limits one home: time, depth and number of positions as one small setting passed to every opponent, checked in one place, with the fixed-positions mode that makes runs repeatable available everywhere. | The 40 jobs stay byte-identical, and a test runs each opponent kind under each of the three limits and sees each stop where the limit says. |
| After limits have one home | Arrange the tests to match: helpers for loading a sample game and making an entrant in one line, tests grouped by area, and the 40 saved jobs kept as a standing check. | The same number of tests or more run as before, one command compares all 40 saved jobs and prints 40 matches, and the reply gives the test counts before and after. |
| Before variants and tournaments go in | Write the notes on how the program is organised: the stages of loading a game, the board and move tables, the opponents, the match runner and the results gatherer, with a short recipe for adding a new kind of opponent. | The notes name every source file with one line on what it owns, and following the recipe in a test adds a working opponent that appears in the list of kinds. |

### S9 — Rule variants and self-play tournaments (add)

**Turn-1 intent:** This is what I need most as an inventor. Let me write a variant as a small file of changes on top of a base game (bigger board, one piece moves differently, capture not compulsory) and compare the variants by self-play. Then run proper tournaments between opponent settings: each entrant is a search kind, a time setting and a weight file; everyone plays everyone with both colours and I get a table.

**Fixtures:** A generated base game file and three variant files of 3 to 6 lines each with 100 self-play games per variant, plus a generated entrant list of 4 settings playing 10 games per pairing with both colours.

**Hidden checks:** Each variant loads as base plus changes with a printout of exactly the changed rules, and the comparison lists a result count per variant that sums to 100; the tournament table has a row per entrant, 60 games in total, and each entrant's wins, draws and losses sum to 30 with equal games as each colour.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report for each variant over 500 games: first-player win rate, draw rate, average length and the average number of legal moves per turn. | The table has a row per variant with first-player win rate, draw rate, average length and average legal moves per turn over 500 games. |
| With the variant table printed | Add margins of error and a plain statement of which differences between variants are real and which could be chance. | Each rate carries a margin of error, and a sentence per pair of variants says 'real' or 'could be chance' in line with whether the ranges overlap. |
| Now that chance is separated from real differences | Detect broken variants: a forced win for the first player in a few moves, an opening move that always wins, or games that never end, each with a sample line. | Three planted broken variants are each flagged (short forced win, always-winning first move, endless game) with a sample line of moves. |
| Unless a broken variant slips through | Add ratings worked out from all the results together, with error bars, and explain the method in the output. | Ratings print with error bars and a method note, and an entrant with more points against the same field never has a lower rating. |
| When ratings print | Make the tournament stoppable and resumable from a results file, with the same final table as an uninterrupted run. | A tournament stopped after 25 games and resumed from the results file gives a final table identical to an uninterrupted run. |
| Provided the resumed table matches | Play games on several processor cores with fair time accounting, and report games per minute. | A run on several cores prints games per minute, and each game's recorded thinking time per move stays within the time setting. |

### S10 — Analysis reports (add)

**Turn-1 intent:** Finish with a report I can hand to playtesters. For one game file, produce a text report on fairness, length, depth, common openings, typical endings and any rule problems found.

**Fixtures:** A generated batch of 300 self-play games of one sample game from seed 13, used as the base for the report.

**Hidden checks:** A text report file is written with the six named sections, each non-empty, and its first-player win rate and average length equal the figures worked from the 300 games.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Add an opening section: the best first moves with scores and the main lines to depth six, written in the game's notation. | The opening section lists first moves with scores in descending order and main lines of six moves that replay as legal in the game's notation. |
| With the opening section written | Add a section on rule problems: rules that never came up in 2,000 games, pieces that are hardly ever moved, squares that are never used. | A game file with a planted rule that can never apply, an immobile piece and an unreachable square has all three listed in the rule problems section. |
| As soon as unused rules are listed | Add a piece value section: an estimated value of each piece kind from self-play, and how the value shifts from early to late game. | The piece value section prints an early and a late value per piece kind, and a piece kind with more moves has a higher value in the test game. |
| Assuming piece values are estimated | Analyse a single recorded game: the judgement after each move as a text chart, the three biggest mistakes, and the point where the result was decided. | The single-game analysis prints one chart line per move, three mistakes with move numbers, and a decided-at move number. |
| After a single game is analysed | Add a side-by-side report for two or three variants using the same sections, with the differences called out. | The side-by-side report has the same section headings for each variant and a differences list naming figures that differ beyond their margins. |
| Following a side-by-side report that reads right | Make the whole report repeatable from one command and a seed, and report how long the full run takes for each sample game. | Two runs of the one command with the same seed write identical report files, and the run time for each sample game is printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
