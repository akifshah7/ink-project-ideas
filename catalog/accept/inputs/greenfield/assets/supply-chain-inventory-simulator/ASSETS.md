# supply-chain-inventory-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated network file with 3 suppliers, 4 warehouses, 40 shops, 500 items and one supply lane into every warehouse and shop. |
| 2 | The sample network of 40 shops and 500 items with a set average daily demand per item and seed 1. |
| 3 | The sample network with a policy of reorder point 20 and order quantity 50 on every shop item and one year of generated demand, run once with a fixed 5-day lead time and once with lane lead times averaging 5 days with a spread of 2 days, seed 7. |
| 4 | A generated set of 30 saved runs with different seeds, policies, lead time spreads, working calendars and part shipments, each with its ledger file, order log and printed report stored before the tidy-up. |
| 5 | The sample network with opening stock at the 4 warehouses, a warehouse order-up-to policy, one year of seeded demand, 100 items given low stock and a setting that 60 percent of unserved customers wait and 40 percent leave. |
| 6 | 200 generated one-year runs of the sample network with seeds 1 to 200 and settings drawn from the seed: mixed policies, varying lead times, part shipments, calendars, sharing rules, substitutes, waiting orders and shelf life. |
| 7 | Four saved one-year result sets from named runs of the sample network under different policies, with set unit holding, ordering, transport and shortage cost rates. |
| 8 | A generated network of 2,000 items across 200 shops with varying lead times, multi-level stocking, substitutes and shelf life, run for three years on seed 11, with its ledger checksum and cost report stored before any change. |
| 9 | One generated item at one shop with average daily demand of 12, a 5-day varying lead time and set cost rates, compared over 20 fixed seeds. |
| 10 | The sample network plus a generated scenario file with a 21-day supplier shutdown, one closed lane and a 50 percent demand surge in one region. |
