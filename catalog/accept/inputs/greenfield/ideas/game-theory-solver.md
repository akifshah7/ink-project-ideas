# game-theory-solver — Game theory solver

## Persona

Economics lecturer who tries each change on generated games with answers known in advance and reports the equilibria, payoffs and worked steps the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, payoff, prints its name and runs a first smoke check: it builds the two-player matching-coins game, in which one player wins on a match and the other on a mismatch, and prints mixed equilibrium 1/2 1/2 with value 0. Use only the Rust standard library, no outside crates and no network. Generated game files, exercise sets, solutions and tournament tables all go under scratch/, which is not kept in the repository.

## Product thinking

I am an economics lecturer and I need a command-line tool that solves the games I set in class and in exams, and shows its working so students can follow. The hard part is exactness and completeness: answers must come out as fractions, not rounded decimals, every equilibrium has to be found and not just one, and awkward games with ties must not be quietly mishandled. It needs a file format for matrix and tree games, removal of dominated strategies, pure and mixed equilibria, a linear programming solver for zero-sum games, backward induction and games with hidden information, repeated games with strategy tournaments and population dynamics, auctions with simulated bidders, games with many players and coalitions, a generator of exercises with known answers, and step-by-step written solutions.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Matrix games, dominance and pure equilibria** (add) | I want a game theory solver in Rust called payoff, a command-line tool that solves games exactly and shows its working step by step. To start, I want to write a two-player game as a table of payoffs in a text file, with named strategies, and have the tool remove dominated strategies step by step, find each player's best replies, and list every equilibrium in pure strategies. Payoffs are whole numbers or fractions and must stay exact. | The eight classroom games give the answers in their comments, all 500 generated games report exactly the planted pure equilibria, the dominated strategies removed match the generator's record, and payoffs such as 7/3 print as fractions. | Eight classroom games written by hand with their answers in comments (a dilemma, a coordination game, a chicken game, matching coins and four others); and a seeded generator of 500 games from 2 by 2 to 8 by 8 that plants a chosen number of pure equilibria and dominated strategies and records them. | See S1 | None new |
| 2 | **Mixed equilibria for two players** (add) | Most interesting games have no equilibrium in pure strategies. Find the mixed ones: for zero-sum games give the value and best mixtures by linear programming, and for general two-player games find every equilibrium by going through the possible sets of strategies in use. Everything in exact fractions. | The hand-worked answers match as fractions, all 300 zero-sum games give the known value exactly, every planted equilibrium appears among those found, and each reported equilibrium passes a separate check that no player can gain by switching to any pure strategy. | Hand-worked 2 by 2 and 3 by 3 games with mixed answers in comments; a generator of 300 zero-sum games up to 10 by 10 built so the value and one best mixture are known; and 200 general games up to 5 by 5 with a planted fully mixed equilibrium. | See S2 | None new |
| 3 | **Exact fractions and game tables made uniform** (refactor) | From what you have told me, exact fractions were bolted on: some routines use them, some convert to decimals and back, the linear program has its own fraction code, and tables are passed around as bare nested lists with strategy names kept separately. Tree games and repeated games are next and will lean on all of this, so tidy it now. I want one number type used everywhere and one description of a game that carries its names with it. No answer or printed step may change. | The whole test suite passes; all stored outputs are reproduced byte for byte; a search finds no decimal arithmetic in any solving routine; time to solve the 200 general games is within a stated small margin; and the notes on how the program is organised describe the number type and the game model. | The eight classroom games, the 500 pure-strategy games, the 300 zero-sum and 200 general games, each with its stored full output including worked steps, tableaux and equilibrium lists. | See S3 | None new |
| 4 | **Tree games and backward induction** (add) | Now games played in turns. Let me describe a game tree in a text file, who moves where, what moves they have, chance moves with probabilities, and payoffs at the ends, and solve it by working backwards from the ends. Show the chosen move at every decision point and the path that play follows. | The five classroom trees give the answers in their comments, all 300 generated trees match the recorded solution at every decision point, the expected payoff at the chance tree's root is the exact fraction, and the path of play is printed from root to end. | Five classroom trees by hand with answers in comments (an entry game, an ultimatum game with four offers, a centipede of six steps, a take-away game, and one with a chance move); and a generator of 300 random trees of up to 2,000 nodes with distinct payoffs so the backward solution is unique and recorded. | See S4 | None new |
| 5 | **Hidden information and beliefs** (add) | In many games a player does not know exactly what has happened: cards are hidden, or moves are made at the same time. Let the tree group nodes a player cannot tell apart, solve such games with strategies that say what to do in each group, and include games where one side has a private type, such as signalling games, with the beliefs that support each equilibrium. | The bluffing game gives the hand-worked bluffing and calling frequencies as fractions and its value, the signalling game lists its separating and pooling equilibria with beliefs, and for all 100 generated trees the equilibria found on the tree match those of the table form. | Hand-worked cases with answers in comments: a simultaneous-move game written as a tree, a tiny bluffing card game with two cards and one bet, and a signalling game with two types and two messages; plus a generator of 100 small hidden-information trees whose table form is solved separately for comparison. | See S5 | None new |
| 6 | **Awkward games that give wrong answers** (reliability) | If this gives one wrong answer in front of a class I will stop trusting it, so go looking for where it could. Build games that are awkward on purpose, with ties, repeated rows, zero payoffs and equilibria on the edge, check each method against another method that should agree, and go through every way a game file can be malformed. Fix what you find, with a test for each that would have caught it, and tell me what turned up. | The reply lists each fault with its cause; every fix has a named test that fails on the old code; the strategy-set search, the path method and the linear program agree wherever more than one applies across the 1,000 games; and every awkward game ends in a checked answer or a clear message. | A generator of awkward games: all payoffs equal, duplicated rows and columns, a 1 by 1 game, 1 by n games, games where every cell is an equilibrium, games with a continuum of equilibria, trees of one node, trees with zero-probability chance moves, and trees 5,000 moves deep; plus 1,000 seeded random games small enough to solve by brute force over a fine grid. | See S6 | None new |
| 7 | **Repeated games, tournaments and population dynamics** (add) | My favourite lectures are on cooperation. Let a base game be played over and over, with strategies written as small machines that react to what the other side did, such as copying the last move or punishing forever. Run round-robin tournaments, work out exact long-run payoffs with discounting, and show how a population of strategies shifts over generations. | The four hand-worked discounted payoffs match as fractions, a 200-round tournament prints a ranked table whose pairwise scores match a slow move-by-move replay, and a population run from equal shares prints each strategy's share per generation, summing to one. | The dilemma game with a strategy file of 12 named machines; hand-worked discounted payoffs for four pairings; and a generator of random machines with up to 6 states. | See S7 | None new |
| 8 | **Auctions with simulated bidders** (add) | Add auctions. I want first-price and second-price sealed bids, rising and falling open auctions, and the all-pay kind, with bidders whose values are drawn at random. Give the equilibrium bidding rule where one is known, simulate many auctions to measure the seller's revenue and how often the keenest bidder wins, and let me test what happens when bidders bid differently. | For each format and bidder count the simulated average revenue is within half a percent of the hand-derived expectation, the four standard formats give the same average revenue within that margin, and bidding one's true value is shown never to lose against any alternative in the second-price format. | Settings for 2 to 10 bidders with values drawn evenly between 0 and 100 from a seed, the hand-derived equilibrium bid rules and expected revenues for those settings, and 200,000 simulated auctions per setting. | See S8 | None new |
| 9 | **Research-sized games solved in reasonable time** (optimise) | A colleague wants to use this for research-sized games and it crawls. Measure three cases first: a 300 by 300 zero-sum game, all equilibria of a 13 by 13 general game, and backward induction on a tree of five million nodes. Tell me where the time and memory go in each, then speed them up. Exact answers must stay exact and identical. | A table gives time and peak memory for the three cases before and after; the reply says where the time went in each; the after figures are clearly better; and the answers on the smaller versions are identical to the stored ones, fraction for fraction. | Seeded generated games of those three sizes, plus the stored exact answers from the present code on smaller versions (100 by 100, 10 by 10 and 500,000 nodes); timings from an optimised build. | See S9 | None new |
| 10 | **Many players, coalitions and exercise sets** (add) | Finish with what I need for the second half of the course and for setting work. Games with three or more players, cooperative games where groups form and share a prize, voting power, and a generator that produces exercise sheets with full solutions, graded by difficulty, so every student can have a different paper. | The three-player game's pure equilibria match, the fair shares equal the hand-worked fractions and sum to the whole prize, the voting power figures match, and the exercise sheet and its solution sheet are written with 12 questions whose answers the solver confirms. | Hand-worked cases with answers in comments: a three-player game with two pure equilibria, a three-player prize-sharing game with its fair shares, and a weighted vote of four parties; and a request for an exercise sheet of 12 questions at three difficulty levels from seed 2026. | See S10 | None new |

