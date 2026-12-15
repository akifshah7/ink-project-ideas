# supply-chain-inventory-simulator — Supply chain inventory simulator

## Persona

Supply planner who wants each change proven on realistic networks, with the figures written out in the reply.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The folder starts with pyproject.toml, src/main.py and a tests/ folder of unittest cases for a command called `stocksim`; its first smoke check steps a one-shop, one-item network through three days and prints the closing stock balance. Use only the Python standard library, with no outside packages and no network. Generated networks, demand files and run results go in `scratch/`, which is not kept in the repository, and small worked examples with hand-checked answers live in `examples/`.

## Product thinking

I am a supply planner and I need a simulator I can trust for deciding how much stock to hold and when to reorder across suppliers, warehouses and shops. The hard parts are the real ones: demand that is lumpy and seasonal, lead times that slip, orders that arrive in part, stock that sits at the wrong level of the chain, and shortages that push customers onto substitute items. Small bookkeeping slips, such as counting stock on order twice, ruin every result. The product needs a supply network and item model, demand generation, reorder policies, lead times and delays, multi-level stocking, shortage and substitution handling, cost and service measures, a policy search, disruption scenarios and comparison reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Network and item model** (add) | Help me build stocksim, a supply chain inventory simulator in Python for deciding how much stock to hold and when to reorder across suppliers, warehouses and shops. To start, I want to describe a supply network in a file: suppliers, warehouses, shops, the lanes between them and the items each one stocks. Generate a sample with 3 suppliers, 4 warehouses, 40 shops and 500 items, load it, and print a summary. | The printed summary shows 3 suppliers, 4 warehouses, 40 shops, 500 items and the lane count, each matching the generator's totals. | A generated network file with 3 suppliers, 4 warehouses, 40 shops, 500 items and one supply lane into every warehouse and shop. | See S1 | None new |
| 2 | **Demand generation** (add) | I need customers. Generate daily demand at each shop for each item from a seed, with a steady average first, and report the totals over a year for a few items. | Yearly totals for five items are printed and each is within 3 percent of 365 times its average across the 40 shops, and the same seed gives the same file twice. | The sample network of 40 shops and 500 items with a set average daily demand per item and seed 1. | See S2 | None new |
| 3 | **Reorder policies and lead times** (add) | Shops need to reorder by themselves, and deliveries must stop arriving exactly on time. Add a reorder-point policy where a fixed quantity is ordered whenever stock plus stock on order drops to a set level, and give every lane a lead time that varies from a seed. Run one year for the sample network and report orders, stock-outs and the spread of actual lead times, against a run with fixed lead times. | The run prints orders placed and stock-out days per shop, every order is for exactly 50 units, no order is placed while stock plus on-order is above 20, the lowest, average and highest actual lead time per lane is printed with the average within 0.3 days of 5, and stock-out days are higher than in the fixed lead time run. | The sample network with a policy of reorder point 20 and order quantity 50 on every shop item and one year of generated demand, run once with a fixed 5-day lead time and once with lane lead times averaging 5 days with a spread of 2 days, seed 7. | See S3 | None new |
| 4 | **One kind of stocking point for every place** (refactor) | The day-by-day loop has grown awkward: shops, warehouses and suppliers are handled by separate branches, ordering and receiving are tangled into the calendar step, and suppliers are treated as bottomless through special cases. Next I want warehouses to hold stock and reorder under their own policies, which this layout would make hard. Tidy it so every place is the same kind of stocking point, with a policy, a ledger and lanes in and out, and the day is a clear sequence of named steps. Behaviour must not change: the whole test suite passes and saved runs come out identical. Bring the notes on how the program is organised up to date. | All 30 saved runs give byte-identical ledger files, order logs and reports before and after, the full test suite passes, and the organisation notes list the steps of a day in order and what a stocking point holds. | A generated set of 30 saved runs with different seeds, policies, lead time spreads, working calendars and part shipments, each with its ledger file, order log and printed report stored before the tidy-up. | See S4 | None new |
| 5 | **Multi-level stocking and shortages** (add) | Warehouses are just pass-through so far, and when a shop runs out the sale just vanishes. Make warehouses hold stock, reorder from suppliers under their own policies and serve shop orders from what they have, and model what really happens in a shortage: some customers wait and some leave. Report stock at each level over a year, and waiting orders, lost sales and fill rate per item. | The report prints average stock at supplier, warehouse and shop level with warehouse stock non-zero through the year, no shop order ships more than the warehouse held, and for every item demand equals sales plus lost sales plus orders still waiting. | The sample network with opening stock at the 4 warehouses, a warehouse order-up-to policy, one year of seeded demand, 100 items given low stock and a setting that 60 percent of unserved customers wait and 40 percent leave. | See S5 | None new |
| 6 | **Hardening the bookkeeping** (reliability) | Small bookkeeping slips ruin every result, so before I put costs on anything I want a hardening round. Go looking for faults yourself: add a daily audit that checks, for every place and item, that stock on hand plus in transit equals opening stock plus receipts minus sales and write-offs, that on-order totals equal the open order lines, and that nothing is counted twice or goes negative. Run it across many seeds and settings, fix what it finds, each with a test that would have caught it, and tell me what you found. | The audit reports zero breaks across all 200 runs after the fixes, exits non-zero naming the place, item and day when one ledger entry is altered on purpose, and the reply lists each fault found with the name of its new test. | 200 generated one-year runs of the sample network with seeds 1 to 200 and settings drawn from the seed: mixed policies, varying lead times, part shipments, calendars, sharing rules, substitutes, waiting orders and shelf life. | See S6 | None new |
| 7 | **Cost and service measures with comparison reports** (add) | I need to put numbers on a run and hand results to my manager. Report holding cost, ordering cost, transport cost, shortage cost and write-offs, together with fill rate and the share of days in stock, for each place and item and in total. Then produce a plain-text report comparing several named runs side by side on cost, service and stock, with the differences from the first run. | Each run's report prints the five cost lines, fill rate and in-stock share per place and item and in total with the per-place figures summing to the totals, and the comparison report has one column per run with cost, fill rate and average stock and the differences from the first run. | Four saved one-year result sets from named runs of the sample network under different policies, with set unit holding, ordering, transport and shortage cost rates. | See S7 | None new |
| 8 | **Speed pass before the policy search** (optimise) | The policy search I want next will need thousands of simulated years, so speed matters now. Measure first: time a three-year run of 2,000 items across 200 shops, report days simulated per second and where the time and memory go, then make the slowest part faster and show the before and after numbers with the ledger checksum for the same seed unchanged. | The reply shows where the time went before the change, days simulated per second before and after with the after figure higher, and the ledger checksum and cost report identical to the stored ones. | A generated network of 2,000 items across 200 shops with varying lead times, multi-level stocking, substitutes and shelf life, run for three years on seed 11, with its ledger checksum and cost report stored before any change. | See S8 | None new |
| 9 | **Policy optimisation** (add) | I want the tool to suggest settings. For one item at one shop, search for the reorder point and order quantity with the lowest total cost that still meets a 97 percent fill rate, and show the search path. | The search path prints each candidate reorder point and quantity with its cost and fill rate, and the final choice has the lowest cost among those at or above 97 percent. | One generated item at one shop with average daily demand of 12, a 5-day varying lead time and set cost rates, compared over 20 fixed seeds. | See S9 | None new |
| 10 | **Disruption scenarios** (add) | I need to stress the chain. Describe disruptions in a scenario file, such as a supplier shut for three weeks, a lane closed or a demand surge in one region, and report the damage against the undisturbed run. | The report prints fill rate, lost sales and cost for the disturbed and undisturbed runs on the same seed, and the two runs' ledgers are identical up to the first disruption day. | The sample network plus a generated scenario file with a 21-day supplier shutdown, one closed lane and a 50 percent demand surge in one region. | See S10 | None new |

