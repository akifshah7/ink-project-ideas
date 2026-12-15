# warehouse-inventory-system — Warehouse inventory system

## Persona

Stock controller who asks for each feature to be shown on a generated warehouse with realistic volumes and goes by the figures the reply reports.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The starting folder is a Go module with a main package for a command called `stock`. Its first smoke check loads a tiny built-in warehouse and prints `stock: 2 items, 3 locations, 40 units on hand, books balance`. Use only the Go standard library, with no network access. Generated warehouses, delivery files and scan files go under `scratch/`, which is not kept in the repository, and tests sit beside the code in `_test.go` files.

## Product thinking

I am a stock controller for a mid-sized warehouse and I need a terminal system that knows what is where and why. Stock is hard because the same item sits in many locations in different lots, quantities are promised to orders before they are picked, units change between pallet, case and each, and the books must still add up after a count finds a difference. I need items and locations, receiving against expected deliveries, putaway rules, order allocation and picking, lots and expiry, counts and adjustments, replenishment, returns, a complete audit history, and performance and accuracy reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Items and locations** (add) | Let's start on stock, a warehouse inventory system in Go that runs in the terminal and knows what is where and why. Set up the basics: items with a code, description, unit and size, and locations named by zone, aisle, bay and level. I want to add them, list them and see stock by item and by location, saved to a file that reopens. | Stock by item and stock by location both total the same number of units, and after saving and reopening the file both listings print identical output. | A generated starter warehouse of 50 items and 120 locations in 3 zones, with stock placed in 80 of the locations. | See S1 | None new |
| 2 | **Receiving and putaway** (add) | I need to record deliveries and then get them off the dock. Let me enter an expected delivery from a supplier with lines, receive against it and see what is still outstanding. Then the system should tell me where to put each thing: suggest a location for stock on the dock using rules I can set. | After receiving part of one delivery, the outstanding list shows each line's ordered, received and remaining quantities and they add up, and stock on hand rises by the received amounts; every dock pallet gets a printed suggested location that exists, is not full, and follows the default rule, with the rule named beside it. | Twenty generated expected deliveries from 6 made-up suppliers with 5 to 15 lines each, about 200 lines in all, plus a generated dock holding 40 pallets of 25 different items and a warehouse of 600 locations of which 200 are already partly filled. | See S2 | None new |
| 3 | **Orders and picking** (add) | Now customer orders. Enter orders with lines, promise stock to them, and produce pick lists that tell a picker where to go. | Each order shows promised quantities per line, and every pick list line names a location that holds at least the quantity to pick. | Sixty generated customer orders with 1 to 8 lines each over 150 stocked items, with stock set so that 10 orders cannot be fully met. | See S3 | None new |
| 4 | **One place for stock figures** (refactor) | The stock figures are worked out in too many places now: on hand, on the dock waiting for putaway, on hold, promised to orders and free to promise are each added up inside the receiving, putaway, order and picking commands in their own way. Before I bring in lot numbers and expiry dates, which will cut every one of those figures a further way, pull them into one stock book that every command asks, with one set of states a unit can be in and one way of moving between them. No figure the program prints may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the 45 saved commands print byte-identical output and write byte-identical files before and after, and the organisation notes describe the single stock book, the states a unit can be in and which commands use it. | A saved script of 45 commands run against three generated warehouses (listings by item and location, receipts, holds, putaway suggestions, promises, pick lists, short picks, shipments and cancellations), with every printed output and the saved file recorded before the tidy-up. | See S4 | None new |
| 5 | **Lots and expiry** (add) | Many of my items have lot numbers and expiry dates. Track stock by lot and make picking take the earliest expiry first. | Stock by lot sums to stock by item for every item, and a pick for an item held in three lots takes the lot with the earliest expiry date. | Generated stock of 80 lot-tracked items in 400 lots with expiry dates spread over the next 12 months, held across 300 locations. | See S5 | None new |
| 6 | **Stock counts, adjustments and returns** (add) | Two ways the books get put right. I need to count stock and correct the books: create count tasks, let me enter what was found, and post the differences. And customers send things back: record a return against the original order, decide what happens to each unit, and adjust the stock. | After posting, the 15 planted locations show the found quantity, the other 85 are unchanged and the differences list holds exactly those 15 with signed amounts; each return is linked to its order, every returned unit has a recorded decision, and stock in each location changes by the units sent there. | A generated warehouse of 500 stocked locations with a found-quantities file for 100 count tasks, of which 15 differ from the books, and a history of 200 shipped orders with 40 returns against them, each return with 1 to 5 units and a reason. | See S6 | None new |
| 7 | **Hardening the books** (reliability) | Before I build more on top, I want you to go looking for ways the books can go wrong and fix what you find. Go through every command that changes stock and try to break the rule that on hand equals free plus promised plus held plus blocked, for every item, lot and location: bad input files, quantities of zero or negative or huge, actions in the wrong order, the same action twice, and a save cut off partway. Each fault you find gets a fix and a test that would have caught it. Tell me what you found. | The reply lists each fault found with the test now covering it, all 70 awkward cases give the expected refusal or result with no crash, the balance rule holds after every one, and the full test suite passes. | A generated set of 70 awkward cases with the expected outcome beside each: import files with missing columns, stray quotes, blank lines and wrong units; scan files with unknown codes; quantities of zero, negative and beyond any location limit; receipts, picks, shipments, cancellations, counts and returns applied twice or out of order; and saved files cut off at ten different points. | See S7 | None new |
| 8 | **Replenishment** (add) | Pick locations run empty while reserve stock sits up high. Create top-up tasks from reserve to pick locations, and tell me what to reorder from suppliers. | A top-up task list is printed with one task for each of the low pick locations that has reserve stock, each naming a reserve location that holds the quantity, and a reorder list names the items with no reserve. | A generated set of 200 pick locations with 40 below a sensible level, reserve stock for 150 of the items, and supplier details with lead time and pack size for each item. | See S8 | None new |
| 9 | **Audit history and management reports** (add) | Every change to stock must leave a trace I can show an auditor: who, when, what, from where to where and why. I want to query that history and prove the books agree with it. On top of that history give me the management reports: how well we receive, pick and ship, how accurate the stock is, and where space is wasted. | A history query by item, by user and by date range returns the planted number of entries with all fields filled, stock rebuilt from the movements equals the books, and reports for receiving, picking, shipping, stock accuracy and space each print with totals that match counts worked out separately from the generated activity. | A generated 90 days of activity by 8 users on 300 items across 4 zones: 1,500 receipts, 8,000 pick lines, 2,000 shipments and 600 counts, about 15,000 stock movements in all, each with time, user, quantity, from, to and reason. | See S9 | None new |
| 10 | **Speed pass on a year of history** (optimise) | A real year here is around half a million movements, so I want to know how the system copes at that size. Generate a year of activity for the 2,000-item, 5,000-location warehouse, time opening the file, posting a day's work, a history query, the rebuild check, the past-date stock view and each management report, and tell me where the time and memory go. Then make the slowest ones faster and report before and after numbers with every figure unchanged. | The reply holds a table of time and peak memory before and after for each timed operation on the 500,000-movement file, at least the three slowest are faster afterwards, and the 30 recorded outputs are byte-identical before and after. | A generated year of activity from a fixed seed: 2,000 items, 5,000 locations and 500,000 stock movements, plus a saved set of 30 queries and reports whose output was recorded before any change. | See S10 | None new |

