# city-economy-simulation-game — City economy simulation game

## Persona

Simulation fan who runs scripted cities from fixed seeds for many game years and reports the figures the game printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The starting folder is a Go module with a main package for a command named townloop; its first smoke check, `townloop selfcheck`, prints a built-in empty map of 8 by 8 cells as eight lines of text with a legend and a clock line reading month 0. Use only the Go standard library, with no network access. Small hand-built test cities live in testdata/ and scenario files in scenarios/; generated maps, command scripts, saves, table files and timing output go in scratch/, which is not kept in the repository.

## Product thinking

I am a simulation fan and I want an original city-building game for the terminal where I zone land, lay roads, set taxes and keep services running while a simulated population reacts. The interest is in the feedback loops: people move in only if there are jobs, jobs appear only if there are workers and customers, traffic chokes growth, services cost money, and a careless tax change can empty the city a year later. The product needs a map with zones and roads, a population and job model, commerce, a budget, power and water networks, traffic, services with happiness, disasters, scenarios with goals, and save files with statistics, all driven by typed commands or script files so a city can be replayed exactly.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grid, zones and roads** (add) | I'm making an original city-building game for the terminal in Go, called townloop, where the player zones land, lays roads, sets taxes and keeps services running while a simulated population reacts. Start the game: a grid of land where I can mark residential, commercial and industrial zones and lay roads, by typed commands or from a script file. Print the map as text with a legend, and advance the clock in monthly steps. Make a sample 64 by 64 map with a river. | The map prints as 64 lines of 64 characters with a legend, the counts of each zone kind and of road cells match the script, the clock reads month 6, and running the script twice gives identical output. | A generated 64 by 64 land map with a river 3 cells wide running top to bottom, and a script file of 25 commands that marks 3 zone patches, lays 2 roads and advances 6 months. | See S1 | None new |
| 2 | **Population, jobs and commerce** (add) | Make people move in. Empty residential cells with road access should develop into housing over time when the city is attractive, and the population figure should grow month by month. People then need work, so the second half of this session brings jobs, goods and shops. | The monthly population figures start at 0 and rise over the 36 months, the 60 served cells show housing by the end, and the 10 cells without road access stay empty. | A hand-built 32 by 32 city with a block of 60 residential cells along a road, 10 residential cells with no road access, and a script that advances 36 months. | See S2 | None new |
| 3 | **Budget and taxes** (add) | Give the city money. Collect taxes from residents and businesses each month, pay for roads and buildings, and print a yearly budget with income, spending and the balance. | Three yearly budgets print income by source, spending by item and the balance, and each closing balance equals the opening balance plus income minus spending. | A hand-built city of 2,000 residents and 40 business cells with 120 road cells, a starting balance of 20,000 and set tax rates, run for 3 years. | See S3 | None new |
| 4 | **Hardening the simulation core** (reliability) | Everything later rests on these feedback loops behaving and the money adding up, so go looking for faults yourself now and fix what you find, each fix with a test that would have caught it. Start with long runs: write a tester that grows many seeded cities for 100 years from generated scripts of zoning, road, tax and loan commands, and checks every month the rules that must always hold: no figure below zero that cannot be, age groups adding up to the population, filled plus unfilled jobs equal to jobs offered, the ledger summing exactly to the balance, and no figure that is not a number. Tell me what you found. | The reply lists every fault the tester found beside its fix and the test added, a final pass prints 240,000 city-months checked with zero failures, and a rule deliberately broken in a test build is caught with its seed and month printed. | 200 seeded generated maps in scratch/long/, each with a generated script of zoning, road, tax and loan commands spread over 100 years. | See S4 | None new |
| 5 | **Power and water networks** (add) | Buildings need power and water. Let me build power plants and lines, pumps and pipes, and work out which buildings are supplied through connected networks. | The supply report lists the 50 buildings of the first district as having power and water and the 30 of the second as unsupplied, and adding one line cell and one pipe cell to bridge the gap makes all 80 supplied. | A hand-built 40 by 40 city of 80 buildings in two districts, with one power plant and one pump whose lines and pipes reach only the first district. | See S5 | None new |
| 6 | **Traffic, services and happiness** (add) | Roads should fill up. Send workers from homes to jobs and goods from industry to shops along the roads, count the load on every road cell, and report the busiest ones. The same road distances then decide who is covered by public services, which is the second half of this session. | The load table gives a count for every road cell, the top 10 busiest cells all lie on the short road, and the total number of trips equals the number of employed residents plus goods trips. | A hand-built 40 by 40 city with housing for 5,000 residents on the west side, workplaces on the east side, and two roads across the middle, one short and one long. | See S6 | None new |
| 7 | **Speed pass on the monthly step** (optimise) | With traffic and services in, a big city has become heavy, so do a proper speed pass. Measure before changing anything: a fully built 256 by 256 city with 200,000 residents advanced 24 months, with the time per monthly step split between population and jobs, goods, traffic, the power and water networks, service coverage and the budget. Tell me where the time goes, then make it faster and report before and after numbers, keeping the exact per-person traffic method and identical city figures. | The reply gives the breakdown of where the time went, the time per monthly step before and after with the second clearly lower, and the 24 months of figures and the final map are byte-identical to the saved ones. | A generated fully built 256 by 256 city with 200,000 residents saved as a script in scratch/speed/, with its monthly figures and final map over 24 months saved before the pass. | See S7 | None new |
| 8 | **Untangling the monthly step** (refactor) | The monthly step has grown into one long routine in which population, jobs, goods, the budget, the networks, traffic and services each reach straight into one another's numbers, and the order they run in is an accident of when they were written. Before disasters, events and scenarios arrive, which need to read and nudge almost any figure, break the step into named stages run in a written-down order, and keep every city figure in one registry where it can be read by name. Afterwards a goal such as unemployment below 5 percent, or an event that cuts industry output by a fifth, should be expressible just by naming a figure. No printed figure may change. | The same 30 cities give byte-identical yearly tables, maps and ledgers afterwards, the whole test suite passes, a list command prints every registered figure by name, and the notes on how the program is organised are brought up to date with the order of the stages. | 30 seeded scripted cities in scratch/before/, each run for 30 years with networks, traffic and services in play, with their yearly tables, final maps and ledgers captured before the tidy-up starts. | See S8 | None new |
| 9 | **Disasters, scenarios and goals** (add) | Things should go wrong sometimes. Add fires that start in buildings, spread to neighbours depending on density and fire cover, and are put out by fire stations. With trouble in the game I also want something to aim for, so this session ends with scenarios that set goals. | The month-by-month log lists burning cells and every newly burning cell is a neighbour of one already burning; the dense uncovered block loses more buildings than the covered one, and both fires are out by the end. | A hand-built 40 by 40 city with a dense block of 60 buildings without fire cover and a sparse block of 60 with a fire station, and a test fire started at a set cell in each from seed 9. | See S9 | None new |
| 10 | **Save files and statistics** (add) | Save a city to a file and load it later with everything intact, including the state of the random source, so the future plays out the same. | The figures and map printed after loading equal those printed before saving line for line, including the balance, the population by age group and the random source's state value. | A scripted city on a 64 by 64 map grown for 15 years from seed 21, with power and water networks, a loan and one active event, saved to a file. | See S10 | None new |

