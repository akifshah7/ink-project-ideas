# container-load-planner — Container load planner

## Persona

Freight forwarder who tries each change on generated manifests and reports the fill figures, checker verdicts and messages the commands printed.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project for one executable, stowplan, with a CTest smoke test. Its first smoke check prints the project name and the inside size and volume of a built-in standard container: 5.898 by 2.352 by 2.393 metres, 33.2 cubic metres. Use only the C++ standard library, with no outside code and no network access. Generated manifests, plans, drawings and reports go under scratch/, which is not kept in the repository.

## Product thinking

I am a freight forwarder and I need a planner that takes a list of boxes and pallets and tells me how to pack them into shipping containers, in three dimensions, so that I use as few containers as I can and the load is still legal and safe. The hard part is that filling space well is only half of it: nothing may hang in the air, heavy goods cannot sit on fragile ones, the weight has to be balanced along and across the container, and goods for the first delivery stop must come out without moving the rest. The product needs a manifest reader, a packing engine with rotation, support and stacking rules, weight and balance limits, unloading order for several stops, pallet building, a choice among container types, an improving search, an independent checker of every plan, and load sheets with step lists and layer drawings.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Manifests and a first packing** (add) | I need a container load planner in C++ called stowplan that takes a list of boxes and pallets and works out how to pack them into shipping containers in three dimensions, using few containers while keeping the load legal and safe. Start with the basics: read a manifest of boxes, each with length, width, height, weight and a count, and a container with its inside size, and place the boxes inside without overlaps, working in whole millimetres. Write the plan as a file listing every box with its position, and print how many fitted and how full the container is. Build a manifest generator too, including one that cuts a container into boxes so we know a perfect fill exists. | The plan for the identical boxes shows room for 9 by 5 by 5, a capacity of 225, so all 200 fit and the printed fill is 57.8 percent; every plan passes a separate overlap-and-bounds test, and the mixed and perfect-fill runs print their fitted counts and fill. | Three generated manifests from fixed seeds: 200 identical boxes of 600 by 400 by 400 mm, 500 mixed boxes of 12 sizes, and a perfect-fill manifest of 150 boxes made by cutting the 5898 by 2352 by 2393 mm container into pieces. | See S1 | None new |
| 2 | **Rotation, support and stacking rules** (add) | Real boxes have rules. Let each line of the manifest say which ways up the box may go, and make sure nothing hangs in mid-air: every box must rest on the floor or on boxes beneath it over most of its base. Then add stacking limits: how much weight may sit on top of a box, and boxes marked as nothing-on-top. The checker has to enforce all of this independently of the packer. | The plan passes the checker with zero boxes resting on less than 70 percent of their base, zero top-load limits exceeded and nothing on the 60 marked boxes, and a perfect-fill manifest with free rotation still reaches at least 90 percent fill. | A generated manifest of 400 boxes of 15 sizes from a fixed seed: 30 percent may turn any way, 50 percent must stay upright but may turn on the floor, 20 percent are fixed; 60 are marked nothing-on-top and every box has a top-load limit between 50 and 800 kg. | See S2 | None new |
| 3 | **Weight limits and balance** (add) | A container that is full but lopsided gets rejected at the terminal. Enforce the payload limit, and work out the centre of gravity of the load along the length, across the width and in height. Keep it within limits I can set, such as within 5 percent of the middle lengthwise, and make the packer aim for that instead of just checking afterwards. Print the figures for every plan. | The 4-box case prints the centre of gravity worked by hand to the millimetre, the 300-box plan prints a lengthwise offset within 5 percent of the middle and a crosswise offset within 3 percent, total weight stays under payload, and the checker recomputes the same figures. | A generated manifest of 300 boxes from a fixed seed in which 40 dense boxes of 400 to 900 kg make up 70 percent of the weight, a container with a payload of 26,500 kg, and a hand-worked case of 4 boxes whose centre of gravity is known. | See S3 | None new |
| 4 | **Packing 50,000 boxes in less time** (optimise) | Some of our consolidations run to tens of thousands of small parcels, so measure before we add more rules. Generate a manifest of 50,000 boxes across enough containers to hold them, time the packing, and tell me where the time and memory go: finding free space, testing support, working out loads. Speed up the worst part and report before and after times, with the plan files unchanged byte for byte. | The output prints packing time and peak memory at 1,000, 5,000, 20,000 and 50,000 boxes before and after with a breakdown by part, the 50,000-box time after is lower, and all plan files are byte-identical. | A generated manifest of 50,000 boxes of 40 sizes from a fixed seed with rotation, stacking and balance rules on, plus manifests of 1,000, 5,000 and 20,000 boxes to show how time grows, and saved plan files from before the speed work. | See S4 | None new |
| 5 | **Unloading order across several stops** (add) | Most of our containers deliver to several places. Give each box a stop number, and plan the load so that at every stop the boxes for that stop can be taken out through the door without moving anything meant for a later stop: nothing for a later stop in front of them or on top of them. Balance and stacking still have to hold. Show me the cost in lost space compared with ignoring the order. | The checker confirms zero boxes blocked at any of the 5 stops, meaning no later-stop box lies between a box and the door or rests on it, the 12-box case matches the hand-worked order, and the output prints fill with and without the stop rule. | A generated manifest of 450 boxes from a fixed seed for 5 stops with 60 to 130 boxes each, and a small hand-checkable case of 12 boxes for 3 stops. | See S5 | None new |
| 6 | **Load plans verified by a second checker** (reliability) | Plans that are quietly wrong cost real money, so I want you to go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Throw thousands of seeded random manifests at the packer under every rule combination and check every plan with the independent checker and with a second, slower way of working out support, loads and balance. Tell me what you found. | The output lists each fault found beside the test added for it, and after the fixes all 5,000 plans pass the checker and agree with the reference figures to the millimetre and the kilogram. | 5,000 generated manifests from seeds 1 to 5,000, of 5 to 400 boxes, with random mixes of rotation, support, stacking, balance and stop rules, plus a slow reference calculation of support area, carried load and centre of gravity written only for the tests. | See S6 | None new |
| 7 | **Pallets and a mix of containers** (add) | Two things I do every day. First, build pallets: stack boxes onto pallets of a given size and height limit, then load the pallets into the container as single items that cannot be turned on their side. Second, when one container is not enough, choose how many and which types to book, each with a cost, so the total cost is as low as possible, and show how close that is to the least that could ever be needed. | Every pallet passes the checker with no overhang beyond its edge and height at or under 1,600 mm including the 144 mm pallet, the container plan for the 3,000 boxes prints the types chosen and total cost, and the container count is within one of the printed lower bound from volume and weight. | A generated order of 1,800 boxes from a fixed seed to go on 1200 by 800 mm pallets with a 1,600 mm height limit, and a generated shipment of 3,000 mixed boxes with three container types costing 1,000, 1,800 and 1,950. | See S7 | None new |
| 8 | **Improving search for tighter loads** (add) | The first plan is rarely the best one. Add a search that keeps improving a plan for as long as I allow, by reordering, turning and regrouping boxes, and stops when time runs out or it has stopped getting better. It must give the same answer for the same seed, never return a plan that breaks a rule, and show me how the fill improved along the way. Use the perfect-fill manifests to show how close it gets. | On the 50 perfect-fill manifests the average fill after search is printed alongside the first plan's and is at least 5 points higher, every plan passes the checker, and two runs with the same seed and step limit write byte-identical plans. | 50 generated perfect-fill manifests of 60 to 300 boxes from fixed seeds, where 100 percent fill is known to be possible, and 20 mixed manifests with all rules switched on. | See S8 | None new |
| 9 | **Stacking, balance and stop order judged together** (refactor) | Support, stacking, balance, stop order, pallets and separation were each added as their own test on a candidate spot, and I understand the packer, the search and the repair step each call them in a slightly different way. I want one description of a placed item and one list of rules that all three go through, so a new rule is written once and applies everywhere. Nothing may change in the plans: save the outputs of a fixed set of runs first, then show the whole test suite passes and the same runs write byte-identical files. Bring the notes on how the program is organised up to date. | The whole test suite passes, the plan files and printed reports of the 80 runs are byte-identical before and after, and the notes show one rule list used by the packer, the search and the repair step. | A fixed set of 80 runs saved in scratch/ before the tidy-up starts, covering single containers, multi-stop routes, pallets, container mixes, search and repair, with every plan file, summary and checker report kept. | See S9 | None new |
| 10 | **Load sheets, step lists and drawings** (add) | The warehouse team needs something to work from. Produce a load sheet for each container: a numbered loading sequence a person can follow from the back wall to the door, with each box's position in plain words, and a drawing of each layer written as a plain image file. Since I cannot look at the pictures here, prove the drawings are right by counting pixels against the plan. | The loading sequence lists every box once in an order where each box's supports and everything behind it come earlier, as a test confirms; for the 6-box plan the count of pixels in each box's colour equals its footprint area in pixels exactly, and the image files have the stated width and height. | The 450-box five-stop plan and a 22-pallet plan from earlier sessions, drawn at 1 pixel per 10 mm, plus a small plan of 6 boxes whose layer drawing can be worked out by hand. | See S10 | None new |

