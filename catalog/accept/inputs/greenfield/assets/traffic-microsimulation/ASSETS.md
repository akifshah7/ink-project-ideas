# traffic-microsimulation fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated town network file with 120 junctions and 340 road sections, each with 1 to 3 lanes, a length, a speed limit and a list of allowed turns. |
| 2 | A generated straight road of 10 km with 50 vehicles placed at 40 m spacing behind a leader driving at a steady 20 metres per second. Plus a generated three-lane road of 5 km carrying 600 seeded vehicles with wished speeds between 20 and 35 metres per second. |
| 3 | A generated four-arm junction with a two-stage light plan of 60 seconds, and a second junction with give-way signs on the minor road, each fed 800 vehicles an hour. |
| 4 | A set of 40 seeded sample runs covering every feature so far (straight road, braking line, ring, three-lane road, lane drop, signalled junction, give-way junction, roundabout, corridor), with their logs and summaries saved to scratch/ before the tidy-up. |
| 5 | A generated trip table of 8 zones by 8 zones for each of 24 hours, totalling about 12,000 trips, on the 340-section town. |
| 6 | The generated 5,000-section grid town with a seeded 40-zone trip table of 100,000 trips over 24 hours, with the summary and the per-vehicle trip file saved to scratch/ before any change. |
| 7 | A generated incident file that blocks one lane of a two-lane main road from 08:00 to 08:45 and shuts a side road from 12:00 to 14:00, on the town with a 12,000-trip day. Plus a generated bus line of 12 stops along the main road with a bus every 10 minutes from 06:00 to 22:00, running in the same traffic. |
| 8 | Generated copies of every kind of input file (network, signal plans, trip table, incidents, bus lines and timetable), each damaged on purpose in many ways and kept in scratch/. Plus a set of tiny networks whose answers can be worked out by hand, and one overloaded town with three times the normal demand. |
| 9 | A generated corridor of five signalled junctions with fixed 90-second plans and measured arrivals of 400 to 1,200 vehicles an hour on each arm. |
| 10 | A generated base town with a 12,000-trip day and three option files: a new link between two junctions, one closed road, and a new signal plan. Plus a generated survey for the town: hourly counts at 30 count points and travel times on 8 timed sections, produced from a hidden set of driver settings plus small random noise, and a second set of 15 held-back count points. |