## Session plans

### S1 — Grid, zones and roads (add)

**Turn-1 intent:** I'm making an original city-building game for the terminal in Go, called townloop, where the player zones land, lays roads, sets taxes and keeps services running while a simulated population reacts. Start the game: a grid of land where I can mark residential, commercial and industrial zones and lay roads, by typed commands or from a script file. Print the map as text with a legend, and advance the clock in monthly steps. Make a sample 64 by 64 map with a river.

**Fixtures:** A generated 64 by 64 land map with a river 3 cells wide running top to bottom, and a script file of 25 commands that marks 3 zone patches, lays 2 roads and advances 6 months.

**Hidden checks:** The map prints as 64 lines of 64 characters with a legend, the counts of each zone kind and of road cells match the script, the clock reads month 6, and running the script twice gives identical output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add ground kinds (water, hills, forest) that limit or raise the cost of building, and explain a refused command in words. | A zone command on water is refused with a sentence saying why, building on hills or forest is charged the higher stated cost, and the refused command leaves the map unchanged. |
| With refused commands explained | Only let a zone develop when it is within a few cells of a road, and print which zoned cells have no road access. | The no-access list contains exactly the zoned cells more than 3 cells from any road in a hand-built test, and only cells with access develop after 12 months. |
| Now that road access is reported | Add bridges over water, bulldozing, and area commands that zone a rectangle or draw a road line in one go. | A bridge command turns river cells into road for a higher cost, bulldozing clears a cell, and a rectangle zone of 5 by 4 plus a road line of 10 change exactly 20 and 10 cells. |
| Given area commands that change exactly the cells asked for | Generate a random map from a seed with a river, a coast, hills and forest, always leaving enough buildable land. | Maps for 200 seeds each contain a river, a coast, hills and forest, the same seed gives the same map, and the buildable share is at least the stated minimum on every one. |
| As soon as map generation works | Find the separate road networks and report whether each zone area connects to the others. | On a test city with 3 unconnected road systems the report lists 3 networks with their cell counts and names the zone areas that cannot reach each other. |
| Should a 256 by 256 map be slow to update | Speed up the monthly step and report the time. | On a fully built 256 by 256 map the time per monthly step is printed before and after, and the city figures after 24 months are identical. |