## Session plans

### S1 — Manifests and a first packing (add)

**Turn-1 intent:** I need a container load planner in C++ called stowplan that takes a list of boxes and pallets and works out how to pack them into shipping containers in three dimensions, using few containers while keeping the load legal and safe. Start with the basics: read a manifest of boxes, each with length, width, height, weight and a count, and a container with its inside size, and place the boxes inside without overlaps, working in whole millimetres. Write the plan as a file listing every box with its position, and print how many fitted and how full the container is. Build a manifest generator too, including one that cuts a container into boxes so we know a perfect fill exists.

**Fixtures:** Three generated manifests from fixed seeds: 200 identical boxes of 600 by 400 by 400 mm, 500 mixed boxes of 12 sizes, and a perfect-fill manifest of 150 boxes made by cutting the 5898 by 2352 by 2393 mm container into pieces.

**Hidden checks:** The plan for the identical boxes shows room for 9 by 5 by 5, a capacity of 225, so all 200 fit and the printed fill is 57.8 percent; every plan passes a separate overlap-and-bounds test, and the mixed and perfect-fill runs print their fitted counts and fill.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Write the independent checker as its own command: given a manifest, a container and a plan file, it confirms every box is inside, none overlap, and counts match the manifest, and names the first offending pair otherwise. | The checker passes all three plans, and three planted faults, a box moved 1 mm into its neighbour, one poking 5 mm out of the door and one missing, are each named with box numbers. |
| With the checker in place | Fill the space better than simple rows: keep track of the free spaces left after each box and choose the next box and spot by a stated rule. | On the 500 mixed boxes the printed fill rises from the first method's figure to at least 80 percent, and the plan still passes the checker. |
| Where a manifest has faults | Report bad manifest lines with their line numbers: missing sizes, zero or negative values, a box bigger than the container in every direction, and counts that are not whole numbers. | A manifest with 6 planted faults prints 6 messages each naming the line and the fault, and no plan is written. |
| Next, for mixed units | Accept sizes in millimetres, centimetres, metres or inches and weights in kilograms or pounds, stated per file or per line, and convert once on the way in. | The same manifest written in 4 unit mixes produces byte-identical plan files, and an inch value such as 23.5 converts to 597 mm by the stated rounding rule. |
| Given clean unit handling | Add the usual container sizes as a built-in list plus a file of my own, with inside sizes, door opening size and payload, and refuse boxes that cannot pass the door. | The list prints 5 built-in types with their inside volume, and a 2,300 mm tall box is refused for a container whose door is 2,280 mm high though the inside is 2,393. |
| Once door limits apply | Print a plain summary of any plan: boxes placed and left behind by type, volume and weight loaded, fill percentage, and the length of floor used. | For the 200-box plan the summary prints 200 placed, 0 left, 19.2 cubic metres, 57.8 percent, and a floor length used that matches the furthest box face in the plan file. |

