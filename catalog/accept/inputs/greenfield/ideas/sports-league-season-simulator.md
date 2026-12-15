# sports-league-season-simulator — Sports league season simulator

## Persona

Fantasy league organiser who tries each change by running seeded matches and seasons and reports the scores, tables, statistics and timings the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, kessel, prints its name and runs a first smoke check: it creates two seven-player sides named Reds and Blues from seed 1, plays one match of four 12-minute quarters and prints the final score with the number of goals worth 1 and long goals worth 2 for each side. Use only the Rust standard library, no outside crates and no network. Generated leagues, saved seasons, match reports and archives all go under scratch/, which is not kept in the repository.

## Product thinking

I am a fantasy league organiser and I need a simulator for an invented seven-a-side ball game, which I call kessel, that can run whole seasons of a made-up league so my group has matches, tables and player statistics to follow all year. The hard part is making results believable and fair: better teams should win more often but not always, numbers must add up from every player's line to the league table, and a seeded season must replay exactly so nobody can accuse me of fiddling. It needs a match engine that plays minute by minute, generated players and clubs, fixture lists, league tables with tie-breaks, player ageing, form, fatigue, injuries and suspensions, transfers and contracts run by computer club managers, cups, play-offs and promotion between divisions, a fantasy points competition with weekly reports and match odds, and season archives with records that can be searched.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Players, sides and the match engine** (add) | Here is the project: a sports league season simulator in Rust called kessel, which runs whole seasons of a made-up league for an invented seven-a-side ball game, also called kessel. Start with a single match of kessel. Players have ratings for shooting, passing, tackling, keeping and stamina, a side fields seven with five on the bench, and the match is played minute by minute through four quarters: possession, passes, tackles, shots, saves, goals worth 1 from inside the arc and 2 from outside. I want a match report and a line of statistics for every player. | One seeded match prints the same report twice, each side's score equals the sum of its players' goals with long goals counted double, shots equal goals plus saves plus misses, equal sides each win 45 to 55 percent of decided matches over 20,000, and the much stronger side wins at least 80 percent. | A seeded generator of players and sides with an overall strength I can set; two sides of equal strength and two with a large gap; and 20,000 seeded matches of each pairing. | See S1 | None new |
| 2 | **Fixture lists and the league table** (add) | Now a league. Generate a division of 16 clubs with squads of 14, draw up a fixture list where everyone plays everyone home and away over 30 rounds, play it through round by round, and keep a table: played, won, drawn, lost, points for and against, and league points, with proper tie-breaks. | The fixture list has 240 matches with every pair meeting once at each ground and no club playing twice in a round, the mini league's table matches the hand-worked one, the season's table columns add up (wins equal losses across the league, points for equal points against), and the same seed gives the same final table. | A seeded division of 16 clubs with strengths spread from weak to strong; a hand-worked 4-club mini league with all 12 results and the final table written out, including a tie settled on head-to-head; and one full seeded season. | See S2 | None new |
| 3 | **Thousands of seasons for calibration** (optimise) | To tune this I need to run a season thousands of times and look at the spread, how often the strongest club wins the title, how many points the bottom club gets, and at the moment that would take far too long. Measure 2,000 seasons of the 16-club league first, tell me where the time and memory go, then make it fast. A seeded season must still produce exactly the same results. | A table gives matches per second, time for 2,000 seasons and peak memory before and after; the reply says where the time went; the after figures are clearly better; and the final tables and scorer lists for seeds 1 to 20 are byte-identical to the stored ones. | The seeded 16-club league, a batch of 2,000 season seeds, and stored final tables and top-scorer lists for seeds 1 to 20 from the present code; timings from an optimised build. | See S3 | None new |
| 4 | **Ageing, form, fatigue and injuries** (add) | Players should not be fixed numbers. They improve when young and decline with age, run hot and cold, tire if they play every match, get injured for days or months, and are suspended after too many cautions. Clubs need to pick a side for each match from who is available. | Over 15 seasons the average rating by age rises to a peak in the mid-twenties and falls after thirty in a printed table, no injured or suspended player appears in any match line, the hand-worked suspension falls on the expected match, and squad sizes stay between 12 and 18 throughout. | A seeded league run for 15 seasons with a youth intake each year and retirements; a constructed club with three injured and two suspended players before a match; and a hand-worked suspension case under the caution rules. | See S4 | None new |
| 5 | **Transfers, contracts and club budgets** (add) | Clubs should trade. Give each club a budget from gate money and prize money, players contracts with wages and an end date, and a transfer window between seasons and one mid-season, where computer-run club managers buy to fix weaknesses, sell surplus players and let contracts run out. Nobody may spend money they do not have. | The keeperless club buys a keeper in the constructed market, every transfer's fee leaves one club and arrives at the other, no club's balance goes below its allowed overdraft in 10 seasons, the hand-worked accounts match, and every player belongs to exactly one club or the free-agent list at all times. | A seeded 16-club league with budgets spread from rich to poor, run for 10 seasons; a constructed market with one club lacking a keeper and three keepers for sale; and a hand-worked season of one club's accounts. | See S5 | None new |
| 6 | **A calendar of dated events** (refactor) | I gather the season is driven by one long routine that knows about rounds, injuries, windows, ageing and the end of the year all at once, and that rules like the points for a win or the size of a squad are written into the code in many places. Cups and several divisions are coming, which will not fit that shape. Rework it so a season is a calendar of dated events, each handled by the part of the program that owns it, and a league's rules live in one rules file. Seeded seasons must come out exactly as now. | The whole test suite passes; all stored outputs are reproduced byte for byte; seasons per second in the batch run is within a stated small margin; and the notes on how the program is organised describe the calendar, the event handlers and the rules file. | Stored outputs from seeded runs: 20 single seasons with final tables, statistics and transfer lists; one 15-season run with career records; and the calibration summary of 500 seasons. | See S6 | None new |
| 7 | **Cups, play-offs and divisions** (add) | One league is not a whole sporting world. Add three divisions with promotion and relegation, end-of-season play-offs for the title and for the last promotion place, and a knockout cup across all divisions with a seeded draw, all sharing one calendar without any club playing twice on a day. | Each season the bottom two and top two change places between divisions as the rules state, the cup has exactly one winner after the right number of rounds with byes for the highest-ranked clubs, the hand-worked bracket matches, no club has two matches on one date in 10 seasons, and each division keeps its size. | A seeded world of three divisions of 16, 16 and 14 clubs and a 46-club cup with byes; a hand-worked play-off bracket for four clubs; and a 10-season run. | See S7 | None new |
| 8 | **Season archives, records and history** (add) | A league needs a memory. Keep every finished season in an archive on disk, compact enough for a hundred seasons, and let me ask it things: past tables, a club's history, head-to-head between two clubs, all-time records such as the biggest win, the longest unbeaten run and the highest scorer. | The 100-season archive's size on disk is printed and is under a stated number of megabytes, any past season's table prints identically to the one printed at the time, the 30 questions return the answers found by the plain scan, and the hand-checked records match. | A seeded three-division world run for 100 seasons into an archive; a 3-season archive small enough to check records by hand; and a set of 30 questions with answers worked out by a separate plain scan of the full results. | See S8 | None new |
| 9 | **Fantasy competition, weekly reports and odds** (add) | This is what my group is waiting for. Each member picks a fantasy squad of ten players under a spending limit before the season, and earns points each round from what those players actually do. I need squad checking, the points rules in a file, weekly standings and a newsletter, trades between rounds, and published odds for each match so we can run a prediction game alongside. | Squads over budget or with too many players from one club are refused with the reason, the hand-worked round's points match, the weekly standings after every round sum each squad's players' points exactly, and across 3,000 matches the outcomes given 60 to 70 percent odds happen 60 to 70 percent of the time within chance. | Twelve fantasy squads generated under a budget of 100 with player prices from ratings; a hand-worked round of points for one squad; a full seeded season; and 3,000 seeded matches for checking the odds. | See S9 | None new |
| 10 | **Long-running leagues without embarrassing faults** (reliability) | Before I put this in front of my group for a whole year, go looking for everything that could embarrass me. Run long worlds with every invariant checked after each date, attack the rules files, saves, squad files and archive with malformed input, interrupt saving at bad moments, and check the match engine's statistics against exact calculations where those are possible. Fix what you find, with a test for each fix that would have caught it, and tell me what turned up. | The reply lists each fault with its cause; every fix has a named test that fails on the old code; the 40 long worlds finish with zero check failures; the quick mode's score probabilities match exact enumeration on the small cases to within sampling error; and every malformed file is refused with a clear message. | Forty seeded worlds run for 50 seasons with checks after every date (each player in one place, money conserved, tables adding up, no double-booked club, fantasy points equal to the statistics); malformed rules, save, squad, pick and archive files; a set of odd leagues (4 clubs, 24 clubs, one division, squads at the minimum); and small cases where exact probabilities are worked out by enumeration. | See S10 | None new |

