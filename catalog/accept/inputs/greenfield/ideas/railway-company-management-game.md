# railway-company-management-game — Railway company management game

## Persona

Strategy game player who plays each change through typed command scripts on seeded maps and reports the balance sheets, delivery totals and event logs the game printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, railco, prints its name and runs a first smoke check: it makes a 16 by 16 map from seed 1, lays a straight track of 5 tiles between two towns and prints track length 5, the cost charged, and the company's cash before and after. Use only the Rust standard library, no outside crates and no network. Generated maps, saved games, command scripts and printed reports all go under scratch/, which is not kept in the repository.

## Product thinking

I am a strategy game player and I need a turn-based railway game of my own that I can play from the keyboard by typing commands, against companies run by the computer. The hard part is making many moving parts add up month after month: trains sharing track without passing through each other, cargo that is produced, carried and paid for without a single wagonload or coin appearing from nowhere, and rivals clever enough to be a threat. It needs a generated map with towns and industries, track building with terrain costs, trains with routes and orders, a cargo economy with prices that react, company finances with loans and shares, computer-run companies, signals and track capacity, breakdowns and events, scenarios with goals and a score table, saved games and command scripts that replay exactly, and enough speed to run a century on a large map.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Generated map and track building** (add) | We are making railco, a turn-based railway company management game in Rust, played from the keyboard by typing commands against companies run by the computer. First the land and the rails. Generate a map from a seed with plains, hills, mountains, rivers and sea, scatter towns of different sizes on it, and let me build track tile by tile or by naming two ends and having the game find a route. Hills, bridges and tunnels cost more, and I want the map printed as text so I can follow it. | The same seed prints the same map twice, every town sits on buildable land, the cheapest route on the hand-made map has the worked-out cost, the script's six builds are charged the sum of their tile costs, and building on sea or through a town centre the wrong way is refused with a reason. | Seeded maps of 64 by 64 and 128 by 128 tiles with about 12 and 40 towns; a hand-made 8 by 8 map with known terrain where the cheapest route between two corners is worked out in a comment; and a command script that builds six pieces of track. | See S1 | None new |
| 2 | **Trains, orders and movement** (add) | Now trains. Let me buy a locomotive and wagons, give a train a list of stations to visit in order, and advance time in days with trains moving along the track at their speed, slower uphill and with heavy loads. A train must never be in the same stretch of track as another, so one waits. | Over 60 days the log shows each train's arrivals at the stations in the order listed, the two trains pass at the loop with one waiting, no two trains ever occupy the same tile on any day, and a train's journey time on the flat matches distance over speed. | A hand-made line of 40 tiles with a passing loop in the middle and two trains running in opposite directions; three locomotive types with different speed, pulling power and price; and a script that runs 60 days. | See S2 | None new |
| 3 | **Industries, cargo and reacting prices** (add) | Trains need something to carry. Add industries that produce and consume goods in chains, mines to steelworks to factories, farms to mills to towns, plus passengers and mail between towns. Cargo waits at stations, is carried, and pays on delivery by distance and speed, with prices that fall when a place is flooded with a good and recover with time. | On the hand-made chain the year's tonnes produced equal tonnes carried plus tonnes still waiting plus tonnes spoiled, the steelworks makes steel only in months when both inputs arrived, and each delivery's payment matches the printed price rule for its distance and days in transit. | A seeded 128 by 128 map with 60 industries of ten kinds, a hand-made chain of one coal mine, one iron mine, one steelworks and one factory with known output rates, and a script running one train on each link for a year. | See S3 | None new |
| 4 | **Company finances, loans and shares** (add) | Make it a business. Each company has cash, a loan it can raise or repay with interest, track and trains that lose value over time, and shares that can be bought and sold, including shares in other companies. I want monthly accounts and a yearly report, and a company that cannot pay its way must go bankrupt. | The hand-worked year's income statement and balance sheet match line by line, in every month of the 5-year game assets equal debts plus the owners' stake, cash at the end equals cash at the start plus every logged receipt minus every logged payment, and the doomed company is declared bankrupt in the expected month. | A scripted 5-year single-company game with builds, purchases, two loans and a repayment; a hand-worked first year of accounts for a tiny company; and a scripted game that is driven into bankruptcy on purpose. | See S4 | None new |
| 5 | **Commands as data and one turn order** (refactor) | I gather that typed commands change the game directly from the code that reads them, that what happens within a day, trains, loading, production, prices, accounts, is spread across the program in an order nobody wrote down, and that saved games are just a dump of whatever is in memory. Before rival companies arrive this needs straightening: every action a company can take should be a piece of data applied in one place, and a day should be a fixed, written-down sequence of steps. A script must play out exactly as before. | The whole test suite passes; all twelve scripts give byte-identical logs, accounts and maps before and after; days per second on the 10-year game is within a stated small margin; and the notes on how the program is organised list the steps of a day in order and describe the action type. | Twelve command scripts from earlier sessions (building, train orders, the cargo chain year, the 5-year finance game, the bankruptcy, a 10-year game on the 128 by 128 map), each with its stored full log, final accounts and final map print. | See S5 | None new |
| 6 | **Computer-run rival companies** (add) | Give me competition. Computer-run companies should start with the same money as I do, look for profitable links between industries and towns, build track, buy suitable trains, adjust when a route loses money, borrow sensibly and stay out of bankruptcy. They must play by exactly the same rules and actions as I do, with no hidden help. | Across the ten maps at least 30 of the 40 computer-run companies are still solvent and profitable in year 30, every one finishes ahead of the do-nothing and build-at-random companies on company value, every action they took passes the same check as a human action, and the same seed gives the same 30-year history twice. | Ten seeded 128 by 128 maps, each run for 30 years with four computer-run companies and no human; and a do-nothing company and a build-at-random company for comparison. | See S6 | None new |
| 7 | **Saves, scripts and accounts that hold up** (reliability) | With rivals in, games are long and complicated, and I want you to go looking for what breaks. Run very long games with checks switched on after every day, throw malformed commands, scripts and saved games at it, interrupt saving, and compare the accounts against an independent recount from the event log. Fix what you find, give each fix a test that would have caught it, and tell me what turned up. | The reply lists each fault with its cause; every fix has a named test that fails on the old code; the 50 century-long games finish with zero check failures; the recount equals the accounts and cargo ledger for every company in every game; and every malformed input is refused with a clear message. | Fifty seeded maps run for 100 years with six rivals and daily checks (no two trains on a tile, cargo balance zero, accounts balanced, no orphaned track or trains); a set of malformed scripts and saves (cut short, wrong version, absurd numbers, unknown commands, references to things that do not exist); and a plain recount tool that rebuilds cash and cargo totals from the event log alone. | See S7 | None new |
| 8 | **Signals, capacity, breakdowns and events** (add) | Busy lines need more than one train per stretch. Add signals that divide track into blocks, double track, and stations with several platforms, so capacity is something I build. Then make the world less tidy: engines break down more as they age, and now and then there is a flood, a strike, a boom or a slump that I have to manage through. | On the signalled line six trains run with no two in one block and carry at least twice the yearly tonnage of the unsignalled line, a breakdown is logged with its delay and repair cost, the events in the 20-year game are the same on two runs of the seed, and each event's effect appears in the accounts. | A hand-made 80-tile double-track main line with signals every 8 tiles and six trains; the same line unsignalled for comparison; and a seeded 20-year game with events switched on. | See S8 | None new |
| 9 | **Scenarios, goals and the score table** (add) | Give the game shape. I want scenarios with a starting position and a goal, such as connect two cities by a set year, haul so many tonnes of steel, or be the richest company after 25 years, with medals for how well I did, a free-play mode, and a score table kept between games. A scenario should be a file I can write myself. | Each winning script ends with the goal declared met in the expected year and the right medal, each losing script ends with it declared missed and the reason, the score table lists both runs with seed, scenario and score, and the faulty scenario is refused with the line at fault. | Six scenario files with different goals and maps; for each, a winning command script and a losing one; and a deliberately faulty scenario file. | See S9 | None new |
| 10 | **Hundred-year games on large maps, sooner** (optimise) | I want epic games: a 512 by 512 map, eight rivals, a hundred years. That is far too slow now, and saving takes an age. Measure such a game first, tell me how the time splits between train movement, route finding, the economy, the rivals' thinking and saving, and where memory goes, and then speed it up. A seeded game must play out exactly the same. | A table gives days simulated per second, time for the 100-year game, peak memory, and save and load time and size before and after; the reply says where the time went; each is clearly better; and the thirty-year game's log and accounts are byte-identical to the stored ones. | A seeded 512 by 512 map with 300 towns and 500 industries and eight rivals, run for 100 years; a 128 by 128 thirty-year game with the stored log and final accounts from the present code; timings from an optimised build. | See S10 | None new |