## Session plans

### S1 — Items and locations (add)

**Turn-1 intent:** Let's start on stock, a warehouse inventory system in Go that runs in the terminal and knows what is where and why. Set up the basics: items with a code, description, unit and size, and locations named by zone, aisle, bay and level. I want to add them, list them and see stock by item and by location, saved to a file that reopens.

**Fixtures:** A generated starter warehouse of 50 items and 120 locations in 3 zones, with stock placed in 80 of the locations.

**Hidden checks:** Stock by item and stock by location both total the same number of units, and after saving and reopening the file both listings print identical output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Generate a sample warehouse with 2,000 items and 5,000 locations and import both from comma-separated files, reporting every rejected row with its reason. | Importing generated files of 2,000 items and 5,000 locations with 30 planted bad rows loads the good rows and prints 30 rejections, each with row number and reason. |
| Where a duplicate item code or location is accepted | Refuse duplicates and bad location names with a message that says which rule was broken. | Adding an item code or location that already exists, or a location name missing a level, is refused with a message naming the broken rule, and the counts do not change. |
| With import working | Add units of measure per item, such as each, case and pallet with conversion factors, and show stock in any of them without rounding errors. | An item with 12 each per case and 40 cases per pallet shows the same stock in all three units, and converting there and back returns the exact starting number. |
| Now that units convert correctly | Give locations a type, a weight limit and a volume limit, and refuse stock that would not fit. | Putting stock that goes over a location's weight or volume limit is refused with the limit and the attempted figure, and stock that fits is accepted. |
| Provided the saved file reopens correctly | Make saving safe against a cut-off write and add a version mark so an older file is upgraded or clearly refused. | A test cuts the save off halfway and the old file still opens unchanged, and a file with an older version mark is either upgraded with a notice or refused by name. |
| As soon as limits are enforced | Add a stock move command between locations that checks quantity, capacity and unit, and never lets stock go negative. | A valid move lowers one location and raises the other by the same amount, and moves that are too large, too heavy or in an unknown unit are refused with stock unchanged. |