## Session plans

### S1 — Players, sides and the match engine (add)

**Turn-1 intent:** Here is the project: a sports league season simulator in Rust called kessel, which runs whole seasons of a made-up league for an invented seven-a-side ball game, also called kessel. Start with a single match of kessel. Players have ratings for shooting, passing, tackling, keeping and stamina, a side fields seven with five on the bench, and the match is played minute by minute through four quarters: possession, passes, tackles, shots, saves, goals worth 1 from inside the arc and 2 from outside. I want a match report and a line of statistics for every player.

**Fixtures:** A seeded generator of players and sides with an overall strength I can set; two sides of equal strength and two with a large gap; and 20,000 seeded matches of each pairing.

**Hidden checks:** One seeded match prints the same report twice, each side's score equals the sum of its players' goals with long goals counted double, shots equal goals plus saves plus misses, equal sides each win 45 to 55 percent of decided matches over 20,000, and the much stronger side wins at least 80 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After player lines add up to the score | Add positions and formations: a keeper, backs, a pivot and forwards, with a player out of position playing worse, and let each side choose one of four formations that change how it attacks and defends. | Over 10,000 matches a side with every player in position beats the same side scrambled in a clear majority, and each formation's printed shots for and against differ as its description says. |
| With formations in play | Add substitutions and tiredness: players tire through the match by stamina, tired players perform worse, and the bench is used by a simple rule. Record minutes played. | Minutes played per side sum to 7 times 48 in every match of 5,000, and a side barred from substituting scores less in the fourth quarter than the same side allowed to. |
| When a match ends level | Add the rule for drawn matches where a winner is needed: a sudden-death extra quarter, then alternating long shots, with league matches allowed to end drawn. | In 5,000 knockout-mode matches none ends drawn, the report says how each tied match was settled, and league-mode draws occur at a printed rate between 5 and 15 percent. |
| Should discipline matter | Add fouls, cautions and sendings-off: a sent-off player leaves the side one short for the rest of the match, and rough tacklers foul more. | Sides reduced to six concede more per minute than at seven over 20,000 matches, by a printed margin, and every sending-off appears in the report with its minute. |
| Now that cards are shown | Give home sides a modest edge and make it a setting, and add weather for the day that affects long shooting and passing. | Equal sides at home win a printed 53 to 60 percent of decided matches, with the edge set to zero the figure returns to 50 within chance, and long-goal rate is lower in wind. |
| Given a believable single match | Write a text commentary of the key moments by minute, built from the same events as the statistics, and a compact results line for lists. | The goals mentioned in the commentary match the scorers and minutes in the statistics for 500 matches checked by a test, and the results line parses back to the same score. |

