# abstract-board-game-framework fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three generated game description files on square boards of 5 by 5, 6 by 6 and 8 by 8, each with 2 to 4 piece kinds that step, slide or jump. |
| 2 | A generated set of 30 test positions, 10 for each sample game, each with a hand-written list of expected legal moves. |
| 3 | Three generated move files of 20 to 40 moves, one complete game for each sample game, and a generated set of 10 finished games written as record files with game name, player labels, date, result, moves and two comments each. |
| 4 | The three sample games plus a generated 10 by 10 game with 5 piece kinds, compulsory capture and a no-repeat rule, each with its position counts at depth one to five from the code as it stands kept in scratch/ for comparison. |
| 5 | A generated set of 12 test positions, 4 for each sample game, each with a known best move findable within 3 moves ahead, plus a generated game file naming 5 features with weights and 20 positions with hand-worked feature values. |
| 6 | A generated batch of 200 self-play games of the smallest sample game from seed 9, and all its positions with 3 or fewer pieces. |
| 7 | A generated folder scratch/broken/ of at least 70 damaged files, about a dozen for each of the six kinds of file, each made from a good file by one named kind of damage. |
| 8 | A generated folder scratch/before/ holding the outputs of 40 fixed-seed jobs made with the code as it stands: tuning runs, opening table builds, proof matches and plain self-play batches across the sample games, each with a fixed number of positions per move. |
| 9 | A generated base game file and three variant files of 3 to 6 lines each with 100 self-play games per variant, plus a generated entrant list of 4 settings playing 10 games per pairing with both colours. |
| 10 | A generated batch of 300 self-play games of one sample game from seed 13, used as the base for the report. |
