# supply-chain-inventory-simulator — Supply chain inventory simulator

## Persona

Supply planner who tests each change on realistic networks and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a supply planner and I need a simulator I can trust for deciding how much stock to hold and when to reorder across suppliers, warehouses and shops. The hard parts are the real ones: demand that is lumpy and seasonal, lead times that slip, orders that arrive in part, stock that sits at the wrong level of the chain, and shortages that push customers onto substitute items. Small bookkeeping slips, such as counting stock on order twice, ruin every result. The product needs a supply network and item model, demand generation, reorder policies, lead times and delays, multi-level stocking, shortage and substitution handling, cost and service measures, a policy search, disruption scenarios and comparison reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Network and item model** (add) | I want to describe my supply network in a file: suppliers, warehouses, shops, the lanes between them and the items each one stocks. Generate a sample with 3 suppliers, 4 warehouses, 40 shops and 500 items, load it, and print a summary. | The printed summary shows 3 suppliers, 4 warehouses, 40 shops, 500 items and the lane count, each matching the generator's totals. | A generated network file with 3 suppliers, 4 warehouses, 40 shops, 500 items and one supply lane into every warehouse and shop. | See S1 | None new |
| 2 | **Demand generation** (add) | I need customers. Generate daily demand at each shop for each item from a seed, with a steady average first, and report the totals over a year for a few items. | Yearly totals for five items are printed and each is within 3 percent of 365 times its average across the 40 shops, and the same seed gives the same file twice. | The sample network of 40 shops and 500 items with a set average daily demand per item and seed 1. | See S2 | None new |
| 3 | **Reorder policies** (add) | Shops need to reorder by themselves. Add a reorder-point policy where a fixed quantity is ordered whenever stock plus stock on order drops to a set level, and run one year for the sample network with orders and stock-outs reported. | The run prints orders placed and stock-out days per shop, every order is for exactly 50 units, and no order is placed while stock plus on-order is above 20. | The sample network with a policy of reorder point 20 and order quantity 50 on every shop item, a fixed 3-day lead time and one year of generated demand. | See S3 | None new |
| 4 | **Lead times and delays** (add) | Deliveries currently arrive exactly on time. Give every lane a lead time that varies from a seed, and report the spread of actual lead times and the effect on stock-outs over a year. | The report prints lowest, average and highest actual lead time per lane, with the average within 0.3 days of 5, and stock-out days are higher than in the fixed lead time run. | The sample network with lane lead times averaging 5 days with a spread of 2 days, seed 7, and the reorder policy from the previous session. | See S4 | None new |
| 5 | **Multi-level stocking** (add) | Warehouses are just pass-through so far. Make warehouses hold stock, reorder from suppliers under their own policies, and serve shop orders from what they have, then report stock at each level over a year. | The report prints average stock at supplier, warehouse and shop level, warehouse stock is non-zero through the year, and no shop order ships more than the warehouse held. | The sample network with opening stock at the 4 warehouses, a warehouse order-up-to policy and one year of seeded demand. | See S5 | None new |
| 6 | **Shortages and substitutions** (add) | When a shop runs out, the sale just vanishes. Model what really happens: some customers wait, some leave, and report waiting orders, lost sales and fill rate per item. | The report prints waiting orders, lost sales and fill rate per item, and for every item demand equals sales plus lost sales plus orders still waiting. | The sample network with 100 items given low stock and a setting that 60 percent of unserved customers wait and 40 percent leave. | See S6 | None new |
| 7 | **Cost and service measures** (add) | I need to put numbers on a run. Report holding cost, ordering cost, transport cost, shortage cost and write-offs, together with fill rate and the share of days in stock, for each place and item and in total. | The report prints the five cost lines, fill rate and in-stock share per place and item and in total, and the per-place figures sum to the totals. | A finished one-year run of the sample network with set unit holding, ordering, transport and shortage cost rates. | See S7 | None new |
| 8 | **Policy optimisation** (add) | I want the tool to suggest settings. For one item at one shop, search for the reorder point and order quantity with the lowest total cost that still meets a 97 percent fill rate, and show the search path. | The search path prints each candidate reorder point and quantity with its cost and fill rate, and the final choice has the lowest cost among those at or above 97 percent. | One generated item at one shop with average daily demand of 12, a 5-day varying lead time and set cost rates, compared over 20 fixed seeds. | See S8 | None new |
| 9 | **Disruption scenarios** (add) | I need to stress the chain. Describe disruptions in a scenario file, such as a supplier shut for three weeks, a lane closed or a demand surge in one region, and report the damage against the undisturbed run. | The report prints fill rate, lost sales and cost for the disturbed and undisturbed runs on the same seed, and the two runs' ledgers are identical up to the first disruption day. | The sample network plus a generated scenario file with a 21-day supplier shutdown, one closed lane and a 50 percent demand surge in one region. | See S9 | None new |
| 10 | **Comparison reports** (add) | I need to hand results to my manager. Produce a plain-text report comparing several named runs side by side on cost, service and stock, with the differences and whether they exceed the run-to-run spread. | The plain-text report has one column per run with cost, fill rate and average stock, the differences from the first run, and a mark showing whether each exceeds the seed-to-seed spread. | Four saved result sets from named runs of the sample network, each with 20 seeds. | See S10 | None new |

