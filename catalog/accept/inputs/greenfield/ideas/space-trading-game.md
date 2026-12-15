# space-trading-game — Space trading game

## Persona

Player who enjoys economies, tries each feature in a realistic play session and reports what happened.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The folder starts as a Go module with a main package and one test file. The program is called startrade, and its first smoke check makes a five-system star map from seed 1 and prints the five invented system names with the number of jump links between them. Use only the Go standard library, with no network access. Tables of goods, ships and equipment live in data/, and generated command files, saved games, logs and economy reports go in scratch/, which is not kept in the repository.

## Product thinking

I like games where the economy feels alive, and I want my own original space trading and exploration game that runs in a terminal. The hard part is the market: prices have to follow supply and demand in each star system, react to what I and other traders do, recover over time, and never offer a money loop that can be milked forever. I need a generated star map with travel and fuel, goods and prices, a ship with cargo and upgrades, missions, encounters, factions with reputation, save files, and a way to run the economy for years of game time and report whether it stays healthy. Everything is played through typed commands or command files and printed text.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Star map and travel** (add) | The idea is an original space trading and exploration game in Go called startrade that runs in a terminal, with prices that follow supply and demand in each star system. To begin, make a star map from a seed number: a few hundred systems with invented names, positions, a type (farming, mining, industrial, high-tech, frontier) and jump links, and let me travel between them using fuel and time. | The same seed prints the same 300 systems and links twice, and after the 10 scripted jumps the fuel used and time passed equal the sums of the link costs. | A generated star map of 300 systems from seed 17 with invented names, positions, five types and about 600 jump links, plus a script of 10 jumps. | See S1 | None new |
| 2 | **Goods and prices** (add) | Add trade goods. About 25 goods from a data file (food, ore, machinery, medicine, luxuries and so on), each with a base price, and each system makes some and uses others, which sets the local price. | Local prices print for every good in every system, with a good cheaper than base where it is made and dearer where it is used. | A generated goods file of 25 goods with base prices from 5 to 2,000, and a 300-system map where each system makes 4 goods and uses 4 others. | See S2 | None new |
| 3 | **Ship, cargo and upgrades** (add) | Give me a proper ship. It has a hull, a fuel tank, a cargo hold measured in units, crew places and a value, and there are several ship classes to buy at shipyards. Let me improve it too: shipyards sell equipment (bigger hold, extra tank, better engine, shields, weapons, scanner, hidden compartment) limited by slots, power and the system's level of technology. | The ship printout shows hull, fuel tank, hold, crew places and value for the starting ship, buying another class changes money by price minus trade-in, the shipyard lists only items at or below the system's technology level, and fitting one changes money, free slots and free power by the item's figures. | A generated ship file of 4 classes with hull 50 to 300, tank 10 to 60, hold 20 to 400 units and price 5,000 to 120,000, three shipyards, and a generated equipment file of 14 items across 7 kinds with slot, power, price and technology level. | See S3 | None new |
| 4 | **Market dynamics** (add) | Now make the market live. Stock should rise with what a system makes and fall with what it uses each day, prices should follow stock, and what I buy and sell should leave a mark that fades. | The daily printout shows stock rising for goods a system makes and falling for goods it uses, price moving opposite to stock, and the price change from each player trade shrinking over the following days. | A generated 20-system map with 10 goods, run for 60 days with a script of 6 large player trades in the first 10 days. | See S4 | None new |
| 5 | **Speed pass on the living economy** (optimise) | I am going to want years of game time on a big map, so do a speed pass on the economy now. On a 5,000-system map with 25 goods, 500 computer traders, production chains and events, time one game year of daily updates; tell me where the time goes (stock and price updates, traders choosing routes, events spreading, the news feed), then make it clearly faster. I want days per second before and after, and every stock and price at the end of the year must be the same. | The reply says where the time went, prints simulated days per second before and after with the later figure clearly higher, and the table of stocks and prices at day 365 is byte-identical to the kept one. | A generated 5,000-system map from seed 31 with 25 goods, 500 computer traders and seeded events, with the full table of stocks and prices at day 365 from the code as it stands kept in scratch/ for comparison. | See S5 | None new |
| 6 | **Missions and encounters** (add) | Give me things to do besides trading, and some danger on the way. Stations offer missions made from the state of the world: deliver cargo by a date, carry a passenger, fetch a scarce good, survey an unvisited system. On a jump I may meet pirates, a patrol, a trader or a distress call, depending on the system and what I carry, and I choose what to do by command. | The mission board prints 20 offers, each with kind, target system, deadline and pay, and each refers to a real system, good or state in the world; the jump log lists an encounter kind or 'none' for each of the 12 jumps with the scripted choices applied, and the same seed gives the same log twice. | A generated 300-system world at day 50 with 4 stations offering 5 missions each across the four mission kinds, and a generated route of 12 jumps through lawful, lawless and frontier systems, flown with seed 23 and a scripted choice for each encounter. | See S6 | None new |
| 7 | **Factions and reputation** (add) | Add powers that hold territory. Five or six invented factions each own a region of the map, have their own laws and prices for friends, and keep a view of me that changes with what I do. | Every system prints one owning faction, each faction's region is connected, a banned good cannot be sold legally in that faction's systems, and a friendly standing lowers the printed price. | A generated 300-system map split among 5 invented factions with a laws file of banned goods per faction and a friend price discount. | See S7 | None new |
| 8 | **Hardening round** (reliability) | The world is nearly complete, so before I ask for saving, go looking for faults yourself across everything and fix what you find, each with a test that would have caught it. Start with what the game reads: go through every way the goods, ship, equipment and laws tables and a command file can be malformed (empty, cut off halfway, a negative price, a name used twice, a command with missing words, a number too large to hold) and make sure each gives a clear message with file and line, never a crash and never a half-applied command. Tell me what you found. | Every damaged file ends with a message naming the file and line and a non-zero exit, the game state after a refused command equals the state before it, and the reply lists each fault found with the test added for it. | A generated folder scratch/broken/ of at least 60 damaged files, a dozen for each of the five kinds of file the game reads, each made from a good file by one named kind of damage. | See S8 | None new |
| 9 | **Tidy-up of the game state** (refactor) | Saving the whole game comes next, and it will only be exact if the game's state is in good order. As things have grown I expect the map, markets, calendar, ship, missions, reputations, borders and news are each kept by their own part of the code and reach into one another freely, and that chance is drawn from wherever was handy. Tidy it: one world value that holds everything that can change, one route through which every change is made, a stated order for what happens when a day passes, and a separate named stream of chance for each area. Nothing I can observe may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the same 40 command files give byte-identical output and checksums before and after the tidy-up, and a test copies the world value in the middle of a game, plays the same commands on both copies and gets equal results. | A generated folder scratch/before/ holding the full printed output and end-of-day checksums of 40 command-file games made with the code as it stands, between 50 and 400 days long, covering trade, upgrades, missions, fights, faction wars and events. | See S9 | None new |
| 10 | **Save files and economy health reports** (add) | Two things to finish. I need to stop and come back: save the whole game (map seed, markets, calendar, ship, missions, reputations, news) to a file and reopen it so play continues exactly as it would have. And prove the economy is healthy: run the whole map forward for ten game years with only computer traders and events, and write a report on prices, wealth and trade flows. | The reopened save prints the same date, money, ship, cargo, missions, reputations and news as the live game, and 20 more scripted days give the same results from both; the report file has sections on prices, wealth and trade flows, no price in it is negative or beyond the stated ceiling, and the same seed writes the same file twice. | A generated game played for 100 days from a command file of 60 commands, with trades, two missions and one fight, then saved; and a generated 100-system map with 25 goods, 40 computer traders and seeded events, run forward 10 game years from seed 29. | See S10 | None new |