## Session plans

### S1 — Generated map and track building (add)

**Turn-1 intent:** We are making railco, a turn-based railway company management game in Rust, played from the keyboard by typing commands against companies run by the computer. First the land and the rails. Generate a map from a seed with plains, hills, mountains, rivers and sea, scatter towns of different sizes on it, and let me build track tile by tile or by naming two ends and having the game find a route. Hills, bridges and tunnels cost more, and I want the map printed as text so I can follow it.

**Fixtures:** Seeded maps of 64 by 64 and 128 by 128 tiles with about 12 and 40 towns; a hand-made 8 by 8 map with known terrain where the cheapest route between two corners is worked out in a comment; and a command script that builds six pieces of track.

**Hidden checks:** The same seed prints the same map twice, every town sits on buildable land, the cheapest route on the hand-made map has the worked-out cost, the script's six builds are charged the sum of their tile costs, and building on sea or through a town centre the wrong way is refused with a reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the hand-made route costs what it should | Make terrain believable: heights that form ranges and valleys, rivers that run downhill to the sea, and towns that prefer coasts and river mouths. Print a summary of how much of the map is each kind of land. | On 20 seeds every river tile's next tile is at the same height or lower until it meets the sea, land shares stay within stated ranges, and the summary prints for each. |
| With rivers running downhill | Add gradients: track climbing more than a set steepness is not allowed without a tunnel or a longer way round, and the route finder should weigh cost against steepness and length. | A route over a ridge is longer than the straight line, its steepest tile is within the limit, and choosing the tunnel option gives a shorter, dearer route with both costs printed. |
| Where two tracks meet | Handle junctions, crossings and stations properly: track pieces have directions, a junction allows only smooth turns, and a station of a given length is placed beside a town. | A constructed junction allows the two smooth paths and refuses the sharp reversal, and a station placed too far from any town is refused. |
| Should a build be regretted | Let me remove track for a partial refund, and preview the cost and route of a build before committing to it. | A preview changes neither cash nor map, the following build charges exactly the previewed cost, and removal refunds the stated share and frees the tiles. |
| Now that previews are free | Print maps usefully: a whole-map overview, a zoomed window around a place, and a legend, and also write the map as a plain image file with counts I can check. | The zoomed window shows the tiles around a named town, and the image file's reported count of track-coloured pixels equals the number of track tiles times the pixels per tile. |
| Given maps I can read | Add a network query: is there a rail path from A to B, how long, and through which stations. List separate networks that do not connect. | After the script's six builds the query reports two separate networks with their stations, and joining them with one more build makes it one. |