## Session plans

### S1 — Network and item model (add)

**Turn-1 intent:** I want to describe my supply network in a file: suppliers, warehouses, shops, the lanes between them and the items each one stocks. Generate a sample with 3 suppliers, 4 warehouses, 40 shops and 500 items, load it, and print a summary.

**Fixtures:** A generated network file with 3 suppliers, 4 warehouses, 40 shops, 500 items and one supply lane into every warehouse and shop.

**Hidden checks:** The printed summary shows 3 suppliers, 4 warehouses, 40 shops, 500 items and the lane count, each matching the generator's totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the network for mistakes, such as a shop with no source, a lane to a missing place, a loop in the supply lanes or an item stocked nowhere, and list each problem with its line in the file. | A copy of the file with one of each mistake planted lists four problems with the correct line numbers, and the clean file lists none. |
| If loading the sample is slow or the file is awkward | Split the description into separate table files for places, lanes, items and stocking, and load 2,000 items across 200 shops with the time reported. | Four table files for 2,000 items and 200 shops load with the time printed, and the summary counts match the row counts of the files. |
| Once the network loads cleanly | Add item details that matter later: unit cost, pack size, minimum order quantity, shelf life and volume, with checks for nonsense values. | Items load with cost, pack size, minimum order, shelf life and volume shown in a dump, and five planted nonsense values are each rejected by name. |
| Once item details are in | Add opening stock per place and item, and a stock ledger where every movement is a dated entry and the balance always equals the sum of entries. | After a set of generated movements, a test confirms each place and item balance equals opening stock plus the sum of its ledger entries. |
| If the ledger balances | Step the calendar day by day with shipments moving along lanes by hand-entered orders, and show stock leaving one place and arriving at another on the right day. | A hand-entered order on a 3-day lane shows stock leaving the source on day 1 and arriving on day 4 in the ledger, with total stock unchanged in between. |
| If the state should survive a restart | Save the whole state at any day to a file and reopen it, and prove a run that is saved and resumed matches an uninterrupted run exactly. | A 60-day run saved at day 30 and resumed produces a ledger file byte-identical to an uninterrupted 60-day run. |

### S2 — Demand generation (add)

**Turn-1 intent:** I need customers. Generate daily demand at each shop for each item from a seed, with a steady average first, and report the totals over a year for a few items.

**Fixtures:** The sample network of 40 shops and 500 items with a set average daily demand per item and seed 1.

