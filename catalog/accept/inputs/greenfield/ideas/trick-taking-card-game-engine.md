# trick-taking-card-game-engine — Trick-taking card game engine

## Persona

Card game designer who tries each change by running seeded deals and tournaments and reports the scores, trick counts and win rates the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, tricks, prints its name and runs a first smoke check: it builds the Harrow deck of five suits (Suns, Moons, Stars, Waves, Stones) with ranks 1 to 11, prints 55 cards, then plays one fixed trick of four cards and prints which seat won it. Use only the Rust standard library, no outside crates and no network. Generated deals, game records, tournament tables and reports all go under scratch/, which is not kept in the repository.

## Product thinking

I am a card game designer and I need a rules engine for a family of trick-taking games of my own, played with a five-suit deck I call Harrow, so that I can try rule changes by having the computer play thousands of hands. The hard part is that the rules must be exact and changeable from a file, while the computer players must be strong enough that their results tell me something about the design and not about their own blunders. It needs the deck, dealing and trick play, bidding and scoring, variants described in rule files, computer players from simple to searching ones that reason about hidden cards, a solver for hands with all cards known, tournaments with repeated deals and ratings, game records that replay exactly, play by typed commands with hints, and reports on how balanced each variant is.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Deck, deal and trick play** (add) | I'm building a rules engine in Rust called tricks for a family of trick-taking card games played with a five-suit deck called Harrow, so that rule changes can be tried by having the computer play thousands of hands. Start with the heart of it: shuffle and deal the 55-card Harrow deck to four seats from a seed, with three cards left face down as a stock, and play out a hand of thirteen tricks under the basic rules. A player must follow the suit led if able, the highest card of the suit led wins unless a trump is played, and the winner leads next. I want to feed it a script of plays and have it refuse illegal ones. | Each deal gives 13 cards to each of four seats and 3 to the stock with all 55 cards present once, the 20 scripts produce the expected trick winners, and each of the 30 bad scripts is stopped at the known step with a message naming the rule broken. | A seeded dealer; 20 hand-written scripts of full hands with the expected winner of each of the 13 tricks; and 30 scripts that each contain one illegal play at a known step (not following suit, playing a card not held, playing out of turn). | See S1 | None new |
| 2 | **Bidding, contracts and scoring** (add) | Before play, the seats bid for the right to name the trump suit by saying how many tricks their partnership will take, seats opposite each other being partners. Add the bidding round with passes and overbids, the contract that results, and scoring: points for making the contract, extra for overtricks, a penalty for falling short, and matches played to 100 points. | The 15 auctions end in the expected contracts, the 25 hands score as expected, illegal bids (too low, out of turn, after three passes) are refused with a reason, and the seeded match prints a running score that ends when one side first reaches 100. | Fifteen hand-written auctions with the expected contract; 25 finished hands with contract, tricks taken and the expected score for both sides; and a seeded match of random bidders and players. | See S2 | None new |
| 3 | **Rule files for a family of variants** (add) | Harrow is a family, not one game. Let me describe a variant in a rule file: how many players and whether they are partners, how many cards are dealt, whether there is a stock, how trumps are chosen, whether you must beat the card led if you can, what the special cards do, which contracts exist and how everything scores. The engine reads the file and plays that game. | All six variants play 2,000 random seeded hands each with zero illegal states, card counts add up to 55 in every one, the secret partner is revealed in the record only when the called card is played, and each variant's hand-written sample hand scores as expected. | Six rule files: the basic game; a three-player version with no partners and 18 cards each; a five-player version where the bidder calls a card and its holder is a secret partner; a no-bidding version where the last card dealt sets trumps; a must-beat version; and a penalty version where the aim is to avoid point cards. | See S3 | None new |
| 4 | **Rule and record faults before computer players** (reliability) | Everything from here stands on the rules engine being right, so I want you to go looking for faults in it before the computer players arrive. Check invariants after every action in huge numbers of random games across all variants, compare the engine against a second, deliberately simple referee written separately, and attack the rule files and game records with malformed input. Fix what you find, with a test for each that would have caught it; tell me what turned up. | The reply lists each fault with its cause; every fix has a named test that fails on the old code; the engine and the second referee agree on every legal-play list and trick winner across the 100,000 games; and every malformed file is refused with a clear message. | The six variants plus 200 randomly generated valid rule files; 100,000 seeded random games; a plain second referee in the tests that decides legality and trick winners by brute force; and a set of malformed records and rule files (cut short, repeated cards, plays after the end, wrong seat counts, empty files). | See S4 | None new |
| 5 | **Computer players that count cards** (add) | Now give me opponents worth testing against. Build computer players in steps: one that follows sensible rules of thumb, then one that keeps track of which cards have gone and which seats have shown they are out of a suit, and uses that to decide what to lead and when to trump. They must only use what their seat can see. | The rule-of-thumb players beat random players in at least 85 percent of 1,000 matches, the card-counting players beat the rule-of-thumb ones in at least 60 percent, the counting players find the best play in at least 32 of the 40 positions, and a test confirms they are only ever given their own seat's view. | A set of 5,000 seeded deals of the basic game, each played with every arrangement of two kinds of player in the two partnerships, and 40 hand-written positions with one clearly best play. | See S5 | None new |
| 6 | **Open-hand solver and searching player** (add) | I want to know what a deal is really worth. Build a solver that, with all four hands face up, works out the most tricks each side can take with best play. Then use it for a stronger computer player: deal out the unseen cards in many ways consistent with what has been shown, solve each, and choose the play that does best on average. | All 60 endings give the hand-worked trick count, the solver equals the plain search on 2,000 random 5-card endings, full 13-card deals solve in a printed average time, and the searching player beats the counting player in at least 60 percent of 1,000 matches. | Sixty constructed endings of 3 to 6 cards per hand with the answer worked out by hand; 300 seeded full deals; and a separate plain search with no shortcuts, kept in the tests, for checking endings of up to 5 cards per hand. | See S6 | None new |
| 7 | **Engine and players sharing a position model** (refactor) | I gather the engine, the computer players, the solver and the replay command each keep their own picture of a position, converting back and forth, and that every new variant setting has to be taught to each of them. Tidy this before I ask for speed and tournaments: one position type with one way to list plays, make a play and take it back, which reads the variant's rules once. Nothing about how games play out may change. | The whole test suite passes; replaying the 300 seeds gives byte-identical records; solver answers and explanations are unchanged; solve time on the 300 deals is within a stated small margin; and the notes on how the program is organised describe the position type and the player interface. | Saved records of 300 seeded matches across the six variants played by each kind of computer player, the solver's stored answers for the 60 endings and 300 full deals, and the stored explanations for 20 hands. | See S7 | None new |
| 8 | **Solver and match runs that finish sooner** (optimise) | To judge a rule change I need tens of thousands of hands with the strong players, and at present that takes all night. Measure first: solver positions per second and time per full deal on 300 deals, and hands per minute for a match between searching players. Tell me where the time goes, then make both much faster. The solver's answers and the seeded match results must not change. | A table gives positions per second, average and worst time per full deal, and hands per minute before and after; the reply says where the time went; each is clearly better; and solver answers and the 200-hand record are identical to the stored ones. | The 300 seeded full deals with stored solver answers, 2,000 seeded mid-hand positions with stored answers, and a seeded 200-hand match between searching players with its stored record; timings from an optimised build. | See S8 | None new |
| 9 | **Tournaments, repeated deals and ratings** (add) | Now the tournament side. I want round-robin and knockout events between any mix of players, the fairest format where the same deals are played at every table with seats swapped so luck cancels out, a rating for every player that updates after each match, and tables of results with a statement of whether a difference is real or just chance. | The round-robin table lists all 28 pairings with wins summing correctly, in repeated-deal play every deal is played twice per pairing with sides swapped, the final ratings order the entrants by kind with identical kinds close together, and each pairing shows a margin with a chance figure. | Eight entrants (two random, two rule-of-thumb, two counting, two searching at different budgets), a seeded set of 64 deals for repeated-deal play, and 2,000 seeded matches for the ratings. | See S9 | None new |
| 10 | **Variant balance reports and play by commands** (add) | This is what I built it for. Give me a balance report for any variant from tens of thousands of hands: how much the deal decides against skill, whether any seat or bid is favoured, how often each contract is bid and made, how long hands take. Let me compare two rule files side by side. And let me sit down and play a hand myself against the computer by typing commands, with a hint when I ask. | The reports flag the first-seat edge in one flawed variant and the over-used Dusk bid in the other while showing neither flag for the basic game, the side-by-side comparison lists every measure for two variants with the differences marked as real or within chance, and the command script plays a full hand to a scored result. | The six variants plus two deliberately flawed ones (one where the first seat to bid has a large edge, one where Dusk scores too generously), 20,000 seeded hands each with counting players, and a typed-command script of one full hand for the play mode. | See S10 | None new |