### S2 — Population, jobs and commerce (add)

**Turn-1 intent:** Make people move in. Empty residential cells with road access should develop into housing over time when the city is attractive, and the population figure should grow month by month. People then need work, so the second half of this session brings jobs, goods and shops.

**Fixtures:** A hand-built 32 by 32 city with a block of 60 residential cells along a road, 10 residential cells with no road access, and a script that advances 36 months.

**Hidden checks:** The monthly population figures start at 0 and rise over the 36 months, the 60 served cells show housing by the end, and the 10 cells without road access stay empty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Give buildings density levels from houses to towers, upgrading when demand and land value are high and emptying out when they fall. | With demand forced high the density level of central cells rises step by step to the top level, and with demand forced low the levels fall again and population drops. |
| With density changing both ways | Track the population by age groups, with births, deaths, ageing, and people moving in and out, and print the breakdown each year. | The yearly table prints population by age group with births, deaths and moves in and out, and each year's total equals last year's plus births and arrivals minus deaths and departures. |
| Now that the age breakdown prints | Print a demand figure for each zone kind and say in words what is holding growth back. | The output prints three demand figures and a sentence naming the limiting factor, which reads lack of jobs in a city with no workplaces and lack of zoned land in a city with none free. |
| Next, with the limiting factor named | People need work. Industrial and commercial zones should offer jobs, residents should fill them, and the city should report employment, unfilled jobs and people without work. Use a hand-built 32 by 32 city with 40 developed residential cells, 10 industrial cells and 10 commercial cells all on one road network, advanced 24 months. | The report prints workers, jobs offered, jobs filled, unfilled jobs and people without work, where filled plus unfilled equals offered and filled plus jobless equals the workforce. |
| Given an employment report that adds up | Match workers to jobs by distance along roads, so a housing area far from any workplace has high unemployment, and show it on a test city. | In a test city with two equal housing areas, one 5 cells and one 40 cells by road from the only workplaces, the far area's unemployment share is clearly higher in the per-area table. |
| When distance to work matters | Make industry produce goods that shops sell to residents, so shops fail without customers or without supply. | A goods table prints produced, delivered and sold per year, shops in a city with no industry close within the stated months, and shops in a city with no residents close as well. |

### S3 — Budget and taxes (add)

**Turn-1 intent:** Give the city money. Collect taxes from residents and businesses each month, pay for roads and buildings, and print a yearly budget with income, spending and the balance.

**Fixtures:** A hand-built city of 2,000 residents and 40 business cells with 120 road cells, a starting balance of 20,000 and set tax rates, run for 3 years.

**Hidden checks:** Three yearly budgets print income by source, spending by item and the balance, and each closing balance equals the opening balance plus income minus spending.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Let me set separate tax rates for each zone kind, and make high taxes slow growth and drive people away over the following months, not instantly. | After raising the residential rate from 7 to 15 percent, population in the first month is unchanged, then falls over the next 12 months compared with the same-seed run at 7 percent. |
| With tax changes taking effect after a delay | Add upkeep costs that grow with the age and amount of roads and buildings, and let me set a funding level for each department. | Road upkeep per cell in year 10 is higher than in year 1, and setting road funding to 50 percent halves that budget line and raises the printed road wear figure. |
| Now that funding levels work | Add loans with interest and a repayment schedule, a credit limit that depends on the city's size, and bankruptcy rules. | A loan adds its amount to the balance, the schedule prints equal monthly payments with interest, a loan above the credit limit is refused, and a balance held below the stated floor for 12 months prints a bankruptcy line. |
| Provided loans add up | Print a detailed ledger for any month, and check that every unit of money is accounted for from the start of the game. | The ledger for a chosen month lists every entry, and the sum of all entries since the start equals the current balance minus the starting balance exactly. |
| As soon as the ledger balances | Add local rules I can switch on, each with a cost and an effect, such as free transit or a pollution fee. | Switching on a rule adds its monthly cost line to the budget, and its named effect shows in the matching figure (such as pollution) within the stated months. |
| In case rounding makes the totals drift over 100 years | Use exact whole-number money and show the ledger still balances to the last unit. | A 100-year run prints the difference between the ledger sum and the balance as exactly 0, and all money values in the output are whole numbers. |

