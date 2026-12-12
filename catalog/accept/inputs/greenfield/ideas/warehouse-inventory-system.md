# warehouse-inventory-system — Warehouse inventory system

## Persona

Stock controller who runs each feature on a generated warehouse with realistic volumes and reports the figures that came back.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am a stock controller for a mid-sized warehouse and I need a terminal system that knows what is where and why. Stock is hard because the same item sits in many locations in different lots, quantities are promised to orders before they are picked, units change between pallet, case and each, and the books must still add up after a count finds a difference. I need items and locations, receiving against expected deliveries, putaway rules, order allocation and picking, lots and expiry, counts and adjustments, replenishment, returns, a complete audit history, and performance and accuracy reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Items and locations** (add) | Set up the basics: items with a code, description, unit and size, and locations named by zone, aisle, bay and level. I want to add them, list them and see stock by item and by location, saved to a file that reopens. | Stock by item and stock by location both total the same number of units, and after saving and reopening the file both listings print identical output. | A generated starter warehouse of 50 items and 120 locations in 3 zones, with stock placed in 80 of the locations. | See S1 | None new |
| 2 | **Receiving** (add) | I need to record deliveries. Let me enter an expected delivery from a supplier with lines, then receive against it and see what is still outstanding. | After receiving part of one delivery, the outstanding list shows each line's ordered, received and remaining quantities and they add up, and stock on hand rises by the received amounts. | Twenty generated expected deliveries from 6 made-up suppliers with 5 to 15 lines each, about 200 lines in all. | See S2 | None new |
| 3 | **Putaway rules** (add) | After receiving, the system should tell me where to put each thing. Suggest a location for stock on the dock using rules I can set. | Every dock pallet gets a printed suggested location that exists, is not full, and follows the default rule, with the rule named beside it. | A generated dock holding 40 pallets of 25 different items, and a warehouse of 600 locations of which 200 are already partly filled. | See S3 | None new |
| 4 | **Orders and picking** (add) | Now customer orders. Enter orders with lines, promise stock to them, and produce pick lists that tell a picker where to go. | Each order shows promised quantities per line, and every pick list line names a location that holds at least the quantity to pick. | Sixty generated customer orders with 1 to 8 lines each over 150 stocked items, with stock set so that 10 orders cannot be fully met. | See S4 | None new |
| 5 | **Lots and expiry** (add) | Many of my items have lot numbers and expiry dates. Track stock by lot and make picking take the earliest expiry first. | Stock by lot sums to stock by item for every item, and a pick for an item held in three lots takes the lot with the earliest expiry date. | Generated stock of 80 lot-tracked items in 400 lots with expiry dates spread over the next 12 months, held across 300 locations. | See S5 | None new |
| 6 | **Stock counts and adjustments** (add) | I need to count stock and correct the books. Create count tasks, let me enter what was found, and post the differences. | After posting, the 15 planted locations show the found quantity, the other 85 are unchanged, and the differences list holds exactly those 15 with signed amounts. | A generated warehouse of 500 stocked locations and a found-quantities file for 100 count tasks, of which 15 differ from the books. | See S6 | None new |
| 7 | **Replenishment** (add) | Pick locations run empty while reserve stock sits up high. Create top-up tasks from reserve to pick locations, and tell me what to reorder from suppliers. | A top-up task list is printed with one task for each of the low pick locations that has reserve stock, each naming a reserve location that holds the quantity, and a reorder list names the items with no reserve. | A generated set of 200 pick locations with 40 below a sensible level, reserve stock for 150 of the items, and supplier details with lead time and pack size for each item. | See S7 | None new |
| 8 | **Returns** (add) | Customers send things back. Record a return against the original order, decide what happens to each unit, and put the books right. | Each return is linked to its order, every returned unit has a recorded decision, and stock in each location changes by the units sent there. | A generated history of 200 shipped orders and 40 returns against them, each return with 1 to 5 units and a reason. | See S8 | None new |
| 9 | **Audit history** (add) | Every change to stock must leave a trace I can show an auditor: who, when, what, from where to where and why. I want to query that history and prove the books agree with it. | A history query by item, by user and by date range returns the planted number of entries with all fields filled, and stock rebuilt from the movements equals the books. | A generated log of 5,000 stock movements over 30 days by 8 users on 300 items, each with time, user, quantity, from, to and reason. | See S9 | None new |
| 10 | **Performance and accuracy reports** (add) | Give me the management reports: how well we receive, pick and ship, how accurate the stock is, and where space is wasted. | Reports for receiving, picking, shipping, stock accuracy and space each print with totals that match counts worked out separately from the generated activity. | A generated 90 days of activity: 1,500 receipts, 8,000 pick lines, 2,000 shipments and 600 counts across 4 zones. | See S10 | None new |