## Session plans

### S1 — Network and item model (add)

**Turn-1 intent:** Help me build stocksim, a supply chain inventory simulator in Python for deciding how much stock to hold and when to reorder across suppliers, warehouses and shops. To start, I want to describe a supply network in a file: suppliers, warehouses, shops, the lanes between them and the items each one stocks. Generate a sample with 3 suppliers, 4 warehouses, 40 shops and 500 items, load it, and print a summary.

**Fixtures:** A generated network file with 3 suppliers, 4 warehouses, 40 shops, 500 items and one supply lane into every warehouse and shop.

**Hidden checks:** The printed summary shows 3 suppliers, 4 warehouses, 40 shops, 500 items and the lane count, each matching the generator's totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check the network for mistakes, such as a shop with no source, a lane to a missing place, a loop in the supply lanes or an item stocked nowhere, and list each problem with its line in the file. | A copy of the file with one of each mistake planted lists four problems with the correct line numbers, and the clean file lists none. |
| Should loading the sample be slow or the file awkward | Split the description into separate table files for places, lanes, items and stocking, and load 2,000 items across 200 shops with the time reported. | Four table files for 2,000 items and 200 shops load with the time printed, and the summary counts match the row counts of the files. |
| With the network loading cleanly | Add item details that matter later: unit cost, pack size, minimum order quantity, shelf life and volume, with checks for nonsense values. | Items load with cost, pack size, minimum order, shelf life and volume shown in a dump, and five planted nonsense values are each rejected by name. |
| Now that item details are in | Add opening stock per place and item, and a stock ledger where every movement is a dated entry and the balance always equals the sum of entries. | After a set of generated movements, a test confirms each place and item balance equals opening stock plus the sum of its ledger entries. |
| Provided the ledger balances | Step the calendar day by day with shipments moving along lanes by hand-entered orders, and show stock leaving one place and arriving at another on the right day. | A hand-entered order on a 3-day lane shows stock leaving the source on day 1 and arriving on day 4 in the ledger, with total stock unchanged in between. |
| For state that should survive a restart | Save the whole state at any day to a file and reopen it, and prove a run that is saved and resumed matches an uninterrupted run exactly. | A 60-day run saved at day 30 and resumed produces a ledger file byte-identical to an uninterrupted 60-day run. |

