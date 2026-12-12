# city-economy-simulation-game — City economy simulation game

## Persona

Simulation fan who runs scripted cities from fixed seeds for many game years and reports the figures the game printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am a simulation fan and I want an original city-building game for the terminal where I zone land, lay roads, set taxes and keep services running while a simulated population reacts. The interest is in the feedback loops: people move in only if there are jobs, jobs appear only if there are workers and customers, traffic chokes growth, services cost money, and a careless tax change can empty the city a year later. The product needs a map with zones and roads, a population and job model, commerce, a budget, power and water networks, traffic, services with happiness, disasters, scenarios with goals, and save files with statistics, all driven by typed commands or script files so a city can be replayed exactly.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Grid, zones and roads** (add) | Start the game: a grid of land where I can mark residential, commercial and industrial zones and lay roads, by typed commands or from a script file. Print the map as text with a legend, and advance the clock in monthly steps. Make a sample 64 by 64 map with a river. | The map prints as 64 lines of 64 characters with a legend, the counts of each zone kind and of road cells match the script, the clock reads month 6, and running the script twice gives identical output. | A generated 64 by 64 land map with a river 3 cells wide running top to bottom, and a script file of 25 commands that marks 3 zone patches, lays 2 roads and advances 6 months. | See S1 | None new |
| 2 | **Population growth** (add) | Make people move in. Empty residential cells with road access should develop into housing over time when the city is attractive, and the population figure should grow month by month. | The monthly population figures start at 0 and rise over the 36 months, the 60 served cells show housing by the end, and the 10 cells without road access stay empty. | A hand-built 32 by 32 city with a block of 60 residential cells along a road, 10 residential cells with no road access, and a script that advances 36 months. | See S2 | None new |
| 3 | **Jobs and commerce** (add) | People need work. Industrial and commercial zones should offer jobs, residents should fill them, and the city should report employment, unfilled jobs and people without work. | The report prints workers, jobs offered, jobs filled, unfilled jobs and people without work, where filled plus unfilled equals offered and filled plus jobless equals the workforce. | A hand-built 32 by 32 city with 40 developed residential cells, 10 industrial cells and 10 commercial cells all on one road network, advanced 24 months. | See S3 | None new |
| 4 | **Budget and taxes** (add) | Give the city money. Collect taxes from residents and businesses each month, pay for roads and buildings, and print a yearly budget with income, spending and the balance. | Three yearly budgets print income by source, spending by item and the balance, and each closing balance equals the opening balance plus income minus spending. | A hand-built city of 2,000 residents and 40 business cells with 120 road cells, a starting balance of 20,000 and set tax rates, run for 3 years. | See S4 | None new |
| 5 | **Power and water networks** (add) | Buildings need power and water. Let me build power plants and lines, pumps and pipes, and work out which buildings are supplied through connected networks. | The supply report lists the 50 buildings of the first district as having power and water and the 30 of the second as unsupplied, and adding one line cell and one pipe cell to bridge the gap makes all 80 supplied. | A hand-built 40 by 40 city of 80 buildings in two districts, with one power plant and one pump whose lines and pipes reach only the first district. | See S5 | None new |
| 6 | **Traffic** (add) | Roads should fill up. Send workers from homes to jobs and goods from industry to shops along the roads, count the load on every road cell, and report the busiest ones. | The load table gives a count for every road cell, the top 10 busiest cells all lie on the short road, and the total number of trips equals the number of employed residents plus goods trips. | A hand-built 40 by 40 city with housing for 5,000 residents on the west side, workplaces on the east side, and two roads across the middle, one short and one long. | See S6 | None new |
| 7 | **Services and happiness** (add) | Add public services: police, fire stations, clinics, schools and parks, each covering the area within a travel distance along roads. Report coverage for each service. | The coverage report prints for each of the five services the count and share of buildings covered, and those counts equal a breadth-first count along roads from each service building. | A hand-built 40 by 40 city with 6 neighbourhoods, one police station, one fire station, one clinic, one school and one park, each with a travel distance of 12 road cells. | See S7 | None new |
| 8 | **Disasters and events** (add) | Things should go wrong sometimes. Add fires that start in buildings, spread to neighbours depending on density and fire cover, and are put out by fire stations. | The month-by-month log lists burning cells and every newly burning cell is a neighbour of one already burning; the dense uncovered block loses more buildings than the covered one, and both fires are out by the end. | A hand-built 40 by 40 city with a dense block of 60 buildings without fire cover and a sparse block of 60 with a fire station, and a test fire started at a set cell in each from seed 9. | See S8 | None new |
| 9 | **Scenarios and goals** (add) | Give me something to aim for. Define scenarios in files: a starting map and city, a time limit, and goals such as reach a population, hold a budget surplus, or cut unemployment. | Each scenario loads and prints its goals and limit; the winning script ends with a scenario-won line listing each goal as met, and the idle script ends with a scenario-lost line at year 10. | Three generated scenario files, each with a starting 48 by 48 map and small city, a time limit of 10 years and two goals (such as population 5,000 and a budget surplus), plus one winning and one idle command script per scenario. | See S9 | None new |
| 10 | **Save files and statistics** (add) | Save a city to a file and load it later with everything intact, including the state of the random source, so the future plays out the same. | The figures and map printed after loading equal those printed before saving line for line, including the balance, the population by age group and the random source's state value. | A scripted city on a 64 by 64 map grown for 15 years from seed 21, with power and water networks, a loan and one active event, saved to a file. | See S10 | None new |

