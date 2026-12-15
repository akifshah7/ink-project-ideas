# deck-building-card-game — Deck-building card game

## Persona

Card game designer who tries each change on a realistic card set and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The folder starts as a small Python project: a pyproject.toml, src/main.py and a tests folder run with unittest. The command is called decktool, and its first smoke check loads a three-card set written inside the test and prints the three card names with their costs. Use only the Python standard library, with no network access. Card sets live in sets/, and generated sample sets, move scripts, game logs and reports go in scratch/, which is not kept in the repository.

## Product thinking

I design card games and I need a tool on my own machine to try out an original deck-building game before I print anything. The hard part is that cards change the rules as they are played: effects chain into other effects, some last for several turns, and the order they resolve in can decide who wins. I need card and set files I can edit by hand, a rules engine that plays full games exactly, a market for buying cards, computer players of different strength, and thousands of simulated games that tell me which cards are too strong or never bought. Games must be saved as logs that replay move for move, and I want tournament reports I can read at the end.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Card and deck files** (add) | This project, decktool, is a Python tool for trying out an original deck-building card game: it loads card files, plays full games by the rules and simulates many games to show which cards are too strong. First, I want to write my cards in plain text files, with a name, cost, type and what the card does, and have the tool load them and build each player's starting deck. Make a sample set of about 40 original cards so we have something to work with. | The load command prints 40 cards with name, cost, type and effect text, and each of two players gets a 10-card starting deck listed by name. | A generated card file of 40 original cards across 4 types with costs from 0 to 8, plus a starting-deck rule of 10 cards per player. | See S1 | None new |
| 2 | **Turn structure** (add) | Now make a turn work: draw five, play cards for coins and attack points, then clean up and draw a new hand, with the discard pile reshuffled when the deck runs out. Play a short two-player game from a script of moves and print what happened each turn. | The turn printout shows a five-card draw, coins and attack totals for each turn, and at least one reshuffle line when a deck runs out; card counts per player stay constant across hand, deck and discard pile. | A generated move script of 12 turns for a two-player game with seed 11, using the 40-card sample set and 10-card starting decks. | See S2 | None new |
| 3 | **Effects engine** (add) | Cards need to do things. Let me write effects in the card file (draw cards, gain coins, deal damage, heal, make the other player discard, remove a card from my deck for good) and have the engine carry them out in the order written. | The turn printout lists each effect in written order and the hand size, coins, health, discard pile and removed-card count after each match the values in the tests. | A generated set of 18 test cards, three for each of the six effect kinds, plus a 6-turn move script that plays each one. | See S3 | None new |
| 4 | **Market and buying** (add) | Add the market: a row of five cards dealt from a shared market deck plus a few piles that are always available, where I spend coins to buy and the bought card goes to my discard pile. The row should refill as cards are bought. | After each buy the printout shows the coins spent, the bought card on the buyer's discard pile and a row refilled to five cards; the total number of cards across market deck, row, piles and players never changes. | A generated market deck of 60 cards with costs 1 to 8 and three always-available piles of 10 cards each, with a buy script of 15 purchases. | See S4 | None new |
| 5 | **Tidy-up of the effects code** (refactor) | Before I ask for cards that react and cards that stay in play, I want the effects code tidied. By now drawing, coins, damage, healing, discarding, removing, choices, conditions, counted effects and the market effects have each been bolted on, and I expect the code that carries them out has turned into one long tangle. Rework it so each effect kind is its own small piece listed in one table, with one place that decides order and one place that asks for a choice, so that adding a new effect kind or a new moment for effects to fire means adding one piece, not editing many. Nothing a player can observe may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the same 40 scripted games give byte-identical turn printouts before and after the tidy-up, and the reply shows a new made-up effect kind added in a test by registering one piece, with no change to the engine's main loop. | A generated folder scratch/before/ holding the turn printouts of 40 scripted games made with the code as it stands, covering every effect kind, every market effect and the expansion keyword, from seeds 1 to 40. | See S5 | None new |
| 6 | **Triggered and lasting effects** (add) | I need cards that react and cards that stay. Add triggers such as "when you buy a card", "when you take damage" and "at the start of your turn", and cards that stay in play for several turns or until something destroys them. | The turn log shows each trigger firing once on its event and each lasting card still in play for its stated number of turns, then leaving play on the right turn. | A generated set of 12 trigger cards (four each for buy, damage and turn-start triggers) and 6 lasting cards that stay 2 to 4 turns, with a 10-turn move script. | See S6 | None new |
| 7 | **Computer players and balance simulation** (add) | Give me computer players so games can run by themselves: one that picks random legal moves and one that follows simple sense, playing everything and then buying the most expensive card it can afford. Then the reason I wanted this tool: run a few thousand games between them and tell me which cards are too strong, too weak or never bought. | All 100 games finish without an illegal move, the win counts add up to 100 and the simple-sense player wins more than half; the 3,000-game report lists cards under too strong, too weak and never bought, with the two planted cards under the right headings. | A generated batch of 100 game seeds between the random player and the simple-sense player on the 40-card sample set, and a generated run of 3,000 game seeds on the same set with two cards planted as too strong and too weak by changed costs. | See S7 | None new |
| 8 | **Speed pass on simulated games** (optimise) | Balance runs are going to be the thing I wait for, so do a speed pass now. Time a 5,000-game run between the three profile players on the sample set, tell me where the time goes (shuffling, working out legal moves, carrying out effects, the players' thinking, writing the report), then make it clearly faster. I want games per second before and after, and the report file must be exactly the same for the same seed. | The reply gives a breakdown of where the time went, games per second before and after with the later figure clearly higher, and the 5,000-game report file is byte-identical to the one kept from before. | A generated run of 5,000 game seeds between the rush, economy and control profiles on the 40-card sample set, with the report file from the code as it stands kept in scratch/ for comparison. | See S8 | None new |
| 9 | **Game logs, replay and tournaments** (add) | Save every game as a log file I can read and replay: the sets used, the seed, every move and every choice, with a replay that reaches exactly the same final position. Then build tournaments on top: a list of player profiles and deck choices play everyone against everyone over many games, every game is logged, and I get a standings report in a text file. | Replaying each of the 20 logs reaches a final position that matches the stored one value for value; the standings text file has one row per entrant in order of wins, with wins and losses that sum to 300 games, and names a log file for every game. | A generated set of 20 complete games between computer players, each saved as a log file, and a generated entrant list of 6 profile and deck pairings playing every pairing 20 times, 300 games in all, from seed 21. | See S9 | None new |
| 10 | **Hardening round** (reliability) | Before I rely on this for a real set, go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with the files I edit by hand: go through every way a card file, set file, deck list, profile file and move script can be malformed (empty, cut off halfway, wrong letters, huge numbers, the same thing stated twice) and make sure each one gives a clear message with the file and line, never a crash. Tell me what you found and what you changed. | Every one of the damaged files ends with a message naming the file and line and a non-zero exit, none ends in a crash report, and the reply lists each fault found with the test added for it. | A generated folder scratch/broken/ of at least 60 damaged files, a dozen for each kind of file the tool reads, each made from a good file by one named kind of damage. | See S10 | None new |

## Session plans

### S1 — Card and deck files (add)

**Turn-1 intent:** This project, decktool, is a Python tool for trying out an original deck-building card game: it loads card files, plays full games by the rules and simulates many games to show which cards are too strong. First, I want to write my cards in plain text files, with a name, cost, type and what the card does, and have the tool load them and build each player's starting deck. Make a sample set of about 40 original cards so we have something to work with.

**Fixtures:** A generated card file of 40 original cards across 4 types with costs from 0 to 8, plus a starting-deck rule of 10 cards per player.

**Hidden checks:** The load command prints 40 cards with name, cost, type and effect text, and each of two players gets a 10-card starting deck listed by name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report every problem in a card file with the line number and card name (missing cost, unknown card type, two cards with the same name) and keep reading so I see all the problems in one go. | A generated card file with 6 planted faults (two missing costs, two unknown types, two repeated names) produces exactly 6 messages, each with the right line number and card name, in one run. |
| With the sample set loading | Add a deck list file that names cards and counts, and refuse lists that name a card not in the set or break the deck size limits, saying which line is wrong. | A valid 30-card deck list loads with correct counts, and three bad lists (unknown card, too few cards, too many copies) are each refused with the faulty line number. |
| Now that deck lists load | Add shuffling from a seed number so the same seed always gives the same order, and print the first ten cards for two different seeds. | Running the shuffle twice with seed 7 prints the same first ten cards, and seed 8 prints a different ten. |
| Given a shuffle that repeats for the same seed | Add a command that prints a set summary: how many cards by type and by cost, the average cost, and any cost that has no cards at all. | The summary's counts by type and by cost each add up to 40, the printed average cost matches a hand sum in a test, and a cost with no cards is listed as empty. |
| As soon as the summary prints | Let one card file pull in other card files, and explain clearly when two files pull each other in a loop. | A main file that pulls in three other files loads all their cards, and two files that pull each other in give a message naming both files instead of hanging. |
| Should a generated set of 2,000 cards load slowly | Speed up loading and tell me the time before and after. | A generated 2,000-card set loads with the same card count before and after the change, and the output prints both load times with the second one lower. |

### S2 — Turn structure (add)

**Turn-1 intent:** Now make a turn work: draw five, play cards for coins and attack points, then clean up and draw a new hand, with the discard pile reshuffled when the deck runs out. Play a short two-player game from a script of moves and print what happened each turn.

**Fixtures:** A generated move script of 12 turns for a two-player game with seed 11, using the 40-card sample set and 10-card starting decks.

**Hidden checks:** The turn printout shows a five-card draw, coins and attack totals for each turn, and at least one reshuffle line when a deck runs out; card counts per player stay constant across hand, deck and discard pile.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Refuse illegal moves with a clear reason (playing a card that is not in hand, acting in the wrong step, acting out of turn) and leave the game unchanged after a refused move. | A script with three illegal moves (card not in hand, wrong step, out of turn) prints a reason for each, and a state dump before and after each refused move is identical. |
| Provided the reshuffle works | Handle the case where deck and discard pile together hold fewer cards than the draw needs, and add a test for it. | A test with 3 cards left across deck and discard pile draws exactly 3 without error and the printout notes the short draw. |
| When a scripted game runs to the end | Add the end-of-game rules: the game ends when a player's health reaches zero or three market piles are empty, and print final scores with the tie-break that was used. | One scripted game ends on zero health and another on three empty market piles, and each prints final scores and names the tie-break used. |
| With two players working | Support three and four players with a turn order, and skip a knocked-out player without breaking the order. | A four-player scripted game prints the turn order each round, and after one player is knocked out the order skips that player and keeps the rest in sequence. |
| After illegal moves are refused | Add a command that lists every legal move for the current player in a given position. | For a fixed position the legal-moves command prints a list that a test matches against a hand-written list of expected moves. |
| Assuming the list of legal moves is right | Save a game in the middle of a turn to a file and reopen it so play carries on with exactly the same hands, piles and shuffle order. | A game saved mid-turn and reopened, then played on with the same script, prints the same remaining turns as a run that was never saved. |

### S3 — Effects engine (add)

**Turn-1 intent:** Cards need to do things. Let me write effects in the card file (draw cards, gain coins, deal damage, heal, make the other player discard, remove a card from my deck for good) and have the engine carry them out in the order written.

**Fixtures:** A generated set of 18 test cards, three for each of the six effect kinds, plus a 6-turn move script that plays each one.

**Hidden checks:** The turn printout lists each effect in written order and the hand size, coins, health, discard pile and removed-card count after each match the values in the tests.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add effects that need a choice, such as picking a card from hand to discard or picking one of two options, let the move script supply the choice, and refuse a choice that is not allowed. | A script that supplies a valid choice carries out the chosen option, and a script that picks a card not in hand is refused with a message naming the allowed choices. |
| Now that choices work | Add conditions on effects such as "if you played another card of this colour this turn" or "if your discard pile holds ten or more cards", and add sample cards that use them. | Tests show each conditional sample card firing when its condition is met and doing nothing when it is not, for both the same-colour and ten-card discard pile cases. |
| With conditions working | Add counted and repeated effects such as "gain one coin for each card of this type in play" and "do this twice". | A card giving one coin per card of a type in play yields 3 coins with three such cards in play, and a 'do this twice' card shows its effect twice in the turn printout. |
| Whenever an effect text cannot be understood | Make the loader point to the exact word and line and list the effect words it knows. | A card file with a misspelled effect word on line 14 gives a message with line 14, the bad word and the full list of known effect words. |
| After counted effects work | Handle effects that cannot be done in full (draw three with one card left, discard from an empty hand) under one stated rule, do as much as possible, and record it in the turn printout. | A draw-three with one card left draws one, a discard from an empty hand does nothing, and both are marked as partial in the turn printout. |
| Given partial effects recorded in the printout | Add a command that explains any card in plain sentences built from its effect text, and run it over the whole sample set. | The explain command prints at least one plain sentence for every card in the sample set with no card skipped and no raw effect words left unexplained. |

### S4 — Market and buying (add)

**Turn-1 intent:** Add the market: a row of five cards dealt from a shared market deck plus a few piles that are always available, where I spend coins to buy and the bought card goes to my discard pile. The row should refill as cards are bought.

**Fixtures:** A generated market deck of 60 cards with costs 1 to 8 and three always-available piles of 10 cards each, with a buy script of 15 purchases.

**Hidden checks:** After each buy the printout shows the coins spent, the bought card on the buyer's discard pile and a row refilled to five cards; the total number of cards across market deck, row, piles and players never changes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Refuse buys that cost too much or name an empty slot, and when the market deck runs out let the row shrink without errors. | A buy that costs too much and a buy from an empty slot are both refused with a reason, and a game that empties the market deck prints rows of 4, 3 and fewer cards without error. |
| As the row refills correctly | Add cards whose effects touch the market: clear a card from the row, buy a card straight to hand or to the top of the deck, make the next buy cheaper this turn. | Tests show a clear-card effect removing a named row card, a bought card arriving in hand and on top of the deck, and the next buy costing less in the same turn only. |
| When discounts work | Make sure a price never goes below zero, apply several discounts in one stated order, and print the price working for a buy. | A buy with three discounts on a 2-cost card prints each step of the price working and ends at 0, never a negative number. |
| Provided the always-available piles work | Let the set file say how many copies of each card go in the market deck and piles, and scale the pile sizes by the number of players. | A set file stating copy counts gives a market deck of exactly that total, and pile sizes printed for 2, 3 and 4 players follow the stated scaling rule. |
| With the set file controlling the copies | Add a command that deals 10,000 opening rows from a set and reports how often each cost appears and the chance that nothing is affordable on the first turn. | The 10,000-row report prints a share for each cost that sums to 100 percent and one chance figure for nothing affordable, the same on two runs with one seed. |
| After the opening-row report prints | Let an expansion be its own folder of card files that adds new cards, a new card type and a keyword defined in the expansion's own file out of existing effect pieces. Let me choose which sets a game uses, and explain clashes: the same card name in two sets, an expansion whose base set is missing, a keyword from a set that was not chosen. | A game with base only lists 40 cards and one with base plus an 8-card generated expansion lists 48 including the new type; a card using the new keyword behaves in a test exactly like the pieces it is defined from; three planted clashes each give their own message naming the card and set; the base set files are unchanged. |

### S5 — Tidy-up of the effects code (refactor)

**Turn-1 intent:** Before I ask for cards that react and cards that stay in play, I want the effects code tidied. By now drawing, coins, damage, healing, discarding, removing, choices, conditions, counted effects and the market effects have each been bolted on, and I expect the code that carries them out has turned into one long tangle. Rework it so each effect kind is its own small piece listed in one table, with one place that decides order and one place that asks for a choice, so that adding a new effect kind or a new moment for effects to fire means adding one piece, not editing many. Nothing a player can observe may change. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated folder scratch/before/ holding the turn printouts of 40 scripted games made with the code as it stands, covering every effect kind, every market effect and the expansion keyword, from seeds 1 to 40.

**Hidden checks:** The whole test suite passes, the same 40 scripted games give byte-identical turn printouts before and after the tidy-up, and the reply shows a new made-up effect kind added in a test by registering one piece, with no change to the engine's main loop.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the 40 printouts match byte for byte | Do the same for the card file reader: split reading the text, checking it, and turning effect text into effect pieces into three separate steps, so a new effect word is declared in one table that the reader, the explain command and the error messages all use. | The list of known effect words printed by the misspelling message, the explain command's output for all 40 cards and the load printout are byte-identical before and after, and a test adds a word by one table entry and sees it in all three places. |
| With effect words declared in one table | Pull the game position into one clearly described structure: hands, decks, discard piles, the market, coins, health and whose step it is, with one function that copies it and one that prints it, and make save, the state dump and the legal-moves list all use those. | Saved mid-turn files written before the change reopen and play on to the same remaining turns, state dumps of 10 positions are byte-identical before and after, and the tests no longer build positions by hand in more than one helper. |
| Next, provided saved games still reopen | Give every change to the game one route: each effect and each move produces a small record of what changed, and the turn printout is written from those records instead of from print lines scattered through the rules. | The 40 turn printouts stay byte-identical, a search of the source shown in the reply finds no direct printing inside the rules code, and a test reads the change records of one turn and rebuilds its printout from them. |
| Should any rule still be written twice | Look for rules that exist in two places, such as the price working in the market and in the legal-moves list, or the short-draw rule in drawing and in effects, and leave each with one home that the others call. | The reply lists each doubled rule found and where it now lives, the full test suite passes, and the legal-moves lists and price workings for 20 fixed positions are identical before and after. |
| After the doubled rules are gone | Sort out the tests so they follow the new shape: one test file per area, shared helpers for building a small set and a position, and no test that depends on another having run first. | The same number of test cases or more run as before, the suite passes when the test files are run one at a time and in reverse order, and the reply gives the count before and after. |
| Before moving on to cards that react | Write the notes on how the program is organised: the pieces, what each one owns, how a card's text becomes effect pieces and how a turn flows through them, and a short recipe for adding a new effect kind. | The notes file names every source file with one line on what it owns, and following its recipe word for word in a test adds a working effect kind that appears in the explain command and the turn printout. |

### S6 — Triggered and lasting effects (add)

**Turn-1 intent:** I need cards that react and cards that stay. Add triggers such as "when you buy a card", "when you take damage" and "at the start of your turn", and cards that stay in play for several turns or until something destroys them.

**Fixtures:** A generated set of 12 trigger cards (four each for buy, damage and turn-start triggers) and 6 lasting cards that stay 2 to 4 turns, with a 10-turn move script.

**Hidden checks:** The turn log shows each trigger firing once on its event and each lasting card still in play for its stated number of turns, then leaving play on the right turn.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | When several triggers fire at once, resolve them in a stated order (current player first, then the order the cards came into play) and print that order in the turn log. | A turn where four triggers fire together prints them in the stated order, current player's first and then by order of entry, and a test compares the log lines. |
| With the order printed in the log | Stop endless chains: detect a trigger loop, cut it at a stated limit, and report the cards involved. | Two cards built to trigger each other stop at the stated limit, and the log names both cards and the count reached. |
| As soon as loops are caught | Add lasting changes to other cards such as "all your attack cards deal one more" and "cards cost the other player one more", and make them end correctly when the card leaves play. | With an attack bonus card in play damage is one higher and buy prices for the other player are one higher, and both return to normal on the turn the card is destroyed. |
| Provided lasting changes end correctly | Add reaction cards played from the hand during another player's turn to block or reduce an attack, with the choice supplied by the move script. | A script that plays a reaction card on the other player's turn reduces the attack by the printed amount, and a script with no reaction takes full damage. |
| After reactions work | Add replacement effects such as "instead of discarding this card put it on top of your deck" and "if you would take damage, discard a card instead", and state which one wins when two apply. | A test with two replacement effects on one event shows only the one named by the stated rule applying, and the log says which rule decided. |
| Where two replacements are settled by a stated rule | Add countdown cards that do something after a set number of turns, and make sure a saved game reopens with countdowns and lasting cards intact. | A countdown card set to 3 fires on the third turn, and a game saved at countdown 2 reopens showing countdown 2 and the same lasting cards in play. |

### S7 — Computer players and balance simulation (add)

**Turn-1 intent:** Give me computer players so games can run by themselves: one that picks random legal moves and one that follows simple sense, playing everything and then buying the most expensive card it can afford. Then the reason I wanted this tool: run a few thousand games between them and tell me which cards are too strong, too weak or never bought.

**Fixtures:** A generated batch of 100 game seeds between the random player and the simple-sense player on the 40-card sample set, and a generated run of 3,000 game seeds on the same set with two cards planted as too strong and too weak by changed costs.

**Hidden checks:** All 100 games finish without an illegal move, the win counts add up to 100 and the simple-sense player wins more than half; the 3,000-game report lists cards under too strong, too weak and never bought, with the two planted cards under the right headings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a stronger player that plays the rest of the game out many times from each candidate move and picks the best, with a setting for how long it may think. | The look-ahead player takes a thinking-time setting, and the printout for one move shows more playouts with a longer setting than with a shorter one. |
| Should the look-ahead player beat the simple one over 200 games | Prove it does not cheat: it must not know the order of its own deck or the cards in the other hand, and a test should show that. | A test swaps the hidden order of the player's deck and the other hand while keeping what is visible the same, and the look-ahead player's chosen move scores do not change. |
| Now that it plays fairly | Add player profiles in a file (how much it values coins, attack and thinning its deck at each stage of the game) and include three clearly different ones: rush, economy and control. | A profile file with rush, economy and control loads, and over 50 games each the three profiles show clearly different average counts of attack cards bought and cards removed. |
| With the three profiles loading | For every card report how often it was bought when offered, the win rate of decks that held it and the average turn it was bought, then sort and flag the outliers by a stated rule. | The card report has one row per card with buy rate, win rate and average buy turn, is sorted, and the flag rule is printed above the flagged rows. |
| When the card report prints | Add a margin of error to each win rate and do not flag a card when the sample is too small to tell. | Each win rate carries a plus-or-minus figure, and a card offered fewer times than the stated minimum is marked as too few games rather than flagged. |
| Following margins on every win rate | Add what-if runs: change one card's cost or one number in its effect from the command line without editing the file, and compare before and after over the same seeds. | A what-if run changing one card's cost prints before and after figures over the same seeds, and the card file's contents are unchanged afterwards. |

### S8 — Speed pass on simulated games (optimise)

**Turn-1 intent:** Balance runs are going to be the thing I wait for, so do a speed pass now. Time a 5,000-game run between the three profile players on the sample set, tell me where the time goes (shuffling, working out legal moves, carrying out effects, the players' thinking, writing the report), then make it clearly faster. I want games per second before and after, and the report file must be exactly the same for the same seed.

**Fixtures:** A generated run of 5,000 game seeds between the rush, economy and control profiles on the 40-card sample set, with the report file from the code as it stands kept in scratch/ for comparison.

**Hidden checks:** The reply gives a breakdown of where the time went, games per second before and after with the later figure clearly higher, and the 5,000-game report file is byte-identical to the one kept from before.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the first speed-up measured | Use several processor cores for a run, splitting the seeds between them, while keeping the report identical to a one-core run for the same seeds. | A 5,000-game run on one core and on several cores writes byte-identical report files, and the printed time is lower with several cores. |
| Once several cores give the same report | Measure the look-ahead player next: time 200 games against the simple player, say where its playouts spend their time, and make each playout cheaper without changing the move it picks. | Playouts per second before and after are printed with the later figure higher, and the moves chosen over 200 fixed-seed games are identical before and after. |
| Should copying the position show up as the main cost | Stop copying the whole game position for every playout and every what-if: copy only what a move can change, or undo moves instead. | The measurement shows the share of time spent copying before and after with the later share smaller, and state dumps after 1,000 playout-and-undo rounds equal the starting dump. |
| After playouts are cheaper | Measure memory for a 20,000-game run and stop the run from keeping every game in memory: the card figures should be added up as games finish. | Peak memory for 20,000 games is printed before and after with the later figure lower and roughly flat between 5,000 and 20,000 games, and the report equals the one from before. |
| Given flat memory on long runs | Speed up what-if comparisons: when one card's cost changes, do not rework the parts of the run that the change cannot touch, and say plainly which parts those are. | A what-if run over 3,000 seeds prints the time before and after with the later one lower, and its before-and-after figures equal those from the slow way. |
| Before leaving speed, provided all reports still match | Add a small timing command that runs a fixed 500-game set and prints games per second and the time breakdown, and a test that fails when the report for that set changes. | The timing command prints games per second and a breakdown that sums to the total within a stated margin, and the test compares the 500-game report with a stored copy. |

### S9 — Game logs, replay and tournaments (add)

**Turn-1 intent:** Save every game as a log file I can read and replay: the sets used, the seed, every move and every choice, with a replay that reaches exactly the same final position. Then build tournaments on top: a list of player profiles and deck choices play everyone against everyone over many games, every game is logged, and I get a standings report in a text file.

**Fixtures:** A generated set of 20 complete games between computer players, each saved as a log file, and a generated entrant list of 6 profile and deck pairings playing every pairing 20 times, 300 games in all, from seed 21.

**Hidden checks:** Replaying each of the 20 logs reaches a final position that matches the stored one value for value; the standings text file has one row per entrant in order of wins, with wins and losses that sum to 300 games, and names a log file for every game.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add a step-through command that prints the position after any numbered move: hands, piles, market and health. | Stepping to move 15 of a log prints hands, piles, market and health that equal a state dump taken at move 15 of the live game. |
| With replays matching | Detect a log that was edited or cut short, and say at which move it stops matching and why. | A log with one move edited and a log cut off halfway are each reported with the move number where they stop matching and the reason. |
| After damaged logs are explained | Keep older logs usable when a card file changes: store a fingerprint of the sets in the log and warn with a list of the changed cards when it differs. | After one card's cost is changed in the set file, replaying an old log prints a warning that lists that card by name and no others. |
| Now that the standings print | Add ratings that move after each game, show each entrant's rating history, and explain the formula in the report. | The report shows a rating history line per entrant with one value per game played, and the formula text in the report gives the same numbers when applied in a test. |
| Given ratings that work | Make a tournament resumable: stop it after any game, and carrying on from the saved file must give the same final result as an uninterrupted run. | A tournament stopped after game 137 and resumed writes a final standings file identical to that of an uninterrupted run with the same seed. |
| Provided the resumed result matches | Write the full report: standings, head-to-head table, most bought cards, longest and shortest game, average length and the log file names. | The full report file contains all the named sections, and the head-to-head table totals agree with the standings wins. |

### S10 — Hardening round (reliability)

**Turn-1 intent:** Before I rely on this for a real set, go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with the files I edit by hand: go through every way a card file, set file, deck list, profile file and move script can be malformed (empty, cut off halfway, wrong letters, huge numbers, the same thing stated twice) and make sure each one gives a clear message with the file and line, never a crash. Tell me what you found and what you changed.

**Fixtures:** A generated folder scratch/broken/ of at least 60 damaged files, a dozen for each kind of file the tool reads, each made from a good file by one named kind of damage.

**Hidden checks:** Every one of the damaged files ends with a message naming the file and line and a non-zero exit, none ends in a crash report, and the reply lists each fault found with the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged file gets a clear message | Check the rules against an independent way of working out the same thing: write a second, deliberately simple version of the turn and effect rules inside the tests, play 2,000 random games through both, and chase down every difference. | The reply states how many of the 2,000 games agreed at first, describes each difference found and which side was wrong, and the final run shows all 2,000 final positions equal. |
| With the two versions of the rules agreeing | Test interrupted saves: stop the program at many points while it writes a saved game, a log, a search index and a tournament file, and make sure what is left on disk is either the old file or the new one, never half of each. | A test that cuts each kind of write at 50 different points always reopens either the earlier file or the complete new one, and the tournament resumed after each cut ends with the same standings file. |
| Next, with saves surviving an interruption | Push the sizes: a 5,000-card set, a deck of 2,000 cards, a game that lasts 10,000 turns, a chain of 500 triggers in one turn, a log folder of 20,000 games, and fix whatever runs out of memory, time or depth. | Each of the five oversized cases finishes or stops at a stated limit with a clear message, and the reply gives the time and peak memory for each. |
| Should any count of cards ever fail to add up | Add checks that hold after every single move in every simulated game: the total number of cards never changes except by stated effects, no card is in two places, health and coins are never negative, and whose turn it is always follows the order. Run 3,000 games with the checks on. | The 3,000-game run with checks on reports zero broken checks at the end, and the reply lists any that fired on the way with the fix and the test for each. |
| Given clean runs with the checks on | Go through the awkward corners of the rules on purpose: a reaction played during a trigger, a lasting card destroyed by its own trigger, a replacement effect on an empty deck, an expansion banning a card that sits in a saved game, a countdown ending on the turn the game ends. | Each of at least ten named corner cases has a test with a stated expected result, and the reply says which ones behaved wrongly before and how each was settled. |
| Before calling it done | Make sure the same seed gives the same result everywhere: run the 300-game tournament and a 3,000-game balance run three times each, on one core and on several, and track down anything that differs, such as an order that depends on how the machine lists files. | All three runs of each produce byte-identical standings and report files on one core and on several, and the reply names each cause of difference that was found and removed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