### S2 — Fixture lists and the league table (add)

**Turn-1 intent:** Now a league. Generate a division of 16 clubs with squads of 14, draw up a fixture list where everyone plays everyone home and away over 30 rounds, play it through round by round, and keep a table: played, won, drawn, lost, points for and against, and league points, with proper tie-breaks.

**Fixtures:** A seeded division of 16 clubs with strengths spread from weak to strong; a hand-worked 4-club mini league with all 12 results and the final table written out, including a tie settled on head-to-head; and one full seeded season.

**Hidden checks:** The fixture list has 240 matches with every pair meeting once at each ground and no club playing twice in a round, the mini league's table matches the hand-worked one, the season's table columns add up (wins equal losses across the league, points for equal points against), and the same seed gives the same final table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the season's columns add up | Make the fixture list fair: nobody has more than two home or two away matches in a row, home and away alternate as far as possible, and the reverse fixtures come in the second half. | A checker reports the longest home or away run as 2 or fewer for all 16 clubs, and each pair's two meetings are at least 8 rounds apart. |
| With a fair list | Work for any number of clubs from 4 to 24, odd numbers included with a rest round, and for leagues where clubs meet three or four times. | Fixture lists for 5, 9, 16 and 24 clubs and for a four-meeting league of 10 each pass the checker, with the rest rounds listed. |
| Where clubs finish level on points | Let me choose the tie-break order in the league's rules file, head-to-head, score difference, scores for, wins, and a final draw of lots from the seed, and show which rule separated each tied pair. | Three constructed tables each need a different tie-break, the output names the deciding rule for each tied pair, and a three-way tie is settled by a mini table among the three. |
| Should a match be called off | Handle postponements: a match moved to a later date, a table with clubs having played different numbers of matches, and a walkover awarded with a set score. | With three postponed matches the table shows differing played counts and the correct order, and once they are played the final table equals the season without postponements when results are the same. |
| Now that awkward tables are right | Print the round-by-round story: results per round, the table after any round, each club's position through the season, and form over the last five. | The table after round 15 equals one rebuilt from the first 120 results by a separate routine in a test, and each club's position line has 30 entries. |
| For player numbers across a season | Add season statistics for players: appearances, minutes, goals, long goals, assists, saves, cards, with top-ten lists. | League goals in the scorers list sum to the points-for column once long goals are doubled, and no player has more appearances than his club has played. |