## Session plans

### S1 — Matrix games, dominance and pure equilibria (add)

**Turn-1 intent:** I want a game theory solver in Rust called payoff, a command-line tool that solves games exactly and shows its working step by step. To start, I want to write a two-player game as a table of payoffs in a text file, with named strategies, and have the tool remove dominated strategies step by step, find each player's best replies, and list every equilibrium in pure strategies. Payoffs are whole numbers or fractions and must stay exact.

**Fixtures:** Eight classroom games written by hand with their answers in comments (a dilemma, a coordination game, a chicken game, matching coins and four others); and a seeded generator of 500 games from 2 by 2 to 8 by 8 that plants a chosen number of pure equilibria and dominated strategies and records them.

**Hidden checks:** The eight classroom games give the answers in their comments, all 500 generated games report exactly the planted pure equilibria, the dominated strategies removed match the generator's record, and payoffs such as 7/3 print as fractions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the planted equilibria are all found | Print the working: at each round of elimination say which strategy is removed, which one dominates it and whether strictly or weakly, and show the smaller table that remains. | For a 4 by 4 game needing three rounds the output shows three numbered steps each naming the removed and the dominating strategy, ending in the generator's recorded reduced game. |
| With each elimination step shown | Handle the trap in weak dominance, where the order of removal can change what is left: report when the order matters and list the different end results. | A hand-written game whose result depends on order prints both end tables with the orders that lead to them, and strict-only elimination gives a single result. |
| Where a strategy is beaten only by a mixture | Detect strategies that no single strategy dominates but a mix of two or more does, and show the mixing weights that do it. | A 3 by 2 game written so the middle row is dominated only by a half-and-half mix of the others reports that row as dominated with weights 1/2 and 1/2. |
| When a game file has a mistake | Give the line and the reason for a ragged table, a repeated strategy name, a payoff that is not a number or a zero denominator, and refuse to solve. | Four broken game files each produce a message with the line number and fault and a non-zero exit, with no solution printed. |
| Once malformed files are refused | Classify each game: zero-sum or not, symmetric or not, whether it is a dilemma, a coordination game or a contest of nerve in the 2 by 2 case, and which outcomes cannot be improved for one player without hurting the other. | The eight classroom games are each labelled with the type in their comments, and the list of unimprovable outcomes matches a brute-force comparison in a test. |
| Given games sorted into types | Add security levels: each player's best guaranteed payoff in pure strategies, and whether the game has a saddle point, with the reasoning printed. | For 100 generated zero-sum games the saddle point is reported exactly when the two security levels are equal, matching the generator's record. |

