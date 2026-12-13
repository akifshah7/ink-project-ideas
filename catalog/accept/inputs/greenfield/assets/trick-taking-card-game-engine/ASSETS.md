# trick-taking-card-game-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded dealer; 20 hand-written scripts of full hands with the expected winner of each of the 13 tricks; and 30 scripts that each contain one illegal play at a known step (not following suit, playing a card not held, playing out of turn). |
| 2 | Fifteen hand-written auctions with the expected contract; 25 finished hands with contract, tricks taken and the expected score for both sides; and a seeded match of random bidders and players. |
| 3 | Six rule files: the basic game; a three-player version with no partners and 18 cards each; a five-player version where the bidder calls a card and its holder is a secret partner; a no-bidding version where the last card dealt sets trumps; a must-beat version; and a penalty version where the aim is to avoid point cards. |
| 4 | The six variants plus 200 randomly generated valid rule files; 100,000 seeded random games; a plain second referee in the tests that decides legality and trick winners by brute force; and a set of malformed records and rule files (cut short, repeated cards, plays after the end, wrong seat counts, empty files). |
| 5 | A set of 5,000 seeded deals of the basic game, each played with every arrangement of two kinds of player in the two partnerships, and 40 hand-written positions with one clearly best play. |
| 6 | Sixty constructed endings of 3 to 6 cards per hand with the answer worked out by hand; 300 seeded full deals; and a separate plain search with no shortcuts, kept in the tests, for checking endings of up to 5 cards per hand. |
| 7 | Saved records of 300 seeded matches across the six variants played by each kind of computer player, the solver's stored answers for the 60 endings and 300 full deals, and the stored explanations for 20 hands. |
| 8 | The 300 seeded full deals with stored solver answers, 2,000 seeded mid-hand positions with stored answers, and a seeded 200-hand match between searching players with its stored record; timings from an optimised build. |
| 9 | Eight entrants (two random, two rule-of-thumb, two counting, two searching at different budgets), a seeded set of 64 deals for repeated-deal play, and 2,000 seeded matches for the ratings. |
| 10 | The six variants plus two deliberately flawed ones (one where the first seat to bid has a large edge, one where Dusk scores too generously), 20,000 seeded hands each with counting players, and a typed-command script of one full hand for the play mode. |