## Session plans

### S1 — Items and locations (add)

**Turn-1 intent:** Set up the basics: items with a code, description, unit and size, and locations named by zone, aisle, bay and level. I want to add them, list them and see stock by item and by location, saved to a file that reopens.

**Fixtures:** A generated starter warehouse of 50 items and 120 locations in 3 zones, with stock placed in 80 of the locations.

**Hidden checks:** Stock by item and stock by location both total the same number of units, and after saving and reopening the file both listings print identical output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Generate a sample warehouse with 2,000 items and 5,000 locations and import both from comma-separated files, reporting every rejected row with its reason. | Importing generated files of 2,000 items and 5,000 locations with 30 planted bad rows loads the good rows and prints 30 rejections, each with row number and reason. |
| If a duplicate item code or location is accepted | Refuse duplicates and bad location names with a message that says which rule was broken. | Adding an item code or location that already exists, or a location name missing a level, is refused with a message naming the broken rule, and the counts do not change. |
| Once import works | Add units of measure per item, such as each, case and pallet with conversion factors, and show stock in any of them without rounding errors. | An item with 12 each per case and 40 cases per pallet shows the same stock in all three units, and converting there and back returns the exact starting number. |
| Once units convert correctly | Give locations a type, a weight limit and a volume limit, and refuse stock that would not fit. | Putting stock that goes over a location's weight or volume limit is refused with the limit and the attempted figure, and stock that fits is accepted. |
| If the saved file reopens correctly | Make saving safe against a cut-off write and add a version mark so an older file is upgraded or clearly refused. | A test cuts the save off halfway and the old file still opens unchanged, and a file with an older version mark is either upgraded with a notice or refused by name. |
| Once limits are enforced | Add a stock move command between locations that checks quantity, capacity and unit, and never lets stock go negative. | A valid move lowers one location and raises the other by the same amount, and moves that are too large, too heavy or in an unknown unit are refused with stock unchanged. |

### S2 — Receiving (add)

**Turn-1 intent:** I need to record deliveries. Let me enter an expected delivery from a supplier with lines, then receive against it and see what is still outstanding.

**Fixtures:** Twenty generated expected deliveries from 6 made-up suppliers with 5 to 15 lines each, about 200 lines in all.

**Hidden checks:** After receiving part of one delivery, the outstanding list shows each line's ordered, received and remaining quantities and they add up, and stock on hand rises by the received amounts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle a short delivery, an over delivery and an item that was not expected at all, each with its own outcome and a tolerance I can set. | A short line, an over-delivered line and an unexpected item each print their own outcome, and changing the tolerance from 5 to 10 percent flips the planted borderline case. |
| If receiving the same line twice doubles the stock without warning | Track received quantity per line and stop anything beyond the tolerance unless I confirm it. | Receiving the same line a second time beyond tolerance is stopped with the received-so-far figure, and goes through only with the confirm option. |
| Once tolerances work | Receive into a dock location first and mark the stock as waiting for putaway, so it cannot be promised to orders yet. | Received stock sits in the dock location flagged as waiting for putaway, and the free-to-promise figure for that item does not rise. |
| Once dock stock is held back | Add a quality hold: a received line can be put on hold, released or rejected, with rejected stock going to a quarantine location. | A held line is left out of free stock, a released line is added back, and a rejected line shows its full quantity in the quarantine location. |
| If receiving in cases against a line ordered in eaches gives wrong numbers | Convert between the units on the delivery and the units received and show both. | Receiving 5 cases against a line ordered as 60 each shows both units on the line and leaves zero outstanding. |
| Once holds work | Import a batch of 300 expected deliveries from a file and receive a day's worth from a scan-style text file, with a summary of differences per supplier. | Loading 300 generated deliveries and a scan file of 1,200 lines prints a per-supplier summary whose short, over and unexpected counts match the planted differences. |

