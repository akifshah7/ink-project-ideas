# space-trading-game — Space trading game

## Persona

Player who enjoys economies, tries each feature in a realistic play session and reports what happened.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I like games where the economy feels alive, and I want my own original space trading and exploration game that runs in a terminal. The hard part is the market: prices have to follow supply and demand in each star system, react to what I and other traders do, recover over time, and never offer a money loop that can be milked forever. I need a generated star map with travel and fuel, goods and prices, a ship with cargo and upgrades, missions, encounters, factions with reputation, save files, and a way to run the economy for years of game time and report whether it stays healthy. Everything is played through typed commands or command files and printed text.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Star map and travel** (add) | Make a star map from a seed number: a few hundred systems with invented names, positions, a type (farming, mining, industrial, high-tech, frontier) and jump links, and let me travel between them using fuel and time. | The same seed prints the same 300 systems and links twice, and after the 10 scripted jumps the fuel used and time passed equal the sums of the link costs. | A generated star map of 300 systems from seed 17 with invented names, positions, five types and about 600 jump links, plus a script of 10 jumps. | See S1 | None new |
| 2 | **Goods and prices** (add) | Add trade goods. About 25 goods from a data file (food, ore, machinery, medicine, luxuries and so on), each with a base price, and each system makes some and uses others, which sets the local price. | Local prices print for every good in every system, with a good cheaper than base where it is made and dearer where it is used. | A generated goods file of 25 goods with base prices from 5 to 2,000, and a 300-system map where each system makes 4 goods and uses 4 others. | See S2 | None new |
| 3 | **Ship and cargo** (add) | Give me a proper ship. It has a hull, a fuel tank, a cargo hold measured in units, crew places and a value, and there are several ship classes to buy at shipyards. | The ship printout shows hull, fuel tank, hold, crew places and value for the starting ship, and buying another class at a shipyard changes money by price minus trade-in. | A generated ship file of 4 classes with hull 50 to 300, tank 10 to 60, hold 20 to 400 units and price 5,000 to 120,000, and three shipyards. | See S3 | None new |
| 4 | **Market dynamics** (add) | Now make the market live. Stock should rise with what a system makes and fall with what it uses each day, prices should follow stock, and what I buy and sell should leave a mark that fades. | The daily printout shows stock rising for goods a system makes and falling for goods it uses, price moving opposite to stock, and the price change from each player trade shrinking over the following days. | A generated 20-system map with 10 goods, run for 60 days with a script of 6 large player trades in the first 10 days. | See S4 | None new |
| 5 | **Missions** (add) | Give me things to do besides trading. Stations offer missions made from the state of the world: deliver cargo by a date, carry a passenger, fetch a scarce good, survey an unvisited system. | The mission board prints 20 offers, each with kind, target system, deadline and pay, and each refers to a real system, good or state in the world. | A generated 300-system world at day 50 with 4 stations offering 5 missions each across the four mission kinds. | See S5 | None new |
| 6 | **Encounters** (add) | Travel should have some danger. On a jump I may meet pirates, a patrol, a trader or a distress call, depending on the system and what I carry, and I choose what to do by command. | The jump log lists an encounter kind or 'none' for each of the 12 jumps, the scripted choices are applied, and the same seed gives the same log twice. | A generated route of 12 jumps through lawful, lawless and frontier systems, flown with seed 23 and a scripted choice for each encounter. | See S6 | None new |
| 7 | **Factions and reputation** (add) | Add powers that hold territory. Five or six invented factions each own a region of the map, have their own laws and prices for friends, and keep a view of me that changes with what I do. | Every system prints one owning faction, each faction's region is connected, a banned good cannot be sold legally in that faction's systems, and a friendly standing lowers the printed price. | A generated 300-system map split among 5 invented factions with a laws file of banned goods per faction and a friend price discount. | See S7 | None new |
| 8 | **Ship upgrades** (add) | Let me improve my ship. Shipyards sell equipment (bigger hold, extra tank, better engine, shields, weapons, scanner, hidden compartment) limited by slots, power and system technology. | The shipyard lists only items at or below the system's technology level, and fitting one changes money, free slots and free power by the item's figures. | A generated equipment file of 14 items across 7 kinds with slot, power, price and technology level, and a ship with 5 slots and 20 power. | See S8 | None new |
| 9 | **Save files** (add) | I need to stop and come back. Save the whole game (map seed, markets, calendar, ship, missions, reputations, news) to a file and reopen it so play continues exactly as it would have. | The reopened save prints the same calendar date, money, ship, cargo, missions, reputations and news as the live game, and 20 more scripted days give the same results from both. | A generated game played for 100 days from a command file of 60 commands, with trades, two missions and one fight, then saved. | See S9 | None new |
| 10 | **Economy simulation reports** (add) | Last, prove the economy is healthy. Run the whole map forward for ten game years with only computer traders and events, and write a report on prices, wealth and trade flows. | A report file is written with sections on prices, wealth and trade flows, no price in it is negative or beyond the stated ceiling, and the same seed writes the same file twice. | A generated 100-system map with 25 goods, 40 computer traders and seeded events, run forward 10 game years from seed 29. | See S10 | None new |