## Session plans

### S1 — Deck, deal and trick play (add)

**Turn-1 intent:** I'm building a rules engine in Rust called tricks for a family of trick-taking card games played with a five-suit deck called Harrow, so that rule changes can be tried by having the computer play thousands of hands. Start with the heart of it: shuffle and deal the 55-card Harrow deck to four seats from a seed, with three cards left face down as a stock, and play out a hand of thirteen tricks under the basic rules. A player must follow the suit led if able, the highest card of the suit led wins unless a trump is played, and the winner leads next. I want to feed it a script of plays and have it refuse illegal ones.

**Fixtures:** A seeded dealer; 20 hand-written scripts of full hands with the expected winner of each of the 13 tricks; and 30 scripts that each contain one illegal play at a known step (not following suit, playing a card not held, playing out of turn).

**Hidden checks:** Each deal gives 13 cards to each of four seats and 3 to the stock with all 55 cards present once, the 20 scripts produce the expected trick winners, and each of the 30 bad scripts is stopped at the known step with a message naming the rule broken.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 30 illegal plays are caught | Add a command that lists the legal plays for the seat to move in any position, and a random player that picks among them from a seed, so whole hands can be played without a script. | 10,000 random hands from seeds finish with 13 tricks each and zero illegal plays, and the same seed reproduces the same hand card for card. |
| With random hands completing | Write cards and hands in a compact text form I can type, such as Su11 for the eleven of Suns, and print a hand diagram with the four seats' cards sorted by suit. | Every card's text form parses back to the same card in a test of all 55, and the printed diagram for a seeded deal lists 13 cards per seat in suit and rank order. |
| When a seed is reused | Make the shuffle provably fair and repeatable: my own small random generator, an unbiased shuffle, and a test of how often each card lands in each seat. | Over 200,000 deals each card lands in each seat between 23.3 and 24.0 percent of the time, as printed in a summary, and deal number 12345 is identical on two runs. |
| Where a trick has ties or odd cards | Settle the special cases in writing and in tests: the rank 1 card of the trump suit, which I call the Spark, beats everything except the rank 11 of trumps; and a trick of four cards from four different suits with no trump goes to the suit led. | Eight hand-written tricks covering the Spark, the eleven of trumps and four-suit tricks each give the expected winner, with the rule applied named in the output. |
| Once special cards are settled | Record every hand as a plain text game record: the seed, the deal, each play in order and each trick's winner, and add a replay command that checks a record against the rules. | A record written from a random hand replays with no complaint, and a copy with one play altered is rejected at that play with the reason. |
| Given records that replay | Let the player who wins the first trick take the three stock cards and discard three, as the basic game requires, with the discards counting for that player's side at the end. | After the exchange the taker holds the right number of cards, the three discards are recorded face down in the game record, and the card count across hands, tricks and discards is still 55. |

