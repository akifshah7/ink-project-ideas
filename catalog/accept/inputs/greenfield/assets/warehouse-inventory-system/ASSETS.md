# warehouse-inventory-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated starter warehouse of 50 items and 120 locations in 3 zones, with stock placed in 80 of the locations. |
| 2 | Twenty generated expected deliveries from 6 made-up suppliers with 5 to 15 lines each, about 200 lines in all, plus a generated dock holding 40 pallets of 25 different items and a warehouse of 600 locations of which 200 are already partly filled. |
| 3 | Sixty generated customer orders with 1 to 8 lines each over 150 stocked items, with stock set so that 10 orders cannot be fully met. |
| 4 | A saved script of 45 commands run against three generated warehouses (listings by item and location, receipts, holds, putaway suggestions, promises, pick lists, short picks, shipments and cancellations), with every printed output and the saved file recorded before the tidy-up. |
| 5 | Generated stock of 80 lot-tracked items in 400 lots with expiry dates spread over the next 12 months, held across 300 locations. |
| 6 | A generated warehouse of 500 stocked locations with a found-quantities file for 100 count tasks, of which 15 differ from the books, and a history of 200 shipped orders with 40 returns against them, each return with 1 to 5 units and a reason. |
| 7 | A generated set of 70 awkward cases with the expected outcome beside each: import files with missing columns, stray quotes, blank lines and wrong units; scan files with unknown codes; quantities of zero, negative and beyond any location limit; receipts, picks, shipments, cancellations, counts and returns applied twice or out of order; and saved files cut off at ten different points. |
| 8 | A generated set of 200 pick locations with 40 below a sensible level, reserve stock for 150 of the items, and supplier details with lead time and pack size for each item. |
| 9 | A generated 90 days of activity by 8 users on 300 items across 4 zones: 1,500 receipts, 8,000 pick lines, 2,000 shipments and 600 counts, about 15,000 stock movements in all, each with time, user, quantity, from, to and reason. |
| 10 | A generated year of activity from a fixed seed: 2,000 items, 5,000 locations and 500,000 stock movements, plus a saved set of 30 queries and reports whose output was recorded before any change. |