### S2 — Trains, orders and movement (add)

**Turn-1 intent:** Now trains. Let me buy a locomotive and wagons, give a train a list of stations to visit in order, and advance time in days with trains moving along the track at their speed, slower uphill and with heavy loads. A train must never be in the same stretch of track as another, so one waits.

**Fixtures:** A hand-made line of 40 tiles with a passing loop in the middle and two trains running in opposite directions; three locomotive types with different speed, pulling power and price; and a script that runs 60 days.

**Hidden checks:** Over 60 days the log shows each train's arrivals at the stations in the order listed, the two trains pass at the loop with one waiting, no two trains ever occupy the same tile on any day, and a train's journey time on the flat matches distance over speed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the trains pass at the loop | Add loading and unloading time at stations, orders such as wait until full or skip if empty, and a turn-round time at the end of a line. | A train told to wait until full leaves on the day its last wagon fills, shown in the log, and the turn-round delay appears at each terminus. |
| With orders richer | Make speed depend properly on power, weight and gradient, so a small engine with ten loaded wagons crawls uphill, and print a train's expected timetable for its route. | The printed timetable's leg times match the simulated run within a day, and the same train loaded takes longer on a climbing leg than empty. |
| When two trains block each other head-on | Detect the stand-off on single track, resolve it by making one back up to the last loop or by refusing the orders in the first place, and report it. | A constructed stand-off is reported with both train names and resolved within a stated number of days, and both trains reach their next stations. |
| Should a route be impossible | Refuse orders that name stations with no rail path between them, and when track is later removed under a running train's route, stop the train safely and tell me. | An order between unconnected stations is refused naming the gap, and removing a tile on a route makes the affected train report lost at the next station. |
| Now that broken routes are reported | Add running costs: fuel by distance and load, crew wages by day, and wear that raises upkeep as an engine ages. Show cost per train per month. | A month's train cost equals fuel plus wages plus upkeep as itemised, and an engine of 20 years costs more to keep than a new one of the same type. |
| For a growing fleet | Give me fleet commands: list trains with where they are and what they carry, copy one train's orders to another, and change the wagons of a train at a depot. | The list shows position, load and next stop for every train, a copied train follows the same stations, and changing wagons away from a depot is refused. |