### S2 — Rotation, support and stacking rules (add)

**Turn-1 intent:** Real boxes have rules. Let each line of the manifest say which ways up the box may go, and make sure nothing hangs in mid-air: every box must rest on the floor or on boxes beneath it over most of its base. Then add stacking limits: how much weight may sit on top of a box, and boxes marked as nothing-on-top. The checker has to enforce all of this independently of the packer.

**Fixtures:** A generated manifest of 400 boxes of 15 sizes from a fixed seed: 30 percent may turn any way, 50 percent must stay upright but may turn on the floor, 20 percent are fixed; 60 are marked nothing-on-top and every box has a top-load limit between 50 and 800 kg.

**Hidden checks:** The plan passes the checker with zero boxes resting on less than 70 percent of their base, zero top-load limits exceeded and nothing on the 60 marked boxes, and a perfect-fill manifest with free rotation still reaches at least 90 percent fill.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Work out the load on each box properly: weight carried through several levels and shared among the boxes underneath in proportion to the area resting on each. | A hand-worked stack of a 120 kg box resting two thirds on one box and one third on another prints loads of 80 and 40 kg, and a three-level tower prints the sum on the bottom box. |
| Where a box overhangs | Let me set the support rule: the percentage of base that must be supported, and whether all four corners must rest on something. Report the least-supported box in each plan. | At 100 percent support the plan has no overhang at all, at 70 percent the least-supported box prints a figure at or above 70, and the corner rule is confirmed by the checker on 400 boxes. |
| With support adjustable | Group identical boxes into neat blocks and layers where that loses no space, since blocks load faster than a jigsaw. | For a manifest of 6 sizes with 80 of each, the plan prints at least 70 percent of boxes in blocks of 8 or more, and the fill is within 2 points of the ungrouped plan. |
| Should fragile and heavy goods share a container | Add weight classes so heavier classes go low and lighter ones high, and a fragile flag that keeps a box away from the door edge and under nothing heavy. | No box of the heavy class sits above a light one anywhere in the plan, as the checker confirms pair by pair, and fragile boxes carry at most their stated top load. |
| Next, for odd-shaped goods | Support cylinders such as drums and rolls: they stand upright or lie along the container, take up their bounding box, and lying rolls must be chocked by neighbours on both sides. | 40 drums of 600 mm diameter stand in rows, and every lying roll in the plan has a neighbour or wall within 20 mm on both sides, as listed in the output. |
| Having covered shapes | Explain every box left behind: for each, say which rule stopped it at the best spot found, so I know whether to relax a rule or book more space. | For a manifest that overfills the container by 30 boxes, the output lists each left-behind box with a named reason, and the reasons are counted by kind. |