## Session plans

### S1 — Star map and travel (add)

**Turn-1 intent:** The idea is an original space trading and exploration game in Go called startrade that runs in a terminal, with prices that follow supply and demand in each star system. To begin, make a star map from a seed number: a few hundred systems with invented names, positions, a type (farming, mining, industrial, high-tech, frontier) and jump links, and let me travel between them using fuel and time.

**Fixtures:** A generated star map of 300 systems from seed 17 with invented names, positions, five types and about 600 jump links, plus a script of 10 jumps.

**Hidden checks:** The same seed prints the same 300 systems and links twice, and after the 10 scripted jumps the fuel used and time passed equal the sums of the link costs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Guarantee that every system can be reached, report how many links were added to make that so, and print a text chart of the region around any system. | A reachability test finds all 300 systems from any start, the output states how many links were added, and the text chart lists a system's neighbours within two jumps. |
| With the map fully connected | Add a route planner: fewest jumps, least fuel or quickest time, with refuelling stops, and a clear message when the tank is too small for a link. | The planner prints three routes for one pair (fewest jumps, least fuel, quickest) with refuelling stops, and a tank smaller than a link's cost gives a message naming that link. |
| Now that routes are planned | Give each system detail: planets and stations with population, level of technology and government, made from the seed so they never change. | System detail printed on two separate runs is identical, with planets, stations, population, technology level and government for each. |
| Given system details that stay the same between runs | Add travel time that moves a game calendar forward, and hazards on some links (a nebula slows travel, a radiation belt damages the hull). | The calendar date after a route equals the start date plus the summed travel times, a nebula link takes longer, and a radiation link lowers hull by the stated amount. |
| As soon as the calendar moves | Add a search: nearest system of a type, systems within a number of jumps, systems by name with a hint for near misses. | Searches for nearest of a type, within three jumps and by name return results a slow test confirms, and a misspelled name prints the closest real name. |
| Should a 5,000-system map be slow to make or to route across | Speed it up and report the time before and after. | A 5,000-system map prints build and routing times before and after, the later lower, with the same route cost. |