**Hidden checks:** Yearly totals for five items are printed and each is within 3 percent of 365 times its average across the 40 shops, and the same seed gives the same file twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add weekly and yearly seasonal patterns and a growth trend per item, and report the measured weekday and monthly averages against what I asked for. | Measured weekday and monthly averages for a test item are printed beside the requested pattern and agree within 5 percent, and yearly growth matches the trend. |
| If slow-selling items look too smooth | Generate lumpy demand for slow sellers, with many zero days and occasional bulk purchases, and report the share of zero days and the spread. | For 50 slow sellers the report gives a share of zero days above 70 percent and a spread well above that of steady demand with the same average. |
| Once seasonal demand works | Add promotions with a start date, end date and uplift, including the dip afterwards, read from a promotions file. | A generated promotions file of 10 promotions loads, and measured demand in each promotion window shows the uplift and a dip in the following week. |
| If demand between related items should move together | Let items in a family share part of their random movement, and report the measured link between two items against the setting. | The measured link between two items in one family is printed beside the setting and is within 0.05 of it over a 3-year run. |
| Once demand patterns are in | Read real-looking demand history from a table file instead of generating it, with errors for missing days, negative values and unknown items. | A generated history table for 20 items over one year loads, and files with a missing day, a negative value and an unknown item are each refused with the row named. |
| If I want to plan from history | Add simple forecasts, such as a moving average and a smoothed average with season, and report forecast error per item over a held-back period. | Forecast error per item over the last 8 held-back weeks is printed for both methods, and on seasonal items the seasonal method's error is lower. |

### S3 — Reorder policies (add)

**Turn-1 intent:** Shops need to reorder by themselves. Add a reorder-point policy where a fixed quantity is ordered whenever stock plus stock on order drops to a set level, and run one year for the sample network with orders and stock-outs reported.

**Fixtures:** The sample network with a policy of reorder point 20 and order quantity 50 on every shop item, a fixed 3-day lead time and one year of generated demand.

**Hidden checks:** The run prints orders placed and stock-out days per shop, every order is for exactly 50 units, and no order is placed while stock plus on-order is above 20.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add an order-up-to policy checked every so many days, and a min-max policy, selectable per place and item in a policy file. | A generated policy file mixing the three policies across 100 place and item pairs loads, and the order log shows each pair ordering by its own rule. |
| If orders pile up while earlier orders are still on the way | Show the stock position including on-order quantities for a troubled item day by day, and fix any double ordering. | The day-by-day table for a troubled item shows stock, on-order and position, and after the fix no order is placed while position is above the reorder point. |
| Once several policies work | Respect pack sizes, minimum order quantities and a maximum per order, and report how often each rule changed an order. | Every order quantity in the log is a whole number of packs between the minimum and maximum, and the report counts how often each rule changed an order. |
| If policies are set by hand | Work out reorder points and safety stock from demand during lead time and a target service level, and print the settings for 20 items with the working shown. | Settings for 20 items are printed with average demand, lead time, spread and service factor shown, and one item's figures match a hand-worked sum. |
| Once settings can be worked out | Combine orders from one shop to one source on fixed delivery days with a truck volume limit, and report how full the trucks run. | The truck report lists each delivery day's load as a share of the volume limit, never above 100 percent, and deliveries occur only on the fixed days. |
| If a policy file has a mistake | Explain unknown policy names, missing settings and settings that make no sense, such as a maximum below the minimum, with the line each came from. | A generated policy file with five planted mistakes produces five messages with the correct line numbers and no run starts. |

### S4 — Lead times and delays (add)

**Turn-1 intent:** Deliveries currently arrive exactly on time. Give every lane a lead time that varies from a seed, and report the spread of actual lead times and the effect on stock-outs over a year.

**Fixtures:** The sample network with lane lead times averaging 5 days with a spread of 2 days, seed 7, and the reorder policy from the previous session.

