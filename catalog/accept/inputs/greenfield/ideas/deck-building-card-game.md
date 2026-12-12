# deck-building-card-game — Deck-building card game

## Persona

Card game designer who tries each change on a realistic card set and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I design card games and I need a tool on my own machine to try out an original deck-building game before I print anything. The hard part is that cards change the rules as they are played: effects chain into other effects, some last for several turns, and the order they resolve in can decide who wins. I need card and set files I can edit by hand, a rules engine that plays full games exactly, a market for buying cards, computer players of different strength, and thousands of simulated games that tell me which cards are too strong or never bought. Games must be saved as logs that replay move for move, and I want tournament reports I can read at the end.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Card and deck files** (add) | I want to write my cards in plain text files, with a name, cost, type and what the card does, and have the tool load them and build each player's starting deck. Make a sample set of about 40 original cards so we have something to work with. | The load command prints 40 cards with name, cost, type and effect text, and each of two players gets a 10-card starting deck listed by name. | A generated card file of 40 original cards across 4 types with costs from 0 to 8, plus a starting-deck rule of 10 cards per player. | See S1 | None new |
| 2 | **Turn structure** (add) | Now make a turn work: draw five, play cards for coins and attack points, then clean up and draw a new hand, with the discard pile reshuffled when the deck runs out. Play a short two-player game from a script of moves and print what happened each turn. | The turn printout shows a five-card draw, coins and attack totals for each turn, and at least one reshuffle line when a deck runs out; card counts per player stay constant across hand, deck and discard pile. | A generated move script of 12 turns for a two-player game with seed 11, using the 40-card sample set and 10-card starting decks. | See S2 | None new |
| 3 | **Effects engine** (add) | Cards need to do things. Let me write effects in the card file (draw cards, gain coins, deal damage, heal, make the other player discard, remove a card from my deck for good) and have the engine carry them out in the order written. | The turn printout lists each effect in written order and the hand size, coins, health, discard pile and removed-card count after each match the values in the tests. | A generated set of 18 test cards, three for each of the six effect kinds, plus a 6-turn move script that plays each one. | See S3 | None new |
| 4 | **Market and buying** (add) | Add the market: a row of five cards dealt from a shared market deck plus a few piles that are always available, where I spend coins to buy and the bought card goes to my discard pile. The row should refill as cards are bought. | After each buy the printout shows the coins spent, the bought card on the buyer's discard pile and a row refilled to five cards; the total number of cards across market deck, row, piles and players never changes. | A generated market deck of 60 cards with costs 1 to 8 and three always-available piles of 10 cards each, with a buy script of 15 purchases. | See S4 | None new |
| 5 | **Triggered and lasting effects** (add) | I need cards that react and cards that stay. Add triggers such as "when you buy a card", "when you take damage" and "at the start of your turn", and cards that stay in play for several turns or until something destroys them. | The turn log shows each trigger firing once on its event and each lasting card still in play for its stated number of turns, then leaving play on the right turn. | A generated set of 12 trigger cards (four each for buy, damage and turn-start triggers) and 6 lasting cards that stay 2 to 4 turns, with a 10-turn move script. | See S5 | None new |
| 6 | **Computer players** (add) | Give me computer players so games can run by themselves. Start with one that picks random legal moves and one that follows simple sense: play everything, then buy the most expensive card it can afford. | All 100 games finish without an illegal move, the win counts printed add up to 100, and the simple-sense player wins more than half. | A generated batch of 100 game seeds for games between the random player and the simple-sense player on the 40-card sample set. | See S6 | None new |
| 7 | **Card balance simulation** (add) | Now the reason I wanted this: run a few thousand games between the computer players and tell me which cards are too strong, too weak or never bought. | The report lists cards under too strong, too weak and never bought, and the two planted cards appear under the right headings. | A generated run of 3,000 game seeds between the three profile players on the sample set, with two cards planted as too strong and too weak by changed costs. | See S7 | None new |
| 8 | **Expansion sets** (add) | I want to add expansions without touching the base set. Let an expansion be its own folder of card files that adds new cards, a new card type and a new keyword or two, and let me choose which sets a game uses. | A game started with base only lists 40 cards, a game with base plus expansion lists 48 and includes the new type, and the base set files are unchanged. | A generated expansion folder of 8 cards with one new card type and one new keyword, alongside the 40-card base set. | See S8 | None new |
| 9 | **Game logs and replay** (add) | Save every game as a log file I can read and replay. The log should hold the sets used, the seed, every move and every choice, and replaying it must reach exactly the same final position. | Replaying each of the 20 logs reaches a final position whose printed state matches the one stored at the end of the original game, value for value. | A generated set of 20 complete games between computer players, each saved as a log file with sets, seed, moves and choices. | See S9 | None new |
| 10 | **Tournament mode and reports** (add) | Finish with tournaments: a list of player profiles and deck choices play everyone against everyone over many games, and I get a standings report in a text file. | A standings text file is written with one row per entrant, wins and losses that sum to 300 games across the table, and rows in order of wins. | A generated entrant list of 6 profile and deck pairings playing every pairing 20 times, 300 games in all, from seed 21. | See S10 | None new |