### S3 — Putaway rules (add)

**Turn-1 intent:** After receiving, the system should tell me where to put each thing. Suggest a location for stock on the dock using rules I can set.

**Fixtures:** A generated dock holding 40 pallets of 25 different items, and a warehouse of 600 locations of which 200 are already partly filled.

**Hidden checks:** Every dock pallet gets a printed suggested location that exists, is not full, and follows the default rule, with the rule named beside it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me write rules in a file: by item group, by zone, heavy items low, fast movers near the front, and apply them in order with the first match winning. | With a rules file of five ordered rules, each suggestion names the first rule that matched, and swapping two rules changes the suggestions for the planted items only. |
| If a suggestion ignores the location limits | Respect weight and volume limits, and split a pallet over several locations only when no single one fits. | No suggestion goes over any location's weight or volume limit, and a pallet is split only in the planted case where no single location can take it. |
| Once rules apply in order | Prefer topping up a location that already holds the same item and lot before opening an empty one, and never mix lots in one location unless the rule allows it. | A pallet of an item and lot already stored is sent to that same location while room remains, and no location ends up with two lots unless the rule allows it. |
| If no location fits | Explain which rule or limit excluded each candidate zone rather than just saying none found. | For a pallet planted to fit nowhere, the output lists each candidate zone with the rule or limit that ruled it out. |
| Once explanations work | Produce putaway task lists for a whole dock of several hundred pallets, ordered to shorten the walk, with total distance reported. | The task list for 300 generated pallets covers every pallet once, and the reported walk distance is lower than the distance for the same tasks in dock order. |
| Once task lists work | Let me confirm a task into a different location than suggested, record the override with a reason, and report how often suggestions are overridden. | Confirming three tasks into other locations stores each reason, and the override report shows three overrides out of the tasks confirmed with the right percentage. |

### S4 — Orders and picking (add)

**Turn-1 intent:** Now customer orders. Enter orders with lines, promise stock to them, and produce pick lists that tell a picker where to go.

**Fixtures:** Sixty generated customer orders with 1 to 8 lines each over 150 stocked items, with stock set so that 10 orders cannot be fully met.

**Hidden checks:** Each order shows promised quantities per line, and every pick list line names a location that holds at least the quantity to pick.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep promised stock separate from free stock so two orders can never be promised the same units, and show both figures per item. | For every item, promised plus free equals on hand, and two orders for the last units of one item leave the second one unpromised. |
| If an order with not enough stock is quietly part-promised | Add order rules: ship complete, allow part shipment, or back-order the rest, and say which applied. | The 10 short orders each print which rule applied, ship complete, part shipment or back-order, and the promised quantities follow that rule. |
| Once promises are correct | Order each pick list as a walking route through the aisles and report the distance against the unordered list. | Each pick list prints route distance and unordered distance, and the route figure is never the larger one. |
| Once routes work | Combine many small orders into one batch pick with a sort list per order, and wave-release 500 generated orders by cut-off time and priority. | A batch pick of 20 small orders has one line per item and location with a sort list that splits it back into exact order quantities, and 500 generated orders are released into waves in cut-off and priority order. |
| If a picker finds less than the system says | Record a short pick, re-promise from another location if there is one, and flag the first location for a count. | A recorded short pick re-promises the shortfall from a second location where one exists and adds the first location to the count task list. |
| Once short picks are handled | Add packing and shipping confirmation that takes stock out of the books, and cancellation that releases promises at any stage before shipping. | After ship confirmation on-hand stock falls by the shipped units and the promise is cleared, and cancelling an unshipped order returns its promised units to free stock. |