### S3 — Thousands of seasons for calibration (optimise)

**Turn-1 intent:** To tune this I need to run a season thousands of times and look at the spread, how often the strongest club wins the title, how many points the bottom club gets, and at the moment that would take far too long. Measure 2,000 seasons of the 16-club league first, tell me where the time and memory go, then make it fast. A seeded season must still produce exactly the same results.

**Fixtures:** The seeded 16-club league, a batch of 2,000 season seeds, and stored final tables and top-scorer lists for seeds 1 to 20 from the present code; timings from an optimised build.

**Hidden checks:** A table gives matches per second, time for 2,000 seasons and peak memory before and after; the reply says where the time went; the after figures are clearly better; and the final tables and scorer lists for seeds 1 to 20 are byte-identical to the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Take the match loop apart: time spent on random numbers, on working out each minute's event, on recording statistics and on building commentary. Stop building text nobody asked for. | A breakdown of match time by part is printed before and after, matches per second is higher, and a match with commentary requested prints the same text as before. |
| Where each minute recomputes the same strengths | Work out a side's attacking and defending figures once and update them only when something changes, a substitution, a sending-off, tiredness crossing a step. | Recomputations per match are printed before and after, far fewer after, with identical scores across 20,000 seeded matches. |
| Next, for many seasons at once | Run seasons on all processor cores with standard threads, each from its own seed, with results gathered in seed order so the summary does not depend on timing. | Time for 2,000 seasons is printed for 1, 4 and 8 threads, lower with more, and the summary file is byte-identical across thread counts. |
| Should memory climb with the number of seasons | Keep only running summaries when I ask for distributions, not every match of every season, and report peak memory against season count. | Peak memory for 2,000 and 20,000 seasons is printed and nearly equal, and the distributions equal those computed from full records on 200 seasons. |
| With batches quick | Add the calibration report I wanted: title chances per club, the spread of league points per finishing place, how often the best-rated club finishes top, and the share of results explained by strength. | Title chances sum to 100 percent, the strongest club's chance is the highest, and the report for 2,000 seasons prints in a stated time. |
| Before leaving the subject, given identical seeded tables | Offer a quick mode for when only results matter, drawing the score from the two sides' strengths without playing every minute, and show how closely its distributions follow the full engine. | Over 100,000 matches of five strength pairings the quick mode's win, draw and loss rates are within one percentage point of the full engine's, and it is at least ten times faster as printed. |

### S4 — Ageing, form, fatigue and injuries (add)

**Turn-1 intent:** Players should not be fixed numbers. They improve when young and decline with age, run hot and cold, tire if they play every match, get injured for days or months, and are suspended after too many cautions. Clubs need to pick a side for each match from who is available.

