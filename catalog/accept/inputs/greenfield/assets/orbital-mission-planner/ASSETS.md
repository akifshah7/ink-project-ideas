# orbital-mission-planner fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated system file with one star, four planets and two moons (masses, radii, starting positions and speeds) plus one craft in a 7,000 km circular orbit around the second planet. |
| 2 | samples/celestrak/: orbit element sets for a few hundred real satellites in the usual two-line text form, treated here as plain orbit shapes around the Earth. Plus a seeded set of 2,000 random orbits around one generated planet, each given as position and speed, covering stretch from 0 to 0.95 and tilt from 0 to 180 degrees. |
| 3 | samples/horizons/: daily position-and-speed tables for the Sun, the eight planets and the Moon over a few years, as published by JPL Horizons. Plus the generated seven-body system from session one with a craft on a slow path that passes within 50,000 km of the third planet, and a generated flattened planet with a thin-air table of density at 20 heights and a craft of 500 kg and 4 square metres in a 400 km orbit tilted 51 degrees. |
| 4 | samples/celestrak/: the real satellite element sets, plus copies of some of them damaged on purpose in scratch/ (a wrong check digit, a line cut short, letters where a number belongs). samples/horizons/: the real planet tables. Plus generated orbits right on the awkward edges: exactly circular, exactly flat, tilt of exactly 180 degrees, speed exactly at escape. |
| 5 | A generated planet with a craft in a 7,000 km circular orbit and a target circular orbit at 42,000 km. Plus two generated planets on circular orbits at 1.0 and 1.6 distance units and a search range of 800 leaving days by 800 arrival days. |
| 6 | The two-planet 300 by 300 date grid (90,000 cells) and the generated seven-body system run for 100 years, with their outputs saved to scratch/ before any change so they can be compared afterwards. |
| 7 | A generated planet of known mass and radius with a set of 20 incoming paths at different arrival speeds and pass heights from 500 km to 100,000 km. |
| 8 | A generated burn list of six burns totalling 4.2 km/s for a craft with 1,200 kg dry mass and an engine of stated exhaust speed. |
| 9 | A set of 40 sample commands covering every feature so far (orbits, conversions, all-bodies runs, transfers, date grids, swing-bys, budgets), with their outputs saved to scratch/ before the tidy-up. |
| 10 | A generated mission file holding the seven-body system, one craft, four dated burns and a launch date, about 80 lines long, with a stated error of 0.5 percent in size and 0.2 degrees in direction on every burn for the sensitivity runs. |