### S2 — Mixed equilibria for two players (add)

**Turn-1 intent:** Most interesting games have no equilibrium in pure strategies. Find the mixed ones: for zero-sum games give the value and best mixtures by linear programming, and for general two-player games find every equilibrium by going through the possible sets of strategies in use. Everything in exact fractions.

**Fixtures:** Hand-worked 2 by 2 and 3 by 3 games with mixed answers in comments; a generator of 300 zero-sum games up to 10 by 10 built so the value and one best mixture are known; and 200 general games up to 5 by 5 with a planted fully mixed equilibrium.

**Hidden checks:** The hand-worked answers match as fractions, all 300 zero-sum games give the known value exactly, every planted equilibrium appears among those found, and each reported equilibrium passes a separate check that no player can gain by switching to any pure strategy.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every reported equilibrium passes the no-gain check | Write the linear programming solver so it cannot cycle on ties, and print the tableau after each pivot when I ask for the working. | A zero-sum game built to cause ties at every pivot ends with the right value, and the working shows each tableau with the entering and leaving variable named. |
| With pivots shown | For 2 by n and n by 2 zero-sum games, produce the graphical method as text: the lines, where they cross, and which crossing gives the value, as I would draw it on the board. | For a 2 by 4 game the output lists four lines, the crossing points on the lower envelope with exact coordinates, and the highest of them, equal to the value from the linear program. |
| Where a game has a whole range of equilibria | Report the range properly, as the end points of a segment or the corners of a region, and say clearly that every mixture between them is also an equilibrium. | A hand-written game with a line of equilibria prints two end points and the word segment, and three sampled points between them pass the no-gain check. |
| Should the search over strategy sets be slow at 8 by 8 | Add a second way of finding equilibria that follows a path of pivots from a starting label, reaching one equilibrium quickly, and by varying the start often several. | On 100 generated 8 by 8 games the path method returns an equilibrium that passes the no-gain check every time, and each is among those found by the full search. |
| Now that two methods agree | For each equilibrium print both players' expected payoffs, mark which equilibria are better for both than others, and which use dominated strategies. | In the coordination classroom game the three equilibria are listed with payoffs, and the one better for both is marked as such. |
| For a pair of mixtures I supply | Add a check command: say whether my proposed mixtures are an equilibrium, and if not, name the player and the pure strategy that would gain and by how much. | A true equilibrium is confirmed, and a slightly altered one is rejected naming a profitable switch with the exact gain as a fraction. |