### S3 — Industries, cargo and reacting prices (add)

**Turn-1 intent:** Trains need something to carry. Add industries that produce and consume goods in chains, mines to steelworks to factories, farms to mills to towns, plus passengers and mail between towns. Cargo waits at stations, is carried, and pays on delivery by distance and speed, with prices that fall when a place is flooded with a good and recover with time.

**Fixtures:** A seeded 128 by 128 map with 60 industries of ten kinds, a hand-made chain of one coal mine, one iron mine, one steelworks and one factory with known output rates, and a script running one train on each link for a year.

**Hidden checks:** On the hand-made chain the year's tonnes produced equal tonnes carried plus tonnes still waiting plus tonnes spoiled, the steelworks makes steel only in months when both inputs arrived, and each delivery's payment matches the printed price rule for its distance and days in transit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every tonne is accounted for | Add a full cargo ledger command: for any good and any period, produced, loaded, delivered, spoiled and waiting, per industry and per station, with a check line that the totals balance. | The ledger for coal over the year prints per-place figures and a balance line of zero, and it still balances on the 60-industry map after a 5-year scripted game. |
| With the ledger balancing | Make prices react: each delivery pushes the price at that place down a little, time brings it back, and scarce goods pay a premium. Show a price history. | Thirty deliveries of one good to one town in a month drive its printed price down month on month, and it recovers toward the base price over the following quiet months. |
| Where towns should respond to service | Let towns grow when they receive passengers, mail, food and goods regularly and shrink when neglected, with bigger towns producing more passengers. | In a 10-year script the served town's population rises and the unserved twin town's does not, and passenger numbers per month track population. |
| Should an industry be starved or thriving | Industries should change: a well-served one raises output, an unserved one declines and may close, and new ones open from time to time from the seed. | The yearly industry report lists openings, closures and output changes with reasons, and the same seed and script give the same list twice. |
| Now that the economy moves | Passengers and mail should have destinations they want, not just the next station, and should change trains at a junction station if my network allows. | A passenger group from A to C with no direct train is logged travelling via B, and with no route at all waits, is counted as unhappy and eventually leaves. |
| Given goods that spoil | Add wagon types suited to goods, with refrigerated wagons slowing spoilage, and station facilities such as a warehouse that keeps more cargo waiting for longer. | The same slow food run delivers more tonnes in refrigerated wagons than in plain ones, and a station with a warehouse loses less waiting cargo over a month. |

### S4 — Company finances, loans and shares (add)

**Turn-1 intent:** Make it a business. Each company has cash, a loan it can raise or repay with interest, track and trains that lose value over time, and shares that can be bought and sold, including shares in other companies. I want monthly accounts and a yearly report, and a company that cannot pay its way must go bankrupt.

**Fixtures:** A scripted 5-year single-company game with builds, purchases, two loans and a repayment; a hand-worked first year of accounts for a tiny company; and a scripted game that is driven into bankruptcy on purpose.