## Session plans

### S1 — Grid, zones and roads (add)

**Turn-1 intent:** Start the game: a grid of land where I can mark residential, commercial and industrial zones and lay roads, by typed commands or from a script file. Print the map as text with a legend, and advance the clock in monthly steps. Make a sample 64 by 64 map with a river.

**Fixtures:** A generated 64 by 64 land map with a river 3 cells wide running top to bottom, and a script file of 25 commands that marks 3 zone patches, lays 2 roads and advances 6 months.

**Hidden checks:** The map prints as 64 lines of 64 characters with a legend, the counts of each zone kind and of road cells match the script, the clock reads month 6, and running the script twice gives identical output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add ground kinds (water, hills, forest) that limit or raise the cost of building, and explain a refused command in words. | A zone command on water is refused with a sentence saying why, building on hills or forest is charged the higher stated cost, and the refused command leaves the map unchanged. |
| If refused commands are explained | Only let a zone develop when it is within a few cells of a road, and print which zoned cells have no road access. | The no-access list contains exactly the zoned cells more than 3 cells from any road in a hand-built test, and only cells with access develop after 12 months. |
| Once road access is reported | Add bridges over water, bulldozing, and area commands that zone a rectangle or draw a road line in one go. | A bridge command turns river cells into road for a higher cost, bulldozing clears a cell, and a rectangle zone of 5 by 4 plus a road line of 10 change exactly 20 and 10 cells. |
| If area commands work | Generate a random map from a seed with a river, a coast, hills and forest, always leaving enough buildable land. | Maps for 200 seeds each contain a river, a coast, hills and forest, the same seed gives the same map, and the buildable share is at least the stated minimum on every one. |
| Once map generation works | Find the separate road networks and report whether each zone area connects to the others. | On a test city with 3 unconnected road systems the report lists 3 networks with their cell counts and names the zone areas that cannot reach each other. |
| If a 256 by 256 map is slow to update | Speed up the monthly step and report the time. | On a fully built 256 by 256 map the time per monthly step is printed before and after, and the city figures after 24 months are identical. |

### S2 — Population growth (add)

**Turn-1 intent:** Make people move in. Empty residential cells with road access should develop into housing over time when the city is attractive, and the population figure should grow month by month.

**Fixtures:** A hand-built 32 by 32 city with a block of 60 residential cells along a road, 10 residential cells with no road access, and a script that advances 36 months.