### S2 — Goods and prices (add)

**Turn-1 intent:** Add trade goods. About 25 goods from a data file (food, ore, machinery, medicine, luxuries and so on), each with a base price, and each system makes some and uses others, which sets the local price.

**Fixtures:** A generated goods file of 25 goods with base prices from 5 to 2,000, and a 300-system map where each system makes 4 goods and uses 4 others.

**Hidden checks:** Local prices print for every good in every system, with a good cheaper than base where it is made and dearer where it is used.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Print a market listing for a system: each good with buy price, sell price and stock, and explain the working behind one price. | A market listing for one system shows buy price, sell price and stock for 25 goods, and the working for one price gives the stated formula's result. |
| When the price working is shown | Let me buy and sell with money and cargo checks, and refuse trades I cannot afford, cannot carry or that the station has no stock for. | A buy and a sell change money and cargo by the right amounts, and three bad trades (too dear, no room, no stock) are each refused with a reason. |
| With trades refused correctly | Add the buy and sell gap, station fees and tax by government type, and prove with a test that buying and selling straight back always loses money. | A test buys and at once sells every good in 50 systems and finds a loss every time, with the gap, fee and tax printed for one case. |
| Provided the round trip loses money | Add illegal goods in some systems, with a higher price and a risk I will meet later, and quantity pricing where a large order moves the price as it fills. | A good marked illegal shows a higher price where banned, and buying 100 units costs more than 100 times the single-unit price, with the fill steps printed. |
| After large orders move the price | Add a trade helper that only uses markets I have visited: best known place to sell what I carry and best known round trip from here. | The helper's answers name only markets in the visited list, and a better deal in an unvisited system is not suggested. |
| Assuming the helper uses only visited markets | Check the goods file on load and explain mistakes: a negative price, a good nobody makes, a good nobody uses. | A goods file with a negative price, a good nobody makes and a good nobody uses reports all three by name. |

### S3 — Ship, cargo and upgrades (add)

**Turn-1 intent:** Give me a proper ship. It has a hull, a fuel tank, a cargo hold measured in units, crew places and a value, and there are several ship classes to buy at shipyards. Let me improve it too: shipyards sell equipment (bigger hold, extra tank, better engine, shields, weapons, scanner, hidden compartment) limited by slots, power and the system's level of technology.

**Fixtures:** A generated ship file of 4 classes with hull 50 to 300, tank 10 to 60, hold 20 to 400 units and price 5,000 to 120,000, three shipyards, and a generated equipment file of 14 items across 7 kinds with slot, power, price and technology level.