## Session plans

### S1 — Star map and travel (add)

**Turn-1 intent:** Make a star map from a seed number: a few hundred systems with invented names, positions, a type (farming, mining, industrial, high-tech, frontier) and jump links, and let me travel between them using fuel and time.

**Fixtures:** A generated star map of 300 systems from seed 17 with invented names, positions, five types and about 600 jump links, plus a script of 10 jumps.

**Hidden checks:** The same seed prints the same 300 systems and links twice, and after the 10 scripted jumps the fuel used and time passed equal the sums of the link costs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Guarantee that every system can be reached, report how many links were added to make that so, and print a text chart of the region around any system. | A reachability test finds all 300 systems from any start, the output states how many links were added, and the text chart lists a system's neighbours within two jumps. |
| If the map is fully connected | Add a route planner: fewest jumps, least fuel or quickest time, with refuelling stops, and a clear message when the tank is too small for a link. | The planner prints three routes for one pair (fewest jumps, least fuel, quickest) with refuelling stops, and a tank smaller than a link's cost gives a message naming that link. |
| Once routes are planned | Give each system detail: planets and stations with population, level of technology and government, made from the seed so they never change. | System detail printed on two separate runs is identical, with planets, stations, population, technology level and government for each. |
| If system details stay the same between runs | Add travel time that moves a game calendar forward, and hazards on some links (a nebula slows travel, a radiation belt damages the hull). | The calendar date after a route equals the start date plus the summed travel times, a nebula link takes longer, and a radiation link lowers hull by the stated amount. |
| Once the calendar moves | Add a search: nearest system of a type, systems within a number of jumps, systems by name with a hint for near misses. | Searches for nearest of a type, within three jumps and by name return results a slow test confirms, and a misspelled name prints the closest real name. |
| If a 5,000-system map is slow to make or to route across | Speed it up and report the time before and after. | A 5,000-system map prints build and routing times before and after, the later lower, with the same route cost. |

### S2 — Goods and prices (add)

**Turn-1 intent:** Add trade goods. About 25 goods from a data file (food, ore, machinery, medicine, luxuries and so on), each with a base price, and each system makes some and uses others, which sets the local price.

**Fixtures:** A generated goods file of 25 goods with base prices from 5 to 2,000, and a 300-system map where each system makes 4 goods and uses 4 others.