**Hidden checks:** The hand-worked year's income statement and balance sheet match line by line, in every month of the 5-year game assets equal debts plus the owners' stake, cash at the end equals cash at the start plus every logged receipt minus every logged payment, and the doomed company is declared bankrupt in the expected month.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the balance sheet balances every month | Add an audit trail: every movement of money gets a dated entry with a reason, and a command lists them by period and category and proves they sum to the change in cash. | The audit for year 3 lists entries by category whose total equals the change in cash exactly, and no entry has an empty reason. |
| With every coin traced | Make the share price follow the company's fortunes, profits, debts, growth, and let companies issue new shares or buy their own back at that price. | Share price rises across three profitable scripted years and falls after a loss-making one, and issuing shares raises cash by price times shares less a stated fee. |
| Where one company owns much of another | Add takeovers: owning more than half of a rival's shares lets me merge it, taking on its track, trains, cash and debts. | After a scripted merger the combined balance sheet equals the sum of the two less the cancelled shares, and all the rival's trains now list under my company. |
| Should borrowing get out of hand | Give companies a credit rating from their debts and profits that sets the interest rate and the borrowing limit, and warn me in the months before bankruptcy. | A heavily indebted company's printed rating falls and its rate rises, a loan beyond the limit is refused with the figures, and two warnings precede the bankruptcy. |
| Now that credit is rated | Print proper reports: profit per train, per route and per cargo, return on each piece of investment, and a comparison with last year. | Per-train profits sum to the operating profit in the income statement, and the report names the least profitable train with its loss. |
| For a company that fails | Handle the aftermath: its assets are auctioned, lenders are paid in order, shareholders lose their stake, and its track either goes to the buyer or is lifted. | After the scripted bankruptcy the auction proceeds equal the sum paid to lenders and others in the printed order, and no cash is left unaccounted for. |

### S5 — Commands as data and one turn order (refactor)

**Turn-1 intent:** I gather that typed commands change the game directly from the code that reads them, that what happens within a day, trains, loading, production, prices, accounts, is spread across the program in an order nobody wrote down, and that saved games are just a dump of whatever is in memory. Before rival companies arrive this needs straightening: every action a company can take should be a piece of data applied in one place, and a day should be a fixed, written-down sequence of steps. A script must play out exactly as before.

**Fixtures:** Twelve command scripts from earlier sessions (building, train orders, the cargo chain year, the 5-year finance game, the bankruptcy, a 10-year game on the 128 by 128 map), each with its stored full log, final accounts and final map print.

**Hidden checks:** The whole test suite passes; all twelve scripts give byte-identical logs, accounts and maps before and after; days per second on the 10-year game is within a stated small margin; and the notes on how the program is organised list the steps of a day in order and describe the action type.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the twelve scripts reproducing exactly | Make every action go through check then apply: a check that says whether it is allowed and what it will cost without changing anything, then an apply that cannot fail. Previews should simply be the check. | A search finds no game state changed outside apply functions, every refused action in the scripts gives the same message as before, and previews leave a checksum of the game unchanged. |
| Next, for saved games | Give saves a proper versioned format with a check value, written from the game model rather than from memory layout, and make a game loaded from a save continue exactly as the unsaved one would. | Saving and reloading at 20 random points in the 10-year script yields a final log byte-identical to the uninterrupted run, and a save with a changed byte is refused. |
| Where randomness is drawn in scattered places | Give each part of the game, map, economy, events, its own seeded stream stored in the save, so that adding a random draw in one part cannot change what happens in another. | A test adds extra draws to the events stream and confirms industry openings and closures are unchanged, and the twelve stored logs still match. |
| Should the log be printed from inside the simulation | Have the simulation emit events as data and let a separate writer turn them into text, so the same events can feed reports, the audit trail and later the rivals' decision-making. | The simulation contains no printing by search, the audit trail and cargo ledger are built from the event stream, and all stored text is unchanged. |
| Once events are data | Separate the company from the player: everything a company owns and does should be keyed by company, with nothing assuming there is exactly one or that it is the person typing. | A test runs two scripted companies on one map with separate accounts that each balance, and the single-company scripts are unchanged. |
| Before rivals arrive, provided no log has moved | Lay the crate out by job, map, track, trains, cargo, economy, finance, actions, day steps, saves, text output, commands, gather the map and company builders used in tests, and bring the notes up to date. | The build and tests pass with no warnings, the test count is the same or higher, and the notes list each module with a line on what it owns. |