**Hidden checks:** The ship printout shows hull, fuel tank, hold, crew places and value for the starting ship, buying another class changes money by price minus trade-in, the shipyard lists only items at or below the system's technology level, and fitting one changes money, free slots and free power by the item's figures.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Add cargo handling: goods of different sizes per unit, a hold report, dumping cargo, and a refusal when a trade would overfill the hold. | The hold report sums goods by size to the used units, dumping lowers it, and a trade that would overfill the hold is refused with the space left stated. |
| With the hold limits holding | Add wear: the hull is damaged by hazards, repairs cost money by system technology, and fuel prices differ by system. | Hull drops after a hazard link, repair cost differs between a high and a low technology system, and fuel price per unit differs by system. |
| When repairs and fuel cost money | Add crew with wages and skills (pilot, engineer, trader) that change fuel use, repair cost and prices slightly, with wages due on the calendar. | With a pilot, engineer and trader hired, fuel use, repair cost and prices each shift by the stated share, and wages are deducted on the due date. |
| Now that wages come due on the calendar | Enforce the fitting rules: the slot count, the power budget, items that cannot go together, and removal with partial refund, with a clear refusal for each. | Four refusals each print their own message (no free slot, over power budget, items that cannot go together, nothing to remove), and removal refunds the stated share. |
| Provided the fitting rules are enforced | Make every upgrade change the numbers the rest of the game already uses: jump range, fuel use per link, cargo space, hull strength and repair cost, and show the route planner giving a different answer with a bigger tank fitted. | Tests show each of the five figures before and after fitting the matching item, and the same route request prints fewer refuelling stops once the extra tank is fitted. |
| After upgrades change the numbers | Add condition and upkeep: equipment wears out, breaks down more often when worn, and costs more to repair in low-technology systems. | Condition falls with use, breakdown count over 1,000 seeded jumps is higher at low condition, and repair costs more in a low-technology system. |

### S4 — Market dynamics (add)

**Turn-1 intent:** Now make the market live. Stock should rise with what a system makes and fall with what it uses each day, prices should follow stock, and what I buy and sell should leave a mark that fades.

**Fixtures:** A generated 20-system map with 10 goods, run for 60 days with a script of 6 large player trades in the first 10 days.

**Hidden checks:** The daily printout shows stock rising for goods a system makes and falling for goods it uses, price moving opposite to stock, and the price change from each player trade shrinking over the following days.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Run one system forward 200 days with no player and print the stock and price of five goods every 20 days to show that they settle and do not run away. | The 200-day table for one system prints stock and price for five goods every 20 days, and the last three rows differ by less than the stated share. |
| As prices settle without running away | Add computer traders that carry goods along profitable links each day, so price gaps between neighbours close over time, and show a gap closing. | With computer traders on, the printed price gap for one good between two neighbours is smaller at day 100 than at day 1. |
| With gaps between neighbours closing | Add events: a harvest failure, a mining boom, a plague, a blockade. Each shifts making or using for a while, spreads to neighbours through trade and shows up in a news feed. | Each of four events appears in the news feed with a start and end day, and the price of the hit good rises in the system and by less in its neighbours. |
| When events move prices | Add production chains: factories need ore to make machinery, so a shortage upstream raises prices downstream after a delay. | After ore supply is cut in one system, the machinery price there rises a stated number of days later, as shown in the daily table. |
| After shortages pass down the chain | Hunt for money loops: search the map for any repeated route whose profit does not shrink when it is worked again and again, and fix the rules if one is found. | The loop search prints the routes tested and either 'none found' or a route whose profit over 20 repeats is listed and falls after the fix. |
| For a year of daily updates across the whole map that takes more than a few seconds | Speed it up and report the time before and after. | A one-year update for the whole map prints times before and after, the later lower, with the same end-of-year prices. |

### S5 — Speed pass on the living economy (optimise)

**Turn-1 intent:** I am going to want years of game time on a big map, so do a speed pass on the economy now. On a 5,000-system map with 25 goods, 500 computer traders, production chains and events, time one game year of daily updates; tell me where the time goes (stock and price updates, traders choosing routes, events spreading, the news feed), then make it clearly faster. I want days per second before and after, and every stock and price at the end of the year must be the same.

**Fixtures:** A generated 5,000-system map from seed 31 with 25 goods, 500 computer traders and seeded events, with the full table of stocks and prices at day 365 from the code as it stands kept in scratch/ for comparison.