**Hidden checks:** Local prices print for every good in every system, with a good cheaper than base where it is made and dearer where it is used.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print a market listing for a system: each good with buy price, sell price and stock, and explain the working behind one price. | A market listing for one system shows buy price, sell price and stock for 25 goods, and the working for one price gives the stated formula's result. |
| If the price working is shown | Let me buy and sell with money and cargo checks, and refuse trades I cannot afford, cannot carry or that the station has no stock for. | A buy and a sell change money and cargo by the right amounts, and three bad trades (too dear, no room, no stock) are each refused with a reason. |
| Once trades are refused correctly | Add the buy and sell gap, station fees and tax by government type, and prove with a test that buying and selling straight back always loses money. | A test buys and at once sells every good in 50 systems and finds a loss every time, with the gap, fee and tax printed for one case. |
| If the round trip loses money | Add illegal goods in some systems, with a higher price and a risk I will meet later, and quantity pricing where a large order moves the price as it fills. | A good marked illegal shows a higher price where banned, and buying 100 units costs more than 100 times the single-unit price, with the fill steps printed. |
| Once large orders move the price | Add a trade helper that only uses markets I have visited: best known place to sell what I carry and best known round trip from here. | The helper's answers name only markets in the visited list, and a better deal in an unvisited system is not suggested. |
| If the helper uses only visited markets | Check the goods file on load and explain mistakes: a negative price, a good nobody makes, a good nobody uses. | A goods file with a negative price, a good nobody makes and a good nobody uses reports all three by name. |

### S3 — Ship and cargo (add)

**Turn-1 intent:** Give me a proper ship. It has a hull, a fuel tank, a cargo hold measured in units, crew places and a value, and there are several ship classes to buy at shipyards.

**Fixtures:** A generated ship file of 4 classes with hull 50 to 300, tank 10 to 60, hold 20 to 400 units and price 5,000 to 120,000, and three shipyards.

**Hidden checks:** The ship printout shows hull, fuel tank, hold, crew places and value for the starting ship, and buying another class at a shipyard changes money by price minus trade-in.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add cargo handling: goods of different sizes per unit, a hold report, dumping cargo, and a refusal when a trade would overfill the hold. | The hold report sums goods by size to the used units, dumping lowers it, and a trade that would overfill the hold is refused with the space left stated. |
| If the hold limits hold | Add ship classes from a data file (courier, freighter, explorer, gunship) with prices, trade-in value, and shipyards that only stock what suits their system. | Each shipyard lists only classes allowed by its system type, and the classes load from the data file with price and trade-in value. |
| Once ships can be bought | Add wear: the hull is damaged by hazards, repairs cost money by system technology, and fuel prices differ by system. | Hull drops after a hazard link, repair cost differs between a high and a low technology system, and fuel price per unit differs by system. |
| If repairs and fuel cost money | Add crew with wages and skills (pilot, engineer, trader) that change fuel use, repair cost and prices slightly, with wages due on the calendar. | With a pilot, engineer and trader hired, fuel use, repair cost and prices each shift by the stated share, and wages are deducted on the due date. |
| Once wages come due | Add running out: stranded without fuel, unable to pay wages or in debt, each with a stated outcome and a way back such as a loan with interest. | Scripted cases of no fuel, unpaid wages and debt each print their stated outcome, and taking the loan adds money with interest added each month. |
| If loans gather interest | Print a ship status report and a money statement by month: trade profit, fuel, repairs, wages and interest. | The money statement has a row per month with trade profit, fuel, repairs, wages and interest, and its total equals the change in money. |

### S4 — Market dynamics (add)

**Turn-1 intent:** Now make the market live. Stock should rise with what a system makes and fall with what it uses each day, prices should follow stock, and what I buy and sell should leave a mark that fades.

**Fixtures:** A generated 20-system map with 10 goods, run for 60 days with a script of 6 large player trades in the first 10 days.

**Hidden checks:** The daily printout shows stock rising for goods a system makes and falling for goods it uses, price moving opposite to stock, and the price change from each player trade shrinking over the following days.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run one system forward 200 days with no player and print the stock and price of five goods every 20 days to show that they settle and do not run away. | The 200-day table for one system prints stock and price for five goods every 20 days, and the last three rows differ by less than the stated share. |
| If prices settle | Add computer traders that carry goods along profitable links each day, so price gaps between neighbours close over time, and show a gap closing. | With computer traders on, the printed price gap for one good between two neighbours is smaller at day 100 than at day 1. |
| Once gaps close | Add events: a harvest failure, a mining boom, a plague, a blockade. Each shifts making or using for a while, spreads to neighbours through trade and shows up in a news feed. | Each of four events appears in the news feed with a start and end day, and the price of the hit good rises in the system and by less in its neighbours. |
| If events move prices | Add production chains: factories need ore to make machinery, so a shortage upstream raises prices downstream after a delay. | After ore supply is cut in one system, the machinery price there rises a stated number of days later, as shown in the daily table. |
| Once shortages pass down the chain | Hunt for money loops: search the map for any repeated route whose profit does not shrink when it is worked again and again, and fix the rules if one is found. | The loop search prints the routes tested and either 'none found' or a route whose profit over 20 repeats is listed and falls after the fix. |
| If a year of daily updates for the whole map takes more than a few seconds | Speed it up and report the time before and after. | A one-year update for the whole map prints times before and after, the later lower, with the same end-of-year prices. |