## Session plans

### S1 — Card and deck files (add)

**Turn-1 intent:** I want to write my cards in plain text files, with a name, cost, type and what the card does, and have the tool load them and build each player's starting deck. Make a sample set of about 40 original cards so we have something to work with.

**Fixtures:** A generated card file of 40 original cards across 4 types with costs from 0 to 8, plus a starting-deck rule of 10 cards per player.

**Hidden checks:** The load command prints 40 cards with name, cost, type and effect text, and each of two players gets a 10-card starting deck listed by name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report every problem in a card file with the line number and card name (missing cost, unknown card type, two cards with the same name) and keep reading so I see all the problems in one go. | A generated card file with 6 planted faults (two missing costs, two unknown types, two repeated names) produces exactly 6 messages, each with the right line number and card name, in one run. |
| If the sample set loads | Add a deck list file that names cards and counts, and refuse lists that name a card not in the set or break the deck size limits, saying which line is wrong. | A valid 30-card deck list loads with correct counts, and three bad lists (unknown card, too few cards, too many copies) are each refused with the faulty line number. |
| Once deck lists load | Add shuffling from a seed number so the same seed always gives the same order, and print the first ten cards for two different seeds. | Running the shuffle twice with seed 7 prints the same first ten cards, and seed 8 prints a different ten. |
| If shuffling is repeatable | Add a command that prints a set summary: how many cards by type and by cost, the average cost, and any cost that has no cards at all. | The summary's counts by type and by cost each add up to 40, the printed average cost matches a hand sum in a test, and a cost with no cards is listed as empty. |
| Once the summary prints | Let one card file pull in other card files, and explain clearly when two files pull each other in a loop. | A main file that pulls in three other files loads all their cards, and two files that pull each other in give a message naming both files instead of hanging. |
| If a generated set of 2,000 cards loads slowly | Speed up loading and tell me the time before and after. | A generated 2,000-card set loads with the same card count before and after the change, and the output prints both load times with the second one lower. |

### S2 — Turn structure (add)

**Turn-1 intent:** Now make a turn work: draw five, play cards for coins and attack points, then clean up and draw a new hand, with the discard pile reshuffled when the deck runs out. Play a short two-player game from a script of moves and print what happened each turn.

**Fixtures:** A generated move script of 12 turns for a two-player game with seed 11, using the 40-card sample set and 10-card starting decks.