### S3 — Weight limits and balance (add)

**Turn-1 intent:** A container that is full but lopsided gets rejected at the terminal. Enforce the payload limit, and work out the centre of gravity of the load along the length, across the width and in height. Keep it within limits I can set, such as within 5 percent of the middle lengthwise, and make the packer aim for that instead of just checking afterwards. Print the figures for every plan.

**Fixtures:** A generated manifest of 300 boxes from a fixed seed in which 40 dense boxes of 400 to 900 kg make up 70 percent of the weight, a container with a payload of 26,500 kg, and a hand-worked case of 4 boxes whose centre of gravity is known.

**Hidden checks:** The 4-box case prints the centre of gravity worked by hand to the millimetre, the 300-box plan prints a lengthwise offset within 5 percent of the middle and a crosswise offset within 3 percent, total weight stays under payload, and the checker recomputes the same figures.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the figures agree | Check the floor: there is a limit on weight per metre of length and on the pressure under any one item. Spread heavy items out, and flag any that need boards under them. | No one-metre stretch of the plan carries more than the set 4,500 kg, as a printed table by metre shows, and a 2,000 kg item on a 500 by 500 mm base is flagged as needing load spreading. |
| Where the load does not fill the container | A half-full container must not have everything at the front. Spread the load or state where blocking and bracing is needed, with the size of each gap. | For a manifest filling 55 percent of the floor the plan keeps the lengthwise offset within limits and prints each gap over 200 mm with its position and size. |
| With gaps listed | When the weight limit is hit before the space is, choose which boxes to leave behind using a priority field in the manifest instead of whatever came last. | With 31,000 kg offered against 26,500 kg payload the plan loads at most 26,500 kg, every left-behind box has a priority no higher than any loaded box of the same size, and the weight left is printed. |
| Next, for the road leg | Add a truck and trailer check: given where the container sits on a chassis, estimate the load on each axle group from the centre of gravity and compare with limits. | A hand-worked case of 20,000 kg centred 500 mm ahead of the middle of a 12 m span prints axle group loads of 10,833 and 9,167 kg, and a nose-heavy plan is flagged. |
| Should height matter for tipping | Keep the centre of gravity low: report its height and refuse plans above a set fraction of the inside height unless I allow it. | With the limit at 50 percent of inside height, a plan with dense boxes stacked high is reworked to bring the figure from the printed before value to under 1,196 mm. |
| Once the balance holds | Let me fix some boxes in place by hand in a file, such as a machine that must sit over the middle, and have the packer fill around them while keeping balance. | With 3 boxes pinned at given positions the plan keeps them exactly there, places the rest around them, and still passes the balance limits and the checker. |