### S2 — Demand generation (add)

**Turn-1 intent:** I need customers. Generate daily demand at each shop for each item from a seed, with a steady average first, and report the totals over a year for a few items.

**Fixtures:** The sample network of 40 shops and 500 items with a set average daily demand per item and seed 1.

**Hidden checks:** Yearly totals for five items are printed and each is within 3 percent of 365 times its average across the 40 shops, and the same seed gives the same file twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given yearly totals that match the averages | Add weekly and yearly seasonal patterns and a growth trend per item, and report the measured weekday and monthly averages against what I asked for. | Measured weekday and monthly averages for a test item are printed beside the requested pattern and agree within 5 percent, and yearly growth matches the trend. |
| Where slow-selling items look too smooth | Generate lumpy demand for slow sellers, with many zero days and occasional bulk purchases, and report the share of zero days and the spread. | For 50 slow sellers the report gives a share of zero days above 70 percent and a spread well above that of steady demand with the same average. |
| As soon as seasonal demand works | Add promotions with a start date, end date and uplift, including the dip afterwards, read from a promotions file. | A generated promotions file of 10 promotions loads, and measured demand in each promotion window shows the uplift and a dip in the following week. |
| In case demand between related items should move together | Let items in a family share part of their random movement, and report the measured link between two items against the setting. | The measured link between two items in one family is printed beside the setting and is within 0.05 of it over a 3-year run. |
| Having put the demand patterns in | Read real-looking demand history from a table file instead of generating it, with errors for missing days, negative values and unknown items. | A generated history table for 20 items over one year loads, and files with a missing day, a negative value and an unknown item are each refused with the row named. |
| When I want to plan from history | Add simple forecasts, such as a moving average and a smoothed average with season, and report forecast error per item over a held-back period. | Forecast error per item over the last 8 held-back weeks is printed for both methods, and on seasonal items the seasonal method's error is lower. |