**Hidden checks:** The reply says where the time went, prints simulated days per second before and after with the later figure clearly higher, and the table of stocks and prices at day 365 is byte-identical to the kept one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the first before and after figures reported | Look at how the computer traders pick their runs: they should not price every good on every link every day. Find a cheaper way to reach the same choices and show the choices are the same. | The list of every trader's cargo and destination for the first 60 days is identical before and after, and the share of time spent on trader choices is printed as lower. |
| Once trader choices are cheap | Speed up route planning on the 5,000-system map for fewest jumps, least fuel and quickest time with refuelling stops, keeping every route the same. | A fixed set of 1,000 route requests returns identical routes before and after, and the time for the set is printed with the later figure lower. |
| Should memory grow with the length of the run | Measure memory over a ten-year run and stop anything that grows without limit, such as old news, faded price marks or finished events, while keeping what the reports need. | Peak memory at years one, five and ten is printed before and after, the later figures are roughly flat across the years, and the day-365 table is unchanged. |
| After memory stays flat | Use several processor cores for the daily update, with exactly the same result for the same seed however many cores are used. | A one-year run on one core and on several cores writes byte-identical stock and price tables, and the printed time is lower with several cores. |
| Given the same day-365 table at every step so far | Skip work that cannot matter: a system with no trade, no event and stock at rest need not be worked through in full each day. Say exactly when a system may be skipped and prove the rule. | The reply states the skip rule and how many system-days were skipped in the year, a test compares skipped and unskipped runs for 20 seeds on a small map, and all tables are equal. |
| Before moving on, provided nothing has shifted | Add a timing command that runs a fixed 500-system year and prints days per second with the time breakdown, plus a test that fails when the end-of-year table changes. | The timing command prints the rate, a breakdown and a checksum of the table, and the test compares that checksum with a stored value. |

### S6 — Missions and encounters (add)

**Turn-1 intent:** Give me things to do besides trading, and some danger on the way. Stations offer missions made from the state of the world: deliver cargo by a date, carry a passenger, fetch a scarce good, survey an unvisited system. On a jump I may meet pirates, a patrol, a trader or a distress call, depending on the system and what I carry, and I choose what to do by command.

**Fixtures:** A generated 300-system world at day 50 with 4 stations offering 5 missions each across the four mission kinds, and a generated route of 12 jumps through lawful, lawless and frontier systems, flown with seed 23 and a scripted choice for each encounter.

**Hidden checks:** The mission board prints 20 offers, each with kind, target system, deadline and pay, and each refers to a real system, good or state in the world; the jump log lists an encounter kind or 'none' for each of the 12 jumps with the scripted choices applied, and the same seed gives the same log twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the opening check passes | Make each mission consistent: it can be reached in time by a suitable ship, the pay matches distance and risk, and the offer lists what I need to take it. | A test over 200 offers confirms each target can be reached before its deadline by a listed ship class, and pay rises with jump distance and route risk. |
| With mission offers consistent | Track accepted missions with deadlines on the calendar, cargo space set aside, and success, lateness and failure each with their own result. | Accepting a delivery sets aside hold space, and three scripted missions end as success, late and failed with different pay and reputation results. |
| After deadlines are enforced | Tie missions to the economy: a plague system offers medicine runs at high pay, and completing them really does ease the shortage. | A plague system's board shows medicine runs paying more than elsewhere, and the medicine price there falls after the delivery. |
| Now that missions change the shortage | Make the chance of each encounter come from the place (lawless systems have more pirates, patrols care about illegal cargo) and print the chances for a planned route. | The route printout shows a chance per encounter kind for each jump, with pirate chance higher on lawless links and patrol chance higher when carrying illegal cargo. |
| When the route chances print | Add outcomes with numbers: flee by speed and pilot skill, fight by weapons and hull, pay up, or hand over cargo, each settled from the seed with the working shown. | Each outcome prints its working (speed, skill, weapons, hull and the seeded roll), and money, cargo and hull change by the printed amounts. |
| Provided outcomes show their working | Add ship fights in rounds with range, shields, weapon kinds and a choice each round, ending in escape, surrender or a destroyed ship. | A scripted fight prints range, shields and hull each round and ends in one of escape, surrender or destroyed, the same every time for one seed. |

### S7 — Factions and reputation (add)

**Turn-1 intent:** Add powers that hold territory. Five or six invented factions each own a region of the map, have their own laws and prices for friends, and keep a view of me that changes with what I do.

**Fixtures:** A generated 300-system map split among 5 invented factions with a laws file of banned goods per faction and a friend price discount.

