# delivery-route-optimiser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator that writes a day of 200 stops with weights of 1 to 40 kilograms around one depot and 12 vans of 600 kilograms each, plus a small hand-worked case of 6 stops and 2 vans whose best plan is written out in a comment. |
| 2 | A generated day of 300 stops where 40 percent have a two-hour window, 20 percent a one-hour window and the rest are open all day, with service times of 3 to 12 minutes; the generator first lays out 15 hidden routes that meet every window so a feasible plan is known to exist. |
| 3 | The 300-stop time-window day; a generated ring day of 120 stops spread evenly on four circles around the depot with vans sized to hold exactly one circle, so the best total is known from geometry; and 200 tiny days of 7 stops for comparison against trying every order. |
| 4 | A generator of awkward days: stops on top of each other, a stop at the depot, zero-weight parcels, windows one minute wide, windows that close before the depot opens, a single stop, no stops at all, 1,000 stops with one van, and distance tables with zeros and very large entries; plus 500 seeded random days of 20 to 150 stops. |
| 5 | A generated day of 400 stops with windows and a fleet of 6 small vans, 10 medium vans and 4 lorries with different limits and costs, some starting at 06:00 and some at 10:00; and a hand-worked route of 9 stops where the break must fall between the fourth and fifth stop. |
| 6 | A seeded generated day of 2,000 stops with windows, 120 mixed vehicles and a full distance table, a fixed budget of search rounds, and the stored plan and total that the present code reaches from seed 7; timings from an optimised build. |
| 7 | A generated day of 350 plain deliveries plus 80 pickup-and-delivery pairs across three depots with 10, 8 and 6 vehicles; and a small hand-worked case with 3 pairs and one van where only one order of the six visits is feasible. |
| 8 | Twelve saved days covering every feature so far (plain, windows, soft windows, mixed fleet, breaks, two trips, pairs, three depots, crates, ride limits, 2,000 stops, and the awkward set), each with its stored plan, timetable and report from a fixed seed and round budget. |
| 9 | A generated 400-stop day with its morning plan and a seeded event script: at 10:30 thirty new orders arrive, at 11:15 one van breaks down with 14 stops left, at 12:00 ten stops cancel, and two drivers report 25 minutes behind. |
| 10 | The 400-stop mixed-fleet day and a scenario file describing five variations of it: one van fewer, one lorry swapped for two vans, all one-hour windows widened to two, overtime banned, and the third depot closed. |