### S3 — Reorder policies and lead times (add)

**Turn-1 intent:** Shops need to reorder by themselves, and deliveries must stop arriving exactly on time. Add a reorder-point policy where a fixed quantity is ordered whenever stock plus stock on order drops to a set level, and give every lane a lead time that varies from a seed. Run one year for the sample network and report orders, stock-outs and the spread of actual lead times, against a run with fixed lead times.

**Fixtures:** The sample network with a policy of reorder point 20 and order quantity 50 on every shop item and one year of generated demand, run once with a fixed 5-day lead time and once with lane lead times averaging 5 days with a spread of 2 days, seed 7.

**Hidden checks:** The run prints orders placed and stock-out days per shop, every order is for exactly 50 units, no order is placed while stock plus on-order is above 20, the lowest, average and highest actual lead time per lane is printed with the average within 0.3 days of 5, and stock-out days are higher than in the fixed lead time run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add an order-up-to policy checked every so many days, and a min-max policy, selectable per place and item in a policy file. | A generated policy file mixing the three policies across 100 place and item pairs loads, and the order log shows each pair ordering by its own rule. |
| Whenever orders pile up while earlier orders are still on the way | Show the stock position including on-order quantities for a troubled item day by day, and fix any double ordering. | The day-by-day table for a troubled item shows stock, on-order and position, and after the fix no order is placed while position is above the reorder point. |
| With several policies working | Respect pack sizes, minimum order quantities and a maximum per order, and report how often each rule changed an order. | Every order quantity in the log is a whole number of packs between the minimum and maximum, and the report counts how often each rule changed an order. |
| Unless reorder points are to stay hand-set | Work out reorder points and safety stock from demand during lead time and a target service level, and print the settings for 20 items with the working shown. | Settings for 20 items are printed with average demand, lead time, spread and service factor shown, and one item's figures match a hand-worked sum. |
| Now that lead times vary | Let suppliers ship only part of an order and send the rest later, and track each order line through ordered, shipped, received and outstanding. | For orders shipped in two parts the line status table shows ordered equals shipped plus outstanding on every day, and all lines end fully received. |
| Following correct part shipments | Add working calendars, with no deliveries on closed days and holiday weeks per supplier, and show an order placed before a holiday arriving on the right day. | An order placed two days before a generated holiday week arrives on the first open day after it, and no receipts are dated on closed days. |

### S4 — One kind of stocking point for every place (refactor)

**Turn-1 intent:** The day-by-day loop has grown awkward: shops, warehouses and suppliers are handled by separate branches, ordering and receiving are tangled into the calendar step, and suppliers are treated as bottomless through special cases. Next I want warehouses to hold stock and reorder under their own policies, which this layout would make hard. Tidy it so every place is the same kind of stocking point, with a policy, a ledger and lanes in and out, and the day is a clear sequence of named steps. Behaviour must not change: the whole test suite passes and saved runs come out identical. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated set of 30 saved runs with different seeds, policies, lead time spreads, working calendars and part shipments, each with its ledger file, order log and printed report stored before the tidy-up.