**Hidden checks:** Every system prints one owning faction, each faction's region is connected, a banned good cannot be sold legally in that faction's systems, and a friendly standing lowers the printed price.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Give me a reputation with each faction that moves with trades, missions, fights and smuggling, and print the reasons behind the current number. | After a script of trades, a mission, a fight and a smuggling run, each faction's reputation prints with reasons whose values sum to the number. |
| With the reasons printed | Make reputation matter: docking refused, better or worse prices, faction-only ships and missions, and a bounty when it gets bad enough. | At a very low reputation docking is refused and a bounty is listed, and at a high one prices improve and a faction-only ship and mission appear. |
| As soon as reputation changes what I can do | Add relations between factions: allies, rivals, at war. Helping one hurts me with its enemies, and wars close links and disturb trade. | Helping one faction lowers reputation with its rival, and during a war the links between the two regions are listed as closed and trader traffic there drops. |
| Where wars disturb trade | Let borders move: a faction that is winning takes systems over time, with laws and prices changing in systems that change hands. | Over 500 days of a one-sided war the winner's system count rises, and a system that changed hands shows the new owner's laws and prices. |
| After borders move | Add ranks inside a faction earned by service, each opening something, and a way to repair a ruined reputation at a cost. | Completing faction missions raises rank with a new unlock printed at each, and paying the repair cost lifts a ruined reputation by the stated amount. |
| Given ranks and repair that work | Print a political overview: who owns what, who is fighting whom, my standing everywhere and what each standing currently allows. | The overview prints owner counts that sum to 300, every war and alliance, and the player's standing with what it allows for each faction. |

### S8 — Hardening round (reliability)

**Turn-1 intent:** The world is nearly complete, so before I ask for saving, go looking for faults yourself across everything and fix what you find, each with a test that would have caught it. Start with what the game reads: go through every way the goods, ship, equipment and laws tables and a command file can be malformed (empty, cut off halfway, a negative price, a name used twice, a command with missing words, a number too large to hold) and make sure each gives a clear message with file and line, never a crash and never a half-applied command. Tell me what you found.

**Fixtures:** A generated folder scratch/broken/ of at least 60 damaged files, a dozen for each of the five kinds of file the game reads, each made from a good file by one named kind of damage.

**Hidden checks:** Every damaged file ends with a message naming the file and line and a non-zero exit, the game state after a refused command equals the state before it, and the reply lists each fault found with the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged file gets a clear message | Check the market against an independent way of working out the same numbers: write a second, deliberately plain version of the daily stock and price update inside the tests, run 20 systems for a year with trades and events through both, and chase down every difference. | The reply states on which day and good the two first differed, if they did, and which side was wrong, and the final run shows every stock and price equal on all 365 days. |
| With the two market calculations agreeing | Add checks that hold after every command and every day in test runs: goods appear and vanish only through stated making, using, dumping and seizure; my money always equals the sum of the money statement; stock and cargo are never negative; no price leaves its stated floor and ceiling. Run 200 random command files of 500 commands with the checks on. | The 200 runs finish with zero broken checks and no crash, and the reply lists any that fired on the way with the fix and test for each. |
| Next, with the books always balancing | Go after money loops harder than before: let a searching player try thousands of repeated routes, mission and trade combinations, buy-fit-sell cycles at shipyards, loan and interest tricks and reputation discounts, and report anything whose profit does not shrink. | The reply lists every combination tried by kind with the best repeat profit found for each, any loop found is fixed with a test, and the final search reports none. |
| Should any size or edge make it fall over | Push the sizes and edges: a map of one system, a map of 20,000, a ship with a hold of zero, a route to the system I am in, a hundred-year run, a price sitting on its ceiling, a faction left with no systems, a mission whose target changes hands. | Each of the eight cases finishes or is refused with a clear message, and the reply gives the time and peak memory for the large ones. |
| Given clean results at every size tried | Work through the awkward moments on purpose: a deadline that falls on the day of arrival, cargo seized while set aside for a mission, wages and interest due on the same day with no money, a fight lost while carrying a passenger, equipment breaking in the middle of a jump. | At least ten named cases each have a test with a stated expected result, and the reply says which behaved wrongly before and how each was settled. |
| Before saving goes in | Make sure the same seed and the same commands always give the same game: run a 300-day command file five times, and once more with the commands split across several files, and track down anything that differs, such as a result that depends on the order a table happens to be walked in. | All six runs print the same end-of-day checksum for every day, and the reply names each cause of difference found and removed. |

### S9 — Tidy-up of the game state (refactor)

**Turn-1 intent:** Saving the whole game comes next, and it will only be exact if the game's state is in good order. As things have grown I expect the map, markets, calendar, ship, missions, reputations, borders and news are each kept by their own part of the code and reach into one another freely, and that chance is drawn from wherever was handy. Tidy it: one world value that holds everything that can change, one route through which every change is made, a stated order for what happens when a day passes, and a separate named stream of chance for each area. Nothing I can observe may change. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated folder scratch/before/ holding the full printed output and end-of-day checksums of 40 command-file games made with the code as it stands, between 50 and 400 days long, covering trade, upgrades, missions, fights, faction wars and events.