### S4 — Packing 50,000 boxes in less time (optimise)

**Turn-1 intent:** Some of our consolidations run to tens of thousands of small parcels, so measure before we add more rules. Generate a manifest of 50,000 boxes across enough containers to hold them, time the packing, and tell me where the time and memory go: finding free space, testing support, working out loads. Speed up the worst part and report before and after times, with the plan files unchanged byte for byte.

**Fixtures:** A generated manifest of 50,000 boxes of 40 sizes from a fixed seed with rotation, stacking and balance rules on, plus manifests of 1,000, 5,000 and 20,000 boxes to show how time grows, and saved plan files from before the speed work.

**Hidden checks:** The output prints packing time and peak memory at 1,000, 5,000, 20,000 and 50,000 boxes before and after with a breakdown by part, the 50,000-box time after is lower, and all plan files are byte-identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the worst part is faster | Look at how the free spaces are kept: say how many there are at the peak, how they are searched, and whether stale or swallowed spaces are being tested again and again. | The output prints the peak number of free spaces and the number of spot tests before and after, the tests fall by a stated factor, and the plans are identical. |
| Next, for the support test | Finding which boxes lie under or beside a spot should not scan every placed box. Add a spatial lookup and print how many boxes are examined per test. | Boxes examined per support test drops from a figure near the number placed to a printed average under 20, with the same plans. |
| With the lookup shared | Time the checker on the 50,000-box plan as well, since it tests every pair in principle, and make it fast without making it share code with the packer. | The checker's time on 50,000 boxes is printed before and after, it finishes in under a stated number of seconds, and it still catches the three planted faults. |
| Should memory grow faster than the number of boxes | Print bytes used per box for each table, pack what is wasteful, and show the peak before and after. | Bytes per placed box are printed per table before and after, the total is lower, and a 200,000-box manifest now completes within the stated memory. |
| Where reading and writing take a real share | Time reading the manifest and writing the plan at 200,000 boxes and speed up the slower one without changing a byte of the plan file. | Read and write times at 200,000 lines are printed before and after, the slower is faster after, and the written file's checksum is unchanged. |
| Provided the plans still match | Add a timing command that prints these figures for any manifest and saves them to a file, and a test that fails if the 5,000-box case becomes more than a quarter slower. | The timing command prints the breakdown for a named manifest and writes a figures file, and the guard test reads it and passes. |

### S5 — Unloading order across several stops (add)

**Turn-1 intent:** Most of our containers deliver to several places. Give each box a stop number, and plan the load so that at every stop the boxes for that stop can be taken out through the door without moving anything meant for a later stop: nothing for a later stop in front of them or on top of them. Balance and stacking still have to hold. Show me the cost in lost space compared with ignoring the order.

**Fixtures:** A generated manifest of 450 boxes from a fixed seed for 5 stops with 60 to 130 boxes each, and a small hand-checkable case of 12 boxes for 3 stops.

**Hidden checks:** The checker confirms zero boxes blocked at any of the 5 stops, meaning no later-stop box lies between a box and the door or rests on it, the 12-box case matches the hand-worked order, and the output prints fill with and without the stop rule.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check balance after each stop too, not only at departure: once the first stop's goods are out, the rest must still be within limits, or the plan should say what to shift. | The output prints the centre of gravity after each of the 5 stops, every one is within limits, and a planted plan that goes tail-heavy after stop 2 is flagged at that stop. |
| With balance holding at every stop | Allow a little give: let me say that moving up to a set number of boxes at a stop is acceptable if it saves a container, and count the moves. | With up to 3 moves allowed per stop the plan fits a manifest that otherwise needs a second container, and the printed moves per stop are all 3 or fewer. |
| Where goods are also collected on the way | Add pick-ups: boxes that come aboard at a stop and go off at a later one, fitting into the space freed so far. | A route with 2 pick-ups of 40 boxes each prints a plan per leg, every leg passes the checker, and nothing collected at stop 2 blocks goods for stop 3. |
| Next, for side access | Some containers open along the side or at both ends. Let the container type say which faces open and use that when deciding what blocks what. | The same 450-box manifest in a container with doors at both ends prints a higher fill than the rear-door plan, and the checker applies the two-door blocking rule. |
| Should the stop order itself be open | When I do not fix the stop order, try the possible orders for up to 6 stops and report which packs best, alongside the order I would have guessed. | For 5 stops the output prints the fill for all 120 orders in summary, names the best, and its plan passes the checker. |
| Having the order chosen | Keep each consignee's goods together where possible, even within a stop, so a delivery is found in one place, and report how scattered each consignment is. | For 30 consignments the output prints the number of separate clumps each ended in, at least 25 of them in one clump, with fill within 2 points of the ungrouped plan. |