**Hidden checks:** All 30 saved runs give byte-identical ledger files, order logs and reports before and after, the full test suite passes, and the organisation notes list the steps of a day in order and what a stocking point holds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 30 saved runs match exactly | Prove the new layout: in a test, build a small network where a warehouse is an ordinary stocking point with zero stock and an order-through policy, using only the pieces in the notes, and show it reproduces the old pass-through ledger. | The test network's ledger is byte-identical to the stored pass-through run, and the reply shows the test needed no change to the day loop. |
| With places unified | The three policies and the pack size, minimum and maximum rules are one long chain of branches. Make each policy a small self-contained piece that answers one question, what to order given the stock position, with the order rules applied in one place afterwards. | Order logs for the 30 saved runs are unchanged, a throwaway fourth policy is added in a test by one new piece and one registration line, and it is removed again afterwards. |
| Next, for the file readers | The network file, the table files, promotions, demand history and the policy file are each read by their own code with their own style of error. Put them on one shared table reader that checks columns and reports the file, line and value the same way everywhere. | Every planted-mistake test from earlier sessions still names the same line, messages now share one layout shown in the reply, and loaded data for the 30 runs is identical. |
| Where open orders are tracked in more than one structure | On-order totals, order lines and shipments in transit are kept in separate lists that have to be updated together. Replace them with one order book from which on-order and in-transit figures are always worked out. | The day-by-day stock, on-order and position table for the troubled item is identical before and after, and a test confirms on-order equals the sum of open order book lines on every day. |
| Should saving and reopening still list every field by hand | Let each piece of state describe its own saved form, add a format number to the file, and keep files saved before the tidy-up opening correctly. | A state file saved before the tidy-up reopens and finishes its run with a ledger byte-identical to the stored one, and the 60-day save-and-resume test still matches an uninterrupted run. |
| Before moving on, provided nothing in the results has changed | Tidy the tests: many build the same small networks by hand. Give them shared builders and one helper that runs and compares with a stored ledger checksum, drop tests that duplicate each other, and report the test count and suite time before and after. | The reply lists test counts and suite time before and after, each removed test is named beside the one that covers the same thing, and the full suite passes. |

### S5 — Multi-level stocking and shortages (add)

**Turn-1 intent:** Warehouses are just pass-through so far, and when a shop runs out the sale just vanishes. Make warehouses hold stock, reorder from suppliers under their own policies and serve shop orders from what they have, and model what really happens in a shortage: some customers wait and some leave. Report stock at each level over a year, and waiting orders, lost sales and fill rate per item.

**Fixtures:** The sample network with opening stock at the 4 warehouses, a warehouse order-up-to policy, one year of seeded demand, 100 items given low stock and a setting that 60 percent of unserved customers wait and 40 percent leave.

**Hidden checks:** The report prints average stock at supplier, warehouse and shop level with warehouse stock non-zero through the year, no shop order ships more than the warehouse held, and for every item demand equals sales plus lost sales plus orders still waiting.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | When a warehouse cannot fill all shop orders, share out what it has by a rule I choose: first come, in proportion to need, or by shop priority. | In a generated shortage week the shipped quantities are printed under each of the three sharing rules, each summing to the available stock and differing in the expected way. |
| Should warehouse orders swing far more than shop sales | Measure how much order swings grow at each level compared with customer demand, and report it per item family. | The ratio of order spread to customer demand spread is printed per level and item family, with the warehouse ratio above the shop ratio. |
| Where stock sits in the wrong place | Add sideways transfers between shops or warehouses in the same region when one is short and another is long, with a transfer cost and a count of moves. | The run counts sideways transfers and their cost, each transfer goes from a place over its target to one under it in the same region, and total stock is unchanged by a transfer. |
| With lost sales and waiting orders adding up | Add substitute items, so a customer offered a near match accepts it with a set chance, read from a substitutions file, and report the sales moved onto substitutes. | A generated substitutions file of 80 pairs loads, the report counts sales moved onto substitutes, and the accepted share is within 3 points of the set chance. |
| As soon as substitution works | Fill waiting orders in a fair order when stock arrives, with an age limit after which the customer gives up, and report waiting times. | Waiting orders are filled oldest first when stock arrives, orders older than the age limit are counted as given up, and average and longest waits are printed. |
| Now that waiting orders are filled fairly | Add shelf life, with stock expiring by age, oldest issued first, and report write-offs per item alongside shortages. | Write-offs per item are printed, the issue log always takes the oldest batch first, and no unit older than its shelf life is ever sold. |