### S4 — Hardening the simulation core (reliability)

**Turn-1 intent:** Everything later rests on these feedback loops behaving and the money adding up, so go looking for faults yourself now and fix what you find, each fix with a test that would have caught it. Start with long runs: write a tester that grows many seeded cities for 100 years from generated scripts of zoning, road, tax and loan commands, and checks every month the rules that must always hold: no figure below zero that cannot be, age groups adding up to the population, filled plus unfilled jobs equal to jobs offered, the ledger summing exactly to the balance, and no figure that is not a number. Tell me what you found.

**Fixtures:** 200 seeded generated maps in scratch/long/, each with a generated script of zoning, road, tax and loan commands spread over 100 years.

**Hidden checks:** The reply lists every fault the tester found beside its fix and the test added, a final pass prints 240,000 city-months checked with zero failures, and a rule deliberately broken in a test build is caught with its seed and month printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the long-run round is reported | Go through every command with wrong input: missing or extra values, cells off the map, a negative tax rate, a rate of 1,000 percent, a loan of zero, and script files that are empty, huge, or use the other kind of line ends. Each must be refused in words and leave the city exactly as it was. | A table of at least 40 bad commands shows each refused with a sentence saying why and the printed city state identical before and after, and the awkward script files each end with a clear message and a normal exit code. |
| With bad commands refused cleanly | Check the sums against an independent way of working them out: road access and distance to work against a separate plain breadth-first count, each yearly budget against a fresh total of that year's ledger entries, and each year's population against last year's plus births and arrivals minus deaths and departures. | On 30 seeded cities the three comparisons agree for every cell, every year and every budget line, the number of comparisons made is printed, and any disagreement found is listed with its fix. |
| Next, for policies no sensible mayor would choose | Sweep the extremes: tax rates from 0 to 30 percent, cities zoned with only one kind of land, enormous loans taken and repaid at once. Look for any month where the population jumps or collapses with no command and no stated cause, and damp whatever loop is behind it. | Across 500 seeded extreme runs the largest month-on-month population change without a command is printed before and after the fixes, afterwards it is under 10 percent in every run, and the reply names each loop that was damped. |
| Should any result depend on the order things come out of an unordered table | Make sure the same seed and script always give the same city: run each of 50 cities five times, in one process and in fresh ones, and compare every printed figure. | All 250 runs give byte-identical yearly tables for their seed, and any cause of differences found is listed with its fix and a test. |
| Given clean hundred-year runs | Push size and time together: a fully zoned 256 by 256 map run for 500 years. Watch for memory that grows, money that outgrows its number type, and month counters that go wrong, and state the largest balance the game supports. | The 500-year run completes, peak memory after year 50 and after year 500 differs by less than 5 percent, the ledger difference is exactly 0, and the largest supported balance is printed with a test that a balance beyond it is refused rather than wrapped. |
| Before networks go in, provided the fault list has stopped growing | Try the odd maps: a map of one cell, a map that is all water, one with no buildable land, one split in two by the river with no bridge, and area commands that hang half off the edge. | A table of at least 10 odd maps and edge commands shows each giving a sensible result or a refusal in words, none ending abnormally, and each is in the test suite. |

### S5 — Power and water networks (add)

**Turn-1 intent:** Buildings need power and water. Let me build power plants and lines, pumps and pipes, and work out which buildings are supplied through connected networks.

**Fixtures:** A hand-built 40 by 40 city of 80 buildings in two districts, with one power plant and one pump whose lines and pipes reach only the first district.