**Fixtures:** A seeded league run for 15 seasons with a youth intake each year and retirements; a constructed club with three injured and two suspended players before a match; and a hand-worked suspension case under the caution rules.

**Hidden checks:** Over 15 seasons the average rating by age rises to a peak in the mid-twenties and falls after thirty in a printed table, no injured or suspended player appears in any match line, the hand-worked suspension falls on the expected match, and squad sizes stay between 12 and 18 throughout.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the age curve rises and falls | Give each young player a hidden ceiling and a development rate, helped by playing time, so some prospects flourish and others stall, and show a scouting estimate that is right only roughly. | Across 15 seasons the scouting estimate at 18 correlates with peak rating by a printed figure between 0.4 and 0.8, and prospects with more minutes develop faster on average. |
| With prospects developing | Model injuries properly: chance rising with fatigue and age, kinds with different lay-offs, a risk of recurrence when rushed back, and a medical report per club. | Injuries per 1,000 minutes are higher for players over 32 and for those with high fatigue in a printed table, and the medical report lists each injured player's expected return round. |
| Where a club picks its seven | Give the team selector sense: best available players by position, rest for the tired, form taken into account, and a bench that covers each position. | Over a season the selected side's average fatigue stays below a stated level, no side starts without a keeper, and a club using the selector outscores the same club picking at random. |
| Should form be pure noise | Make form a slow-moving thing tied to recent performances and confidence, for players and for clubs, and show that streaks occur about as often as in my settings and not more. | The distribution of winning streak lengths over 500 seasons is printed beside the distribution expected from strength alone, with the form setting moving it by a stated amount. |
| Now that form drifts | Add retirement and replacement in full: farewell at an age that depends on fitness, a generated youth intake with names from a syllable generator, and squad numbers reissued. | League average rating stays within two points across 50 seasons, no two active players in a club share a squad number, and generated names are unique within a league. |
| For the long view of a player | Keep each player's career record season by season, with a command to print it and career totals. | A retired player's career totals equal the sum of his season lines, and those season lines match the season statistics archives. |

### S5 — Transfers, contracts and club budgets (add)

**Turn-1 intent:** Clubs should trade. Give each club a budget from gate money and prize money, players contracts with wages and an end date, and a transfer window between seasons and one mid-season, where computer-run club managers buy to fix weaknesses, sell surplus players and let contracts run out. Nobody may spend money they do not have.

**Fixtures:** A seeded 16-club league with budgets spread from rich to poor, run for 10 seasons; a constructed market with one club lacking a keeper and three keepers for sale; and a hand-worked season of one club's accounts.

**Hidden checks:** The keeperless club buys a keeper in the constructed market, every transfer's fee leaves one club and arrives at the other, no club's balance goes below its allowed overdraft in 10 seasons, the hand-worked accounts match, and every player belongs to exactly one club or the free-agent list at all times.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every fee is matched at both ends | Make valuations sensible: a player's price depends on rating, age, potential, contract length and form, and managers haggle within a range around it. | Across 10 seasons transfer fees correlate strongly with the printed valuation, and a player with one year left sells for less than his twin with four. |
| With prices behaving | Add contract talks: renewals before expiry, wage demands that rise with performance, players leaving for nothing when a club dithers, and a wage cap the league can set. | No club's wage bill exceeds the cap at any point in 10 seasons, and the log shows renewals, refusals and free departures each occurring. |
| Where rich clubs might buy everything | Measure competitive balance over 30 seasons, how many different champions, how the rich clubs fare, and add league rules I can switch on, shared gate money, a youth draft with the weakest picking first, to see their effect. | A table for three rule sets prints the number of different champions and the link between budget and finishing place over 30 seasons, with the sharing rules lowering that link. |
| Should a manager make a foolish deal | Give managers characters and review their dealings: a report per club of money spent, rating gained, and deals that turned out well or badly two seasons on. | The review lists every deal with its later verdict, and the careful character has a better average verdict than the gambler over 30 seasons. |
| Now that dealings are reviewed | Add loans of young players to lower clubs for playing time, with a recall option, and swap deals with players going both ways. | A loaned player's statistics appear under the borrowing club while his contract stays with the owner, and he returns at the season's end. |
| Given a busy market | Print the transfer window as news: a dated list of deals with fees, a summary of each club's ins and outs, and the biggest fees of the window. | The window's deal list matches the changes in squad lists before and after exactly, and net spend across all clubs sums to zero apart from stated agent costs. |