### S5 — Lots and expiry (add)

**Turn-1 intent:** Many of my items have lot numbers and expiry dates. Track stock by lot and make picking take the earliest expiry first.

**Fixtures:** Generated stock of 80 lot-tracked items in 400 lots with expiry dates spread over the next 12 months, held across 300 locations.

**Hidden checks:** Stock by lot sums to stock by item for every item, and a pick for an item held in three lots takes the lot with the earliest expiry date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Require lot and expiry at receiving for items marked as lot-tracked and refuse a receipt whose remaining life is below a minimum set per item. | A receipt without lot or expiry for a lot-tracked item is refused, and so is one with 20 days of life left against a 30-day minimum, each with the reason shown. |
| If picking takes a later lot while an earlier one is available | Promise by earliest expiry across all locations, and show which lot each pick line uses. | For a planted item with lots in four locations, the pick lines use lots in expiry order across locations and each line prints its lot number. |
| Once earliest-expiry picking works | Add a customer rule for minimum remaining life at shipping, and explain when an order cannot be promised because of it even though stock exists. | An order for a customer needing 90 days of remaining life is not promised from a 60-day lot, and the message says stock exists but fails the life rule. |
| Once customer rules work | Add a lot recall: block a lot everywhere, list where it sits, which open orders it is promised to, and which shipped orders contained it. | After recalling a lot its free stock is zero everywhere, and the recall report lists its locations, the open orders promised from it and the shipped orders that held it, matching the planted counts. |
| If blocked stock is still promised | Take blocked, held and expired stock out of free stock in every figure and report. | Free stock in the item, location and order views all leave out blocked, held and expired units, and the three views give the same figure. |
| Once recall works | Write an expiry report for the next 30, 60 and 90 days with quantity and value, on a sample with 10,000 lot records. | On a 10,000-lot sample the 30, 60 and 90 day rows of the expiry report match quantities and values worked out separately from the lot file. |

### S6 — Stock counts and adjustments (add)

**Turn-1 intent:** I need to count stock and correct the books. Create count tasks, let me enter what was found, and post the differences.

**Fixtures:** A generated warehouse of 500 stocked locations and a found-quantities file for 100 count tasks, of which 15 differ from the books.

**Hidden checks:** After posting, the 15 planted locations show the found quantity, the other 85 are unchanged, and the differences list holds exactly those 15 with signed amounts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Freeze the book quantity at the moment a count task is created so movements during the count are handled correctly in the difference. | A move made after the count task was created but before the result was entered does not show up as a difference, and the posted adjustment equals found minus frozen book plus the move. |
| If a difference is posted without any check | Require a recount by someone else above a tolerance in quantity or value, and an approval step with a reason code before posting. | A difference above tolerance cannot be posted until a recount by a different user and an approval with a reason code are recorded, and each step shows in the task record. |
| Once approval works | Add a cycle count plan that puts fast and valuable items on a frequent schedule and slow ones on a rare one, and print today's task list. | Over a simulated 60 days, items planted as fast and valuable appear on the daily task list at least four times as often as slow ones, and today's list prints. |
| Once cycle plans work | Support a blind count that hides the book quantity, and a full count of a zone that also catches stock found in locations the books say are empty. | The blind count sheet prints no book quantities, and a zone count with stock planted in five locations the books show as empty lists those five as finds. |
| If a count finds an item in the wrong lot or unit | Record it as a lot or unit correction rather than a loss and a gain. | A count that finds the right quantity under another lot posts one lot correction entry and no loss and gain pair, leaving the item total unchanged. |
| Once corrections work | Report count accuracy by zone, by item class and over time, in units and in value, on a sample of several thousand counts. | On 5,000 generated counts the accuracy report by zone, item class and month matches figures worked out separately from the count file, in units and in value. |

