# deck-building-card-game fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated card file of 40 original cards across 4 types with costs from 0 to 8, plus a starting-deck rule of 10 cards per player. |
| 2 | A generated move script of 12 turns for a two-player game with seed 11, using the 40-card sample set and 10-card starting decks. |
| 3 | A generated set of 18 test cards, three for each of the six effect kinds, plus a 6-turn move script that plays each one. |
| 4 | A generated market deck of 60 cards with costs 1 to 8 and three always-available piles of 10 cards each, with a buy script of 15 purchases. |
| 5 | A generated folder scratch/before/ holding the turn printouts of 40 scripted games made with the code as it stands, covering every effect kind, every market effect and the expansion keyword, from seeds 1 to 40. |
| 6 | A generated set of 12 trigger cards (four each for buy, damage and turn-start triggers) and 6 lasting cards that stay 2 to 4 turns, with a 10-turn move script. |
| 7 | A generated batch of 100 game seeds between the random player and the simple-sense player on the 40-card sample set, and a generated run of 3,000 game seeds on the same set with two cards planted as too strong and too weak by changed costs. |
| 8 | A generated run of 5,000 game seeds between the rush, economy and control profiles on the 40-card sample set, with the report file from the code as it stands kept in scratch/ for comparison. |
| 9 | A generated set of 20 complete games between computer players, each saved as a log file, and a generated entrant list of 6 profile and deck pairings playing every pairing 20 times, 300 games in all, from seed 21. |
| 10 | A generated folder scratch/broken/ of at least 60 damaged files, a dozen for each kind of file the tool reads, each made from a good file by one named kind of damage. |