### S6 — Load plans verified by a second checker (reliability)

**Turn-1 intent:** Plans that are quietly wrong cost real money, so I want you to go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Throw thousands of seeded random manifests at the packer under every rule combination and check every plan with the independent checker and with a second, slower way of working out support, loads and balance. Tell me what you found.

**Fixtures:** 5,000 generated manifests from seeds 1 to 5,000, of 5 to 400 boxes, with random mixes of rotation, support, stacking, balance and stop rules, plus a slow reference calculation of support area, carried load and centre of gravity written only for the tests.

**Hidden checks:** The output lists each fault found beside the test added for it, and after the fixes all 5,000 plans pass the checker and agree with the reference figures to the millimetre and the kilogram.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the random runs come back clean | Go through awkward manifests on purpose: one box exactly the size of the container, boxes of 1 mm, zero boxes, a hundred thousand identical ones, weights of zero, and sizes at the top of the number range. Each must give a valid plan or a clear message, never a crash or a hang. | A test runs 40 such manifests, each returns a valid plan or a named message within a stated time, and none overflows a size or volume calculation. |
| Whenever sizes meet exactly | Boxes that touch face to face, or fill a gap with nothing to spare, are where rounding goes wrong. Test exact fits in every direction and confirm touching is never called overlapping and a 1 mm overlap always is. | All 200 generated perfect-fill manifests are checked as valid with 100 percent fill when given their generating plan, and shifting any single box by 1 mm is always caught. |
| Next, for damaged files | Make every reader hold up against broken input: plan files and container files cut off halfway, with repeated box numbers, positions that are not numbers, or the wrong number of fields. | A generated folder of 80 broken files, each damaged in one named way, gives 80 messages naming file and line, with no crash and no partly loaded plan. |
| In case the result depends on the order of the manifest | Decide what should happen when the same manifest is listed in a different order, and make runs repeatable: the same input and seed must write the same bytes on every run. | Two runs on each of 100 manifests write byte-identical plans, and the output states whether line order may change the plan and proves the stated behaviour on shuffled copies. |
| Where a save could be cut short | Make sure a half-written plan never replaces a good one: write under a temporary name and swap it in when complete, proved by stopping the save at several points. | A test stops the save at 8 points, and each time the old plan file is still complete and passes the checker, with no partial file under the final name. |
| Having covered inputs and saves | Check the multi-stop logic the hard way: for each generated plan, actually take the boxes out stop by stop in a small unloading model and confirm each one has a clear straight path to the door. | The unloading model agrees with the checker on all 1,000 multi-stop plans, and every disagreement found before the fixes is kept as a named test. |

### S7 — Pallets and a mix of containers (add)

**Turn-1 intent:** Two things I do every day. First, build pallets: stack boxes onto pallets of a given size and height limit, then load the pallets into the container as single items that cannot be turned on their side. Second, when one container is not enough, choose how many and which types to book, each with a cost, so the total cost is as low as possible, and show how close that is to the least that could ever be needed.

**Fixtures:** A generated order of 1,800 boxes from a fixed seed to go on 1200 by 800 mm pallets with a 1,600 mm height limit, and a generated shipment of 3,000 mixed boxes with three container types costing 1,000, 1,800 and 1,950.