### S2 — Receiving and putaway (add)

**Turn-1 intent:** I need to record deliveries and then get them off the dock. Let me enter an expected delivery from a supplier with lines, receive against it and see what is still outstanding. Then the system should tell me where to put each thing: suggest a location for stock on the dock using rules I can set.

**Fixtures:** Twenty generated expected deliveries from 6 made-up suppliers with 5 to 15 lines each, about 200 lines in all, plus a generated dock holding 40 pallets of 25 different items and a warehouse of 600 locations of which 200 are already partly filled.

**Hidden checks:** After receiving part of one delivery, the outstanding list shows each line's ordered, received and remaining quantities and they add up, and stock on hand rises by the received amounts; every dock pallet gets a printed suggested location that exists, is not full, and follows the default rule, with the rule named beside it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Handle a short delivery, an over delivery and an item that was not expected at all, each with its own outcome and a tolerance I can set. | A short line, an over-delivered line and an unexpected item each print their own outcome, and changing the tolerance from 5 to 10 percent flips the planted borderline case. |
| With tolerances working | Receive into a dock location first and mark the stock as waiting for putaway, so it cannot be promised to orders yet. | Received stock sits in the dock location flagged as waiting for putaway, and the free-to-promise figure for that item does not rise. |
| Now that dock stock is held back | Add a quality hold: a received line can be put on hold, released or rejected, with rejected stock going to a quarantine location. | A held line is left out of free stock, a released line is added back, and a rejected line shows its full quantity in the quarantine location. |
| Next, provided holds keep stock out of the free figure | Let me write rules in a file: by item group, by zone, heavy items low, fast movers near the front, and apply them in order with the first match winning. | With a rules file of five ordered rules, each suggestion names the first rule that matched, and swapping two rules changes the suggestions for the planted items only. |
| Where a suggestion ignores the location limits | Respect weight and volume limits, and split a pallet over several locations only when no single one fits. | No suggestion goes over any location's weight or volume limit, and a pallet is split only in the planted case where no single location can take it. |
| As soon as rules apply in order and limits hold | Produce putaway task lists for a whole dock of several hundred pallets, ordered to shorten the walk, with total distance reported. | The task list for 300 generated pallets covers every pallet once, and the reported walk distance is lower than the distance for the same tasks in dock order. |

### S3 — Orders and picking (add)

**Turn-1 intent:** Now customer orders. Enter orders with lines, promise stock to them, and produce pick lists that tell a picker where to go.

**Fixtures:** Sixty generated customer orders with 1 to 8 lines each over 150 stocked items, with stock set so that 10 orders cannot be fully met.

**Hidden checks:** Each order shows promised quantities per line, and every pick list line names a location that holds at least the quantity to pick.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Keep promised stock separate from free stock so two orders can never be promised the same units, and show both figures per item. | For every item, promised plus free equals on hand, and two orders for the last units of one item leave the second one unpromised. |
| Should an order with not enough stock be quietly part-promised | Add order rules: ship complete, allow part shipment, or back-order the rest, and say which applied. | The 10 short orders each print which rule applied, ship complete, part shipment or back-order, and the promised quantities follow that rule. |
| With promises correct | Order each pick list as a walking route through the aisles and report the distance against the unordered list. | Each pick list prints route distance and unordered distance, and the route figure is never the larger one. |
| Having seen routes come out no longer than the unordered list | Combine many small orders into one batch pick with a sort list per order, and wave-release 500 generated orders by cut-off time and priority. | A batch pick of 20 small orders has one line per item and location with a sort list that splits it back into exact order quantities, and 500 generated orders are released into waves in cut-off and priority order. |
| Whenever a picker finds less than the system says | Record a short pick, re-promise from another location if there is one, and flag the first location for a count. | A recorded short pick re-promises the shortfall from a second location where one exists and adds the first location to the count task list. |
| Once short picks are handled | Add packing and shipping confirmation that takes stock out of the books, and cancellation that releases promises at any stage before shipping. | After ship confirmation on-hand stock falls by the shipped units and the promise is cleared, and cancelling an unshipped order returns its promised units to free stock. |

