# warehouse-inventory-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated starter warehouse of 50 items and 120 locations in 3 zones, with stock placed in 80 of the locations. |
| 2 | Twenty generated expected deliveries from 6 made-up suppliers with 5 to 15 lines each, about 200 lines in all. |
| 3 | A generated dock holding 40 pallets of 25 different items, and a warehouse of 600 locations of which 200 are already partly filled. |
| 4 | Sixty generated customer orders with 1 to 8 lines each over 150 stocked items, with stock set so that 10 orders cannot be fully met. |
| 5 | Generated stock of 80 lot-tracked items in 400 lots with expiry dates spread over the next 12 months, held across 300 locations. |
| 6 | A generated warehouse of 500 stocked locations and a found-quantities file for 100 count tasks, of which 15 differ from the books. |
| 7 | A generated set of 200 pick locations with 40 below a sensible level, reserve stock for 150 of the items, and supplier details with lead time and pack size for each item. |
| 8 | A generated history of 200 shipped orders and 40 returns against them, each return with 1 to 5 units and a reason. |
| 9 | A generated log of 5,000 stock movements over 30 days by 8 users on 300 items, each with time, user, quantity, from, to and reason. |
| 10 | A generated 90 days of activity: 1,500 receipts, 8,000 pick lines, 2,000 shipments and 600 counts across 4 zones. |