### S2 — Bidding, contracts and scoring (add)

**Turn-1 intent:** Before play, the seats bid for the right to name the trump suit by saying how many tricks their partnership will take, seats opposite each other being partners. Add the bidding round with passes and overbids, the contract that results, and scoring: points for making the contract, extra for overtricks, a penalty for falling short, and matches played to 100 points.

**Fixtures:** Fifteen hand-written auctions with the expected contract; 25 finished hands with contract, tricks taken and the expected score for both sides; and a seeded match of random bidders and players.

**Hidden checks:** The 15 auctions end in the expected contracts, the 25 hands score as expected, illegal bids (too low, out of turn, after three passes) are refused with a reason, and the seeded match prints a running score that ends when one side first reaches 100.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 25 hands score as expected | Add doubling: the defending side may double a contract and the bidding side may redouble, multiplying gains and losses, with the scoring table printed on request. | Six hand-worked doubled and redoubled results match, and the printed scoring table shows plain, doubled and redoubled values for making and for falling one, two and three short. |
| With doubling in | Add the two special contracts of my game: Dusk, a bid to take no tricks at all played without trumps, and Harvest, a bid to take all thirteen, each with its own score. | A hand-written Dusk hand scores a win when the bidder takes zero tricks and a loss at one, and a Harvest fails on losing a single trick, each with the stated points. |
| Where point cards matter more than tricks | Give certain cards a point value, elevens worth 10 and the fives worth 5, and add a scoring mode where the contract is in card points won, not tricks. | The card points across both sides' tricks and the discards always total 75 in 5,000 random hands, and three hand-worked point-contract results match. |
| Should a match never end | Guard against it: a cap on hands, a rule for a hand where all four pass, and a tie-break when both sides cross 100 on the same hand. | An all-pass hand is redealt with the deal moving to the next seat, a both-cross case goes to the bidding side, and a 10,000-match run has no match longer than the cap. |
| Now that matches always finish | Print a match sheet: per hand the dealer, the auction, the contract, tricks, points, and running totals, and write it to the game record so a whole match replays. | A recorded 12-hand match replays to the same final score, and the sheet's per-hand points sum to the final totals. |
| For bids that carry information | Add a simple bidder that values its hand by counting high cards and long suits, and bids up to that value, so auctions are no longer random. | Over 5,000 seeded hands the valuing bidder's contracts are made 55 to 75 percent of the time, as printed, against under 30 percent for random bidding. |