**Hidden checks:** The turn printout shows a five-card draw, coins and attack totals for each turn, and at least one reshuffle line when a deck runs out; card counts per player stay constant across hand, deck and discard pile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Refuse illegal moves with a clear reason (playing a card that is not in hand, acting in the wrong step, acting out of turn) and leave the game unchanged after a refused move. | A script with three illegal moves (card not in hand, wrong step, out of turn) prints a reason for each, and a state dump before and after each refused move is identical. |
| If the reshuffle works | Handle the case where deck and discard pile together hold fewer cards than the draw needs, and add a test for it. | A test with 3 cards left across deck and discard pile draws exactly 3 without error and the printout notes the short draw. |
| Once a scripted game runs to the end | Add the end-of-game rules: the game ends when a player's health reaches zero or three market piles are empty, and print final scores with the tie-break that was used. | One scripted game ends on zero health and another on three empty market piles, and each prints final scores and names the tie-break used. |
| If two players work | Support three and four players with a turn order, and skip a knocked-out player without breaking the order. | A four-player scripted game prints the turn order each round, and after one player is knocked out the order skips that player and keeps the rest in sequence. |
| Once illegal moves are refused | Add a command that lists every legal move for the current player in a given position. | For a fixed position the legal-moves command prints a list that a test matches against a hand-written list of expected moves. |
| If the list of legal moves is right | Save a game in the middle of a turn to a file and reopen it so play carries on with exactly the same hands, piles and shuffle order. | A game saved mid-turn and reopened, then played on with the same script, prints the same remaining turns as a run that was never saved. |

### S3 — Effects engine (add)

**Turn-1 intent:** Cards need to do things. Let me write effects in the card file (draw cards, gain coins, deal damage, heal, make the other player discard, remove a card from my deck for good) and have the engine carry them out in the order written.

**Fixtures:** A generated set of 18 test cards, three for each of the six effect kinds, plus a 6-turn move script that plays each one.

**Hidden checks:** The turn printout lists each effect in written order and the hand size, coins, health, discard pile and removed-card count after each match the values in the tests.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add effects that need a choice, such as picking a card from hand to discard or picking one of two options, let the move script supply the choice, and refuse a choice that is not allowed. | A script that supplies a valid choice carries out the chosen option, and a script that picks a card not in hand is refused with a message naming the allowed choices. |
| If choices work | Add conditions on effects such as "if you played another card of this colour this turn" or "if your discard pile holds ten or more cards", and add sample cards that use them. | Tests show each conditional sample card firing when its condition is met and doing nothing when it is not, for both the same-colour and ten-card discard pile cases. |
| Once conditions work | Add counted and repeated effects such as "gain one coin for each card of this type in play" and "do this twice". | A card giving one coin per card of a type in play yields 3 coins with three such cards in play, and a 'do this twice' card shows its effect twice in the turn printout. |
| If an effect text cannot be understood | Make the loader point to the exact word and line and list the effect words it knows. | A card file with a misspelled effect word on line 14 gives a message with line 14, the bad word and the full list of known effect words. |
| Once counted effects work | Handle effects that cannot be done in full (draw three with one card left, discard from an empty hand) under one stated rule, do as much as possible, and record it in the turn printout. | A draw-three with one card left draws one, a discard from an empty hand does nothing, and both are marked as partial in the turn printout. |
| If partial effects are recorded | Add a command that explains any card in plain sentences built from its effect text, and run it over the whole sample set. | The explain command prints at least one plain sentence for every card in the sample set with no card skipped and no raw effect words left unexplained. |

### S4 — Market and buying (add)

**Turn-1 intent:** Add the market: a row of five cards dealt from a shared market deck plus a few piles that are always available, where I spend coins to buy and the bought card goes to my discard pile. The row should refill as cards are bought.

**Fixtures:** A generated market deck of 60 cards with costs 1 to 8 and three always-available piles of 10 cards each, with a buy script of 15 purchases.