**Hidden checks:** The report prints lowest, average and highest actual lead time per lane, with the average within 0.3 days of 5, and stock-out days are higher than in the fixed lead time run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let suppliers ship only part of an order and send the rest later, and track each order line through ordered, shipped, received and outstanding. | For orders shipped in two parts the line status table shows ordered equals shipped plus outstanding on every day, and all lines end fully received. |
| If late orders overtake earlier ones | Report how often orders cross, and make sure receipts and the on-order total stay correct when they do. | The report counts orders that crossed, and a test confirms on-order totals equal the sum of open order lines on every day of the year. |
| Once part shipments work | Add working calendars, with no deliveries on closed days and holiday weeks per supplier, and show an order placed before a holiday arriving on the right day. | An order placed two days before a generated holiday week arrives on the first open day after it, and no receipts are dated on closed days. |
| If lead times are assumed fixed in the policy sums | Measure actual lead time per lane from the run and feed the average and spread back into the safety stock sums, with the before and after settings shown. | Measured average and spread per lane are printed, and safety stock settings before and after are listed with higher values on the more variable lanes. |
| Once lead time spread is handled | Add an urgent delivery option at extra cost that a place may use when stock is about to run out, with rules for when it triggers and a count of uses. | The run counts urgent deliveries used, each is logged with the stock level that triggered it, and stock-out days fall against the run without the option. |
| If a year with 500 items and 40 shops is slow | Report days simulated per second, find the slow part, and speed it up without changing the results for the same seed. | Days simulated per second is printed before and after the speed-up, and the ledger checksum for the same seed is unchanged. |

### S5 — Multi-level stocking (add)

**Turn-1 intent:** Warehouses are just pass-through so far. Make warehouses hold stock, reorder from suppliers under their own policies, and serve shop orders from what they have, then report stock at each level over a year.

**Fixtures:** The sample network with opening stock at the 4 warehouses, a warehouse order-up-to policy and one year of seeded demand.

**Hidden checks:** The report prints average stock at supplier, warehouse and shop level, warehouse stock is non-zero through the year, and no shop order ships more than the warehouse held.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When a warehouse cannot fill all shop orders, share out what it has by a rule I choose: first come, in proportion to need, or by shop priority. | In a generated shortage week the shipped quantities are printed under each of the three sharing rules, each summing to the available stock and differing in the expected way. |
| If warehouse orders swing far more than shop sales | Measure how much order swings grow at each level compared with customer demand, and report it per item family. | The ratio of order spread to customer demand spread is printed per level and item family, with the warehouse ratio above the shop ratio. |
| Once sharing rules work | Let warehouses plan from the total stock below them plus their own, rather than only their own shelf, and compare the swing measure and stock-outs. | The swing measure and stock-out days are printed for both planning methods, and the swing measure is lower when planning from total stock below. |
| If stock sits in the wrong place | Add sideways transfers between shops or warehouses in the same region when one is short and another is long, with a transfer cost and a count of moves. | The run counts sideways transfers and their cost, each transfer goes from a place over its target to one under it in the same region, and total stock is unchanged by a transfer. |
| Once transfers work | Add a central store feeding the warehouses, making three levels, and show totals for the whole chain add up at every day's close. | With the central store added, a daily check shows stock on hand plus in transit across all three levels equals opening stock plus receipts minus sales, on all 365 days. |
| If I need to decide where to hold safety stock | Run the same year with safety stock held mostly at shops, mostly at warehouses, and split, and report service and total stock for each. | A table lists fill rate and total stock for the three placements of safety stock under the same seed. |

### S6 — Shortages and substitutions (add)

**Turn-1 intent:** When a shop runs out, the sale just vanishes. Model what really happens: some customers wait, some leave, and report waiting orders, lost sales and fill rate per item.

**Fixtures:** The sample network with 100 items given low stock and a setting that 60 percent of unserved customers wait and 40 percent leave.

**Hidden checks:** The report prints waiting orders, lost sales and fill rate per item, and for every item demand equals sales plus lost sales plus orders still waiting.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add substitute items, so a customer offered a near match accepts it with a set chance, read from a substitutions file, and report the sales moved onto substitutes. | A generated substitutions file of 80 pairs loads, the report counts sales moved onto substitutes, and the accepted share is within 3 points of the set chance. |
| If substitutes run out in turn | Follow chains of substitutes up to a limit, catch loops in the file, and report the knock-on stock-outs. | With chains limited to 3 steps the report lists knock-on stock-outs, no sale goes beyond 3 steps, and a file with a loop is refused with the loop's items named. |
| Once substitution works | Fill waiting orders in a fair order when stock arrives, with an age limit after which the customer gives up, and report waiting times. | Waiting orders are filled oldest first when stock arrives, orders older than the age limit are counted as given up, and average and longest waits are printed. |
| If measured demand is distorted by lost sales | Keep separate records of true demand, sales and unmet demand, and base forecasts on estimated true demand rather than sales. | True demand, sales and unmet demand are written as separate columns that add up, and forecasts built on estimated true demand come out higher than those built on sales for short items. |
| Once true demand is tracked | Add shelf life, with stock expiring by age, oldest issued first, and report write-offs per item alongside shortages. | Write-offs per item are printed, the issue log always takes the oldest batch first, and no unit older than its shelf life is ever sold. |
| If a substitution file has a mistake | Explain unknown items, an item listed as its own substitute and chances outside zero to one, with line numbers. | A generated file with the three kinds of mistake gives three messages with the correct line numbers. |