### S4 — One place for stock figures (refactor)

**Turn-1 intent:** The stock figures are worked out in too many places now: on hand, on the dock waiting for putaway, on hold, promised to orders and free to promise are each added up inside the receiving, putaway, order and picking commands in their own way. Before I bring in lot numbers and expiry dates, which will cut every one of those figures a further way, pull them into one stock book that every command asks, with one set of states a unit can be in and one way of moving between them. No figure the program prints may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** A saved script of 45 commands run against three generated warehouses (listings by item and location, receipts, holds, putaway suggestions, promises, pick lists, short picks, shipments and cancellations), with every printed output and the saved file recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 45 saved commands print byte-identical output and write byte-identical files before and after, and the organisation notes describe the single stock book, the states a unit can be in and which commands use it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 45 saved commands match byte for byte | Unit conversion between each, case and pallet is also done in several places, each with its own rounding. Move it into one small part with exact whole-number arithmetic that everything else calls. | The reply names the one conversion routine and the places that now call it, the saved commands still match, and a test converts 1,000 random quantities there and back through every unit pair with no difference. |
| With one conversion routine in place | The checks that refuse a change (unknown item, over weight, over volume, negative stock, wrong unit) are repeated in each command. Put them in one list of rules that every stock change passes through, so a new rule is added once. | Every refusal message in the saved runs is unchanged, and a test adds a throwaway rule in one place and sees it applied to receive, move, putaway and pick. |
| Where saving and loading are tangled up with the commands | Separate reading and writing of the saved file from the commands, so the file layout lives in one part with its version mark, and show that a file written before the tidy-up reopens. | Three files saved before the change reopen and save again byte-identically, the saved commands still match, and the organisation notes describe the file layout in one place. |
| Given a separate file layer | The command-line code is one long chain of cases. Give each command its own small part with its options and help text declared the same way, without changing a single line of help output. | Help text for every command is byte-identical to saved copies, exit codes are unchanged for 20 saved good and bad invocations, and the reply lists the new parts with their sizes. |
| Before lots go in, provided nothing printed has changed | The tests build their warehouses by hand in many places. Give them one shared builder for items, locations, deliveries and orders from a seed, and move the tests over to it. | The test suite passes with the same number of tests as before, the generator command and the tests produce identical warehouses from the same seed, and the reply names the test files that lost duplicated set-up code. |
| Having moved the tests onto one builder | Clear out what the tidy-up left behind: functions nothing calls, the old per-command totals, and options nothing reads. List what went. | The reply lists each removed function and option, the standard vet tool reports nothing, and the test suite and the 45 saved commands still pass unchanged. |

### S5 — Lots and expiry (add)

**Turn-1 intent:** Many of my items have lot numbers and expiry dates. Track stock by lot and make picking take the earliest expiry first.

**Fixtures:** Generated stock of 80 lot-tracked items in 400 lots with expiry dates spread over the next 12 months, held across 300 locations.