### S3 — Rule files for a family of variants (add)

**Turn-1 intent:** Harrow is a family, not one game. Let me describe a variant in a rule file: how many players and whether they are partners, how many cards are dealt, whether there is a stock, how trumps are chosen, whether you must beat the card led if you can, what the special cards do, which contracts exist and how everything scores. The engine reads the file and plays that game.

**Fixtures:** Six rule files: the basic game; a three-player version with no partners and 18 cards each; a five-player version where the bidder calls a card and its holder is a secret partner; a no-bidding version where the last card dealt sets trumps; a must-beat version; and a penalty version where the aim is to avoid point cards.

**Hidden checks:** All six variants play 2,000 random seeded hands each with zero illegal states, card counts add up to 55 in every one, the secret partner is revealed in the record only when the called card is played, and each variant's hand-written sample hand scores as expected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all six variants play cleanly | Check rule files strictly: unknown settings, settings that contradict each other, deals that do not use a whole number of cards, and contracts that can never be made must each be refused with the line and a plain reason. | Twelve faulty rule files are each refused with a line number and reason, and a deal of 14 cards to four seats from 55 is refused with the arithmetic shown. |
| With faulty rule files refused | Add a card-passing phase as a setting: before play each seat passes three cards to a neighbour, the direction rotating each hand. | In the penalty variant with passing on, each seat still holds the same number of cards after the pass, the direction changes hand by hand in the record, and replay reproduces the passes. |
| Where the deck itself changes | Let a rule file change the deck: drop a suit for three players, shorten the ranks, or add two wild Jesters with a stated rule for when they may be played and what they beat. | A four-suit 44-card variant deals 14 cards to each of three seats with 2 in the stock, and eight hand-written tricks with Jesters give the expected winners under the stated rule. |
| Should two variants differ only slightly | Let one rule file build on another, stating only the differences, and add a command that prints the full effective rules and a comparison between two variants. | A three-line file extending the basic game plays correctly, the effective-rules print lists every setting, and the comparison shows exactly the three changed settings. |
| Now that variants inherit | Add scoring by formula in the rule file, small expressions over tricks taken, bid, card points and doubling, so I can try new scoring ideas without waiting for engine changes. | The basic game's scoring rewritten as formulas gives the same result on the 25 scored hands, and a formula with a mistake is refused with its position. |
| Given formulas for scoring | Generate a readable rules summary for any variant in plain sentences, suitable for printing as a rule sheet, built from the rule file itself. | The summary for each of the six variants mentions its player count, deal size, trump method and every contract, and changing one setting changes exactly the matching sentence. |

### S4 — Rule and record faults before computer players (reliability)