**Hidden checks:** The monthly population figures start at 0 and rise over the 36 months, the 60 served cells show housing by the end, and the 10 cells without road access stay empty.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give buildings density levels from houses to towers, upgrading when demand and land value are high and emptying out when they fall. | With demand forced high the density level of central cells rises step by step to the top level, and with demand forced low the levels fall again and population drops. |
| If density changes both ways | Track the population by age groups, with births, deaths, ageing, and people moving in and out, and print the breakdown each year. | The yearly table prints population by age group with births, deaths and moves in and out, and each year's total equals last year's plus births and arrivals minus deaths and departures. |
| Once the age breakdown prints | Compute a land value for each cell from its surroundings: water and parks raise it, industry and heavy roads lower it. | In a test city the land value of a cell beside water and a park is higher than the map average, and that of a cell beside industry and a main road is lower. |
| If land value responds to surroundings | Print a demand figure for each zone kind and say in words what is holding growth back. | The output prints three demand figures and a sentence naming the limiting factor, which reads lack of jobs in a city with no workplaces and lack of zoned land in a city with none free. |
| Once the limiting factor is named | Make growth depend on a seed so two runs with the same seed and commands give the same city, and show it. | Two runs with seed 3 and the same script give byte-identical yearly tables, and a run with seed 4 gives a different one. |
| If the population explodes or collapses without reason | Find the runaway loop, damp it, and show a 50-year run that settles. | A 50-year run prints yearly population, and over the last 10 years the figure stays within 5 percent of its average with no year-on-year change above 10 percent. |

### S3 — Jobs and commerce (add)

**Turn-1 intent:** People need work. Industrial and commercial zones should offer jobs, residents should fill them, and the city should report employment, unfilled jobs and people without work.

**Fixtures:** A hand-built 32 by 32 city with 40 developed residential cells, 10 industrial cells and 10 commercial cells all on one road network, advanced 24 months.

**Hidden checks:** The report prints workers, jobs offered, jobs filled, unfilled jobs and people without work, where filled plus unfilled equals offered and filled plus jobless equals the workforce.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Match workers to jobs by distance along roads, so a housing area far from any workplace has high unemployment, and show it on a test city. | In a test city with two equal housing areas, one 5 cells and one 40 cells by road from the only workplaces, the far area's unemployment share is clearly higher in the per-area table. |
| If distance matters | Add education levels: jobs need skills, and a mismatch leaves both jobless people and empty posts. | With mostly low-skill residents and mostly high-skill jobs, the report shows both jobless people and empty posts above zero, broken down by skill level. |
| Once skill mismatch shows up | Make industry produce goods that shops sell to residents, so shops fail without customers or without supply. | A goods table prints produced, delivered and sold per year, shops in a city with no industry close within the stated months, and shops in a city with no residents close as well. |
| If the goods chain works | Add trade with the outside through a road at the map edge or a port: export the surplus, import what is missing, at a price. | With an edge road the trade table prints exports and imports with prices, the money gained or spent matches quantity times price, and without any edge link both are zero. |
| Once trade works | Add a business cycle that moves outside demand up and down over years with a seed, and show the city riding through a slump. | Outside demand over 30 years from a seed prints as a yearly index with at least one slump, exports and employment fall in the slump years, and the city's figures recover afterwards. |
| If the three zone kinds fall badly out of balance | Report the ratio and which kind to zone next, with the figures behind the advice. | On a city built 80 percent residential the report prints the ratio of the three kinds, the figures behind it, and advice to zone industrial or commercial next. |

### S4 — Budget and taxes (add)

**Turn-1 intent:** Give the city money. Collect taxes from residents and businesses each month, pay for roads and buildings, and print a yearly budget with income, spending and the balance.

**Fixtures:** A hand-built city of 2,000 residents and 40 business cells with 120 road cells, a starting balance of 20,000 and set tax rates, run for 3 years.

**Hidden checks:** Three yearly budgets print income by source, spending by item and the balance, and each closing balance equals the opening balance plus income minus spending.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me set separate tax rates for each zone kind, and make high taxes slow growth and drive people away over the following months, not instantly. | After raising the residential rate from 7 to 15 percent, population in the first month is unchanged, then falls over the next 12 months compared with the same-seed run at 7 percent. |
| If tax changes take effect with a delay | Add upkeep costs that grow with the age and amount of roads and buildings, and let me set a funding level for each department. | Road upkeep per cell in year 10 is higher than in year 1, and setting road funding to 50 percent halves that budget line and raises the printed road wear figure. |
| Once funding levels work | Add loans with interest and a repayment schedule, a credit limit that depends on the city's size, and bankruptcy rules. | A loan adds its amount to the balance, the schedule prints equal monthly payments with interest, a loan above the credit limit is refused, and a balance held below the stated floor for 12 months prints a bankruptcy line. |
| If loans add up | Print a detailed ledger for any month, and check that every unit of money is accounted for from the start of the game. | The ledger for a chosen month lists every entry, and the sum of all entries since the start equals the current balance minus the starting balance exactly. |
| Once the ledger balances | Add local rules I can switch on, each with a cost and an effect, such as free transit or a pollution fee. | Switching on a rule adds its monthly cost line to the budget, and its named effect shows in the matching figure (such as pollution) within the stated months. |
| If rounding makes the totals drift over 100 years | Use exact whole-number money and show the ledger still balances to the last unit. | A 100-year run prints the difference between the ledger sum and the balance as exactly 0, and all money values in the output are whole numbers. |