**Hidden checks:** Every pallet passes the checker with no overhang beyond its edge and height at or under 1,600 mm including the 144 mm pallet, the container plan for the 3,000 boxes prints the types chosen and total cost, and the container count is within one of the printed lower bound from volume and weight.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make pallets stable: interlock layers by turning alternate layers where the box sizes allow, and report how many layers on each pallet are interlocked. | For 400 by 300 mm boxes on a 1200 by 800 pallet the output prints 8 boxes per layer with alternate layers turned, and every box above the first layer rests on at least two boxes of the layer below. |
| With stable pallets | Let pallets be stacked on each other where their top is flat and their load limit allows, and keep mixed-height pallets from wasting the space above them. | Two 1,100 mm pallets are stacked under a 2,393 mm roof where the lower one's top-load limit allows, and the output prints how many floor positions were saved. |
| Next, for the floor layout | Place pallets on the floor in the standard patterns, straight, turned and mixed, and pick the pattern that gets the most positions for each container type. | A container 12,032 mm long and 2,352 wide prints 25 positions for 1200 by 800 pallets in the mixed pattern against 20 straight, and the 5,898 mm one prints 11 against 8. |
| Should the cheapest mix leave one container nearly empty | Report the fill of each container, and offer the alternative of leaving the lowest-priority goods for the next sailing with the saving printed. | For a shipment that puts 6 percent of the volume in a last container, the output offers dropping 41 named boxes of lowest priority and prints the cost with and without that container. |
| Where goods must not travel together | Add rules between goods: classes that may not share a container, and classes that must be kept a set distance apart inside one. | With two classes barred from sharing, no container in the plan holds both, and with a 2,000 mm separation rule the smallest printed distance between the two classes is at least 2,000 mm. |
| Once separation rules hold | Balance the weight across containers as well as within them, so no container is near its payload while another is light, when that costs no extra container. | For 4 containers the printed weights differ by no more than 15 percent from their average, and the container count and cost are unchanged. |

### S8 — Improving search for tighter loads (add)

**Turn-1 intent:** The first plan is rarely the best one. Add a search that keeps improving a plan for as long as I allow, by reordering, turning and regrouping boxes, and stops when time runs out or it has stopped getting better. It must give the same answer for the same seed, never return a plan that breaks a rule, and show me how the fill improved along the way. Use the perfect-fill manifests to show how close it gets.

**Fixtures:** 50 generated perfect-fill manifests of 60 to 300 boxes from fixed seeds, where 100 percent fill is known to be possible, and 20 mixed manifests with all rules switched on.

**Hidden checks:** On the 50 perfect-fill manifests the average fill after search is printed alongside the first plan's and is at least 5 points higher, every plan passes the checker, and two runs with the same seed and step limit write byte-identical plans.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the search improves on the first plan | Limit the search by a number of steps as well as by time, so results can be repeated exactly on any machine, and print the best fill after every thousand steps. | A run limited to 20,000 steps prints 20 progress lines with fill that never goes down, and the same limit on a second run gives the same lines. |
| With step limits in place | Use several processor cores: run independent searches from different seeds and keep the best, with the result depending only on the seeds, not on timing. | Runs with 1, 4 and 8 threads over the same 8 seeds write the same final plan, and the printed time falls with more threads. |
| Where the goal is not only space | Let me weigh the goals: fewest containers first, then balance, then fewest loose single boxes, and print the score for each goal before and after. | With balance weighted up, the lengthwise offset after search is smaller than before while the container count is no worse, and each goal's score is printed. |
| Next, for small jobs | For manifests of up to about 12 boxes, find the true best plan by trying everything sensible, and use it to measure how far the search falls short. | On 100 generated manifests of 8 to 12 boxes the exhaustive answer and the search answer are printed side by side, and the search matches the best on at least 90. |
| Should a late change arrive | When a few boxes are added or removed after a plan was made, repair the existing plan with as few moves as possible instead of starting again. | Adding 10 boxes to a 300-box plan moves at most a printed 25 existing boxes, the result passes the checker, and a from-scratch plan is printed for comparison. |
| Having repair in place | Answer the planner's question directly: given this plan, how many more of a named box size could still go in, and where. | For a plan at 82 percent fill the output prints that 14 more boxes of 600 by 400 by 400 fit, lists their positions, and the checker accepts the plan with them added. |

### S9 — Stacking, balance and stop order judged together (refactor)

**Turn-1 intent:** Support, stacking, balance, stop order, pallets and separation were each added as their own test on a candidate spot, and I understand the packer, the search and the repair step each call them in a slightly different way. I want one description of a placed item and one list of rules that all three go through, so a new rule is written once and applies everywhere. Nothing may change in the plans: save the outputs of a fixed set of runs first, then show the whole test suite passes and the same runs write byte-identical files. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set of 80 runs saved in scratch/ before the tidy-up starts, covering single containers, multi-stop routes, pallets, container mixes, search and repair, with every plan file, summary and checker report kept.