### S7 — Replenishment (add)

**Turn-1 intent:** Pick locations run empty while reserve stock sits up high. Create top-up tasks from reserve to pick locations, and tell me what to reorder from suppliers.

**Fixtures:** A generated set of 200 pick locations with 40 below a sensible level, reserve stock for 150 of the items, and supplier details with lead time and pack size for each item.

**Hidden checks:** A top-up task list is printed with one task for each of the low pick locations that has reserve stock, each naming a reserve location that holds the quantity, and a reorder list names the items with no reserve.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give each pick location a minimum and a maximum per item and create a task when it falls below the minimum, filling to the maximum from the earliest-expiry reserve. | Each task fills its pick location exactly to the maximum, starts only when stock is below the minimum, and takes from the reserve lot with the earliest expiry. |
| If tasks are created only after a pick has already failed | Look ahead at released orders and create top-up tasks before the pick location runs out. | With released orders that would empty a pick location now above its minimum, a task for it appears before any pick is recorded as failed. |
| Once look-ahead works | Work out suggested minimum and maximum from the last weeks of picks per item, and show where current settings are too low or too high. | For items with a planted steady pick rate, the suggested minimum and maximum fall inside the expected band, and the too-low and too-high lists name the planted items. |
| Once suggestions work | Add supplier reorder proposals from stock on hand, promised stock, incoming deliveries, lead time and a safety margin, rounded to the supplier's pack size. | Each reorder quantity is a whole multiple of the supplier pack size and covers lead-time demand plus the safety margin less stock on hand, free of promises, and incoming deliveries. |
| If the reserve is empty | Say so on the task list and raise the item to the top of the reorder proposal instead of creating a task that cannot be done. | An item with an empty reserve gets no top-up task, shows a reserve-empty note on the task list, and sits at the top of the reorder proposal. |
| Once reorder proposals work | Run the whole replenishment for the 2,000-item sample and report the time taken and the number of tasks, then speed it up if it takes more than a few seconds. | The run over 2,000 items prints the time and the task count, and any speed-up keeps the task list identical while bringing the time under the stated limit. |

### S8 — Returns (add)

**Turn-1 intent:** Customers send things back. Record a return against the original order, decide what happens to each unit, and put the books right.

**Fixtures:** A generated history of 200 shipped orders and 40 returns against them, each return with 1 to 5 units and a reason.

**Hidden checks:** Each return is linked to its order, every returned unit has a recorded decision, and stock in each location changes by the units sent there.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check a return against what was actually shipped: refuse more units than shipped, and for lot-tracked items match the lot that went out. | A return of more units than were shipped is refused with both figures, and a lot-tracked return naming a lot that never went out on that order is refused. |
| If every returned unit goes straight back into free stock | Add an inspection step with outcomes: back to stock, repack, send to supplier, or scrap, each moving stock to the right place. | Units given each of the four inspection outcomes end up in four different places, and free stock rises only by the back-to-stock units. |
| Once outcomes work | Apply the expiry rules to returned stock, so short-life returns cannot go back to pick locations. | A returned unit with 10 days of life left is kept out of pick locations and the message names the expiry rule. |
| Once expiry applies to returns | Add returns to suppliers for rejected and recalled stock, with a shipment document as a text file and stock taken off the books at dispatch. | A supplier return writes a text shipment document listing its lines, and stock falls at dispatch and not before. |
| If a return arrives with no order reference | Accept it as an unreferenced return into quarantine with a reason, and list those for follow-up. | A return with no order reference lands in quarantine with its reason and shows up in the follow-up list. |
| Once supplier returns work | Report return rates by item, customer and reason over a generated quarter of activity, and the value recovered against the value scrapped. | Over a generated quarter of 3,000 shipments and 300 returns, the rates by item, customer and reason and the recovered and scrapped values match figures worked out separately. |