### S6 — Hardening the bookkeeping (reliability)

**Turn-1 intent:** Small bookkeeping slips ruin every result, so before I put costs on anything I want a hardening round. Go looking for faults yourself: add a daily audit that checks, for every place and item, that stock on hand plus in transit equals opening stock plus receipts minus sales and write-offs, that on-order totals equal the open order lines, and that nothing is counted twice or goes negative. Run it across many seeds and settings, fix what it finds, each with a test that would have caught it, and tell me what you found.

**Fixtures:** 200 generated one-year runs of the sample network with seeds 1 to 200 and settings drawn from the seed: mixed policies, varying lead times, part shipments, calendars, sharing rules, substitutes, waiting orders and shelf life.

**Hidden checks:** The audit reports zero breaks across all 200 runs after the fixes, exits non-zero naming the place, item and day when one ledger entry is altered on purpose, and the reply lists each fault found with the name of its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the audit comes back clean on all 200 runs | Check the simulator against an independent way of working out the same answer: write a deliberately simple one-shop, one-item calculator in a separate file that shares no code with the main loop, and compare the two on 1,000 seeded small cases. Fix every difference. | The comparison over 1,000 seeded small cases reports zero differences in daily stock, orders and lost sales, and prints the seed of any case that fails. |
| With the simple calculator agreeing | Go through every way each input file can be malformed: the network and table files, the policy file, promotions, demand history and substitutions. Missing columns, text where a number belongs, repeated rows, an item as its own substitute, a maximum below a minimum, a file cut off halfway. Each gives a clear message with the file and line and no run starts. | A generated folder of at least 80 damaged input files each produces a message naming the file, line and fault with a non-zero exit, and none crashes or starts a run. |
| For the awkward timings | Try the cases that sit on a boundary: orders that overtake earlier ones, a receipt due on a closed day, a lead time of zero, a lead time longer than the run, a year with no demand at all, demand on the last day, a shelf life of one day. Report how often orders cross and fix anything that mis-states receipts or on-order totals. | A test for each boundary case passes the daily audit, the report counts orders that crossed, and on-order totals equal the sum of open order lines on every day of each run. |
| Whenever a save is interrupted | Cut the state file off at many different points while it is being written and make sure the previous good file is never lost and a damaged file is refused with a clear message. Then resume a run from every tenth day and compare with the uninterrupted run. | Saves stopped at 50 different points each leave the earlier state file byte-identical, a damaged file is refused by name, and resuming from every tenth day of a 360-day run gives ledgers byte-identical to the uninterrupted one. |
| Should a much larger network be loaded | Run 5,000 items across 400 shops for three years and look for anything that breaks at size: totals that lose pennies through rounding, memory that grows without bound, reports that take minutes to add up. Fix what you find and state the limits. | The large run finishes with the audit clean, total stock value added up two different ways agrees exactly, and peak memory and run time are printed with the stated limits. |
| Before moving on, provided results still repeat exactly | Make sure nothing depends on accident: the same seed must give the same ledger when the rows of every input file are shuffled, when the program is started twice, and when items are renamed. Find any place where ordering leaks in and fix it. | Runs with shuffled input rows and from two separate starts give byte-identical ledger files, and a renamed-items run gives the same totals per place. |

### S7 — Cost and service measures with comparison reports (add)

**Turn-1 intent:** I need to put numbers on a run and hand results to my manager. Report holding cost, ordering cost, transport cost, shortage cost and write-offs, together with fill rate and the share of days in stock, for each place and item and in total. Then produce a plain-text report comparing several named runs side by side on cost, service and stock, with the differences from the first run.

**Fixtures:** Four saved one-year result sets from named runs of the sample network under different policies, with set unit holding, ordering, transport and shortage cost rates.