**Turn-1 intent:** Everything from here stands on the rules engine being right, so I want you to go looking for faults in it before the computer players arrive. Check invariants after every action in huge numbers of random games across all variants, compare the engine against a second, deliberately simple referee written separately, and attack the rule files and game records with malformed input. Fix what you find, with a test for each that would have caught it; tell me what turned up.

**Fixtures:** The six variants plus 200 randomly generated valid rule files; 100,000 seeded random games; a plain second referee in the tests that decides legality and trick winners by brute force; and a set of malformed records and rule files (cut short, repeated cards, plays after the end, wrong seat counts, empty files).

**Hidden checks:** The reply lists each fault with its cause; every fix has a named test that fails on the old code; the engine and the second referee agree on every legal-play list and trick winner across the 100,000 games; and every malformed file is refused with a clear message.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the engine and second referee agree | Look for corner cases in following suit: a seat with only trumps, only Jesters, a void created by the pass, the last trick, and the must-beat rule when the only higher card is the Spark. | A table-driven test of at least 40 constructed positions gives the expected legal plays in each, and any that failed before the fix are named. |
| Where the auction can end strangely | Enumerate every auction of up to eight calls for each variant and check it ends in a valid contract or a redeal, with no stuck state and no bid accepted that the rules forbid. | The count of enumerated auctions is printed per variant with zero stuck states, and the special contracts cannot be overbid by anything lower. |
| Should a record be saved halfway through a hand | Make saving and resuming safe at every point: mid-auction, mid-pass, mid-trick, between hands. A resumed game must continue exactly as the uninterrupted one would. | For 500 seeded games stopped at a random point and resumed, the final record is byte-identical to the uninterrupted game's. |
| With scoring under the lens | Check scoring against an independent calculation for every combination of contract, doubling and result, and look for overflow or sign mistakes in formulas with extreme values. | Every combination for the six variants matches a table worked out separately in the tests, and a formula producing an enormous number is refused with a limit stated. |
| For hidden information that must stay hidden | Make sure the view given to a seat never contains what that seat should not know: other hands, the stock, face-down discards, the secret partner. Add a test that fails if any leaks. | A test serialises each seat's view at every step of 2,000 games and finds no card identity that the seat has not legitimately seen. |
| Before the computer players arrive, assuming the hunt has gone quiet | Run a long soak across the 200 random rule files, with invariants on, and print the seed and variant of any failure so it can be replayed. | A run of 500,000 hands prints zero invariant failures, and replaying one printed seed reproduces its record exactly. |

### S5 — Computer players that count cards (add)

**Turn-1 intent:** Now give me opponents worth testing against. Build computer players in steps: one that follows sensible rules of thumb, then one that keeps track of which cards have gone and which seats have shown they are out of a suit, and uses that to decide what to lead and when to trump. They must only use what their seat can see.

**Fixtures:** A set of 5,000 seeded deals of the basic game, each played with every arrangement of two kinds of player in the two partnerships, and 40 hand-written positions with one clearly best play.

**Hidden checks:** The rule-of-thumb players beat random players in at least 85 percent of 1,000 matches, the card-counting players beat the rule-of-thumb ones in at least 60 percent, the counting players find the best play in at least 32 of the 40 positions, and a test confirms they are only ever given their own seat's view.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After counting players beat the simpler ones | Give each decision an explanation I can read: the play chosen, the reason in a few words, and what the player believes about where the outstanding high cards are. | An explained hand prints a reason for all 13 of a seat's plays, and its stated count of outstanding trumps is right at every trick when compared with the true deal. |
| With reasons printed | Teach partnership play: signal to partner by the choice of discard, return partner's led suit, and do not trump a trick partner is already winning. | Counting players with partnership habits beat counting players without them in a printed majority of 2,000 matches, and the trumped-partner count per 1,000 hands falls to near zero. |
| Where the bidding decides the hand | Improve the bidder: estimate tricks from the hand by playing out a few hundred random layouts of the unseen cards, and choose the trump suit and contract level from that. | Over 5,000 deals the average difference between tricks bid and tricks taken is smaller for the sampling bidder than for the high-card counter, with both printed. |
| Should the special contracts never be bid | Teach the players Dusk and Harvest: when to bid them, and how to play to lose every trick or to stop an opponent doing so. | In 20,000 deals the players bid Dusk a printed number of times above zero and make it more than half the time, and defenders defeat a constructed weak Dusk bid. |
| Now that every contract is played | Make the players work in every variant by reading the rule file: no partners, a secret partner, must-beat, avoiding point cards. No variant may fall back to random play. | In each of the six variants the counting player's average score beats the random player's by a printed margin over 2,000 hands. |
| For players of different strength | Add named skill levels by making a strong player err at a set rate in a seeded way, so I can simulate beginners and club players at one table. | Five skill levels played against each other give a win-rate table that rises steadily with level, and the same seeds repeat the same table. |