**Hidden checks:** The supply report lists the 50 buildings of the first district as having power and water and the 30 of the second as unsupplied, and adding one line cell and one pipe cell to bridge the gap makes all 80 supplied.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Give each plant and pump a capacity and each building a demand, and when supply is short decide which areas go without and report them. | With a plant capacity of 100 and a total demand of 140, the report lists which areas go without, supplied demand is at or under 100, and the choice rule is printed. |
| With shortages reported | Make unsupplied buildings stop growing and then decline, and show the effect over a year. | Over 12 months the unsupplied district's population stays flat and then falls while the supplied district grows, shown in a monthly table. |
| Following a year in which the unsupplied district declines | Add plant kinds with different cost, output, pollution and lifetime, and plants that wear out and must be replaced. | A table of 3 plant kinds prints cost, output, pollution and lifetime, and a plant past its lifetime stops giving power until a replace command is run. |
| Assuming plants age and need replacing | Add sewage and water pollution: a pump downstream of a dirty outlet gives poor water that harms health. | A pump placed 5 cells downstream of a sewage outlet reports poor water quality and a lower health figure in the district it serves, and moving it upstream restores both. |
| Now that dirty water has an effect | Print a network report: each separate network, its supply, demand, spare margin and the single link whose loss would cut off the most buildings. | The network report lists each separate network with supply, demand and margin, and the link it names as most critical does cut off the stated number of buildings when removed in a test. |
| Whenever recomputing the networks every month is slow | Recompute only when something changed and report the time on a large city. | On a 256 by 256 city the monthly step time is printed before and after, the log shows no recompute in months without changes, and supplied counts are identical. |

### S6 — Traffic, services and happiness (add)

**Turn-1 intent:** Roads should fill up. Send workers from homes to jobs and goods from industry to shops along the roads, count the load on every road cell, and report the busiest ones. The same road distances then decide who is covered by public services, which is the second half of this session.

**Fixtures:** A hand-built 40 by 40 city with housing for 5,000 residents on the west side, workplaces on the east side, and two roads across the middle, one short and one long.

**Hidden checks:** The load table gives a count for every road cell, the top 10 busiest cells all lie on the short road, and the total number of trips equals the number of employed residents plus goods trips.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make busy roads slower, so trips spread onto other routes, and repeat until the pattern settles. | After the repeat rounds the share of trips on the long road is above zero and the travel times on the two roads are within 5 percent of each other, with the change per round printed and shrinking. |
| With trips spreading over routes | Add road kinds: street, avenue and highway with different capacity, speed and cost, and one-way roads. | Rebuilding the short road as an avenue raises its capacity and load, a highway cell costs more than a street cell, and no trip in the route dump travels a one-way road against its direction. |
| Now that road kinds work | Add public services: police, fire stations, clinics, schools and parks, each covering the area within a travel distance along roads. Report coverage for each service. Use a hand-built 40 by 40 city with 6 neighbourhoods and one building of each service, each with a travel distance of 12 road cells. | The coverage report prints for each of the five services the count and share of buildings covered, and those counts equal a breadth-first count along roads from each service building. |
| Given coverage counts that match a plain count along the roads | Model crime, fire risk, health and education per neighbourhood from coverage, density, wealth and pollution. | The per-neighbourhood table prints crime, fire risk, health and education, and a neighbourhood with no police cover shows the highest crime figure. |
| When the neighbourhood figures respond | Compute a happiness figure per neighbourhood from all the factors and print the top three complaints of the unhappiest areas. | Each neighbourhood gets a happiness figure, and the unhappiest lists three complaints that match its three worst factors in the table. |
| As soon as complaints are named | Make happiness drive behaviour: unhappy people move away, unhappy businesses close, and very unhappy districts protest and cut tax income. | Over 24 months an unhappy neighbourhood loses population and businesses, and a district held below the protest threshold shows a protest line and lower tax income for that month. |

### S7 — Speed pass on the monthly step (optimise)

**Turn-1 intent:** With traffic and services in, a big city has become heavy, so do a proper speed pass. Measure before changing anything: a fully built 256 by 256 city with 200,000 residents advanced 24 months, with the time per monthly step split between population and jobs, goods, traffic, the power and water networks, service coverage and the budget. Tell me where the time goes, then make it faster and report before and after numbers, keeping the exact per-person traffic method and identical city figures.

**Fixtures:** A generated fully built 256 by 256 city with 200,000 residents saved as a script in scratch/speed/, with its monthly figures and final map over 24 months saved before the pass.