**Hidden checks:** Each run's report prints the five cost lines, fill rate and in-stock share per place and item and in total with the per-place figures summing to the totals, and the comparison report has one column per run with cost, fill rate and average stock and the differences from the first run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Show the totals tie back exactly to the stock ledger and order records, with a check that fails loudly if they drift apart. | The tie-out check passes on a clean run and exits non-zero naming the measure when one ledger entry is altered on purpose. |
| Since one seed can give a lucky or unlucky year | Run 50 seeds, and report the average and the range for each measure, with enough detail to say whether two policies really differ. | Average, lowest and highest value of each measure over 50 seeds are printed, and a two-policy comparison states whether the gap exceeds the seed-to-seed spread. |
| In case the first weeks distort the averages | Add a warm-up period that is run but not counted, and show the effect on fill rate for three warm-up lengths. | Fill rate is printed for warm-up lengths of 0, 30 and 90 days, and the counted period excludes exactly those days. |
| With the side-by-side report in place | Add an exceptions section listing the 20 worst items and places in each run with the main reason for each. | The exceptions section lists exactly 20 items and places per run, ordered by lost sales, each with a stated main reason. |
| Where the report is hard to trace back | Stamp every report with the network file, policy file, scenario, seeds and a fingerprint of each input, and refuse to compare runs made on different networks unless I say so. | Every report carries file names, seeds and input fingerprints, and comparing runs from two different network files is refused unless the override option is given. |
| Now that reports are traceable | Describe a whole study in one study file, with the runs, seeds and comparisons, and run it end to end with one command, skipping runs whose saved results are still current. | A generated study file with 6 runs executes with one command, and a second invocation reports all 6 runs skipped as current. |

### S8 — Speed pass before the policy search (optimise)

**Turn-1 intent:** The policy search I want next will need thousands of simulated years, so speed matters now. Measure first: time a three-year run of 2,000 items across 200 shops, report days simulated per second and where the time and memory go, then make the slowest part faster and show the before and after numbers with the ledger checksum for the same seed unchanged.

**Fixtures:** A generated network of 2,000 items across 200 shops with varying lead times, multi-level stocking, substitutes and shelf life, run for three years on seed 11, with its ledger checksum and cost report stored before any change.

**Hidden checks:** The reply shows where the time went before the change, days simulated per second before and after with the after figure higher, and the ledger checksum and cost report identical to the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before and after numbers are in | Take the next slowest spot, which I expect is working out the measures by rescanning the whole ledger. Keep running totals as entries are written instead, and show the tie-out check still passes. | Time to produce the cost and service report is printed before and after, the report is byte-identical, and the tie-out against the ledger passes. |
| With reporting no longer the slow part | Measure peak memory on the same run, say what holds the most, and shrink how ledger entries and order lines are stored without losing any of them. | Peak memory before and after is printed with the largest users named, the after figure is lower, and the ledger file written at the end is byte-identical. |
| Should demand generation show up in the timings | Speed up demand generation for slow sellers, where most days are zero, without changing a single generated number for the same seed. | Demand generation time for 2,000 items over three years is printed before and after, and the generated demand file is byte-identical. |
| For many seeds at once | Run seeds side by side on several processor cores with results identical to one-by-one runs, and report the times for 50 seeds. | The side-by-side run of 50 seeds gives a results file byte-identical to the one-by-one run, with both times printed. |
| Now that seeds run side by side | Do the same for a whole study: run its simulations side by side, report the time for a 12-run study over three years with 500 items, and keep the report identical to the one-by-one result. | The time for a 12-run, three-year, 500-item study is printed, and the side-by-side report is byte-identical to the one-by-one report. |
| Before the search work starts, provided checksums still match | Keep the gains: add a timing command that runs three fixed cases, records days per second in a history file and flags any case more than 15 percent slower than its last record. | The history file gains one line per case per run, and a case slowed on purpose by more than 15 percent is flagged while the others are not. |

### S9 — Policy optimisation (add)