### S5 — Power and water networks (add)

**Turn-1 intent:** Buildings need power and water. Let me build power plants and lines, pumps and pipes, and work out which buildings are supplied through connected networks.

**Fixtures:** A hand-built 40 by 40 city of 80 buildings in two districts, with one power plant and one pump whose lines and pipes reach only the first district.

**Hidden checks:** The supply report lists the 50 buildings of the first district as having power and water and the 30 of the second as unsupplied, and adding one line cell and one pipe cell to bridge the gap makes all 80 supplied.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each plant and pump a capacity and each building a demand, and when supply is short decide which areas go without and report them. | With a plant capacity of 100 and a total demand of 140, the report lists which areas go without, supplied demand is at or under 100, and the choice rule is printed. |
| If shortages are reported | Make unsupplied buildings stop growing and then decline, and show the effect over a year. | Over 12 months the unsupplied district's population stays flat and then falls while the supplied district grows, shown in a monthly table. |
| Once the effect shows | Add plant kinds with different cost, output, pollution and lifetime, and plants that wear out and must be replaced. | A table of 3 plant kinds prints cost, output, pollution and lifetime, and a plant past its lifetime stops giving power until a replace command is run. |
| If plants age | Add sewage and water pollution: a pump downstream of a dirty outlet gives poor water that harms health. | A pump placed 5 cells downstream of a sewage outlet reports poor water quality and a lower health figure in the district it serves, and moving it upstream restores both. |
| Once dirty water has an effect | Print a network report: each separate network, its supply, demand, spare margin and the single link whose loss would cut off the most buildings. | The network report lists each separate network with supply, demand and margin, and the link it names as most critical does cut off the stated number of buildings when removed in a test. |
| If recomputing the networks every month is slow | Recompute only when something changed and report the time on a large city. | On a 256 by 256 city the monthly step time is printed before and after, the log shows no recompute in months without changes, and supplied counts are identical. |

### S6 — Traffic (add)

**Turn-1 intent:** Roads should fill up. Send workers from homes to jobs and goods from industry to shops along the roads, count the load on every road cell, and report the busiest ones.

**Fixtures:** A hand-built 40 by 40 city with housing for 5,000 residents on the west side, workplaces on the east side, and two roads across the middle, one short and one long.

**Hidden checks:** The load table gives a count for every road cell, the top 10 busiest cells all lie on the short road, and the total number of trips equals the number of employed residents plus goods trips.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make busy roads slower, so trips spread onto other routes, and repeat until the pattern settles. | After the repeat rounds the share of trips on the long road is above zero and the travel times on the two roads are within 5 percent of each other, with the change per round printed and shrinking. |
| If trips spread over routes | Add road kinds: street, avenue and highway with different capacity, speed and cost, and one-way roads. | Rebuilding the short road as an avenue raises its capacity and load, a highway cell costs more than a street cell, and no trip in the route dump travels a one-way road against its direction. |
| Once road kinds work | Add buses and rail with stops, where people choose between driving and transit by total trip time. | With a rail line that is faster than the congested road the mode table shows a transit share above zero, and with the line slowed below the road time the share drops to near zero. |
| If people switch to transit when it is faster | Feed traffic back into the city: long commutes lower land value and happiness, congestion hurts commerce, traffic makes noise and pollution. | In two same-seed runs, the city with the long commute shows lower land value and happiness in the housing area, and commerce income falls as congestion rises. |
| Once the feedback works | Print a traffic report: average commute, the twenty worst road cells, the share of trips by each mode, and the trips that could not find a route. | The traffic report prints average commute, 20 road cells sorted by load, mode shares that add up to 100 percent, and a count of unroutable trips that equals the residents of a planted cut-off block. |
| If traffic for 200,000 residents is slow | Group trips by area instead of handling each person alone, and report the time and how close the result stays to the exact method. | For 200,000 residents the time for both methods is printed, the grouped one is faster, and the load on the 20 busiest cells is within 5 percent of the exact method. |