### S6 — A calendar of dated events (refactor)

**Turn-1 intent:** I gather the season is driven by one long routine that knows about rounds, injuries, windows, ageing and the end of the year all at once, and that rules like the points for a win or the size of a squad are written into the code in many places. Cups and several divisions are coming, which will not fit that shape. Rework it so a season is a calendar of dated events, each handled by the part of the program that owns it, and a league's rules live in one rules file. Seeded seasons must come out exactly as now.

**Fixtures:** Stored outputs from seeded runs: 20 single seasons with final tables, statistics and transfer lists; one 15-season run with career records; and the calibration summary of 500 seasons.

**Hidden checks:** The whole test suite passes; all stored outputs are reproduced byte for byte; seasons per second in the batch run is within a stated small margin; and the notes on how the program is organised describe the calendar, the event handlers and the rules file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the stored seasons reproducing exactly | Move every league rule, points for a win and a draw, squad limits, caution thresholds, window dates, the wage cap, tie-break order, into the rules file with defaults, checked once on loading. | A search finds none of those numbers in the simulation code, a rules file with a nonsense value is refused with its line, and default rules reproduce the stored outputs. |
| Next, for the saved season | Save and load a season at any date in a versioned format with a check value, so a resumed season continues exactly, and old saves either load or are refused with a reason. | A season saved and reloaded at ten random dates ends with byte-identical tables and statistics, and a save with one byte changed is refused. |
| Where statistics are tallied in several places | Record match events once and derive tables, player lines, career records and news from that single record, removing the parallel counters. | One event record feeds every statistic by search, a rebuild of the season's tables from stored events equals the live ones, and outputs are unchanged. |
| Should each part draw from one shared random stream | Give matches, injuries, development and the transfer market their own seeded streams, so changing one part's behaviour does not reshuffle the others. | A test that adds extra draws to the injury stream leaves the season's transfer list unchanged, and stored outputs still match. |
| Once streams are separate | Give clubs a clean manager interface, pick a side, respond to an offer, make offers, renew contracts, so a human-scripted manager and a computer one are interchangeable. | A scripted manager file controls one club through a season with its choices honoured in the log, and the all-computer seasons are unchanged. |
| Before cups go in, provided nothing stored has moved | Lay the crate out by job, players, match engine, calendar, competitions, squads, market, finance, records, text output, commands, gather the league builders used in tests, and bring the notes up to date. | The build and tests pass with no warnings, the test count is the same or higher, and the notes list each module with a line on what it owns. |

### S7 — Cups, play-offs and divisions (add)

**Turn-1 intent:** One league is not a whole sporting world. Add three divisions with promotion and relegation, end-of-season play-offs for the title and for the last promotion place, and a knockout cup across all divisions with a seeded draw, all sharing one calendar without any club playing twice on a day.

**Fixtures:** A seeded world of three divisions of 16, 16 and 14 clubs and a 46-club cup with byes; a hand-worked play-off bracket for four clubs; and a 10-season run.

**Hidden checks:** Each season the bottom two and top two change places between divisions as the rules state, the cup has exactly one winner after the right number of rounds with byes for the highest-ranked clubs, the hand-worked bracket matches, no club has two matches on one date in 10 seasons, and each division keeps its size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After divisions keep their sizes | Make the cup draw configurable: seeded or open, one match or home and away with total scores, and neutral ground for the final. Record how the lower-division clubs fare. | Over 200 seeded cups the count of third-division clubs reaching the last eight is printed and is above zero but below the first division's count, and two-leg ties are settled on total score. |
| With cup upsets counted | Handle the squeeze on the calendar: cup replays and postponed league matches need free dates, and a club with a long cup run must not play three times in five days. | The calendar checker reports the least rest between any club's matches as at least two days across 10 seasons, with every postponed match rescheduled before the season ends. |
| Where money follows success | Share out prize money and gate receipts by division, finishing place and cup round, and show the financial shock of relegation and how clubs respond in the next window. | Relegated clubs' income falls by a printed share the next season, their wage bills fall in the following window, and total prize money paid equals the stated pot. |
| Should I want another format entirely | Let the rules file describe other structures: two conferences with a cross-over final series, a split after 22 rounds into top and bottom halves, and a group stage followed by knockouts. | Each of the three formats runs a seeded season to a single champion, and the split league's final table never places a bottom-half club above a top-half one. |
| Now that formats are files | Add a tournament for selected sides: the best players from each region form a team for a short competition between seasons, picked by a selector, with club fatigue as the price. | Each selected side has 12 players from clubs in its region, the tournament produces a winner, and players who took part start the next season with higher fatigue. |
| For the whole world at a glance | Print an end-of-season summary across everything: champions, promotions and relegations, cup winner, awards for best player, best young player and top scorer in each division. | The summary's champions and movements match the final tables, and each award winner leads the statistic the award is defined on. |