**Turn-1 intent:** I want the tool to suggest settings. For one item at one shop, search for the reorder point and order quantity with the lowest total cost that still meets a 97 percent fill rate, and show the search path.

**Fixtures:** One generated item at one shop with average daily demand of 12, a 5-day varying lead time and set cost rates, compared over 20 fixed seeds.

**Hidden checks:** The search path prints each candidate reorder point and quantity with its cost and fill rate, and the final choice has the lowest cost among those at or above 97 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a search path that ends on the cheapest valid choice | Do the same for all 500 items across the network with a sensible search rather than trying everything, and report cost before and after and the time taken. | The network search over 500 items prints total cost before and after and the time taken, the after cost is lower, and far fewer candidates are tried than a full grid would need. |
| Whenever the search chases random noise | Compare candidates on the same seeds, and stop only when the improvement is larger than the run-to-run spread. | Candidate comparisons list the same seeds for both sides, and the log shows the search stopping when the gain falls under the printed run-to-run spread. |
| As soon as the network search works | Add an overall limit, such as total stock value or warehouse space, and find the best settings within it, reporting which items gave up stock. | With a total stock value limit set, the resulting settings keep average stock value under the limit and the report lists the items that gave up stock. |
| For items that cannot reach the target | List them with the reason, such as lead time too variable or minimum order too large, rather than failing the whole search. | Items that cannot reach the target are listed with a reason each, and the search still completes for the rest. |
| Having kept within the overall limit | Set different service targets by item class and find the mix of targets that gives the best overall fill rate for a fixed budget. | A table shows the service target chosen for each item class, the overall fill rate, and total spend at or under the fixed budget. |
| Should the search results need keeping | Save the suggested policy file with a record of the seeds, settings and scores, reopen it, and confirm a fresh run reproduces the reported numbers. | The saved policy file reopens with its seeds and scores, and a fresh run from it prints cost and fill rate equal to the recorded numbers. |

### S10 — Disruption scenarios (add)

**Turn-1 intent:** I need to stress the chain. Describe disruptions in a scenario file, such as a supplier shut for three weeks, a lane closed or a demand surge in one region, and report the damage against the undisturbed run.

**Fixtures:** The sample network plus a generated scenario file with a 21-day supplier shutdown, one closed lane and a 50 percent demand surge in one region.

**Hidden checks:** The report prints fill rate, lost sales and cost for the disturbed and undisturbed runs on the same seed, and the two runs' ledgers are identical up to the first disruption day.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add recovery measures: days until service is back to normal, the deepest stock-out, and the extra cost, per scenario. | Each scenario's line shows days until fill rate is back within 1 point of normal, the deepest stock-out and the extra cost. |
| When a single supplier outage empties everything | Add a second-source rule so places switch to a backup supplier with a longer lead time and higher cost, and report how much of the damage it removes. | With the second-source rule on, the order log shows orders moved to the backup during the outage, and the report gives the share of lost sales removed. |
| With backup sources working | Add random disruptions with a chance per month and a length range, run 200 seeds, and report how bad the worst tenth of years is. | A 200-seed run prints the average and the mean of the worst 20 years for cost and fill rate, and repeats exactly with the same seeds. |
| Where scenarios overlap | Handle two disruptions at once on the same lane or place correctly, and reject a scenario file with impossible dates or unknown places with clear messages. | Two overlapping disruptions on one lane close it for the union of their dates, and scenario files with an end before the start or an unknown place are refused with line numbers. |
| Following repeatable random disruptions | Add a capacity cut rather than a full stop, such as a warehouse at half throughput, with orders queuing and the queue length reported. | With a warehouse at half throughput the daily queue length is printed, shipped volume never exceeds the cut limit, and the queue empties after the cut ends. |
| Assuming I want to compare protections | Test extra safety stock against a backup supplier against urgent deliveries under the same disruptions, and report cost and service for each. | A table gives cost and fill rate for the three protections under the same disruptions and seeds. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