**Hidden checks:** After each buy the printout shows the coins spent, the bought card on the buyer's discard pile and a row refilled to five cards; the total number of cards across market deck, row, piles and players never changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Refuse buys that cost too much or name an empty slot, and when the market deck runs out let the row shrink without errors. | A buy that costs too much and a buy from an empty slot are both refused with a reason, and a game that empties the market deck prints rows of 4, 3 and fewer cards without error. |
| If the row refills | Add cards whose effects touch the market: clear a card from the row, buy a card straight to hand or to the top of the deck, make the next buy cheaper this turn. | Tests show a clear-card effect removing a named row card, a bought card arriving in hand and on top of the deck, and the next buy costing less in the same turn only. |
| Once discounts work | Make sure a price never goes below zero, apply several discounts in one stated order, and print the price working for a buy. | A buy with three discounts on a 2-cost card prints each step of the price working and ends at 0, never a negative number. |
| If the always-available piles work | Let the set file say how many copies of each card go in the market deck and piles, and scale the pile sizes by the number of players. | A set file stating copy counts gives a market deck of exactly that total, and pile sizes printed for 2, 3 and 4 players follow the stated scaling rule. |
| Once the set file controls the copies | Add a command that deals 10,000 opening rows from a set and reports how often each cost appears and the chance that nothing is affordable on the first turn. | The 10,000-row report prints a share for each cost that sums to 100 percent and one chance figure for nothing affordable, the same on two runs with one seed. |
| If the opening-row report prints | Add a second market style, chosen in the set file, where ten cards are picked per game and each has its own pile of ten, and tie the game end to empty piles. | A set file choosing the second style starts a game with ten piles of ten cards, and a scripted game ends when the stated number of piles are empty. |

### S5 — Triggered and lasting effects (add)

**Turn-1 intent:** I need cards that react and cards that stay. Add triggers such as "when you buy a card", "when you take damage" and "at the start of your turn", and cards that stay in play for several turns or until something destroys them.

**Fixtures:** A generated set of 12 trigger cards (four each for buy, damage and turn-start triggers) and 6 lasting cards that stay 2 to 4 turns, with a 10-turn move script.

**Hidden checks:** The turn log shows each trigger firing once on its event and each lasting card still in play for its stated number of turns, then leaving play on the right turn.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When several triggers fire at once, resolve them in a stated order (current player first, then the order the cards came into play) and print that order in the turn log. | A turn where four triggers fire together prints them in the stated order, current player's first and then by order of entry, and a test compares the log lines. |
| If the order is printed | Stop endless chains: detect a trigger loop, cut it at a stated limit, and report the cards involved. | Two cards built to trigger each other stop at the stated limit, and the log names both cards and the count reached. |
| Once loops are caught | Add lasting changes to other cards such as "all your attack cards deal one more" and "cards cost the other player one more", and make them end correctly when the card leaves play. | With an attack bonus card in play damage is one higher and buy prices for the other player are one higher, and both return to normal on the turn the card is destroyed. |
| If lasting changes end correctly | Add reaction cards played from the hand during another player's turn to block or reduce an attack, with the choice supplied by the move script. | A script that plays a reaction card on the other player's turn reduces the attack by the printed amount, and a script with no reaction takes full damage. |
| Once reactions work | Add replacement effects such as "instead of discarding this card put it on top of your deck" and "if you would take damage, discard a card instead", and state which one wins when two apply. | A test with two replacement effects on one event shows only the one named by the stated rule applying, and the log says which rule decided. |
| If two replacements are settled by a stated rule | Add countdown cards that do something after a set number of turns, and make sure a saved game reopens with countdowns and lasting cards intact. | A countdown card set to 3 fires on the third turn, and a game saved at countdown 2 reopens showing countdown 2 and the same lasting cards in play. |

### S6 — Computer players (add)

**Turn-1 intent:** Give me computer players so games can run by themselves. Start with one that picks random legal moves and one that follows simple sense: play everything, then buy the most expensive card it can afford.

**Fixtures:** A generated batch of 100 game seeds for games between the random player and the simple-sense player on the 40-card sample set.