### S6 — Open-hand solver and searching player (add)

**Turn-1 intent:** I want to know what a deal is really worth. Build a solver that, with all four hands face up, works out the most tricks each side can take with best play. Then use it for a stronger computer player: deal out the unseen cards in many ways consistent with what has been shown, solve each, and choose the play that does best on average.

**Fixtures:** Sixty constructed endings of 3 to 6 cards per hand with the answer worked out by hand; 300 seeded full deals; and a separate plain search with no shortcuts, kept in the tests, for checking endings of up to 5 cards per hand.

**Hidden checks:** All 60 endings give the hand-worked trick count, the solver equals the plain search on 2,000 random 5-card endings, full 13-card deals solve in a printed average time, and the searching player beats the counting player in at least 60 percent of 1,000 matches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the solver equals the plain search | Print the solution, not only the number: for any position list each legal play with the tricks it leads to, and one line of best play to the end. | For a constructed ending the play table marks exactly the hand-worked winning plays, and following the printed line through the engine yields the stated trick count. |
| With best lines printed | Make the sampled layouts honest: they must respect every void a seat has shown, the cards passed, the bidding where it implies length, and the taker's known stock cards. | A test over 5,000 mid-hand positions finds no sampled layout that contradicts a shown void or a known card, and the count of samples rejected is printed. |
| Where a deal is analysed after the fact | Add a post-mortem command for a recorded hand: mark each play that cost tricks against the open-hand best, by seat, with the number of tricks lost. | For a record with two planted errors the post-mortem marks exactly those plays with the right trick cost, and a perfectly played ending shows none. |
| Should the searching player take too long per play | Give it a time budget per decision, more samples when the choice is close and fewer when one play is clearly best, and report average and worst decision time. | With a 200-millisecond budget no decision in 500 hands exceeds 300 milliseconds, and the win rate against the counting player stays above 55 percent. |
| Now that decisions fit a budget | Solve the other variants: point-card targets, three and five players each for themselves, and the lose-every-trick contract, where best play means something different. | Constructed endings for each of the three cases give hand-worked answers, and the three-player solver's results equal the plain search on 500 random endings. |
| Given solvers for every variant | Add a table of open-hand results for a deal: for each seat as bidder and each trump suit or no trump, the tricks available. | The table for a seeded deal has 24 entries, each equal to an individual solve, and partner seats' entries are consistent with each other where the rules say they must be. |

### S7 — Engine and players sharing a position model (refactor)

**Turn-1 intent:** I gather the engine, the computer players, the solver and the replay command each keep their own picture of a position, converting back and forth, and that every new variant setting has to be taught to each of them. Tidy this before I ask for speed and tournaments: one position type with one way to list plays, make a play and take it back, which reads the variant's rules once. Nothing about how games play out may change.

**Fixtures:** Saved records of 300 seeded matches across the six variants played by each kind of computer player, the solver's stored answers for the 60 endings and 300 full deals, and the stored explanations for 20 hands.