### S3 — Exact fractions and game tables made uniform (refactor)

**Turn-1 intent:** From what you have told me, exact fractions were bolted on: some routines use them, some convert to decimals and back, the linear program has its own fraction code, and tables are passed around as bare nested lists with strategy names kept separately. Tree games and repeated games are next and will lean on all of this, so tidy it now. I want one number type used everywhere and one description of a game that carries its names with it. No answer or printed step may change.

**Fixtures:** The eight classroom games, the 500 pure-strategy games, the 300 zero-sum and 200 general games, each with its stored full output including worked steps, tableaux and equilibrium lists.

**Hidden checks:** The whole test suite passes; all stored outputs are reproduced byte for byte; a search finds no decimal arithmetic in any solving routine; time to solve the 200 general games is within a stated small margin; and the notes on how the program is organised describe the number type and the game model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With every stored output reproduced | Make the number type safe for big cases: whole numbers of any size underneath, so a 10 by 10 game with awkward payoffs cannot overflow, with fractions always in lowest terms. | A 10 by 10 zero-sum game with five-digit prime payoffs gives a value whose numerator and denominator have more than 20 digits, and the no-gain check passes exactly. |
| Next, for the solving routines | Elimination, the strategy-set search, the linear program and the path method each solve small systems of equations in their own way. Give them one shared exact equation solver. | One equation solver is used by all four by search, outputs are unchanged, and the reply states how many lines of duplicated code went. |
| Where the worked steps are built by print statements inside the solvers | Separate the working from the solving: solvers record steps as data, and one writer turns steps into text, so the same steps can later be printed briefly or in full. | Solvers contain no printing by search, brief and full modes exist for all four methods, and full mode reproduces the stored text exactly. |
| Should reading game files be tangled with checking them | Split reading into parsing the text, then checking the game, with every problem reported with its line, and let games also be built directly in tests without files. | The four broken files give the same messages as before, and at least ten tests now build games in memory. |
| Once reading is split | Give the tool one error type that separates file mistakes, games outside what a method can handle, and internal limits, with consistent wording and exit statuses. | A test triggers each kind and matches the stored messages and statuses, with no error built from loose text elsewhere. |
| Before tree games go in, provided no printed step has moved | Lay the crate out by job, numbers, game model, file reading, dominance, equilibria, linear programming, step writer, generators, commands, and bring the notes up to date. | The build and tests pass with no warnings, the test count is the same or higher, and the notes list each module with a line on what it owns. |

### S4 — Tree games and backward induction (add)

**Turn-1 intent:** Now games played in turns. Let me describe a game tree in a text file, who moves where, what moves they have, chance moves with probabilities, and payoffs at the ends, and solve it by working backwards from the ends. Show the chosen move at every decision point and the path that play follows.

**Fixtures:** Five classroom trees by hand with answers in comments (an entry game, an ultimatum game with four offers, a centipede of six steps, a take-away game, and one with a chance move); and a generator of 300 random trees of up to 2,000 nodes with distinct payoffs so the backward solution is unique and recorded.