**Hidden checks:** All 100 games finish without an illegal move, the win counts printed add up to 100, and the simple-sense player wins more than half.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a stronger player that plays the rest of the game out many times from each candidate move and picks the best, with a setting for how long it may think. | The look-ahead player takes a thinking-time setting, and the printout for one move shows more playouts with a longer setting than with a shorter one. |
| If the look-ahead player beats the simple one over 200 games | Prove it does not cheat: it must not know the order of its own deck or the cards in the other hand, and a test should show that. | A test swaps the hidden order of the player's deck and the other hand while keeping what is visible the same, and the look-ahead player's chosen move scores do not change. |
| Once it plays fairly | Add player profiles in a file (how much it values coins, attack and thinning its deck at each stage of the game) and include three clearly different ones: rush, economy and control. | A profile file with rush, economy and control loads, and over 50 games each the three profiles show clearly different average counts of attack cards bought and cards removed. |
| If the profiles load | Run 500 games for every pairing of players and print a win table, with the first-player advantage shown separately. | The win table has one cell per pairing with 500 games each, win shares in each pair sum to 100 percent, and a separate line gives the first-player win share. |
| If one look-ahead game takes more than a second | Speed it up and report games per second before and after. | The output prints games per second before and after, with the later figure higher and the win counts for a fixed seed unchanged. |
| Once the win table prints | Make every computer player explain a move on request: the top three options it considered and the score of each. | The explain request for any computer move prints three options with a score each, and the move actually played is the one with the highest score. |

### S7 — Card balance simulation (add)

**Turn-1 intent:** Now the reason I wanted this: run a few thousand games between the computer players and tell me which cards are too strong, too weak or never bought.

**Fixtures:** A generated run of 3,000 game seeds between the three profile players on the sample set, with two cards planted as too strong and too weak by changed costs.

**Hidden checks:** The report lists cards under too strong, too weak and never bought, and the two planted cards appear under the right headings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For every card report how often it was bought when offered, the win rate of decks that held it and the average turn it was bought, then sort and flag the outliers by a stated rule. | The card report has one row per card with buy rate, win rate and average buy turn, is sorted, and the flag rule is printed above the flagged rows. |
| If the card report prints | Add a margin of error to each win rate and do not flag a card when the sample is too small to tell. | Each win rate carries a plus-or-minus figure, and a card offered fewer times than the stated minimum is marked as too few games rather than flagged. |
| Once margins are shown | Add what-if runs: change one card's cost or one number in its effect from the command line without editing the file, and compare before and after over the same seeds. | A what-if run changing one card's cost prints before and after figures over the same seeds, and the card file's contents are unchanged afterwards. |
| If what-if runs work | Add a cost suggestion for a flagged card: try costs up and down and report the cost that brings its win rate closest to even. | For the planted strong card the suggestion lists the win rate at each tried cost and picks the cost whose rate is nearest 50 percent. |
| If 5,000 games take more than a couple of minutes | Use several processor cores while keeping the results identical for the same seed. | A 5,000-game run on one core and on several cores writes identical report files for the same seed, and the printed time is lower with several cores. |
| Once the cost suggestion works | Find strong pairs: cards that win much more together than either does alone, and list the top twenty pairs with game counts. | The pairs report lists 20 pairs with joint win rate, each card's solo win rate and the game count, sorted by the gap. |

### S8 — Expansion sets (add)

**Turn-1 intent:** I want to add expansions without touching the base set. Let an expansion be its own folder of card files that adds new cards, a new card type and a new keyword or two, and let me choose which sets a game uses.

**Fixtures:** A generated expansion folder of 8 cards with one new card type and one new keyword, alongside the 40-card base set.

**Hidden checks:** A game started with base only lists 40 cards, a game with base plus expansion lists 48 and includes the new type, and the base set files are unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make a sample expansion of about 30 cards, including a new keyword defined in the expansion's own file out of existing effect pieces. | The sample expansion loads about 30 cards, and a card using the new keyword behaves in a test exactly like the existing effect pieces it is defined from. |
| If the expansion loads | Detect clashes (the same card name in two sets, an expansion that needs a base set that is missing, a card using a keyword from a set that was not chosen) and explain each one. | Three planted clashes (same name in two sets, missing base set, keyword from a set not chosen) each produce their own message naming the card and set. |
| Once clashes are explained | Let an expansion replace or ban a base card and list what was replaced in the game header. | A game header lists each replaced and banned base card, and the banned card never appears in the market over a full logged game. |
| If replacement works | Add a second kind of coin in the expansion that some cards produce and some cards cost, with the market refusing buys correctly. | A card costing the second coin is refused when the buyer has only ordinary coins and bought when the buyer has enough of the second coin, with both balances printed. |
| Once the second coin works | Teach the computer players to value the new coin and cards through their profiles, and compare the balance report for the base set alone against base plus expansion. | Profiles gain a value for the new coin, and two balance reports (base alone, base plus expansion) are written to files that differ in at least the expansion card rows. |
| If the two balance reports differ sensibly | Add a set checker that runs over every chosen set and reports cards that can never be afforded, effect words that no card uses and keywords defined twice. | A checker run over sets with three planted faults lists the card that can never be afforded, the unused effect word and the keyword defined twice. |

