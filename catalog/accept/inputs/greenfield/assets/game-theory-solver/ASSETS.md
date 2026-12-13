# game-theory-solver fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Eight classroom games written by hand with their answers in comments (a dilemma, a coordination game, a chicken game, matching coins and four others); and a seeded generator of 500 games from 2 by 2 to 8 by 8 that plants a chosen number of pure equilibria and dominated strategies and records them. |
| 2 | Hand-worked 2 by 2 and 3 by 3 games with mixed answers in comments; a generator of 300 zero-sum games up to 10 by 10 built so the value and one best mixture are known; and 200 general games up to 5 by 5 with a planted fully mixed equilibrium. |
| 3 | The eight classroom games, the 500 pure-strategy games, the 300 zero-sum and 200 general games, each with its stored full output including worked steps, tableaux and equilibrium lists. |
| 4 | Five classroom trees by hand with answers in comments (an entry game, an ultimatum game with four offers, a centipede of six steps, a take-away game, and one with a chance move); and a generator of 300 random trees of up to 2,000 nodes with distinct payoffs so the backward solution is unique and recorded. |
| 5 | Hand-worked cases with answers in comments: a simultaneous-move game written as a tree, a tiny bluffing card game with two cards and one bet, and a signalling game with two types and two messages; plus a generator of 100 small hidden-information trees whose table form is solved separately for comparison. |
| 6 | A generator of awkward games: all payoffs equal, duplicated rows and columns, a 1 by 1 game, 1 by n games, games where every cell is an equilibrium, games with a continuum of equilibria, trees of one node, trees with zero-probability chance moves, and trees 5,000 moves deep; plus 1,000 seeded random games small enough to solve by brute force over a fine grid. |
| 7 | The dilemma game with a strategy file of 12 named machines; hand-worked discounted payoffs for four pairings; and a generator of random machines with up to 6 states. |
| 8 | Settings for 2 to 10 bidders with values drawn evenly between 0 and 100 from a seed, the hand-derived equilibrium bid rules and expected revenues for those settings, and 200,000 simulated auctions per setting. |
| 9 | Seeded generated games of those three sizes, plus the stored exact answers from the present code on smaller versions (100 by 100, 10 by 10 and 500,000 nodes); timings from an optimised build. |
| 10 | Hand-worked cases with answers in comments: a three-player game with two pure equilibria, a three-player prize-sharing game with its fair shares, and a weighted vote of four parties; and a request for an exercise sheet of 12 questions at three difficulty levels from seed 2026. |