**Hidden checks:** The five classroom trees give the answers in their comments, all 300 generated trees match the recorded solution at every decision point, the expected payoff at the chance tree's root is the exact fraction, and the path of play is printed from root to end.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 300 trees match at every decision point | Print the working backwards in order, deepest decisions first, stating at each node the payoffs of each move and which is chosen, in a form a student could copy. | The six-step centipede prints six numbered steps from last decision to first, each with the compared payoffs and the choice. |
| When a player is indifferent between two moves | Do not pick one silently: report every solution that ties allow, and say how many there are. | A hand-written tree with two ties prints 4 solutions, and a generated tree with no ties prints exactly 1. |
| With ties handled | Turn a tree into its table form, listing each player's complete plans, and find the equilibria of the table that the backward solution rules out as resting on empty threats. | For the entry game the table has the expected plans, two pure equilibria are found, and one is marked as relying on a threat that would not be carried out. |
| Where a tree is drawn rather than read | Print the tree as indented text with the chosen moves marked, and write a plain image file of it with node and branch counts I can check. | The text tree marks one move per decision node, and the image's reported node and branch counts equal those in the game file. |
| Should a game be too deep to write out by hand | Let trees be described by rules in the file, such as a pile of counters from which players alternately take one to three, and expand them, merging positions that are the same. | A take-away game with 30 counters is solved with the winning first move stated, the number of distinct positions is printed as 31 or close to it, and the answer matches the known rule for such games. |
| For bargaining over several rounds | Add alternating-offer bargaining with a shrinking prize over a set number of rounds, solved backwards, with the split at each round shown. | For three rounds with given shrink rates the first offer matches a hand-worked fraction, and with many rounds the split approaches the long-run formula's value, printed alongside. |

### S5 — Hidden information and beliefs (add)

**Turn-1 intent:** In many games a player does not know exactly what has happened: cards are hidden, or moves are made at the same time. Let the tree group nodes a player cannot tell apart, solve such games with strategies that say what to do in each group, and include games where one side has a private type, such as signalling games, with the beliefs that support each equilibrium.

**Fixtures:** Hand-worked cases with answers in comments: a simultaneous-move game written as a tree, a tiny bluffing card game with two cards and one bet, and a signalling game with two types and two messages; plus a generator of 100 small hidden-information trees whose table form is solved separately for comparison.

**Hidden checks:** The bluffing game gives the hand-worked bluffing and calling frequencies as fractions and its value, the signalling game lists its separating and pooling equilibria with beliefs, and for all 100 generated trees the equilibria found on the tree match those of the table form.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After tree and table solutions match | Check that trees make sense: reject files where nodes grouped together have different moves available, and report whether each player always remembers their own past moves. | A file grouping nodes with different moves is refused with the group named, and a hand-written forgetful-player tree is reported as such. |
| With badly formed trees refused | Solve two-player zero-sum hidden-information trees directly from the tree by a linear program over sequences of moves, without building the huge table. | For a bluffing game with 6 cards and two bets the direct method's value equals the table method's on a smaller version and its program size is printed as far smaller than the table. |
| Where an equilibrium rests on odd beliefs | For each equilibrium of a signalling game, print the beliefs after every message including unused ones, and say whether the beliefs pass a reasonableness test that discards unbelievable threats. | In a hand-worked signalling game with two pooling equilibria, one is marked as failing the reasonableness test with the reason stated. |
| Should there be more than one sub-game | Find every sub-game of a tree, solve each, and report the equilibria of the whole game that are also equilibria in every sub-game. | A tree with two sub-games lists both, and the count of whole-game equilibria that survive is lower than the count in the table form, with each rejected one explained. |
| Now that sub-games are found | Add games where types are drawn by chance and players know only their own, written compactly as a table per type combination, and find the equilibria in type-by-type strategies. | A two-type entry game gives the hand-worked strategy for each type, and each type's expected payoff from switching is shown to be no higher. |
| Given equilibria by type | Let players make small mistakes: compute what happens when every move is played by accident with a tiny chance, and report which equilibria survive as the chance shrinks. | For a classroom game with one fragile and one robust equilibrium, the robust one is reported as surviving and the fragile one as not, with the sequence of mistake sizes printed. |