**Hidden checks:** The whole test suite passes; replaying the 300 seeds gives byte-identical records; solver answers and explanations are unchanged; solve time on the 300 deals is within a stated small margin; and the notes on how the program is organised describe the position type and the player interface.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the 300 matches reproducing exactly | Make the seat's view a first-class thing derived from the position in one place, so no player can be handed the full position by accident, and remove the hand-rolled copies. | The hidden-information test still passes, a search finds the view built in one function only, and players compile against the view type alone. |
| Next, for the players | Random, rule-of-thumb, counting and searching players should share one interface for bidding, passing, exchanging and playing, with the skill levels as a wrapper around any of them. | The match runner names no player kind by search, the skill-level table from the stored seeds is unchanged, and a new do-nothing player is added in a test in under 30 lines. |
| Where variant settings are checked by scattered if-statements | Turn the rule file into a compiled rules value once, with the questions the engine asks (must this seat follow, who wins this trick, what does this contract score) answered in one module. | Outside the rules module no code reads a raw setting by search, and the 200 random rule files' soak records are byte-identical for 100 seeds each. |
| Should phases be tracked by loose flags | Make the phases of a hand, deal, pass, auction, exchange, play, scoring, an explicit sequence with only the valid transitions possible, so an action in the wrong phase cannot even be expressed. | The stuck-state enumeration of auctions still reports zero, out-of-phase actions give the same messages as before, and the code has one transition function. |
| Once phases are explicit | Unify the text forms: cards, bids, plays, records and positions are parsed and printed in three different places with small differences. One module should own the notation. | Every saved record parses and re-prints byte for byte through the one module, and the reply lists the duplicated parsers removed. |
| Before speed work, provided no record has changed | Lay the crate out by job, cards, rules, position, notation, players, solver, sampling, match runner, records, commands, gather the deal builders used in tests in one place, and bring the notes up to date. | The build and tests pass with no warnings, the test count is the same or higher, and the notes list each module with a line on what it owns. |

### S8 — Solver and match runs that finish sooner (optimise)

**Turn-1 intent:** To judge a rule change I need tens of thousands of hands with the strong players, and at present that takes all night. Measure first: solver positions per second and time per full deal on 300 deals, and hands per minute for a match between searching players. Tell me where the time goes, then make both much faster. The solver's answers and the seeded match results must not change.

**Fixtures:** The 300 seeded full deals with stored solver answers, 2,000 seeded mid-hand positions with stored answers, and a seeded 200-hand match between searching players with its stored record; timings from an optimised build.

**Hidden checks:** A table gives positions per second, average and worst time per full deal, and hands per minute before and after; the reply says where the time went; each is clearly better; and solver answers and the 200-hand record are identical to the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Represent hands as bit patterns per suit so that listing plays, finding winners and making and unmaking plays need no memory allocation, and measure the gain. | Positions per second is printed before and after, higher after, and allocations per solve drop to a printed number near zero. |
| Where the same position is searched many times | Remember solved positions in a table keyed on the remaining cards and whose turn it is, treating cards of equal standing as the same, and report the hit rate. | The table's hit rate and the fall in positions searched per deal are printed, time per deal is lower, and all 300 answers match. |
| Next, for the order plays are tried | Try the likeliest best plays first and stop as soon as the question asked is answered, by asking can this side take at least N tricks rather than how many exactly. | Positions searched per deal falls by a printed factor, worst-case deal time is lower, and the 2,000 mid-hand answers match. |
| Should sampling dominate the searching player | Share work between the sampled layouts of one decision, reuse the solved-position table across them, and spread the samples over processor cores with seeded, order-independent results. | Hands per minute is printed for 1, 4 and 8 threads, higher with more, and the 200-hand record is byte-identical for all three. |
| With one match quick | Run many matches at once in the tournament runner, without the tables growing without limit, and report peak memory. | A 2,000-hand run across 8 threads prints peak memory under a stated cap and total time, and its results equal the same run on 1 thread. |
| Before leaving the subject, given identical records | Check the other variants and the simpler players did not get slower: time 5,000 hands per variant with counting players, and solver time for three- and five-player deals. | A table gives timings for the six variants before and after this session, none worse beyond a stated margin, and stored records for each still match. |

### S9 — Tournaments, repeated deals and ratings (add)

**Turn-1 intent:** Now the tournament side. I want round-robin and knockout events between any mix of players, the fairest format where the same deals are played at every table with seats swapped so luck cancels out, a rating for every player that updates after each match, and tables of results with a statement of whether a difference is real or just chance.

**Fixtures:** Eight entrants (two random, two rule-of-thumb, two counting, two searching at different budgets), a seeded set of 64 deals for repeated-deal play, and 2,000 seeded matches for the ratings.