**Hidden checks:** The reply gives the breakdown of where the time went, the time per monthly step before and after with the second clearly lower, and the 24 months of figures and the final map are byte-identical to the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Traffic searches for routes afresh every month although the roads rarely change. Keep the route work from month to month while the roads and their speeds allow it, and count route searches per month before and after. | Route searches per month in months without road changes drop by at least ten times, the time before and after is printed, and the load on every road cell is identical. |
| With traffic no longer the largest share | Service coverage and road access are worked out again each month for the whole map. Recompute them only for the parts a change can reach. | The log shows no coverage or access recomputation in months without building or road changes, the time saved is printed, and the coverage report is identical after 24 months with 10 scripted changes. |
| Next, for the many-core machine | Neighbourhood figures do not depend on one another within a month. Work them out on several processor cores, with results that do not depend on how many are used. | Runs with 1, 2 and 8 workers print their step times with the 8-worker time lower than the 1-worker time, and all three give byte-identical monthly figures. |
| Should memory per cell be large | Report the bytes held per map cell and the peak memory of the 256 by 256 city, then tighten what each cell stores. | Bytes per cell and peak memory are printed before and after with both lower, and the figures and final map are unchanged. |
| Given a faster month | Time a 100-year fast-forward of a mid-sized city, including printing the yearly tables, and remove whatever now dominates. | The 100-year run time is printed before and after with the second lower, the reply names what dominated, and the 100 yearly tables are byte-identical. |
| Before moving on, provided every figure still matches | Add a timing command that advances a fixed seeded city for 12 months and prints the time of each part with a checksum of the figures, so a later slowdown or changed result is noticed. | The timing command prints one line per part and a checksum equal to the one in a saved file, and a test fails when the checksum differs. |

### S8 — Untangling the monthly step (refactor)

**Turn-1 intent:** The monthly step has grown into one long routine in which population, jobs, goods, the budget, the networks, traffic and services each reach straight into one another's numbers, and the order they run in is an accident of when they were written. Before disasters, events and scenarios arrive, which need to read and nudge almost any figure, break the step into named stages run in a written-down order, and keep every city figure in one registry where it can be read by name. Afterwards a goal such as unemployment below 5 percent, or an event that cuts industry output by a fifth, should be expressible just by naming a figure. No printed figure may change.

**Fixtures:** 30 seeded scripted cities in scratch/before/, each run for 30 years with networks, traffic and services in play, with their yearly tables, final maps and ledgers captured before the tidy-up starts.

**Hidden checks:** The same 30 cities give byte-identical yearly tables, maps and ledgers afterwards, the whole test suite passes, a list command prints every registered figure by name, and the notes on how the program is organised are brought up to date with the order of the stages.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 30 saved cities match | Job matching, traffic, service coverage and road access each have their own search along the roads. Give them one road-graph component that answers distance and route questions for all of them. | The reply names the searches that were replaced, the 30 cities still match, and the component has its own tests on a hand-built road layout with one-way cells. |
| With one road-graph component | Some parts change the city's balance directly and write the ledger line separately. Route every change of money through one function that does both, so the two can never disagree. | The 30 saved ledgers are byte-identical, a listing in the reply shows no other code changes the balance, and the ledger difference over a 100-year run is still exactly 0. |
| Now that money has one door | Commands are parsed, costed and refused in one long chain of special cases. Describe each command once in a table with its arguments, cost and refusal wording, and produce the help text from the table. | The help output lists every command, the refusal sentences in the saved outputs are unchanged, and adding a test-only command takes one table entry, shown as a test. |
| Where costs, capacities and distances are written into the code | Plant kinds, pumps, road kinds and service buildings have their numbers scattered as constants. Gather them into one definitions table without changing a single value. | The 30 cities still match, the plant and road kind tables print the same values as before, and a listing in the reply shows the constants that were removed. |
| Given stages and a registry of figures | Every report formats its own table. Use one table writer in which a report only names the figures it wants from the registry. | All saved yearly tables and reports are byte-identical, the writer has its own tests for widths and rounding, and a new test report of three figures is defined in three lines. |
| Before disasters and scenarios, provided nothing printed has changed | Split the code into packages that match the stages, break up the files that have grown too long, and rewrite the notes on how the program is organised: each package, what it owns and which others it may use. | The build and suite pass, no source file is longer than 600 lines, the 30 cities match, and the notes list each package with a one-line purpose and the stage order. |