### S6 — Awkward games that give wrong answers (reliability)

**Turn-1 intent:** If this gives one wrong answer in front of a class I will stop trusting it, so go looking for where it could. Build games that are awkward on purpose, with ties, repeated rows, zero payoffs and equilibria on the edge, check each method against another method that should agree, and go through every way a game file can be malformed. Fix what you find, with a test for each that would have caught it, and tell me what turned up.

**Fixtures:** A generator of awkward games: all payoffs equal, duplicated rows and columns, a 1 by 1 game, 1 by n games, games where every cell is an equilibrium, games with a continuum of equilibria, trees of one node, trees with zero-probability chance moves, and trees 5,000 moves deep; plus 1,000 seeded random games small enough to solve by brute force over a fine grid.

**Hidden checks:** The reply lists each fault with its cause; every fix has a named test that fails on the old code; the strategy-set search, the path method and the linear program agree wherever more than one applies across the 1,000 games; and every awkward game ends in a checked answer or a clear message.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the methods agree on the 1,000 games | Look hard at degenerate games, where the usual assumption of unique answers fails and the search can miss equilibria or report the same one many times. Make the output complete and free of repeats. | On 50 hand-chosen degenerate games the set of reported corner equilibria equals one produced by a separate exhaustive method in the tests, with no duplicates. |
| Where numbers grow very large | Push the exact arithmetic: payoffs with twelve-digit numerators, long chains of pivots, and chance moves with probabilities like 1/997, and look for overflow, slowness or fractions not in lowest terms. | A sweep of 200 large-number games finishes with every answer passing the exact no-gain check, and the largest number of digits seen is printed. |
| For every way a file can be malformed | Feed cut-off files, probabilities that do not sum to one, payoffs for the wrong number of players, cycles in a tree, unknown node names and empty files. Each must give line and reason. | A table-driven test of at least 35 malformed files ends each with a message naming the line and a non-zero exit, with no panic text. |
| Should deep trees exhaust the stack | Make every tree routine work on trees 100,000 moves deep and a million nodes wide, without deep recursion, and set clear limits where a table form would be impossibly big. | A 100,000-deep chain tree is solved, and asking for the table form of a tree with billions of plans is refused with the count stated. |
| With the solvers hardened | Check the worked steps themselves: write a small checker that reads the printed working and verifies each step follows, each elimination is justified and each pivot is correct, and run it over all saved outputs. | The step checker passes every saved working, and a deliberately altered step in a test copy is caught with its step number. |
| Before moving on, assuming the hunt has gone quiet | Run a long randomised comparison: random games and trees from seeds, solved by every applicable method, with the seed printed for any disagreement. | A run of 5,000 seeds prints zero disagreements, and re-running one seed reproduces identical output. |

### S7 — Repeated games, tournaments and population dynamics (add)

**Turn-1 intent:** My favourite lectures are on cooperation. Let a base game be played over and over, with strategies written as small machines that react to what the other side did, such as copying the last move or punishing forever. Run round-robin tournaments, work out exact long-run payoffs with discounting, and show how a population of strategies shifts over generations.

**Fixtures:** The dilemma game with a strategy file of 12 named machines; hand-worked discounted payoffs for four pairings; and a generator of random machines with up to 6 states.