### S7 — Cost and service measures (add)

**Turn-1 intent:** I need to put numbers on a run. Report holding cost, ordering cost, transport cost, shortage cost and write-offs, together with fill rate and the share of days in stock, for each place and item and in total.

**Fixtures:** A finished one-year run of the sample network with set unit holding, ordering, transport and shortage cost rates.

**Hidden checks:** The report prints the five cost lines, fill rate and in-stock share per place and item and in total, and the per-place figures sum to the totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the totals tie back exactly to the stock ledger and order records, with a check that fails loudly if they drift apart. | The tie-out check passes on a clean run and exits non-zero naming the measure when one ledger entry is altered on purpose. |
| If one seed gives a lucky or unlucky year | Run 50 seeds, and report the average and the range for each measure, with enough detail to say whether two policies really differ. | Average, lowest and highest value of each measure over 50 seeds are printed, and a two-policy comparison states whether the gap exceeds the seed-to-seed spread. |
| Once measures tie out | Add stock turns, days of cover, average stock value and cash tied up over time, per item family and place. | Stock turns, days of cover, average stock value and a monthly cash-tied-up table are printed per family and place, and turns equals yearly cost of sales divided by average stock value. |
| If the first weeks distort the averages | Add a warm-up period that is run but not counted, and show the effect on fill rate for three warm-up lengths. | Fill rate is printed for warm-up lengths of 0, 30 and 90 days, and the counted period excludes exactly those days. |
| Once warm-up is handled | Rank items by sales value into fast, medium and slow classes and report measures by class, with the item counts in each. | The class report lists item counts for fast, medium and slow that sum to 500, with measures per class. |
| If 50 seeds take too long | Run seeds side by side on several processor cores with results identical to one-by-one runs, and report the times. | The side-by-side run of 50 seeds gives a results file byte-identical to the one-by-one run, with both times printed. |

### S8 — Policy optimisation (add)

**Turn-1 intent:** I want the tool to suggest settings. For one item at one shop, search for the reorder point and order quantity with the lowest total cost that still meets a 97 percent fill rate, and show the search path.

**Fixtures:** One generated item at one shop with average daily demand of 12, a 5-day varying lead time and set cost rates, compared over 20 fixed seeds.

**Hidden checks:** The search path prints each candidate reorder point and quantity with its cost and fill rate, and the final choice has the lowest cost among those at or above 97 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Do the same for all 500 items across the network with a sensible search rather than trying everything, and report cost before and after and the time taken. | The network search over 500 items prints total cost before and after and the time taken, the after cost is lower, and far fewer candidates are tried than a full grid would need. |
| If the search chases random noise | Compare candidates on the same seeds, and stop only when the improvement is larger than the run-to-run spread. | Candidate comparisons list the same seeds for both sides, and the log shows the search stopping when the gain falls under the printed run-to-run spread. |
| Once the network search works | Add an overall limit, such as total stock value or warehouse space, and find the best settings within it, reporting which items gave up stock. | With a total stock value limit set, the resulting settings keep average stock value under the limit and the report lists the items that gave up stock. |
| If some items cannot reach the target | List them with the reason, such as lead time too variable or minimum order too large, rather than failing the whole search. | Items that cannot reach the target are listed with a reason each, and the search still completes for the rest. |
| Once limits are respected | Set different service targets by item class and find the mix of targets that gives the best overall fill rate for a fixed budget. | A table shows the service target chosen for each item class, the overall fill rate, and total spend at or under the fixed budget. |
| If the search results should be kept | Save the suggested policy file with a record of the seeds, settings and scores, reopen it, and confirm a fresh run reproduces the reported numbers. | The saved policy file reopens with its seeds and scores, and a fresh run from it prints cost and fill rate equal to the recorded numbers. |

