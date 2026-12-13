# pipe-network-hydraulics-solver fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A hand-worked case of two pipes in series and two in parallel with the answer in a comment; a generated tree network of 60 junctions where each pipe's flow is simply the sum of demands beyond it; and a generated looped grid of 100 junctions built backwards, by choosing heads first and deriving the demands that make them exact. |
| 2 | A hand-worked case of one pump lifting from a low reservoir to a high one through one pipe, where the operating point is the crossing of two written-out curves; and a generated network of 80 junctions fed by two pump stations of three pumps each. |
| 3 | A hand-worked single tank drained through one pipe at a known rate; a generated town of 150 junctions with two tanks, one pump station and three demand patterns for homes, shops and industry with a morning and an evening peak. |
| 4 | Hand-worked single-valve cases for each of the five kinds; and a generated hillside town of 200 junctions in three pressure zones separated by 6 pressure-reducing valves, with 4 check valves and 2 flow-control valves. |
| 5 | A generator of awkward networks: zero-demand junctions, pipes of near-zero and of 100-kilometre length, diameters from 10 millimetres to 3 metres in one network, flows near zero where friction laws change, two reservoirs at equal level, dead ends, a tank at exactly full; plus 400 seeded random looped networks built backwards from chosen heads, and a slow but simple loop-by-loop balancing method written separately. |
| 6 | The 150-junction town with a control file of 8 simple controls and 5 if-then rules, an electricity price table with a cheap night band and a costly evening band, and a hand-worked pump that runs 6 hours at a known power. |
| 7 | Fifteen saved networks covering every feature so far (plain, both friction formulas, pumps at three speeds, tanks, each valve kind, zones, controls, rules, leakage, pressure-driven delivery), each with its stored node table, link table, event log and cost report. |
| 8 | A hand-worked single pipe where water takes exactly 2 hours end to end; a hand-worked junction mixing two inflows of known strength; and the 150-junction town with two sources dosed at different chlorine levels, run for 5 days so that the pattern settles. |
| 9 | A seeded generated city of 20,000 junctions, 24,000 pipes, 40 pumps, 15 tanks and 60 valves with demand patterns, and the stored node and link tables for hours 0, 8 and 18 from the present code; timings from an optimised build. |
| 10 | The 200-junction hillside town with 40 junctions marked as hydrants; a list of its 30 largest mains for the break study; and a calibration case where the generator ages the pipes in three groups by hidden roughness factors and writes 25 pressure readings and 6 flow readings taken from the aged network. |