**Hidden checks:** The four hand-worked discounted payoffs match as fractions, a 200-round tournament prints a ranked table whose pairwise scores match a slow move-by-move replay, and a population run from equal shares prints each strategy's share per generation, summing to one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After tournament scores match the replay | Add noise: each move is flipped by accident with a small chance, from a seed, and show how the ranking changes. Unforgiving strategies should suffer. | With 5 percent noise and a fixed seed the table repeats exactly, and the punish-forever strategy's rank is lower than without noise, with both tables printed. |
| With noise in play | Work out exactly, not by playing rounds, the long-run average payoff of any two machines, by finding the cycle their joint state falls into, with and without noise. | The exact average for 20 machine pairs equals the simulated average over a million rounds to three figures, and without noise it is an exact fraction. |
| Where cooperation depends on patience | For a punishing strategy pair, work out the smallest discount factor at which cooperating is an equilibrium, show the one-shot deviation comparison, and do it for any base game. | For the classroom dilemma the threshold equals the hand-worked fraction, and just below it the tool names the profitable deviation and its gain. |
| Should a newcomer be able to invade | Test each strategy for stability against invasion by each other strategy in small numbers, and list which populations can resist all the rest. | A 12 by 12 invasion table is printed, always-defect is reported as resisting invasion by always-cooperate, and the result matches a direct population run started at 99 to 1. |
| Now that invasion is tested | Add other update rules for the population, copying the best neighbour on a grid and random pairing with mutation, and report whether shares settle, cycle or one strategy takes over. | A three-strategy cyclic game is reported as cycling with its period estimated, and a grid run from a fixed seed prints the same final counts twice. |
| Given a zoo of machines | Search for good machines: evolve machines of up to 6 states against the 12 named ones and report the best found, written out state by state. | The best evolved machine scores at least as much as the best named strategy in the tournament, and its printed state table reproduces its score when loaded back. |

### S8 — Auctions with simulated bidders (add)

**Turn-1 intent:** Add auctions. I want first-price and second-price sealed bids, rising and falling open auctions, and the all-pay kind, with bidders whose values are drawn at random. Give the equilibrium bidding rule where one is known, simulate many auctions to measure the seller's revenue and how often the keenest bidder wins, and let me test what happens when bidders bid differently.

**Fixtures:** Settings for 2 to 10 bidders with values drawn evenly between 0 and 100 from a seed, the hand-derived equilibrium bid rules and expected revenues for those settings, and 200,000 simulated auctions per setting.

**Hidden checks:** For each format and bidder count the simulated average revenue is within half a percent of the hand-derived expectation, the four standard formats give the same average revenue within that margin, and bidding one's true value is shown never to lose against any alternative in the second-price format.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the four formats give equal revenue | Add a reserve price: show how revenue changes as it rises, find the best reserve by search, and compare it with the hand-derived best. | A table prints revenue for ten reserve prices with a peak, and the best found is within 1 of the hand-derived value of 50 for the even 0 to 100 case. |
| With reserves working | Find the equilibrium bid rule numerically when I change the value distribution, by repeatedly letting each bidder best-reply to the others, and check it against the formula in the even case. | In the even case the numerically found rule is within 1 percent of the formula at 20 value points, and for a skewed distribution no sampled deviation gains more than a printed small amount. |
| Where bidders dislike risk | Give bidders a risk attitude and show that first-price revenue then exceeds second-price revenue, breaking the equality. | With risk-averse bidders the table shows first-price revenue above second-price by a printed margin beyond simulation error, and with neutral bidders the gap is within error. |
| Should the prize be worth the same to everyone | Add common-value auctions where each bidder sees a noisy signal of one true value, and show the trap: naive bidders who bid their signal lose money on average when they win. | Over 100,000 auctions the naive winner's average profit is negative and printed, and bidders who shade by the derived amount have average profit at or above zero. |
| Now that the winner's trap is shown | Sell several identical items: uniform-price and pay-your-bid rules with bidders wanting up to two units, and report revenue and how often items go to those who value them most. | For 5 bidders and 3 items both rules print revenue and an efficiency percentage, and a hand-worked example with listed bids gives the expected winners and payments. |
| For bidders who collude | Let a ring of bidders agree that only their keenest member bids seriously, and measure the seller's loss and the ring's gain in each format. | With a ring of 3 among 6 bidders the seller's average revenue falls by a printed amount in the second-price format, and the ring's total gain is positive. |

### S9 — Research-sized games solved in reasonable time (optimise)

**Turn-1 intent:** A colleague wants to use this for research-sized games and it crawls. Measure three cases first: a 300 by 300 zero-sum game, all equilibria of a 13 by 13 general game, and backward induction on a tree of five million nodes. Tell me where the time and memory go in each, then speed them up. Exact answers must stay exact and identical.

**Fixtures:** Seeded generated games of those three sizes, plus the stored exact answers from the present code on smaller versions (100 by 100, 10 by 10 and 500,000 nodes); timings from an optimised build.