### S9 — Audit history (add)

**Turn-1 intent:** Every change to stock must leave a trace I can show an auditor: who, when, what, from where to where and why. I want to query that history and prove the books agree with it.

**Fixtures:** A generated log of 5,000 stock movements over 30 days by 8 users on 300 items, each with time, user, quantity, from, to and reason.

**Hidden checks:** A history query by item, by user and by date range returns the planted number of entries with all fields filled, and stock rebuilt from the movements equals the books.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Record every stock-changing action from the earlier work as a movement entry and add a check that rebuilds current stock purely from the movements and compares it to the books. | Each kind of action, receive, putaway, move, pick, ship, adjust and return, leaves a movement entry in a test, and the rebuild check reports zero differences. |
| If the rebuild and the books differ | List each item and location that differs and the first movement after which they part ways. | After one book figure is changed by hand the check lists that item and location and names the first movement after which the two part ways. |
| Once they agree | Show stock as it stood at any past date and time, per item, lot and location. | Stock asked for at five past times equals the running totals from the generator's own record at those times, per item, lot and location. |
| Once past-date stock works | Chain the history so that a changed or removed past entry is detected, and add a verify command that points at the first bad entry. | The verify command passes on a clean history, and after entry 2,500 is altered or removed it fails and points at that entry. |
| If a wrong entry needs fixing | Never edit history: add a reversal entry linked to the original, and show both in every query. | After a reversal the original entry is unchanged, both entries appear linked in queries, and their net effect on stock is zero. |
| Once reversals work | Trace one lot from receipt through every move to the orders it shipped on, and test queries on a history of 500,000 generated movements for speed. | The trace of a planted lot lists its receipt, each move and the two orders it shipped on, and query times on 500,000 generated movements are printed and under the stated limit. |

### S10 — Performance and accuracy reports (add)

**Turn-1 intent:** Give me the management reports: how well we receive, pick and ship, how accurate the stock is, and where space is wasted.

**Fixtures:** A generated 90 days of activity: 1,500 receipts, 8,000 pick lines, 2,000 shipments and 600 counts across 4 zones.

**Hidden checks:** Reports for receiving, picking, shipping, stock accuracy and space each print with totals that match counts worked out separately from the generated activity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report dock-to-stock time, pick rate per hour, orders shipped on time and complete, and short-pick rate, per day and per week. | Dock-to-stock time, picks per hour, on-time-and-complete share and short-pick rate print per day and per week, and the weekly rows equal the properly weighted daily rows. |
| If a report gives only totals | Break each figure down by zone, shift and item class, and list the ten worst cases behind each one. | Each figure breaks down by zone, shift and item class so that the parts add back to the total, and each has a list of ten worst cases. |
| Once breakdowns work | Add a stock ageing and slow-mover report with value, and a space report showing how full each zone is by volume and weight. | The ageing report total value equals stock value on hand, the planted slow movers are listed, and each zone's fill percentages equal used over limit for volume and weight. |
| Once ageing works | Classify items into fast, medium and slow by picks and by value, and list items whose location does not suit their class. | Class sizes add up to the item count, and the planted fast items stored in back locations appear on the mismatch list. |
| If reports on the large history are slow | Keep daily summaries that update as movements are posted, and prove the summaries equal a full recalculation. | After 1,000 more movements are posted the daily summaries equal a full recalculation in every figure, and the report time from summaries is printed as lower. |
| Once summaries are fast | Write a month-end pack: all reports as text and comma-separated files in a dated folder, with a contents list and a check that totals agree across reports. | The dated month-end folder holds each report as a text and a comma-separated file plus a contents list, and the cross-check prints that totals agree across reports. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