### S9 — Disasters, scenarios and goals (add)

**Turn-1 intent:** Things should go wrong sometimes. Add fires that start in buildings, spread to neighbours depending on density and fire cover, and are put out by fire stations. With trouble in the game I also want something to aim for, so this session ends with scenarios that set goals.

**Fixtures:** A hand-built 40 by 40 city with a dense block of 60 buildings without fire cover and a sparse block of 60 with a fire station, and a test fire started at a set cell in each from seed 9.

**Hidden checks:** The month-by-month log lists burning cells and every newly burning cell is a neighbour of one already burning; the dense uncovered block loses more buildings than the covered one, and both fires are out by the end.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add floods along the river and coast based on ground height, with levees I can build and a damage report afterwards. | A flood at water level 3 covers exactly the cells at height 3 or lower that connect to the river or coast, cells behind a levee stay dry, and the damage report totals the flooded buildings. |
| With floods following the ground height | Add economic and social events from a data file: a factory closing, a boom, an epidemic, a grant, each with conditions and effects. | A data file of 4 events loads, each fires only in a month when its conditions hold as shown in the log, and its effect appears in the named figure. |
| Now that events fire by their conditions | Give me something to aim for. Define scenarios in files: a starting map and city, a time limit, and goals such as reach a population, hold a budget surplus, or cut unemployment. Use three generated scenario files, each with a starting 48 by 48 map and small city, a time limit of 10 years and two goals, plus one winning and one idle command script per scenario. | Each scenario loads and prints its goals and limit; the winning script ends with a scenario-won line listing each goal as met, and the idle script ends with a scenario-lost line at year 10. |
| Given winning and idle scripts that end as expected | Print progress against each goal every year, and a final result with a medal by rules in the file. | A yearly progress table prints current value against target for each goal, and the final result prints a medal that matches the file's rules for three scripted outcomes. |
| When the yearly progress table and the medal print | Check a scenario file and report mistakes with line numbers, including a goal that contradicts the time limit or the map. | Four broken files (missing limit, unknown goal name, a population goal above what the map's buildable land can hold, a bad number) are each reported with a line number. |
| Provided scenario files are checked | Write an automatic mayor that plays by simple rules, and use it to show that each scenario can be won and how often over 50 seeds. | The automatic mayor plays each scenario over 50 seeds and prints wins out of 50, with at least one win per scenario and the same counts on a rerun. |

### S10 — Save files and statistics (add)

**Turn-1 intent:** Save a city to a file and load it later with everything intact, including the state of the random source, so the future plays out the same.

**Fixtures:** A scripted city on a 64 by 64 map grown for 15 years from seed 21, with power and water networks, a loan and one active event, saved to a file.

**Hidden checks:** The figures and map printed after loading equal those printed before saving line for line, including the balance, the population by age group and the random source's state value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| As soon as the saved file reopens | Prove it: run a scripted city for 30 years straight, and again with a save and load at year 15, and show the final figures are identical. | The final figures of a straight 30-year run and of the run saved and loaded at year 15 are byte-identical. |
| With the straight run and the saved run matching | Refuse a damaged or cut-off save with a clear message and keep the previous save when writing fails half-way. | A save cut off at half length and one with a flipped byte are refused with a clear message, and after a forced write failure the previous save file is byte-identical and still loads. |
| Now that damaged saves are handled | Keep a history of yearly figures for population, money, jobs, traffic, happiness and pollution, and print any of them as a table over a year range. | A history query for population over years 5 to 12 prints 8 rows, and the values equal the yearly figures printed during the run. |
| Having seen history tables print | Write the history as a table file for a spreadsheet and draw a chart of chosen figures to a picture file, printing facts measured from the file. | The table file has a header and one row per year matching the history query, the picture file's width and height read from its header match the request, and the printed point count per line equals the number of years. |
| After the table and picture files are written | Compare two saved cities and print the differences in the main figures and in land use. | Comparing saves from year 15 and year 30 prints the difference in each main figure and in the cell count per land use, matching the two cities' own summaries. |
| Should a 256 by 256 city with 100 years of history make a large or slow save | Store it compactly and report the size and the save and load times. | For a generated 256 by 256 city with 100 years of history the save size and save and load times are printed before and after compact storage, and the loaded figures are unchanged. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