**Hidden checks:** A table gives time and peak memory for the three cases before and after; the reply says where the time went in each; the after figures are clearly better; and the answers on the smaller versions are identical to the stored ones, fraction for fraction.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Most time in the linear program goes on arithmetic with huge fractions. Work with whole numbers and a common denominator through the pivots, and report the size of the numbers before and after. | Time for the 300 by 300 game and the average digit count per entry are printed before and after, both lower after, with the same exact value. |
| Where the big-number arithmetic itself is slow | Speed up multiplication, division and greatest-common-divisor on large whole numbers, with a fast path for values that fit in one machine word. | A benchmark of a million mixed operations is faster by a printed factor, and a test of 100,000 random operations agrees with the earlier slow code. |
| Next, for the search over strategy sets | Prune it: skip sets ruled out by dominance, check the cheaper conditions first, and avoid re-solving equations shared between neighbouring sets. | Sets examined and time for the 13 by 13 game are printed before and after, both far lower after, and the equilibria on the 10 by 10 version are identical. |
| Should the search still be the bottleneck | Spread it over processor cores with standard threads, with the list of equilibria coming out in the same order whatever the thread count. | Time is printed for 1, 4 and 8 threads, lower with more, and the output is byte-identical across them. |
| With matrix games quick | Lay the five-million-node tree out compactly in flat arrays and solve it in one backward sweep, and for rule-described games recognise repeated positions with a lookup table. | Time and bytes per node are printed before and after for the big tree, both lower, and the 500,000-node answer matches the stored one. |
| Before leaving the subject, given identical exact answers | Check that small classroom games did not get slower from the heavier machinery, and that tournaments and auction simulations gained too: time the 12-machine tournament and 200,000 auctions. | A table shows the eight classroom games, the tournament and the auction run before and after this session, none slower beyond a stated margin, all outputs unchanged. |

### S10 — Many players, coalitions and exercise sets (add)

**Turn-1 intent:** Finish with what I need for the second half of the course and for setting work. Games with three or more players, cooperative games where groups form and share a prize, voting power, and a generator that produces exercise sheets with full solutions, graded by difficulty, so every student can have a different paper.

**Fixtures:** Hand-worked cases with answers in comments: a three-player game with two pure equilibria, a three-player prize-sharing game with its fair shares, and a weighted vote of four parties; and a request for an exercise sheet of 12 questions at three difficulty levels from seed 2026.

**Hidden checks:** The three-player game's pure equilibria match, the fair shares equal the hand-worked fractions and sum to the whole prize, the voting power figures match, and the exercise sheet and its solution sheet are written with 12 questions whose answers the solver confirms.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the fair shares sum to the prize | Add the set of divisions no group would walk away from: say whether it is empty, list its corner points, and check whether the fair shares lie inside it. | A hand-worked three-player game lists the expected corner points, a game with an empty set is reported as such, and the inside-or-not answer matches the hand-worked one. |
| With stable divisions listed | Handle larger cooperative games: with 20 players the fair shares cannot be found by listing every ordering, so estimate them by sampling orderings with an error figure, and compute exactly when the game has a simple structure. | For a 20-player weighted vote the sampled shares are within the printed error of an exact method for that structure, and they sum to one. |
| Where three or more players mix | Find mixed equilibria of three-player games numerically and then confirm each exactly where possible, and say when an answer is only approximate. | For a hand-worked three-player game the mixed equilibrium is found to six figures and marked approximate or exact, and no player gains more than a printed tiny amount by switching. |
| Should the exercise sheet repeat itself | Make the generator aim for variety and a named difficulty: number of steps of elimination needed, whether fractions are friendly, whether there is a trap such as a weakly dominated equilibrium. Tag each question with what it tests. | A sheet of 30 questions has no two with the same table up to relabelling, each is tagged, and the hard ones need more solver steps than the easy ones on average, with both averages printed. |
| Now that sheets are varied | Add marking: read a student's answer file, say which parts are right, give part marks for correct working that ends in a slip, and report class totals. | For 40 generated answer files with planted slips the marks match the planted scheme, and a correct mixed equilibrium written as decimals to three places is accepted. |
| To round off the course material | Produce a full set: 100 different papers of 8 questions each across matrix games, trees, repeated games and auctions, with solutions, and verify every answer by a second method before writing. | 200 files are written, the run prints that every answer was confirmed by a second method, and the time taken is stated. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