**Hidden checks:** Stock by lot sums to stock by item for every item, and a pick for an item held in three lots takes the lot with the earliest expiry date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Require lot and expiry at receiving for items marked as lot-tracked and refuse a receipt whose remaining life is below a minimum set per item. | A receipt without lot or expiry for a lot-tracked item is refused, and so is one with 20 days of life left against a 30-day minimum, each with the reason shown. |
| Where picking takes a later lot while an earlier one is available | Promise by earliest expiry across all locations, and show which lot each pick line uses. | For a planted item with lots in four locations, the pick lines use lots in expiry order across locations and each line prints its lot number. |
| With earliest-expiry picking working | Add a customer rule for minimum remaining life at shipping, and explain when an order cannot be promised because of it even though stock exists. | An order for a customer needing 90 days of remaining life is not promised from a 60-day lot, and the message says stock exists but fails the life rule. |
| Following the customer life rules | Add a lot recall: block a lot everywhere, list where it sits, which open orders it is promised to, and which shipped orders contained it. | After recalling a lot its free stock is zero everywhere, and the recall report lists its locations, the open orders promised from it and the shipped orders that held it, matching the planted counts. |
| In case blocked stock is still promised | Take blocked, held and expired stock out of free stock in every figure and report. | Free stock in the item, location and order views all leave out blocked, held and expired units, and the three views give the same figure. |
| Now that recall works | Write an expiry report for the next 30, 60 and 90 days with quantity and value, on a sample with 10,000 lot records. | On a 10,000-lot sample the 30, 60 and 90 day rows of the expiry report match quantities and values worked out separately from the lot file. |

### S6 — Stock counts, adjustments and returns (add)

**Turn-1 intent:** Two ways the books get put right. I need to count stock and correct the books: create count tasks, let me enter what was found, and post the differences. And customers send things back: record a return against the original order, decide what happens to each unit, and adjust the stock.

**Fixtures:** A generated warehouse of 500 stocked locations with a found-quantities file for 100 count tasks, of which 15 differ from the books, and a history of 200 shipped orders with 40 returns against them, each return with 1 to 5 units and a reason.

**Hidden checks:** After posting, the 15 planted locations show the found quantity, the other 85 are unchanged and the differences list holds exactly those 15 with signed amounts; each return is linked to its order, every returned unit has a recorded decision, and stock in each location changes by the units sent there.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Freeze the book quantity at the moment a count task is created so movements during the count are handled correctly in the difference. | A move made after the count task was created but before the result was entered does not show up as a difference, and the posted adjustment equals found minus frozen book plus the move. |
| Where a difference is posted without any check | Require a recount by someone else above a tolerance in quantity or value, and an approval step with a reason code before posting. | A difference above tolerance cannot be posted until a recount by a different user and an approval with a reason code are recorded, and each step shows in the task record. |
| With approval in place | Add a cycle count plan that puts fast and valuable items on a frequent schedule and slow ones on a rare one, and print today's task list. | Over a simulated 60 days, items planted as fast and valuable appear on the daily task list at least four times as often as slow ones, and today's list prints. |
| Next, provided the cycle count lists favour fast and valuable items | Check a return against what was actually shipped: refuse more units than shipped, and for lot-tracked items match the lot that went out. | A return of more units than were shipped is refused with both figures, and a lot-tracked return naming a lot that never went out on that order is refused. |
| Should every returned unit go straight back into free stock | Add an inspection step with outcomes: back to stock, repack, send to supplier, or scrap, each moving stock to the right place. | Units given each of the four inspection outcomes end up in four different places, and free stock rises only by the back-to-stock units. |
| Now that inspection outcomes work | Apply the expiry rules to returned stock, so short-life returns cannot go back to pick locations. | A returned unit with 10 days of life left is kept out of pick locations and the message names the expiry rule. |

### S7 — Hardening the books (reliability)

**Turn-1 intent:** Before I build more on top, I want you to go looking for ways the books can go wrong and fix what you find. Go through every command that changes stock and try to break the rule that on hand equals free plus promised plus held plus blocked, for every item, lot and location: bad input files, quantities of zero or negative or huge, actions in the wrong order, the same action twice, and a save cut off partway. Each fault you find gets a fix and a test that would have caught it. Tell me what you found.

**Fixtures:** A generated set of 70 awkward cases with the expected outcome beside each: import files with missing columns, stray quotes, blank lines and wrong units; scan files with unknown codes; quantities of zero, negative and beyond any location limit; receipts, picks, shipments, cancellations, counts and returns applied twice or out of order; and saved files cut off at ten different points.