**Hidden checks:** The whole test suite passes, the plan files and printed reports of the 80 runs are byte-identical before and after, and the notes show one rule list used by the packer, the search and the repair step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first pass leaves the files identical | Sizes, positions, weights and turned orientations are handled with loose numbers in many places. Give them proper small types so that mixing a length with a weight, or forgetting to turn a box, will not compile. | The build succeeds, a test file that mixes a length with a weight fails to compile as intended, and the 80 runs are byte-identical. |
| With types in place | The free-space bookkeeping exists in the packer and again in the pallet builder. Make it one component used by both. | The output shows one free-space component used in both places, and pallet plans and container plans from the saved runs are unchanged. |
| Where the readers and writers repeat themselves | Give manifests, container lists, pinned-box files and plan files one shared reading layer for units, line numbers and messages, so a new file kind is a small addition. | The 80 broken files from the fault hunt give the same messages as before, and every file written from the saved runs is byte-identical. |
| Now that the pieces are shared | Prove it by adding one small new rule, a maximum stack height in number of boxes per goods class, in one place, and say how many files it touched. | With a limit of 3 high for one class no stack of that class exceeds 3 in packer, search or repair output, the checker enforces it separately, and runs that do not use it are byte-identical. |
| Before going further | The command options have grown by copying. Read the common ones in one place, keep the printed help exactly as it is, and remove code that is no longer used. | The help text and the output of every command over the saved runs are identical before and after, and the output lists the removed routines with line counts. |
| Following that clear-out | Tidy the tests the same way: shared builders for manifests and plans instead of repeated set-up, without dropping a test, and print the count before and after. | The printed test count after is no lower than before, every test passes, and the output names the shared builders that replaced repeated code. |

### S10 — Load sheets, step lists and drawings (add)

**Turn-1 intent:** The warehouse team needs something to work from. Produce a load sheet for each container: a numbered loading sequence a person can follow from the back wall to the door, with each box's position in plain words, and a drawing of each layer written as a plain image file. Since I cannot look at the pictures here, prove the drawings are right by counting pixels against the plan.

**Fixtures:** The 450-box five-stop plan and a 22-pallet plan from earlier sessions, drawn at 1 pixel per 10 mm, plus a small plan of 6 boxes whose layer drawing can be worked out by hand.

**Hidden checks:** The loading sequence lists every box once in an order where each box's supports and everything behind it come earlier, as a test confirms; for the 6-box plan the count of pixels in each box's colour equals its footprint area in pixels exactly, and the image files have the stated width and height.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Draw side and end views as well as layers from above, with each stop in its own colour and a key written to a text file beside the image. | The side view of the five-stop plan has 5 colours whose pixel counts match the projected areas computed from the plan, and the key file names each colour's stop. |
| With drawings checked by numbers | Make the step list practical: group steps into the blocks and layers a loader would build, say which way up each box goes, and mark where to check balance or add bracing. | For the block plan of 6 sizes the step list has fewer than a fifth as many steps as boxes, each step names size, count, orientation and position, and bracing notes appear at the gaps listed earlier. |
| Next, for the paperwork | Write a packing list and weight declaration per container: goods by consignee and stop, total gross weight, centre of gravity and the limits it was checked against, as text and as a comma-separated file. | The declared total weight equals the sum of the manifest weights of the loaded boxes to the kilogram, and both file forms have one row per consignment with matching totals. |
| Should two plans need comparing | Add a comparison of two plans for the same manifest: containers, cost, fill, balance, boxes left behind and number of boxes that moved. | Comparing the first plan and the searched plan for one manifest prints each figure for both, with the fill difference equal to the two summaries' difference. |
| Where a booking covers many containers | Run a whole booking folder in one go: every manifest planned, checked, drawn and reported, with one summary table and a count of any that failed. | A generated folder of 25 manifests with one deliberately broken produces 24 sets of files, a summary of 25 rows, and a final line saying 1 failed with its reason. |
| Once batches run | Let a small settings file hold my usual rules and limits, support percentage, balance limits, colours and container list, and show which setting each figure in a report came from. | Changing the support setting from 70 to 85 in the file changes the least-supported figure in the report accordingly, and the report footer lists every setting used. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/DIVERSE_50.md)