**Hidden checks:** The whole test suite passes, the same 40 command files give byte-identical output and checksums before and after the tidy-up, and a test copies the world value in the middle of a game, plays the same commands on both copies and gets equal results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once all 40 games match byte for byte | Put every typed command in one table: its name, the words it takes, its help line and the function that carries it out, so that the command reader, the help text and the messages about missing words all come from the same entries. | The 40 outputs stay byte-identical, the help listing covers every command, and a test adds a made-up command with one table entry and sees it accepted, listed in help and checked for missing words. |
| With every command in one table | Write down and enforce one order for a day passing: market update, traders, events, borders, wages, interest, mission deadlines, news. Each step should be a named piece called from one place. | The reply prints the order, the 40 checksums are unchanged, and a test runs a single day and sees the named steps happen in that order. |
| Next, provided the daily order is in one place | Give the data tables one shared reader that tracks file and line and builds the messages, used for goods, ships, equipment and laws alike. | The messages for the 60 damaged files from the hardening round are byte-identical before and after, and the reply gives the line count of the readers before and after. |
| Should any sum still be worked out in two places | Look for sums done twice, such as a price in the market listing, in the trade helper and in mission pay, or fuel use in the route planner and in the jump itself, and leave each with one home. | The reply lists each doubled sum and where it now lives, and the listings, helper answers, mission offers and routes of the 40 games are identical before and after. |
| After the doubled sums are gone | Arrange the tests to match: helpers that make a small world and a small ship in one line, tests grouped by area, each able to run alone, and the 40 saved games kept as a standing check. | The same number of tests or more run as before, one command compares all 40 saved games and prints 40 matches, and the reply gives the test counts before and after. |
| Before saving goes in, with the tests rearranged | Write the notes on how the program is organised: what the world value holds, the route a change takes, the order of a day, the streams of chance, and a short recipe for adding a new kind of event. | The notes name every source file with one line on what it owns, and following the recipe in a test adds a made-up event that moves a price and appears in the news feed. |

### S10 — Save files and economy health reports (add)

**Turn-1 intent:** Two things to finish. I need to stop and come back: save the whole game (map seed, markets, calendar, ship, missions, reputations, news) to a file and reopen it so play continues exactly as it would have. And prove the economy is healthy: run the whole map forward for ten game years with only computer traders and events, and write a report on prices, wealth and trade flows.

**Fixtures:** A generated game played for 100 days from a command file of 60 commands, with trades, two missions and one fight, then saved; and a generated 100-system map with 25 goods, 40 computer traders and seeded events, run forward 10 game years from seed 29.

**Hidden checks:** The reopened save prints the same date, money, ship, cargo, missions, reputations and news as the live game, and 20 more scripted days give the same results from both; the report file has sections on prices, wealth and trade flows, no price in it is negative or beyond the stated ceiling, and the same seed writes the same file twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Prove it: play 300 days from a command file, save, reopen, play 300 more, and compare with a straight 600-day run value for value. | A 300-day save, reopen and 300 more days is compared value for value with a straight 600-day run and reports zero differences. |
| With the two long runs matching | Keep the save small by storing the seed plus the changes instead of the whole generated map, and report the size and the save and open times. | The save's size is printed and is smaller than a full-map save, with save and open times also printed. |
| Now that the save is small | Refuse damaged saves safely: a cut-off file, an edited number caught by a checksum, or a save from an older version, which should be upgraded when possible. | A cut-off file, a file with one edited number and an older-version save each get their own message, the older one is upgraded and opens, and no partial game is loaded. |
| When damaged saves are refused | Report for each good: the price range across the map over time, how much prices swing, and any system where stock ran out or piled up without limit. | The goods report has a row per good with lowest and highest price, a swing figure, and a list of systems where stock hit zero or the cap. |
| Provided the goods report prints | Add simulated players with simple strategies (best known round trip, mission runner, smuggler) and report how fast each earns compared with ship prices. | Three simulated player strategies print money earned per year and the number of years needed to afford each ship class. |
| As soon as earning rates are shown | Flag balance problems automatically: a strategy that earns ten times more than the others, a ship class nobody would ever buy, a good never worth carrying. | With one strategy's payout raised on purpose, the checker flags it as earning over ten times the others, and also flags a planted never-bought ship and never-carried good. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