**Hidden checks:** The reply lists each fault found with the test now covering it, all 70 awkward cases give the expected refusal or result with no crash, the balance rule holds after every one, and the full test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the list of faults comes back with a test for each | Now check the totals an independent way: write a slow, plain recount that starts from an empty warehouse and replays every accepted command, and compare it with the stock book after a few hundred random sequences of commands. | A test runs 300 random sequences of 200 commands from fixed seeds and the stock book equals the plain replay for every item, lot and location in all of them, with any difference found on the way listed beside its fix. |
| Whenever a save can be interrupted | Cut the save off at every write, not only halfway, and during each multi-step action such as a batch pick or a count posting. The next start must give either the state before the action or the state after it, never a mix. | A test interrupts saving at every write point during ten different actions, and each reopened file equals the before or the after state exactly and passes the balance rule. |
| With interrupted saves covered | Look at dates and times: expiry on the day itself, a leap day, the turn of the year, a receipt dated in the future and a count entered before its task was created. Decide the rule for each and test it. | A test table of 20 date cases prints the stated rule and the outcome for each, including that a lot expiring today is not free to promise, and all match the expected column. |
| For very large input files | Feed it a delivery with 100,000 lines, an order with 20,000 lines and an import of 500,000 locations, and make sure each finishes in reasonable memory or is refused with a stated limit. | For each of the three oversized inputs the output prints either correct totals with peak memory or a refusal naming the limit, and none crashes or leaves a part-loaded file. |
| Should two users be able to post against the same stock at once | Work out what happens when two runs of the program change the same file at the same moment, such as two picks of the last units, and make one wait or be refused so stock is never promised or shipped twice. | A test starts two picks of the last five units at the same time, exactly one succeeds, the other is refused or waits with a clear message, and the balance rule holds afterwards. |
| Now that two runs at once are safe | Add a self-check command that tests every rule the books must obey (no negative stock, promises never above on hand, no mixed lots where forbidden, limits respected, every count task and return in a valid state) and names each break it finds. | The self-check exits with code zero on a clean generated warehouse, and on a copy with eight planted breaks it exits non-zero and names all eight by rule, item and location. |

### S8 — Replenishment (add)

**Turn-1 intent:** Pick locations run empty while reserve stock sits up high. Create top-up tasks from reserve to pick locations, and tell me what to reorder from suppliers.

**Fixtures:** A generated set of 200 pick locations with 40 below a sensible level, reserve stock for 150 of the items, and supplier details with lead time and pack size for each item.

**Hidden checks:** A top-up task list is printed with one task for each of the low pick locations that has reserve stock, each naming a reserve location that holds the quantity, and a reorder list names the items with no reserve.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Give each pick location a minimum and a maximum per item and create a task when it falls below the minimum, filling to the maximum from the earliest-expiry reserve. | Each task fills its pick location exactly to the maximum, starts only when stock is below the minimum, and takes from the reserve lot with the earliest expiry. |
| When tasks appear only after a pick has already failed | Look ahead at released orders and create top-up tasks before the pick location runs out. | With released orders that would empty a pick location now above its minimum, a task for it appears before any pick is recorded as failed. |
| With look-ahead working | Work out suggested minimum and maximum from the last weeks of picks per item, and show where current settings are too low or too high. | For items with a planted steady pick rate, the suggested minimum and maximum fall inside the expected band, and the too-low and too-high lists name the planted items. |
| Following the minimum and maximum suggestions | Add supplier reorder proposals from stock on hand, promised stock, incoming deliveries, lead time and a safety margin, rounded to the supplier's pack size. | Each reorder quantity is a whole multiple of the supplier pack size and covers lead-time demand plus the safety margin less stock on hand, free of promises, and incoming deliveries. |
| In case the reserve is empty | Say so on the task list and raise the item to the top of the reorder proposal instead of creating a task that cannot be done. | An item with an empty reserve gets no top-up task, shows a reserve-empty note on the task list, and sits at the top of the reorder proposal. |
| Once reorder proposals work | Run the whole replenishment for the 2,000-item sample and report the time taken and the number of tasks, then speed it up if it takes more than a few seconds. | The run over 2,000 items prints the time and the task count, and any speed-up keeps the task list identical while bringing the time under the stated limit. |

### S9 — Audit history and management reports (add)

**Turn-1 intent:** Every change to stock must leave a trace I can show an auditor: who, when, what, from where to where and why. I want to query that history and prove the books agree with it. On top of that history give me the management reports: how well we receive, pick and ship, how accurate the stock is, and where space is wasted.

**Fixtures:** A generated 90 days of activity by 8 users on 300 items across 4 zones: 1,500 receipts, 8,000 pick lines, 2,000 shipments and 600 counts, about 15,000 stock movements in all, each with time, user, quantity, from, to and reason.