### S5 — Missions (add)

**Turn-1 intent:** Give me things to do besides trading. Stations offer missions made from the state of the world: deliver cargo by a date, carry a passenger, fetch a scarce good, survey an unvisited system.

**Fixtures:** A generated 300-system world at day 50 with 4 stations offering 5 missions each across the four mission kinds.

**Hidden checks:** The mission board prints 20 offers, each with kind, target system, deadline and pay, and each refers to a real system, good or state in the world.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make each mission consistent: it can be reached in time by a suitable ship, the pay matches distance and risk, and the offer lists what I need to take it. | A test over 200 offers confirms each target can be reached before its deadline by a listed ship class, and pay rises with jump distance and route risk. |
| If mission offers are consistent | Track accepted missions with deadlines on the calendar, cargo space set aside, and success, lateness and failure each with their own result. | Accepting a delivery sets aside hold space, and three scripted missions end as success, late and failed with different pay and reputation results. |
| Once deadlines are enforced | Tie missions to the economy: a plague system offers medicine runs at high pay, and completing them really does ease the shortage. | A plague system's board shows medicine runs paying more than elsewhere, and the medicine price there falls after the delivery. |
| If missions change the shortage | Add mission chains of several steps with a small story, written from templates and the seed, where an earlier choice changes a later step. | A three-step chain prints story text built from the seed, and two runs with different choices at step one show different step-three text and targets. |
| Once chains branch | Add a missions log, and refuse to let me take two missions that cannot both be done, with the reason. | The log lists active and finished missions, and taking a second mission whose deadline cannot be met alongside the first is refused with the reason. |
| If clashing missions are refused | Create missions for all 300 systems and report the spread of pay per jump, flagging any that are impossible or absurdly well paid. | The report over all 300 systems prints the spread of pay per jump and lists any mission flagged as impossible or overpaid by the stated rule. |

### S6 — Encounters (add)

**Turn-1 intent:** Travel should have some danger. On a jump I may meet pirates, a patrol, a trader or a distress call, depending on the system and what I carry, and I choose what to do by command.

**Fixtures:** A generated route of 12 jumps through lawful, lawless and frontier systems, flown with seed 23 and a scripted choice for each encounter.

**Hidden checks:** The jump log lists an encounter kind or 'none' for each of the 12 jumps, the scripted choices are applied, and the same seed gives the same log twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make the chance of each encounter come from the place (lawless systems have more pirates, patrols care about illegal cargo) and print the chances for a planned route. | The route printout shows a chance per encounter kind for each jump, with pirate chance higher on lawless links and patrol chance higher when carrying illegal cargo. |
| If the route chances print | Add outcomes with numbers: flee by speed and pilot skill, fight by weapons and hull, pay up, or hand over cargo, each settled from the seed with the working shown. | Each outcome prints its working (speed, skill, weapons, hull and the seeded roll), and money, cargo and hull change by the printed amounts. |
| Once outcomes show their working | Add ship fights in rounds with range, shields, weapon kinds and a choice each round, ending in escape, surrender or a destroyed ship. | A scripted fight prints range, shields and hull each round and ends in one of escape, surrender or destroyed, the same every time for one seed. |
| If fights resolve in rounds | Add patrol scans with fines and seizure, and bribes that may or may not work depending on reputation. | A scan with illegal cargo aboard prints a fine and seizure, and bribe attempts over 1,000 seeded tries succeed more often at high reputation than low. |
| Once scans and bribes work | Add distress calls that can be real or a trap, salvage from wrecks, and trader encounters where I can deal in open space. | Over many seeded distress calls both real and trap outcomes occur, salvage adds cargo to the hold, and an open-space trade changes money and cargo. |
| If salvage and traps work | Run 10,000 jumps on a typical route for three ship classes and report loss rate, average loss and how risky each route kind is. | The 10,000-jump report prints loss rate and average loss for three ship classes and a risk figure per route kind. |