### S8 — Season archives, records and history (add)

**Turn-1 intent:** A league needs a memory. Keep every finished season in an archive on disk, compact enough for a hundred seasons, and let me ask it things: past tables, a club's history, head-to-head between two clubs, all-time records such as the biggest win, the longest unbeaten run and the highest scorer.

**Fixtures:** A seeded three-division world run for 100 seasons into an archive; a 3-season archive small enough to check records by hand; and a set of 30 questions with answers worked out by a separate plain scan of the full results.

**Hidden checks:** The 100-season archive's size on disk is printed and is under a stated number of megabytes, any past season's table prints identically to the one printed at the time, the 30 questions return the answers found by the plain scan, and the hand-checked records match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 30 answers agree with the plain scan | Add indexes so questions about one club or one player do not read the whole archive, and report how much of it each query touched. | A club-history query on the 100-season archive reads a printed small share of the file and returns in a printed time, with the same answer as the plain scan. |
| With queries quick | Add records and streaks in full: runs of wins, unbeaten matches, scoring in consecutive matches, the youngest and oldest scorers, records by division and for cups. | Each record in the 3-season archive matches a hand count, and the longest unbeaten run in the big archive equals the plain scan's. |
| Where history should read like history | Write a club's story as text: founding, promotions and relegations, trophies, its greatest players by appearances and goals, its best and worst seasons. | The story for a chosen club lists every promotion and relegation found in the archive tables, and its trophy count matches the champions lists. |
| Should the archive be damaged or half-written | Protect it: each season is appended safely with a check value, a damaged season is reported and skipped without losing the rest, and a verify command checks the lot. | With one byte flipped in season 40 verify names that season, the other 99 remain readable, and stopping an append halfway leaves the earlier seasons intact. |
| Now that the archive can be trusted | Add all-time tables and rankings: every club's total record across seasons, a rating for each club through time, and the best sides ever by that rating. | All-time wins equal all-time losses across the archive, and the top-rated side of all time is a champion of its season. |
| Given a century on disk | Export any table, player list or record as comma-separated text for spreadsheets, and compare two archives made from different rules files. | An exported table re-read by a test has the same rows as the printed one, and the comparison of two archives prints different-champions counts and average points spread for each. |

### S9 — Fantasy competition, weekly reports and odds (add)

**Turn-1 intent:** This is what my group is waiting for. Each member picks a fantasy squad of ten players under a spending limit before the season, and earns points each round from what those players actually do. I need squad checking, the points rules in a file, weekly standings and a newsletter, trades between rounds, and published odds for each match so we can run a prediction game alongside.

**Fixtures:** Twelve fantasy squads generated under a budget of 100 with player prices from ratings; a hand-worked round of points for one squad; a full seeded season; and 3,000 seeded matches for checking the odds.