### S6 — Computer-run rival companies (add)

**Turn-1 intent:** Give me competition. Computer-run companies should start with the same money as I do, look for profitable links between industries and towns, build track, buy suitable trains, adjust when a route loses money, borrow sensibly and stay out of bankruptcy. They must play by exactly the same rules and actions as I do, with no hidden help.

**Fixtures:** Ten seeded 128 by 128 maps, each run for 30 years with four computer-run companies and no human; and a do-nothing company and a build-at-random company for comparison.

**Hidden checks:** Across the ten maps at least 30 of the 40 computer-run companies are still solvent and profitable in year 30, every one finishes ahead of the do-nothing and build-at-random companies on company value, every action they took passes the same check as a human action, and the same seed gives the same 30-year history twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After most rivals survive 30 years | Have each rival explain itself in the log: why it chose a route, with the expected revenue, cost and payback it worked out, and later whether the route met expectations. | Every route built by a rival has a log line with expected yearly profit, and a yearly review line comparing actual with expected. |
| With reasons logged | Make rivals compete for the same ground: they should notice when a station's cargo is already being taken, connect to towns I have not reached first, and may build alongside or cross my track only where the rules allow. | In a scripted game where I serve one coal mine, no rival builds a second line to that mine while unserved mines remain, as the route log shows. |
| Where a rival's network grows | Teach them to extend and improve, not only to add separate lines: join existing lines, add passing loops where trains wait too long, replace old engines, and remove hopeless routes. | By year 30 the average rival has at least one joined network with through trains, and total train waiting days per year fall after loops are added. |
| Should every rival play the same way | Give them characters: a cautious one that avoids debt, a builder that expands fast on loans, a passenger specialist, and a share dealer who buys into others. Set by name in the game options. | Over the ten maps the cautious character has the lowest average debt and the builder the most track by year 10, with a table printed. |
| Now that characters differ | Let rivals use the share market against me and each other: buy shares in strong companies, attempt takeovers of weak ones, and defend themselves by buying back. | In 30-year runs at least one takeover attempt appears in the log per three maps, and every merger leaves balanced accounts. |
| For different levels of challenge | Add difficulty levels that change how carefully rivals plan and how quickly they react, never the rules they play under, and show their results by level. | Average rival company value at year 20 rises from easy to hard across ten maps, and the action check confirms identical rules at every level. |

### S7 — Saves, scripts and accounts that hold up (reliability)

**Turn-1 intent:** With rivals in, games are long and complicated, and I want you to go looking for what breaks. Run very long games with checks switched on after every day, throw malformed commands, scripts and saved games at it, interrupt saving, and compare the accounts against an independent recount from the event log. Fix what you find, give each fix a test that would have caught it, and tell me what turned up.

**Fixtures:** Fifty seeded maps run for 100 years with six rivals and daily checks (no two trains on a tile, cargo balance zero, accounts balanced, no orphaned track or trains); a set of malformed scripts and saves (cut short, wrong version, absurd numbers, unknown commands, references to things that do not exist); and a plain recount tool that rebuilds cash and cargo totals from the event log alone.