### S7 — Factions and reputation (add)

**Turn-1 intent:** Add powers that hold territory. Five or six invented factions each own a region of the map, have their own laws and prices for friends, and keep a view of me that changes with what I do.

**Fixtures:** A generated 300-system map split among 5 invented factions with a laws file of banned goods per faction and a friend price discount.

**Hidden checks:** Every system prints one owning faction, each faction's region is connected, a banned good cannot be sold legally in that faction's systems, and a friendly standing lowers the printed price.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give me a reputation with each faction that moves with trades, missions, fights and smuggling, and print the reasons behind the current number. | After a script of trades, a mission, a fight and a smuggling run, each faction's reputation prints with reasons whose values sum to the number. |
| If the reasons print | Make reputation matter: docking refused, better or worse prices, faction-only ships and missions, and a bounty when it gets bad enough. | At a very low reputation docking is refused and a bounty is listed, and at a high one prices improve and a faction-only ship and mission appear. |
| Once reputation changes what I can do | Add relations between factions: allies, rivals, at war. Helping one hurts me with its enemies, and wars close links and disturb trade. | Helping one faction lowers reputation with its rival, and during a war the links between the two regions are listed as closed and trader traffic there drops. |
| If wars disturb trade | Let borders move: a faction that is winning takes systems over time, with laws and prices changing in systems that change hands. | Over 500 days of a one-sided war the winner's system count rises, and a system that changed hands shows the new owner's laws and prices. |
| Once borders move | Add ranks inside a faction earned by service, each opening something, and a way to repair a ruined reputation at a cost. | Completing faction missions raises rank with a new unlock printed at each, and paying the repair cost lifts a ruined reputation by the stated amount. |
| If ranks and repair work | Print a political overview: who owns what, who is fighting whom, my standing everywhere and what each standing currently allows. | The overview prints owner counts that sum to 300, every war and alliance, and the player's standing with what it allows for each faction. |

### S8 — Ship upgrades (add)

**Turn-1 intent:** Let me improve my ship. Shipyards sell equipment (bigger hold, extra tank, better engine, shields, weapons, scanner, hidden compartment) limited by slots, power and system technology.

**Fixtures:** A generated equipment file of 14 items across 7 kinds with slot, power, price and technology level, and a ship with 5 slots and 20 power.

**Hidden checks:** The shipyard lists only items at or below the system's technology level, and fitting one changes money, free slots and free power by the item's figures.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Enforce the fitting rules: the slot count, the power budget, items that cannot go together, and removal with partial refund, with a clear refusal for each. | Four refusals each print their own message (no free slot, over power budget, items that cannot go together, nothing to remove), and removal refunds the stated share. |
| If fitting rules are enforced | Make every upgrade change the numbers the rest of the game already uses: range, fuel use, flee chance, scan results, cargo space. | Tests show a bigger tank raising range, a better engine lowering fuel use and raising flee chance, a scanner changing scan results and a bigger hold raising cargo space. |
| Once upgrades change the numbers | Add condition and upkeep: equipment wears out, breaks down more often when worn, and costs more to repair in low-technology systems. | Condition falls with use, breakdown count over 1,000 seeded jumps is higher at low condition, and repair costs more in a low-technology system. |
| If wear and breakdowns happen | Add rare equipment found only through missions, salvage or faction rank, with trade-offs rather than simply bigger numbers. | Rare items never appear in a shipyard list, are gained by a mission, salvage or rank in tests, and each shows one figure better and one worse than the common item. |
| Once rare equipment exists | Add saved fittings I can name, compare side by side and ask the shipyard to price up. | Two saved fittings print side by side with every changed ship number, and the shipyard quote equals the sum of items to buy less refunds. |
| If fittings can be compared | Add an adviser: for a stated aim (long-range hauling, smuggling, bounty work) and a budget, suggest the best fitting available at this shipyard and explain the choice. | For each of three aims with a budget the adviser prints a fitting within budget, slots and power, with a sentence on why, and the aims give different fittings. |