**Hidden checks:** Squads over budget or with too many players from one club are refused with the reason, the hand-worked round's points match, the weekly standings after every round sum each squad's players' points exactly, and across 3,000 matches the outcomes given 60 to 70 percent odds happen 60 to 70 percent of the time within chance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After weekly standings sum correctly | Add captains who score double, a bench that steps in automatically when a starter does not play, and a limit of one trade per round with a points cost for more. | A constructed round with an injured starter shows the first bench player's points counted, captain points doubled, and a second trade costing the stated penalty. |
| With benches and captains | Let player prices move with demand and form through the season, and track each squad's value. | A player bought by eight of twelve squads rises in price round on round, an ignored out-of-form player falls, and squad values are printed weekly. |
| Where the newsletter should write itself | Produce a weekly newsletter as text: results, the league table, fantasy standings with movement, player of the round, best and worst fantasy picks, injuries and next round's fixtures with odds. | The newsletter for round 12 has every section, its results and standings match the season's data in a test that parses them back, and two runs of the seed produce the same text. |
| Should the odds be badly tuned | Build the odds from the sides' current strength, form, injuries and home edge by running each match many times beforehand, and measure them with a proper scoring rule against naive guesses. | The odds' score over 3,000 matches is better than always quoting league-average rates and better than using league position alone, with all three figures printed. |
| Now that odds are sound | Run the prediction game: members submit picks per round in a file, score by the odds beaten, with standings and a season winner; and project each fantasy squad's chance of finishing first. | A scripted set of picks scores as hand-worked for one round, and the projected first-place chances for the twelve squads sum to 100 percent. |
| For next season's draft | Offer a second way to form squads: a live draft in turn order that snakes back and forth, driven by a file of picks, with computer pickers filling empty seats, and a head-to-head fantasy fixture list. | A draft with eight scripted and four computer pickers gives every squad ten players with none picked twice, and the head-to-head table's wins equal its losses. |

### S10 — Long-running leagues without embarrassing faults (reliability)

**Turn-1 intent:** Before I put this in front of my group for a whole year, go looking for everything that could embarrass me. Run long worlds with every invariant checked after each date, attack the rules files, saves, squad files and archive with malformed input, interrupt saving at bad moments, and check the match engine's statistics against exact calculations where those are possible. Fix what you find, with a test for each fix that would have caught it, and tell me what turned up.

**Fixtures:** Forty seeded worlds run for 50 seasons with checks after every date (each player in one place, money conserved, tables adding up, no double-booked club, fantasy points equal to the statistics); malformed rules, save, squad, pick and archive files; a set of odd leagues (4 clubs, 24 clubs, one division, squads at the minimum); and small cases where exact probabilities are worked out by enumeration.

**Hidden checks:** The reply lists each fault with its cause; every fix has a named test that fails on the old code; the 40 long worlds finish with zero check failures; the quick mode's score probabilities match exact enumeration on the small cases to within sampling error; and every malformed file is refused with a clear message.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 long worlds run clean | Go after squads at the edge: a club with so many injuries and suspensions it cannot field seven, no fit keeper, a transfer leaving a club under the minimum, a retiring player mid-contract on loan elsewhere. | Fifteen constructed squad emergencies each end with a legal side fielded by a stated rule or a walkover awarded, and none leaves a player in two places. |
| Where the calendar is under strain | Pile up postponements, cup replays and a selected-sides tournament until there are no free dates, and make sure the season still finishes by a stated rule with nothing left unplayed or played twice. | A season with 40 forced postponements ends with every fixture played exactly once or awarded, and the least rest between matches is reported. |
| Should a save or the archive be interrupted | Stop the program at random moments during saves, archive appends and newsletter writing, and show that restarting always finds a consistent state and repeats nothing. | After 200 seeded interruptions and restarts the final archive is byte-identical to an uninterrupted run's, and no round's newsletter is missing or duplicated. |
| With members' files in mind | Treat squad, trade and pick files as hostile: wrong names, players who have retired, duplicate entries, trades after the deadline, picks for matches already played. Each needs a message the member can act on. | A table-driven test of at least 50 faulty member files gets a specific message for each, and standings are unchanged by any refused file. |
| For fairness I can demonstrate | Prove that results do not depend on anything they should not: the order clubs are listed, which thread ran a match, whether commentary was requested, whether the season was saved and reloaded. | Four tests vary each of those in turn across 20 seeds and find byte-identical season results every time. |
| Before the real season starts, assuming the hunt has gone quiet | Run a full dress rehearsal from a fresh seed: three divisions, cup, twelve fantasy squads with scripted trades and picks, saved and resumed every round, archived at the end, with every check on. | The rehearsal prints zero check failures, produces 30 newsletters, a final summary and an archive that verify accepts, and a second run from the same seed matches it byte for byte. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
