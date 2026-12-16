# airline-disruption-recovery-planner fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated one-day schedule from a fixed seed with 30 airports in 6 time zones, 120 aircraft of 3 fleet types and 800 flights, plus a hand-worked line of 6 flights for one aircraft with known gaps between them. |
| 2 | The 800-flight day with 12 generated event files of rising severity, from one late aircraft to a 3-hour closure of the busiest airport, and a hand-worked small day of 12 flights with 2 events. |
| 3 | 40 generated small cases of up to 8 flights and 3 aircraft whose best cost a test finds by trying every possibility, and the 800-flight day with 10 planted disruptions for each of which the generator knows a swap that removes all knock-on delay. |
| 4 | Saved in scratch/ before any change: 50 outputs covering do-nothing reports for the 12 event files, aircraft plans for the 40 small cases and the planted disruptions, and query output. |
| 5 | 600 generated crew members, captains, first officers and cabin crew, in 250 pairings over the 800-flight day with 40 reserves at 5 bases, and 30 small cases of up to 6 flights and 4 crews with the best answer found exhaustively in a test. |
| 6 | A 3,000-flight day with 400 aircraft, 2,000 crew and 40 events generated in memory from a fixed seed and not written to disk, with the plan costs and a checksum of the change lists recorded before any change, plus the 70 small cases with exhaustive answers. |
| 7 | The 60,000 passengers in about 22,000 booking groups, a file under 3 MB, over the 800-flight day with the plans from earlier sessions, and 30 small cases of up to 6 groups and 5 flights with the best cost found exhaustively in a test. |
| 8 | 500 seeded random days of 200 flights with 1 to 15 random events each, generated in memory, and a folder in scratch/ of 150 broken schedule, event, crew and booking files, each damaged in one named way with the message expected. |
| 9 | 30 seeded days of 800 flights with 5 to 20 events carrying known-at times, the full crew and booking data, and 20 small joint cases whose best total cost a test finds exhaustively. |
| 10 | The 30 seeded days with events, crews and bookings, and for one small day an expected set of instruction files written by hand. |