**Hidden checks:** The reply lists each fault with its cause; every fix has a named test that fails on the old code; the 50 century-long games finish with zero check failures; the recount equals the accounts and cargo ledger for every company in every game; and every malformed input is refused with a clear message.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 50 long games run clean | Go after train movement specifically: build nasty track layouts, loops, crossings, dead ends, stations in the middle of single track, crowd them with trains, and look for collisions, trains stuck for ever, and trains that vanish. | A set of 30 constructed layouts each run for 5 years with twice as many trains as is sensible shows zero shared tiles and zero trains stationary for more than a stated limit without a logged reason. |
| Where numbers get very large or go negative | Look for money and cargo arithmetic that overflows, rounds away coins, or lets something go below zero: century-long compound interest, prices near zero, enormous loans, fractional tonnes. | Tests for each named case pass, cash is exact to the coin in the recount over 100 years, and no stock of cargo or population is ever negative in the daily checks. |
| Should saving be interrupted | Make saves safe: write aside and swap, keep the previous save, and refuse a half-written file. Check that loading any save from any earlier session's format either works or says clearly why not. | A test that stops the save at ten points always leaves a loadable previous save, and saves in each older format version load or are refused with the version named. |
| With commands typed by a human in mind | Go through every command with wrong argument counts, names that almost match, numbers out of range, and actions in the wrong state such as selling a train twice, and make every reply helpful. | A table-driven test of at least 80 bad commands gets a message for each that names the problem, and the game's checksum is unchanged after every one. |
| For events that coincide | Hunt for trouble when things happen on the same day: a company goes bankrupt while its train is mid-journey on my track, an industry closes with cargo waiting, a merger during a share issue, track removed under a station. | Twenty constructed coincidences each end with the daily checks passing and a sensible log, and any that failed before a fix are named with their tests. |
| Before moving on, assuming the hunt has gone quiet | Run a randomised player that fires legal and illegal commands at the game for long periods alongside the rivals, printing the seed of any check failure so it can be replayed. | A run of 300 seeds of 20 years each prints zero check failures, and replaying one seed reproduces the identical log. |

### S8 — Signals, capacity, breakdowns and events (add)

**Turn-1 intent:** Busy lines need more than one train per stretch. Add signals that divide track into blocks, double track, and stations with several platforms, so capacity is something I build. Then make the world less tidy: engines break down more as they age, and now and then there is a flood, a strike, a boom or a slump that I have to manage through.

**Fixtures:** A hand-made 80-tile double-track main line with signals every 8 tiles and six trains; the same line unsignalled for comparison; and a seeded 20-year game with events switched on.

**Hidden checks:** On the signalled line six trains run with no two in one block and carry at least twice the yearly tonnage of the unsignalled line, a breakdown is logged with its delay and repair cost, the events in the 20-year game are the same on two runs of the seed, and each event's effect appears in the accounts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After signalled trains keep to their blocks | Add a capacity report for any line: trains per day it can carry, where the tightest block is, and how many days trains spent waiting at each signal last year. | The report names the longest block as the tightest on the hand-made line, and waiting days per signal sum to the total train waiting days in the log. |
| With bottlenecks named | Let trains choose among several routes and platforms as they go, taking a free line around a waiting train, and give express trains priority over slow freight. | On a constructed layout an express overtakes a freight train at a loop with the freight held, and average express journey time is lower than without priority. |
| When an engine fails out on the line | Handle it fully: the train blocks its section, following trains are held or re-routed, a rescue costs money and time, and regular servicing at a depot lowers the chance of failure. | A scripted breakdown holds the following train until the logged rescue, and over 20 years serviced engines fail less often than unserviced ones by a printed margin. |
| Should an event wreck my plans | Give events warning and a response: a flood closes named track tiles for some weeks and costs repairs, a strike stops one company's trains unless wages rise, a slump cuts prices for a year. Tell me what my options are when one arrives. | A scripted flood closes the named tiles and trains re-route or wait, the strike ends on the day a scripted wage rise is given, and each event's log entry lists the available responses. |
| Now that events demand decisions | Move the game through eras: new engine types become available over the decades, old ones are withdrawn from sale, and electric running needs track fitted with wires. | The engine list offered in year 5 and in year 60 differs as the era table states, and an electric engine is refused a route with any unwired tile. |
| For rivals facing the same troubles | Teach the computer-run companies to use signals and double track when their lines fill up, to service engines, and to respond to events. | In ten 30-year games rivals build signals on their busiest lines as the log shows, and their survival rate with events on stays at or above 70 percent. |

### S9 — Scenarios, goals and the score table (add)

**Turn-1 intent:** Give the game shape. I want scenarios with a starting position and a goal, such as connect two cities by a set year, haul so many tonnes of steel, or be the richest company after 25 years, with medals for how well I did, a free-play mode, and a score table kept between games. A scenario should be a file I can write myself.

**Fixtures:** Six scenario files with different goals and maps; for each, a winning command script and a losing one; and a deliberately faulty scenario file.