**Hidden checks:** A history query by item, by user and by date range returns the planted number of entries with all fields filled, stock rebuilt from the movements equals the books, and reports for receiving, picking, shipping, stock accuracy and space each print with totals that match counts worked out separately from the generated activity.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Record every stock-changing action from the earlier work as a movement entry and add a check that rebuilds current stock purely from the movements and compares it to the books. | Each kind of action, receive, putaway, move, pick, ship, adjust and return, leaves a movement entry in a test, and the rebuild check reports zero differences. |
| As soon as the rebuild and the books agree | Show stock as it stood at any past date and time, per item, lot and location. | Stock asked for at five past times equals the running totals from the generator's own record at those times, per item, lot and location. |
| With past-date stock working | Chain the history so that a changed or removed past entry is detected, and add a verify command that points at the first bad entry. | The verify command passes on a clean history, and after entry 2,500 is altered or removed it fails and points at that entry. |
| When a wrong entry needs fixing | Never edit history: add a reversal entry linked to the original, and show both in every query. | After a reversal the original entry is unchanged, both entries appear linked in queries, and their net effect on stock is zero. |
| Next, provided a reversal and its original net to zero | Report dock-to-stock time, pick rate per hour, orders shipped on time and complete, and short-pick rate, per day and per week. | Dock-to-stock time, picks per hour, on-time-and-complete share and short-pick rate print per day and per week, and the weekly rows equal the properly weighted daily rows. |
| Now that the daily and weekly figures agree | Add a stock ageing and slow-mover report with value, and a space report showing how full each zone is by volume and weight. | The ageing report total value equals stock value on hand, the planted slow movers are listed, and each zone's fill percentages equal used over limit for volume and weight. |

### S10 — Speed pass on a year of history (optimise)

**Turn-1 intent:** A real year here is around half a million movements, so I want to know how the system copes at that size. Generate a year of activity for the 2,000-item, 5,000-location warehouse, time opening the file, posting a day's work, a history query, the rebuild check, the past-date stock view and each management report, and tell me where the time and memory go. Then make the slowest ones faster and report before and after numbers with every figure unchanged.

**Fixtures:** A generated year of activity from a fixed seed: 2,000 items, 5,000 locations and 500,000 stock movements, plus a saved set of 30 queries and reports whose output was recorded before any change.

**Hidden checks:** The reply holds a table of time and peak memory before and after for each timed operation on the 500,000-movement file, at least the three slowest are faster afterwards, and the 30 recorded outputs are byte-identical before and after.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before and after table is printed | Reports should not re-read the whole history each time. Keep daily summaries that update as movements are posted, and prove the summaries equal a full recalculation. | After 1,000 more movements are posted the daily summaries equal a full recalculation in every figure, and report times from summaries are printed beside the earlier figures and are lower. |
| Should opening the file still take more than a second or two | Opening the file to post one pick should not mean reading a year of history. Change how the history is stored so a command reads only what it needs, and convert an existing file the first time it is opened. | Time to open the 500,000-movement file and post one pick is printed before and after and is lower, a counter shows only part of the file was read, and a file in the old layout is converted with a notice and gives the same 30 recorded outputs. |
| With opening no longer reading everything | History queries by item, by lot and by date range: measure each on the year of data and add whatever lookup tables are needed so none scans every movement. | Query times by item, lot and date range are printed before and after, each is lower, the entries returned are identical, and the lookup tables are rebuilt correctly when a file is opened without them. |
| When the past-date view replays from the first movement | Stock as it stood at a past date should not replay the year from the start. Keep periodic snapshots and replay only from the nearest one, and show the answers still match a full replay. | Past-date stock at 20 random times equals a full replay for every item, lot and location, and the printed time per lookup is lower than before. |
| Given faster history | Now the planning side at size: promising and wave release for 5,000 open orders and the replenishment run with look-ahead. Say where the time goes and speed up the worst. | Times for promising and releasing 5,000 generated orders and for the replenishment run are printed before and after, both lower, and the promises, waves and task lists are identical. |
| Before calling this done, provided the figures still match | Bring memory down too: say what the program holds in memory with the year loaded and cut the largest part. Then keep the timing run as a command, with a test that fails if an operation gets more than twice as slow on a small sample. | Peak memory with the year loaded is printed before and after and is lower, the timing command writes one line per operation to a dated file, and a test with a deliberately slowed query fails naming that query. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