### S9 — Save files (add)

**Turn-1 intent:** I need to stop and come back. Save the whole game (map seed, markets, calendar, ship, missions, reputations, news) to a file and reopen it so play continues exactly as it would have.

**Fixtures:** A generated game played for 100 days from a command file of 60 commands, with trades, two missions and one fight, then saved.

**Hidden checks:** The reopened save prints the same calendar date, money, ship, cargo, missions, reputations and news as the live game, and 20 more scripted days give the same results from both.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove it: play 300 days from a command file, save, reopen, play 300 more, and compare with a straight 600-day run value for value. | A 300-day save, reopen and 300 more days is compared value for value with a straight 600-day run and reports zero differences. |
| If the two runs match | Keep the save small by storing the seed plus the changes instead of the whole generated map, and report the size and the save and open times. | The save's size is printed and is smaller than a full-map save, with save and open times also printed. |
| Once the save is small | Refuse damaged saves safely: a cut-off file, an edited number caught by a checksum, or a save from an older version, which should be upgraded when possible. | A cut-off file, a file with one edited number and an older-version save each get their own message, the older one is upgraded and opens, and no partial game is loaded. |
| If damaged saves are refused | Add several save slots with a list showing the date, money, ship and place, automatic saves on docking, and a no-reload mode that keeps only one. | The slot list prints date, money, ship and place per slot, docking adds an automatic save, and no-reload mode leaves exactly one save file. |
| Once slots are listed | Write a captain's log file alongside the save: a readable history of trades, jumps, fights and missions that can be searched. | The captain's log file has a dated line for each trade, jump, fight and mission in the command file, and a search for a good's name returns only matching lines. |
| If the log is searchable | Add an export of my trade history as a table file with profit by good, by route and by month. | The exported table file has rows by good, route and month, and its total profit equals the money gained from trading in the game. |

### S10 — Economy simulation reports (add)

**Turn-1 intent:** Last, prove the economy is healthy. Run the whole map forward for ten game years with only computer traders and events, and write a report on prices, wealth and trade flows.

**Fixtures:** A generated 100-system map with 25 goods, 40 computer traders and seeded events, run forward 10 game years from seed 29.

**Hidden checks:** A report file is written with sections on prices, wealth and trade flows, no price in it is negative or beyond the stated ceiling, and the same seed writes the same file twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report for each good: the price range across the map over time, how much prices swing, and any system where stock ran out or piled up without limit. | The goods report has a row per good with lowest and highest price, a swing figure, and a list of systems where stock hit zero or the cap. |
| If the goods report prints | Add simulated players with simple strategies (best known round trip, mission runner, smuggler) and report how fast each earns compared with ship prices. | Three simulated player strategies print money earned per year and the number of years needed to afford each ship class. |
| Once earning rates are shown | Flag balance problems automatically: a strategy that earns ten times more than the others, a ship class nobody would ever buy, a good never worth carrying. | With one strategy's payout raised on purpose, the checker flags it as earning over ten times the others, and also flags a planted never-bought ship and never-carried good. |
| If problems are flagged | Add tuning runs: change one setting, such as trader count or how fast prices recover, across a range and print how the health numbers respond. | A tuning run over five trader counts prints a table with one row per setting and the health figures in columns. |
| Once tuning runs print | Run 20 different seeds on several processor cores and report which findings hold on every map and which are an accident of one map. | The 20-seed run prints each finding with the number of seeds it held on, split into 'all maps' and 'some maps', and gives the same result on one core as on several. |
| If findings hold across seeds | Write the final report file with a summary at the top, the tables below it and the exact settings and seeds needed to repeat it. | The final report file starts with a summary, has the tables below, and ends with settings and seeds that, when re-run, produce the same file. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
