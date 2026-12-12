# supply-chain-inventory-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated network file with 3 suppliers, 4 warehouses, 40 shops, 500 items and one supply lane into every warehouse and shop. |
| 2 | The sample network of 40 shops and 500 items with a set average daily demand per item and seed 1. |
| 3 | The sample network with a policy of reorder point 20 and order quantity 50 on every shop item, a fixed 3-day lead time and one year of generated demand. |
| 4 | The sample network with lane lead times averaging 5 days with a spread of 2 days, seed 7, and the reorder policy from the previous session. |
| 5 | The sample network with opening stock at the 4 warehouses, a warehouse order-up-to policy and one year of seeded demand. |
| 6 | The sample network with 100 items given low stock and a setting that 60 percent of unserved customers wait and 40 percent leave. |
| 7 | A finished one-year run of the sample network with set unit holding, ordering, transport and shortage cost rates. |
| 8 | One generated item at one shop with average daily demand of 12, a 5-day varying lead time and set cost rates, compared over 20 fixed seeds. |
| 9 | The sample network plus a generated scenario file with a 21-day supplier shutdown, one closed lane and a 50 percent demand surge in one region. |
| 10 | Four saved result sets from named runs of the sample network, each with 20 seeds. |