### S9 — Disruption scenarios (add)

**Turn-1 intent:** I need to stress the chain. Describe disruptions in a scenario file, such as a supplier shut for three weeks, a lane closed or a demand surge in one region, and report the damage against the undisturbed run.

**Fixtures:** The sample network plus a generated scenario file with a 21-day supplier shutdown, one closed lane and a 50 percent demand surge in one region.

**Hidden checks:** The report prints fill rate, lost sales and cost for the disturbed and undisturbed runs on the same seed, and the two runs' ledgers are identical up to the first disruption day.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add recovery measures: days until service is back to normal, the deepest stock-out, and the extra cost, per scenario. | Each scenario's line shows days until fill rate is back within 1 point of normal, the deepest stock-out and the extra cost. |
| If a single supplier outage empties everything | Add a second-source rule so places switch to a backup supplier with a longer lead time and higher cost, and report how much of the damage it removes. | With the second-source rule on, the order log shows orders moved to the backup during the outage, and the report gives the share of lost sales removed. |
| Once backup sources work | Add random disruptions with a chance per month and a length range, run 200 seeds, and report how bad the worst tenth of years is. | A 200-seed run prints the average and the mean of the worst 20 years for cost and fill rate, and repeats exactly with the same seeds. |
| If scenarios overlap | Handle two disruptions at once on the same lane or place correctly, and reject a scenario file with impossible dates or unknown places with clear messages. | Two overlapping disruptions on one lane close it for the union of their dates, and scenario files with an end before the start or an unknown place are refused with line numbers. |
| Once random disruptions run | Add a capacity cut rather than a full stop, such as a warehouse at half throughput, with orders queuing and the queue length reported. | With a warehouse at half throughput the daily queue length is printed, shipped volume never exceeds the cut limit, and the queue empties after the cut ends. |
| If I want to compare protections | Test extra safety stock against a backup supplier against urgent deliveries under the same disruptions, and report cost and service for each. | A table gives cost and fill rate for the three protections under the same disruptions and seeds. |

### S10 — Comparison reports (add)

**Turn-1 intent:** I need to hand results to my manager. Produce a plain-text report comparing several named runs side by side on cost, service and stock, with the differences and whether they exceed the run-to-run spread.

**Fixtures:** Four saved result sets from named runs of the sample network, each with 20 seeds.

**Hidden checks:** The plain-text report has one column per run with cost, fill rate and average stock, the differences from the first run, and a mark showing whether each exceeds the seed-to-seed spread.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write the same comparison as table files, with one row per run, place and item class, ready for charting elsewhere. | Table files are written with one row per run, place and item class, and their totals equal the figures in the text report. |
| Once table files are written | Add an exceptions section listing the 20 worst items and places in each run with the main reason for each. | The exceptions section lists exactly 20 items and places per run, ordered by lost sales, each with a stated main reason. |
| If the report is hard to trace back | Stamp every report with the network file, policy file, scenario, seeds and a fingerprint of each input, and refuse to compare runs made on different networks unless I say so. | Every report carries file names, seeds and input fingerprints, and comparing runs from two different network files is refused unless the override option is given. |
| Once reports are traceable | Describe a whole study in one study file, with the runs, seeds and comparisons, and run it end to end with one command, skipping runs whose saved results are still current. | A generated study file with 6 runs executes with one command, and a second invocation reports all 6 runs skipped as current. |
| If a study file has a mistake | Explain unknown run names, missing files and repeated names with line numbers before any run starts. | A study file with the three kinds of mistake gives messages with line numbers and no run starts. |
| If the full study is slow | Run the study's simulations side by side, report the time for a 12-run study over three years with 500 items, and keep the report identical to the one-by-one result. | The time for a 12-run, three-year, 500-item study is printed, and the side-by-side report is byte-identical to the one-by-one report. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