### S7 — Services and happiness (add)

**Turn-1 intent:** Add public services: police, fire stations, clinics, schools and parks, each covering the area within a travel distance along roads. Report coverage for each service.

**Fixtures:** A hand-built 40 by 40 city with 6 neighbourhoods, one police station, one fire station, one clinic, one school and one park, each with a travel distance of 12 road cells.

**Hidden checks:** The coverage report prints for each of the five services the count and share of buildings covered, and those counts equal a breadth-first count along roads from each service building.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each service building a capacity, so a school that covers too many children is overcrowded and works less well. | A school with a capacity of 300 covering 500 children is reported as overcrowded with a quality figure below 1, and a second school brings the figure back to 1. |
| If overcrowding shows | Model crime, fire risk, health and education per neighbourhood from coverage, density, wealth and pollution. | The per-neighbourhood table prints crime, fire risk, health and education, and a neighbourhood with no police cover shows the highest crime figure. |
| Once the neighbourhood figures respond | Compute a happiness figure per neighbourhood from all the factors and print the top three complaints of the unhappiest areas. | Each neighbourhood gets a happiness figure, and the unhappiest lists three complaints that match its three worst factors in the table. |
| If complaints are named | Make happiness drive behaviour: unhappy people move away, unhappy businesses close, and very unhappy districts protest and cut tax income. | Over 24 months an unhappy neighbourhood loses population and businesses, and a district held below the protest threshold shows a protest line and lower tax income for that month. |
| Once behaviour follows happiness | Let schools raise the education level of the population over years, feeding the skilled jobs from earlier. | Over 20 years with a school the share of residents at the higher education levels rises year by year, and the count of unfilled skilled jobs falls. |
| If the same building is counted in two coverage areas wrongly | Fix the coverage sharing and add a test with overlapping stations. | A test with two fire stations whose areas overlap by 10 buildings counts each building once in the covered total and splits the load between the stations as the stated rule says. |

### S8 — Disasters and events (add)

**Turn-1 intent:** Things should go wrong sometimes. Add fires that start in buildings, spread to neighbours depending on density and fire cover, and are put out by fire stations.

**Fixtures:** A hand-built 40 by 40 city with a dense block of 60 buildings without fire cover and a sparse block of 60 with a fire station, and a test fire started at a set cell in each from seed 9.

**Hidden checks:** The month-by-month log lists burning cells and every newly burning cell is a neighbour of one already burning; the dense uncovered block loses more buildings than the covered one, and both fires are out by the end.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add floods along the river and coast based on ground height, with levees I can build and a damage report afterwards. | A flood at water level 3 covers exactly the cells at height 3 or lower that connect to the river or coast, cells behind a levee stay dry, and the damage report totals the flooded buildings. |
| If floods follow the ground height | Add storms and earthquakes that damage power lines, roads and buildings, and a rebuild phase that costs money and time. | A storm and an earthquake each list damaged lines, roads and buildings, and the rebuild phase charges the listed cost over the stated months until the damaged count returns to 0. |
| Once rebuilding works | Add economic and social events from a data file: a factory closing, a boom, an epidemic, a grant, each with conditions and effects. | A data file of 4 events loads, each fires only in a month when its conditions hold as shown in the log, and its effect appears in the named figure. |
| If events fire by their conditions | Give the player choices in some events, with consequences that arrive months later, recorded in a city history. | A scripted choice in an event is written to the city history with its date, and the delayed consequence shows up in the figures exactly the stated number of months later. |
| Once the history records choices | Make disaster frequency a setting, all driven by the seed, and add a command to trigger one for testing. | With frequency set to none a 50-year run logs 0 disasters, with high it logs more than with low, the same seed gives the same list, and the trigger command starts the named disaster in the current month. |
| If a disaster leaves the city in an invalid state | Check the whole city for consistency after each one (ledger, networks, population counts) and repair the cause. | After each of 200 seeded disasters the consistency check prints 0 problems for ledger, networks and population counts, and the output names the cause that was repaired. |