**Hidden checks:** Each winning script ends with the goal declared met in the expected year and the right medal, each losing script ends with it declared missed and the reason, the score table lists both runs with seed, scenario and score, and the faulty scenario is refused with the line at fault.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After each script wins or loses as expected | Show progress during play: a status command with how far each goal is met, the time left, and what pace is needed from here. | Halfway through a tonnage scenario the status prints tonnes so far, tonnes needed and the monthly rate required, matching the cargo ledger. |
| With progress visible | Allow several goals joined together, all of these, any of those, this before that, and optional bonus goals, and make sure a scenario cannot be written whose goals contradict. | A scenario with a required and a bonus goal awards the higher medal only when both are met, and a file demanding two exclusive goals is refused. |
| Where the score needs to be fair | Design the score so different play styles compare sensibly: company value, deliveries, towns served, years in profit, with the formula printed and the parts shown. | The end-of-game sheet lists each part and its points summing to the score, and the same game replayed gives the same score. |
| Should I want a quick game | Add a new-game command with options for map size, number and character of rivals, starting money, year, and difficulty, and a way to print the options of any saved game. | A game started with given options and its save both print the same options, and two games with the same options and seed begin identically. |
| Now that games are easy to start | Link scenarios into a campaign of eight, where finishing one unlocks the next and my medal carries a small advantage forward, with progress kept on disk. | After the winning script for scenario one, the campaign file shows scenario two unlocked and the carried bonus, and scenario three is still refused. |
| To help me learn the game | Add an adviser command that looks at my company and suggests the three most useful things to do next, with figures, using the same route judgement as the rivals. | On a scripted company with one loss-making train and an unserved steelworks nearby, the adviser's suggestions include dealing with that train and linking the steelworks, with expected profit shown. |

### S10 — Hundred-year games on large maps, sooner (optimise)

**Turn-1 intent:** I want epic games: a 512 by 512 map, eight rivals, a hundred years. That is far too slow now, and saving takes an age. Measure such a game first, tell me how the time splits between train movement, route finding, the economy, the rivals' thinking and saving, and where memory goes, and then speed it up. A seeded game must play out exactly the same.

**Fixtures:** A seeded 512 by 512 map with 300 towns and 500 industries and eight rivals, run for 100 years; a 128 by 128 thirty-year game with the stored log and final accounts from the present code; timings from an optimised build.

**Hidden checks:** A table gives days simulated per second, time for the 100-year game, peak memory, and save and load time and size before and after; the reply says where the time went; each is clearly better; and the thirty-year game's log and accounts are byte-identical to the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Route finding is asked the same questions again and again. Keep answers per network until the track changes, and find paths on a graph of junctions and stations, not tile by tile. | Route searches per simulated year and time in route finding are printed before and after, both far lower after, with identical logs. |
| Where every train is stepped every day | Move trains from event to event, next block boundary, next station, rather than tile by tile each day, while keeping the same arrival days. | Time in train movement is printed before and after, lower after, and every arrival day in the thirty-year log is unchanged. |
| Next, for the rivals' planning | Measure how long rivals spend choosing routes on the big map and cut it: shortlist by distance first, reuse last month's estimates, and spread planning across the days of a month. | The longest single day's computing time and the rivals' total thinking time are printed before and after, both lower, and their decisions in the stored game are the same. |
| Should the economy step dominate now | Update only industries, stations and towns that have something happening, keep cargo in compact tables, and stop the event log growing without limit by summarising old years to disk. | Peak memory at year 100 is printed before and after, lower after, and the cargo ledger and audit trail for an old year can still be produced from the summaries with the same totals. |
| With simulation quick | Make saving and loading fast and small: a compact layout for the map and track, and only what has changed since the map was generated from its seed. | Save size and save and load times for the year-100 game are printed before and after, all lower, and a loaded game continues to an identical log. |
| Before calling it done, given the stored game still matches | Check small games did not suffer and commands still answer at once: time a 64 by 64 ten-year game, and the response of the status, ledger, map and adviser commands on the big game. | A table shows the small game and each command's response time before and after this session, none worse beyond a stated margin, and every command answers within a stated limit on the year-100 game. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