### S9 — Game logs and replay (add)

**Turn-1 intent:** Save every game as a log file I can read and replay. The log should hold the sets used, the seed, every move and every choice, and replaying it must reach exactly the same final position.

**Fixtures:** A generated set of 20 complete games between computer players, each saved as a log file with sets, seed, moves and choices.

**Hidden checks:** Replaying each of the 20 logs reaches a final position whose printed state matches the one stored at the end of the original game, value for value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a step-through command that prints the position after any numbered move: hands, piles, market and health. | Stepping to move 15 of a log prints hands, piles, market and health that equal a state dump taken at move 15 of the live game. |
| If the replay matches | Detect a log that was edited or cut short, and say at which move it stops matching and why. | A log with one move edited and a log cut off halfway are each reported with the move number where they stop matching and the reason. |
| Once damaged logs are explained | Keep older logs usable when a card file changes: store a fingerprint of the sets in the log and warn with a list of the changed cards when it differs. | After one card's cost is changed in the set file, replaying an old log prints a warning that lists that card by name and no others. |
| If the fingerprint warning works | Add a search over a folder of 1,000 logs, for example games where a named card was bought before turn four or where a player won after dropping below five health. | A search over 1,000 generated logs for a named card bought before turn four returns the same file list as a slow test that reads every log in full. |
| If the search is slow | Build an index file so repeated searches are quick, and update it only for new logs. | A second search using the index prints a lower time than the first, and adding 10 new logs updates only 10 index entries. |
| Once the search answers quickly | Add a short written summary per log: the moves where the estimated chance of winning moved the most and the buys that mattered. | The summary for a log lists the five moves with the largest change in estimated win chance, each with its move number and the change in percent. |

### S10 — Tournament mode and reports (add)

**Turn-1 intent:** Finish with tournaments: a list of player profiles and deck choices play everyone against everyone over many games, and I get a standings report in a text file.

**Fixtures:** A generated entrant list of 6 profile and deck pairings playing every pairing 20 times, 300 games in all, from seed 21.

**Hidden checks:** A standings text file is written with one row per entrant, wins and losses that sum to 300 games across the table, and rows in order of wins.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a knockout format with best-of-five matches, seeded from the all-play-all stage, with the bracket printed as text. | The knockout prints a text bracket seeded from the standings, and each match line shows a best-of-five score where the winner has three wins. |
| If the standings print | Add ratings that move after each game, show each entrant's rating history, and explain the formula in the report. | The report shows a rating history line per entrant with one value per game played, and the formula text in the report gives the same numbers when applied in a test. |
| Once ratings work | Make a tournament resumable: stop it after any game, and carrying on from the saved file must give the same final result as an uninterrupted run. | A tournament stopped after game 137 and resumed writes a final standings file identical to that of an uninterrupted run with the same seed. |
| If the resumed result matches | Write the full report: standings, head-to-head table, most bought cards, longest and shortest game, average length and the log file names. | The full report file contains all the named sections, and the head-to-head table totals agree with the standings wins. |
| Once the full report is written | Add a tie-break rules file (head-to-head, then score difference, then a playoff game) and show a made-up tie being settled. | A made-up tie between two entrants is settled by the rules file, and the output names which rule (head-to-head, score difference or playoff) decided it. |
| If a 16-entrant tournament of 2,000 games takes more than a few minutes | Speed it up while keeping the results the same, and report the time before and after. | A 16-entrant, 2,000-game run prints times before and after with the later one lower, and the two standings files are identical. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