### S9 — Scenarios and goals (add)

**Turn-1 intent:** Give me something to aim for. Define scenarios in files: a starting map and city, a time limit, and goals such as reach a population, hold a budget surplus, or cut unemployment.

**Fixtures:** Three generated scenario files, each with a starting 48 by 48 map and small city, a time limit of 10 years and two goals (such as population 5,000 and a budget surplus), plus one winning and one idle command script per scenario.

**Hidden checks:** Each scenario loads and prints its goals and limit; the winning script ends with a scenario-won line listing each goal as met, and the idle script ends with a scenario-lost line at year 10.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print progress against each goal every year, and a final result with a medal by rules in the file. | A yearly progress table prints current value against target for each goal, and the final result prints a medal that matches the file's rules for three scripted outcomes. |
| If the result prints | Add scenarios that start in trouble: a city in debt, one with a failing power grid, one flooded, each needing a turnaround. | Three trouble scenarios load with starting figures showing the debt, the power shortfall and the flooded cells, and each has a script that ends in a win. |
| Once the trouble scenarios load | Check a scenario file and report mistakes with line numbers, including a goal that contradicts the time limit or the map. | Four broken files (missing limit, unknown goal name, a population goal above what the map's buildable land can hold, a bad number) are each reported with a line number. |
| If scenario files are checked | Write an automatic mayor that plays by simple rules, and use it to show that each scenario can be won and how often over 50 seeds. | The automatic mayor plays each scenario over 50 seeds and prints wins out of 50, with at least one win per scenario and the same counts on a rerun. |
| Once the automatic mayor plays | Add an advisor that reads the city's figures and prints the three most pressing problems with reasons. | On a city with a power shortage, high unemployment and a deficit, the advisor prints those three problems in order with the figure behind each. |
| If a scenario is too easy or impossible for the automatic mayor | Report the win rate and adjust the limits to a target band. | The win rate over 50 seeds is printed before and after the limits are adjusted, and afterwards it lies inside the target band of 30 to 70 percent. |

### S10 — Save files and statistics (add)

**Turn-1 intent:** Save a city to a file and load it later with everything intact, including the state of the random source, so the future plays out the same.

**Fixtures:** A scripted city on a 64 by 64 map grown for 15 years from seed 21, with power and water networks, a loan and one active event, saved to a file.

**Hidden checks:** The figures and map printed after loading equal those printed before saving line for line, including the balance, the population by age group and the random source's state value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the saved file reopens | Prove it: run a scripted city for 30 years straight, and again with a save and load at year 15, and show the final figures are identical. | The final figures of a straight 30-year run and of the run saved and loaded at year 15 are byte-identical. |
| If the two runs match | Refuse a damaged or cut-off save with a clear message and keep the previous save when writing fails half-way. | A save cut off at half length and one with a flipped byte are refused with a clear message, and after a forced write failure the previous save file is byte-identical and still loads. |
| Once damaged saves are handled | Keep a history of yearly figures for population, money, jobs, traffic, happiness and pollution, and print any of them as a table over a year range. | A history query for population over years 5 to 12 prints 8 rows, and the values equal the yearly figures printed during the run. |
| If history tables print | Write the history as a table file for a spreadsheet and draw a chart of chosen figures to a picture file, printing facts measured from the file. | The table file has a header and one row per year matching the history query, the picture file's width and height read from its header match the request, and the printed point count per line equals the number of years. |
| Once the files are written | Compare two saved cities and print the differences in the main figures and in land use. | Comparing saves from year 15 and year 30 prints the difference in each main figure and in the cell count per land use, matching the two cities' own summaries. |
| If a 256 by 256 city with 100 years of history makes a large or slow save | Store it compactly and report the size and the save and load times. | For a generated 256 by 256 city with 100 years of history the save size and save and load times are printed before and after compact storage, and the loaded figures are unchanged. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