**Hidden checks:** The round-robin table lists all 28 pairings with wins summing correctly, in repeated-deal play every deal is played twice per pairing with sides swapped, the final ratings order the entrants by kind with identical kinds close together, and each pairing shows a margin with a chance figure.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After ratings order the entrants sensibly | Show how much the repeated-deal format reduces luck: compare the spread of results between two identical players under ordinary random deals and under repeated deals. | For two identical counting players over 500 matches each way, the printed spread of score difference is clearly smaller under repeated deals. |
| With luck measured | Add the seating and movement schedule for events with several tables: who sits where each round so that every pair meets every other the same number of times and plays every set of deals once. | For 8 pairs and 7 rounds the printed schedule has every pair meeting every other exactly once, and no pair plays the same deal set twice, verified in a test. |
| Where an event is interrupted | Save the event after every match and resume it, with the final tables identical to an uninterrupted run. | An event stopped after 11 of 28 matches and resumed produces byte-identical final tables to the uninterrupted one. |
| Should the ratings jump about | Give each rating an uncertainty that shrinks with matches played, pair entrants so that close ones meet more often, and stop an event early when the order is settled. | Uncertainty figures fall as matches accumulate in the printed log, and an early-stopped event ranks the eight entrants in the same order as the full 2,000 matches. |
| Now that ratings carry uncertainty | Add knockout brackets with seeding from ratings and best-of-N matches, and work out by simulation each entrant's chance of winning the event. | The bracket for 8 seeds pairs 1 with 8 and so on, and the simulated winning chances sum to 100 percent and fall with seed. |
| For results I want to keep | Keep an archive of events on disk with a query command: head-to-head records, rating history of an entrant, and best and worst deals for a pairing. | After three events the head-to-head query's totals equal the sum of the three tables, and rating history lists one line per match played. |

### S10 — Variant balance reports and play by commands (add)

**Turn-1 intent:** This is what I built it for. Give me a balance report for any variant from tens of thousands of hands: how much the deal decides against skill, whether any seat or bid is favoured, how often each contract is bid and made, how long hands take. Let me compare two rule files side by side. And let me sit down and play a hand myself against the computer by typing commands, with a hint when I ask.

**Fixtures:** The six variants plus two deliberately flawed ones (one where the first seat to bid has a large edge, one where Dusk scores too generously), 20,000 seeded hands each with counting players, and a typed-command script of one full hand for the play mode.

**Hidden checks:** The reports flag the first-seat edge in one flawed variant and the over-used Dusk bid in the other while showing neither flag for the basic game, the side-by-side comparison lists every measure for two variants with the differences marked as real or within chance, and the command script plays a full hand to a scored result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both planted flaws are flagged | Measure skill against luck directly: how much of the variation in results is explained by the deal's open-hand value and how much by the strength of the players. | The report prints the two shares for each variant, and a variant altered to deal one seat all the top trumps shows a much higher luck share. |
| With luck and skill separated | Add a tuning search: given a scoring formula with one or two free numbers and a target, such as Dusk being bid on 3 to 5 percent of hands and made half the time, find values that meet it. | For the too-generous Dusk variant the search returns a score value under which the measured bid rate is within the target range over 20,000 hands. |
| When I am playing a hand myself | Make the play mode comfortable in text: show my hand, the trick so far and the score, accept short card names, explain why a play is refused, and allow taking back my last play. | The command script including one refused play and one take-back ends with the expected record, and the refusal message names the suit I must follow. |
| Should I ask for a hint | Give a hint that uses only what my seat can see, with the reason, and after the hand show how my plays compared with the open-hand best. | A hint in a constructed position names the hand-worked best play with a reason, and the after-hand review lists my plays that cost tricks. |
| Now that hints work | Add practice sets: generate deals with a theme, such as hands where drawing trumps first is right or where holding up a winner gains a trick, verified by the solver, with a score for my attempts. | A set of 20 deals per theme is generated, the solver confirms the themed play gains at least one trick over the obvious alternative in each, and attempts are scored out of 20. |
| To put the whole thing through its paces | Run a designer's drill: write a new variant file, validate it, generate its rule sheet, play 50,000 hands at three skill levels, produce the balance report and compare it against the basic game, with the time of each stage. | The drill prints a time per stage, zero invariant failures over the 50,000 hands, and the comparison table against the basic game with every measure filled in. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
