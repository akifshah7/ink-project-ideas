# orbital-mission-planner — Orbital mission planner

## Persona

Space-systems student who asks for each feature to be shown on realistic invented missions and on the real planet tables and satellite orbit sets, and goes by what the written output says.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The folder starts as a Cargo binary with src/main.rs for a command called `orbit`; its first smoke check prints the period of a 7,000 km circular orbit around a test planet and exits with code 0. Use only the Rust standard library, no outside crates and no network. samples/ already holds real data staged before the first session: planet position tables from JPL Horizons and satellite orbit element sets from CelesTrak. Generated systems, big run outputs and timing files go in scratch/, which is not kept in the repository.

## Product thinking

I am a space-systems student and I need a planner I can run on my own machine to work through mission design exercises for an invented planetary system, with published positions of the real planets and real satellite orbit sets on hand to prove the sums. Orbits are hard to get right: small step errors pile up over hundreds of revolutions, angles wrap, near-circular and near-flat orbits break the usual formulas, and the pull of several bodies at once has no neat answer. The product needs an orbit propagator, conversions between position-and-speed and orbit shape, transfer and launch-window search, swing-bys, a fuel and staging budget, saved mission files, and reports that say how sensitive a plan is to small errors.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Two-body orbits** (add) | The goal is an orbital mission planner in Rust called orbit, for working through mission design exercises in an invented planetary system. To start, make up a small planetary system with a star, four planets and a couple of moons, and let me put a craft in orbit around one body and step it forward in time. Print position, speed and total energy at chosen times. | Printed rows at ten chosen times show position, speed and total energy, with energy the same to at least six digits and the craft back at its start point after one period. | A generated system file with one star, four planets and two moons (masses, radii, starting positions and speeds) plus one craft in a 7,000 km circular orbit around the second planet. | See S1 | None new |
| 2 | **Orbital elements and conversions** (add) | I want to describe an orbit by its shape instead of raw position and speed: size, stretch, tilt, the direction it points, and where the craft is along it. Convert both ways, and try it on the real satellite orbit sets in samples/celestrak/ as well as on made-up orbits. | Converting a sample state to the six shape values and back prints the original position and speed to within one part in a billion. Every real element set whose two line check digits are right is read, the count read is printed beside the count of sets in the folder, and for each the period worked out from the converted orbit size matches the laps-per-day figure written in the set to the printed tolerance. | samples/celestrak/: orbit element sets for a few hundred real satellites in the usual two-line text form, treated here as plain orbit shapes around the Earth. Plus a seeded set of 2,000 random orbits around one generated planet, each given as position and speed, covering stretch from 0 to 0.95 and tilt from 0 to 180 degrees. | See S2 | None new |
| 3 | **Multi-body integration and small extra forces** (add) | Now let every body pull on the craft and on each other at once, so I can see what really happens over a long flight. Prove it on the real planet tables in samples/horizons/ by starting from one date and seeing how close you land to the published positions a year later. Then add the small extra effects for a craft near a planet: a slightly flattened planet, thin upper air that drags, and light pressure from the star. | A one-year run of the generated system prints every body and the craft at monthly marks with total energy and total spin constant to the printed tolerance. A one-year run started from the first row of the real tables prints, for each planet, the gap to the published position on the last date, each under the stated distance. A 30-day run near the flattened planet with each extra effect on by itself prints a non-zero position shift for each, and with all three off the path matches the clean two-body result. | samples/horizons/: daily position-and-speed tables for the Sun, the eight planets and the Moon over a few years, as published by JPL Horizons. Plus the generated seven-body system from session one with a craft on a slow path that passes within 50,000 km of the third planet, and a generated flattened planet with a thin-air table of density at 20 heights and a craft of 500 kg and 4 square metres in a 400 km orbit tilted 51 degrees. | See S3 | None new |
| 4 | **Hardening orbits, conversions and long runs** (reliability) | Before I build mission plans on top of this, go looking for faults yourself in everything built so far: the two-body stepper, the closed-form jump, the conversions, the all-bodies runs and the extra forces. Feed them awkward and broken input, compare results against a second independent way of working out the same answer, and fix whatever you find, each fix with a test that would have caught it. Tell me what you found. | The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, and no run prints a not-a-number value. | samples/celestrak/: the real satellite element sets, plus copies of some of them damaged on purpose in scratch/ (a wrong check digit, a line cut short, letters where a number belongs). samples/horizons/: the real planet tables. Plus generated orbits right on the awkward edges: exactly circular, exactly flat, tilt of exactly 180 degrees, speed exactly at escape. | See S4 | None new |
| 5 | **Transfers and launch windows** (add) | Plan the engine burns to move a craft from one circular orbit to another around the same body, and tell me the speed change and the travel time. Then, for a trip from one planet to another, search a range of leaving dates and arrival dates and tell me the cheapest combinations. | The plan prints two burns with their speed changes and the travel time, matching the hand-worked values for those two radii to four digits. A coarse 20 by 20 date search prints the five cheapest date pairs with their costs, and the cheapest lies near the half-ellipse transfer time between the two orbits. | A generated planet with a craft in a 7,000 km circular orbit and a target circular orbit at 42,000 km. Plus two generated planets on circular orbits at 1.0 and 1.6 distance units and a search range of 800 leaving days by 800 arrival days. | See S5 | None new |
| 6 | **Faster searches and long runs** (optimise) | The date search and the long all-bodies runs are where the waiting is. Measure first: time a 300 by 300 date grid and a 100-year run of the seven-body system, tell me where the time goes in each, then make them faster. Report the numbers before and after, and show that the answers have not moved. | The reply gives a breakdown of where the time went, the run time before and after for both workloads, and a comparison showing the grid file and the 100-year final states are identical to the ones saved before the change. | The two-planet 300 by 300 date grid (90,000 cells) and the generated seven-body system run for 100 years, with their outputs saved to scratch/ before any change so they can be compared afterwards. | See S6 | None new |
| 7 | **Gravity assists** (add) | Let me use a close pass by a planet to bend the path and gain speed without burning fuel. Tell me how much turn and speed I get for a given pass height. | For each pass the output prints turn angle and speed gained in the star's frame, speed relative to the planet is equal coming in and going out, and turn falls as pass height rises. | A generated planet of known mass and radius with a set of 20 incoming paths at different arrival speeds and pass heights from 500 km to 100,000 km. | See S7 | None new |
| 8 | **Fuel and staging budget** (add) | Turn a list of burns into a fuel budget: given engine efficiency and dry mass, tell me how much propellant each burn needs and what mass is left. | A table prints propellant used and mass left after each burn, and the starting mass over final mass equals the value from the rocket equation to five digits. | A generated burn list of six burns totalling 4.2 km/s for a craft with 1,200 kg dry mass and an engine of stated exhaust speed. | See S8 | None new |
| 9 | **One shared plan description** (refactor) | Transfers, date searches, swing-bys and the fuel budget have each grown their own way of describing a craft, its burns and its dates, and each reads its arguments and units on its own. Tidy that up: one shared description of bodies, craft, burns and dates that every command uses, so that keeping a whole mission in one file becomes easy next. Nothing may behave differently. Save the output of a set of sample commands before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date. | The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised name the shared plan description and which commands use it. | A set of 40 sample commands covering every feature so far (orbits, conversions, all-bodies runs, transfers, date grids, swing-bys, budgets), with their outputs saved to scratch/ before the tidy-up. | See S9 | None new |
| 10 | **Mission files and sensitivity reports** (add) | I want a mission kept as one file: the system, the craft, the burns, the dates. Save it, reopen it, and re-run it to the same answer. Then tell me how fragile the plan in that file is: if a burn is off by a little in size or direction, how far do I miss at the end? | Saving, reopening and re-running the mission prints the same arrival state digit for digit, and the saved-again file is byte-identical to the first. For each burn the output prints the final miss caused by a small size error and by a small direction error, and with zero error the miss is zero. | A generated mission file holding the seven-body system, one craft, four dated burns and a launch date, about 80 lines long, with a stated error of 0.5 percent in size and 0.2 degrees in direction on every burn for the sensitivity runs. | See S10 | None new |

## Session plans

### S1 — Two-body orbits (add)

**Turn-1 intent:** The goal is an orbital mission planner in Rust called orbit, for working through mission design exercises in an invented planetary system. To start, make up a small planetary system with a star, four planets and a couple of moons, and let me put a craft in orbit around one body and step it forward in time. Print position, speed and total energy at chosen times.

**Fixtures:** A generated system file with one star, four planets and two moons (masses, radii, starting positions and speeds) plus one craft in a 7,000 km circular orbit around the second planet.

**Hidden checks:** Printed rows at ten chosen times show position, speed and total energy, with energy the same to at least six digits and the craft back at its start point after one period.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Run a craft for 1,000 revolutions and report how far energy and the orbit period drift, then add a better stepping method that keeps the drift under a stated limit. | The 1,000-revolution report prints energy and period drift for the old and the new stepping method, and the new method's drift is below the limit named in the output. |
| With the energy drift reported for both stepping methods | Add an exact closed-form way to jump to any time on an ellipse and compare it with the stepped result at 500 sample times. | A comparison over 500 sample times prints the largest position gap between the closed-form jump and the stepped path, and it is under the stated tolerance. |
| Now that the closed-form jump and the stepped path agree | Handle escape paths too, where the craft is fast enough never to come back, and report the leaving speed far from the body. | For a craft started above escape speed, the printed far-away speed matches the value worked out from its energy to six digits. |
| When escape paths give the right far-away speed | Detect when a path dips below the body's surface and stop there with the time, place and speed of impact. | A path aimed below the surface stops early and prints impact time, place and speed, with the impact distance equal to the body's radius. |
| As soon as an impact stops a run with its time and place | Let me give times in seconds, hours, days or orbit periods, and reject bad input such as a negative mass or a craft starting at the body's centre with a clear message. | The same run given in seconds, hours, days and periods prints identical states, and a negative mass or a start at the centre exits with a named error and a non-zero code. |
| Given clean rejections of bad input | Save a propagated path of several thousand points to a file, reopen it, and confirm the reopened numbers match to the last printed digit. | A saved path of 5,000 points reloads and a text comparison of the printed original and reloaded tables shows no differing line. |

### S2 — Orbital elements and conversions (add)

**Turn-1 intent:** I want to describe an orbit by its shape instead of raw position and speed: size, stretch, tilt, the direction it points, and where the craft is along it. Convert both ways, and try it on the real satellite orbit sets in samples/celestrak/ as well as on made-up orbits.

**Fixtures:** samples/celestrak/: orbit element sets for a few hundred real satellites in the usual two-line text form, treated here as plain orbit shapes around the Earth. Plus a seeded set of 2,000 random orbits around one generated planet, each given as position and speed, covering stretch from 0 to 0.95 and tilt from 0 to 180 degrees.

**Hidden checks:** Converting a sample state to the six shape values and back prints the original position and speed to within one part in a billion. Every real element set whose two line check digits are right is read, the count read is printed beside the count of sets in the folder, and for each the period worked out from the converted orbit size matches the laps-per-day figure written in the set to the printed tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a clean first conversion there and back | Convert 2,000 random orbits there and back and report the worst round-trip error. | The round-trip run over 2,000 orbits prints the worst position and speed error and the index of the orbit that caused it. |
| Where the worst round-trip errors sit on circular or flat orbits | Fix the special cases: perfectly circular, perfectly flat, and both at once, where some angles have no meaning, and say which angles were set by convention. | Tests for a circular, a flat and a circular-and-flat orbit pass, and the output names which angles were set to zero by convention in each case. |
| With the special cases settled by convention | Add the three ways of measuring where the craft is along the orbit and convert between them, including for very stretched orbits where the simple method converges slowly. | A table for stretch 0.1, 0.9 and 0.999 shows the three along-orbit angles converting there and back within tolerance, with the iteration count printed for each. |
| Should the very stretched orbits converge in a sensible number of rounds | Report closest and farthest distance, period, and speed at both ends for any orbit, and flag orbits whose closest point is under the surface. | The printed closest distance, farthest distance, period and end speeds match hand-worked values for a test orbit, and an orbit dipping under the surface carries a flag. |
| Now that closest and farthest distances print correctly | Let me express an orbit around a moon in the frame of its planet or of the star and convert between them at a given date. | A moon orbit converted to the planet frame, then the star frame, then back at one date prints the starting values again within tolerance. |
| Assuming the frame change returns the starting values | Read a text file of 500 orbits in either description, convert them all, and list the lines that could not be read with the reason. | A generated 500-line file with 12 planted bad lines converts 488 orbits and lists the 12 line numbers each with a reason. |

### S3 — Multi-body integration and small extra forces (add)

**Turn-1 intent:** Now let every body pull on the craft and on each other at once, so I can see what really happens over a long flight. Prove it on the real planet tables in samples/horizons/ by starting from one date and seeing how close you land to the published positions a year later. Then add the small extra effects for a craft near a planet: a slightly flattened planet, thin upper air that drags, and light pressure from the star.

**Fixtures:** samples/horizons/: daily position-and-speed tables for the Sun, the eight planets and the Moon over a few years, as published by JPL Horizons. Plus the generated seven-body system from session one with a craft on a slow path that passes within 50,000 km of the third planet, and a generated flattened planet with a thin-air table of density at 20 heights and a craft of 500 kg and 4 square metres in a 400 km orbit tilted 51 degrees.

**Hidden checks:** A one-year run of the generated system prints every body and the craft at monthly marks with total energy and total spin constant to the printed tolerance. A one-year run started from the first row of the real tables prints, for each planet, the gap to the published position on the last date, each under the stated distance. A 30-day run near the flattened planet with each extra effect on by itself prints a non-zero position shift for each, and with all three off the path matches the clean two-body result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a step size that shrinks during close passes and grows in open space, and report how many steps it took against the fixed-step run. | A side-by-side line shows the step counts of the fixed-step and changing-step runs, with the changing-step run using fewer steps for an equal or smaller energy drift. |
| Once the changing step beats the fixed step | Detect close approaches between the craft and any body and list each with time, distance and relative speed. | The close-approach list has one row per pass with time, distance and relative speed, and the planted 50,000 km pass appears in it within 1 percent. |
| Given a close-approach list that holds the planted pass | Work out each body's region of dominant pull and report when the craft crosses from one region to another. | The crossing log shows the craft entering and leaving the third planet's region at times that bracket the listed close approach. |
| Next, with region crossings logged | Show how a flattened planet slowly turns the orbit plane and the orbit's long axis, and compare the measured rates with the textbook formula over 300 revolutions. | Over 300 revolutions the measured turning rates of the orbit plane and the long axis print beside the formula values and agree within 1 percent. |
| When the measured turning rates match the formula | Model drag with an air density that falls off with height and predict how many days a low craft lasts before it comes down. | The lifetime run prints the days until the craft falls below the stated height, and doubling the air density roughly halves the printed figure. |
| Before moving on, provided the lifetime figure reacts to air density as expected | Let me switch each effect on and off by name and print a table of how much each one moves the craft after 30 days. | The table has one row per named effect with the 30-day shift in kilometres, and switching every effect off by name gives a zero row. |

### S4 — Hardening orbits, conversions and long runs (reliability)

**Turn-1 intent:** Before I build mission plans on top of this, go looking for faults yourself in everything built so far: the two-body stepper, the closed-form jump, the conversions, the all-bodies runs and the extra forces. Feed them awkward and broken input, compare results against a second independent way of working out the same answer, and fix whatever you find, each fix with a test that would have caught it. Tell me what you found.

**Fixtures:** samples/celestrak/: the real satellite element sets, plus copies of some of them damaged on purpose in scratch/ (a wrong check digit, a line cut short, letters where a number belongs). samples/horizons/: the real planet tables. Plus generated orbits right on the awkward edges: exactly circular, exactly flat, tilt of exactly 180 degrees, speed exactly at escape.

**Hidden checks:** The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line and a non-zero code, and no run prints a not-a-number value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Having heard the first list of faults | Go through every way a system file, an orbit list or a real element set can be malformed: cut off halfway, a wrong check digit, a missing field, text where a number belongs, an over-long line, an empty file. Make sure each one gives a clear message with the line, not a crash. | A table lists each kind of damage tried on each kind of file with the message it now gives, every case exits with a non-zero code, and each has a test. |
| With broken files answered clearly | Sweep 100,000 seeded orbits that sit on or right next to the awkward edges (nearly circular, nearly flat, backwards, almost at escape speed, angles near a full turn) through the conversions and both ways of moving along the orbit, and fix every case where the two ways disagree or an angle jumps. | The sweep prints the number of orbits tried, the worst gap between the closed-form and stepped positions, and zero cases outside the stated tolerance, with a test for every case that had to be fixed. |
| Whenever a save could be cut off halfway | Give long all-bodies runs a save point so one can be stopped and continued later, and make that and the saving of a path safe against being interrupted: try stopping the write at many points through the file and show that either the old file is still whole or the new one is, never a half file that loads as if it were fine. | A test cuts the write at 200 evenly spread points, and after each one the file on disk either loads to the old state, loads to the new state, or is refused with a named message, and a run stopped at year 5 and continued to year 10 prints final states identical to an unbroken 10-year run. |
| Now that interrupted saves are safe | Check the all-bodies run against the real tables a second way: run it backwards from the last date to the first and compare with the published first row, and run it with half the step and see that the answer moves by less than the stated amount. | The output prints the forward gap, the backward gap and the change from halving the step for each planet, all under their stated limits. |
| For inputs far larger than anything tried so far | Try a system file with 5,000 bodies, an orbit list of a million lines and a saved path of five million points, and make sure each either works within a stated memory limit or stops with a clear message saying which limit was hit. | Each of the three large inputs prints its run time and peak memory or a named limit message, and none ends with a crash or a silent wrong count. |
| Should any extreme numbers remain untested | Hunt for trouble with extreme values: a million revolutions where angles must still wrap cleanly, a zero or negative step, masses a trillion times apart, a craft starting on the surface, times far in the past. Fix what breaks. | A printed list of the extreme cases shows each one either giving a correct result checked against the closed form or a named error, with tests added for those that were wrong before. |

### S5 — Transfers and launch windows (add)

**Turn-1 intent:** Plan the engine burns to move a craft from one circular orbit to another around the same body, and tell me the speed change and the travel time. Then, for a trip from one planet to another, search a range of leaving dates and arrival dates and tell me the cheapest combinations.

**Fixtures:** A generated planet with a craft in a 7,000 km circular orbit and a target circular orbit at 42,000 km. Plus two generated planets on circular orbits at 1.0 and 1.6 distance units and a search range of 800 leaving days by 800 arrival days.

**Hidden checks:** The plan prints two burns with their speed changes and the travel time, matching the hand-worked values for those two radii to four digits. A coarse 20 by 20 date search prints the five cheapest date pairs with their costs, and the cheapest lies near the half-ellipse transfer time between the two orbits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a tilt change, and find the cheapest way to split the tilt between the burns. | For a 28-degree tilt change the printed split costs less than putting the whole tilt on either burn, and a coarse sweep of splits in the output confirms it is the lowest. |
| With the cheapest tilt split confirmed by the sweep | Solve the general case: given a start place, an end place and a flight time, find the path that joins them, including paths that go more than once around. | For ten generated start, end and flight-time cases, flying the returned path with the two-body stepper lands within a small printed distance of the end place, including two multi-lap cases. |
| As soon as the general solver lands on the end place, multi-lap cases included | Search a grid of at least 300 by 300 dates and report the ten best windows with leaving speed, arrival speed and trip time. | The 300 by 300 run prints ten windows sorted by cost, each with leaving speed, arrival speed and trip time, and the full grid count of 90,000 cells is stated. |
| Once the ten best windows are listed | Write the whole grid to a file as a table I can reload, and print a coarse text map of cost with the best cell marked. | The grid file reloads to the same 90,000 values, and the printed text map has exactly one cell carrying the best mark at the cheapest row and column. |
| Provided the grid file reloads to the same values | Add limits: a ceiling on leaving speed, a ceiling on arrival speed, and a longest allowed trip, and report how many cells survive. | The limits report prints the surviving cell count, and every surviving cell in the saved file meets all three limits. |
| Then, with the limits applied | Include the climb out of a parking orbit at the start and capture into orbit at the end, so the total is in engine speed change rather than far-away speeds. | The total for the best window equals the sum of a printed climb-out burn and capture burn, both matching hand-worked values for the given parking heights. |

### S6 — Faster searches and long runs (optimise)

**Turn-1 intent:** The date search and the long all-bodies runs are where the waiting is. Measure first: time a 300 by 300 date grid and a 100-year run of the seven-body system, tell me where the time goes in each, then make them faster. Report the numbers before and after, and show that the answers have not moved.

**Fixtures:** The two-planet 300 by 300 date grid (90,000 cells) and the generated seven-body system run for 100 years, with their outputs saved to scratch/ before any change so they can be compared afterwards.

**Hidden checks:** The reply gives a breakdown of where the time went, the run time before and after for both workloads, and a comparison showing the grid file and the 100-year final states are identical to the ones saved before the change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | Get the full 300 by 300 grid under five seconds by not redoing work: each planet's position should be worked out once per date, not once per cell. Print how many position look-ups were done before and after. | The output prints grid time and position look-up counts before and after, the after time is under five seconds, and the ten best windows are unchanged. |
| Should the grid still use only one processor core | Spread the grid search over several processor cores and confirm the result does not depend on how many are used. | The grid file from the several-core run is byte-identical to the one-core file, and both run times and the core count are printed. |
| Now that the grid is quick | Turn to memory: run a 1,000 by 1,000 grid, report the peak memory, and change the search so it keeps only what the best-window list and the file writer need. | Peak memory for the million-cell grid is printed before and after, the after figure is under the stated limit, and the best ten windows match a plain run on a 100 by 100 corner. |
| With memory under control | Speed up the 100-year all-bodies run without letting the drift get worse: report steps per second, energy drift and spin drift before and after. | The 100-year report prints run time, step count, energy drift and spin drift before and after, with the after drift no larger and the after time smaller. |
| Where the closed-form jump is called millions of times | Look at the next slow spot, the solver that finds the place along a stretched orbit: count its rounds over a million calls and cut them with a better first guess. | A million-call run prints mean and worst round counts and total time before and after, and the largest change in any answer is below the stated tolerance. |
| Before leaving speed work | Add a timing command that runs a fixed set of standard workloads and writes the times to a file, so later sessions can tell at once if something got slower. | The timing command prints one row per workload with its time, writes the same rows to a file, and a second run compares against that file and prints the percent change for each row. |

### S7 — Gravity assists (add)

**Turn-1 intent:** Let me use a close pass by a planet to bend the path and gain speed without burning fuel. Tell me how much turn and speed I get for a given pass height.

**Fixtures:** A generated planet of known mass and radius with a set of 20 incoming paths at different arrival speeds and pass heights from 500 km to 100,000 km.

**Hidden checks:** For each pass the output prints turn angle and speed gained in the star's frame, speed relative to the planet is equal coming in and going out, and turn falls as pass height rises.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Find the pass height and side needed to link a given arrival path to a given leaving path, and say when no pass above the surface can do it. | Given a reachable pair of paths the solver prints a pass height and side that reproduce the leaving direction within tolerance, and an unreachable pair prints the reason with the height that would be needed. |
| When an impossible pass is explained with the height it would need | Allow a small burn at closest approach and find the least burn that makes the link work. | For the unreachable pair the powered pass prints a burn size, and a sweep of nearby burns in the output shows none smaller makes the link. |
| Supposing the powered pass finds the least burn | Chain two or three swing-bys in a row and search dates for the cheapest full route to the outermost planet. | The chained search prints the best route with each pass date, height and the total speed change, and every pass height is above its planet's surface. |
| As soon as the chained search returns a route | Compare the chained route with a direct transfer for the same target and report the saving in speed change and the cost in years. | A two-line comparison shows the speed change and trip years for the chained and the direct route with the saving and the extra years computed from them. |
| Following the two-line comparison | Fly the best route through the full all-bodies integrator and report how far it misses each pass point. | The all-bodies run prints one miss distance per pass point, and the list has as many rows as the route has passes. |
| Having seen the miss at each pass point | Add small correction burns between passes that bring each miss under a stated distance, and list them with their sizes. | The correction list prints each burn's time and size, and the re-flown route shows every miss below the stated distance. |

### S8 — Fuel and staging budget (add)

**Turn-1 intent:** Turn a list of burns into a fuel budget: given engine efficiency and dry mass, tell me how much propellant each burn needs and what mass is left.

**Fixtures:** A generated burn list of six burns totalling 4.2 km/s for a craft with 1,200 kg dry mass and an engine of stated exhaust speed.

**Hidden checks:** A table prints propellant used and mass left after each burn, and the starting mass over final mass equals the value from the rocket equation to five digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a budget table that matches the rocket equation | Support several stages with their own engines, tank masses and drop points, and report mass after every event. | A three-stage run prints mass after every burn and every stage drop, and each drop lowers mass by exactly that stage's empty tank and engine mass. |
| In case a stage runs dry before its burns finish | Say exactly which burn fails, by how much, and what the smallest fix would be. | With one stage given too little propellant, the output names the failing burn, the shortfall in metres per second and kilograms, and the smallest extra propellant that fixes it. |
| Once the shortfall is explained | Search for the split of propellant between two or three stages that puts the most payload at the target. | The search prints the best split and its payload, and a printed sweep around it shows no neighbouring split delivers more. |
| Assuming the sweep confirms the best split | Add reserves: a percentage margin on each burn, fuel that cannot be drained, and slow boil-off over the coast time. | With a 5 percent margin, 20 kg undrainable fuel and a stated boil-off rate, each appears as its own column and the propellant total equals the base need plus the three additions. |
| With margins included as their own columns | Take a full mission plan from the earlier sessions and produce its budget in one step, with a line per burn. | One command on a saved transfer plan prints a budget with one line per burn, and the line count equals the number of burns in the plan file. |
| Next, when a whole plan budgets in one step | Answer the reverse question: for a fixed launch mass, what is the largest payload, and which stage is the limit. | For a fixed launch mass the tool prints the largest payload and names the limiting stage, and adding one more kilogram of payload makes the forward budget fail at that stage. |

### S9 — One shared plan description (refactor)

**Turn-1 intent:** Transfers, date searches, swing-bys and the fuel budget have each grown their own way of describing a craft, its burns and its dates, and each reads its arguments and units on its own. Tidy that up: one shared description of bodies, craft, burns and dates that every command uses, so that keeping a whole mission in one file becomes easy next. Nothing may behave differently. Save the output of a set of sample commands before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date.

**Fixtures:** A set of 40 sample commands covering every feature so far (orbits, conversions, all-bodies runs, transfers, date grids, swing-bys, budgets), with their outputs saved to scratch/ before the tidy-up.

**Hidden checks:** The same 40 saved samples give byte-identical output before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised name the shared plan description and which commands use it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Now that every command reads the same plan description | Unit and time handling is still scattered. Move it into one place so that seconds, hours, days, orbit periods, kilometres and distance units are read and printed by the same code everywhere. | The reply names the places that used to convert units on their own, the 40 samples are still byte-identical, and the tests pass. |
| With units handled in one place | Do the same for error messages and exit codes: one list of named errors and one way of reporting them, with the wording unchanged. | A printed list shows every named error with its exit code, each still reachable by a test, and the 40 samples plus the bad-input tests give identical output. |
| Where the main file has grown past easy reading | Split the code into parts by subject (orbits, conversions, many-body runs, manoeuvres, searches, budget, files, printing) with a short note at the top of each saying what belongs there. | The reply lists each part with its line count and one-line purpose, no part is over the stated size, and the samples and tests are unchanged. |
| Seeing the three searches written three separate ways | The date grid, the propellant split search and the swing-by date search each have their own sweep-and-narrow loop. Give them one shared search routine. | The three searches call one shared routine named in the reply, and their outputs on the saved samples are byte-identical to before. |
| Once the searches share one routine | Put table and number printing in one place too, so every command prints digits, columns and headers the same way and a later report can reuse it. | The reply names the printing code that was removed from each command, and all 40 samples still match byte for byte. |
| Before any new feature goes in | Tidy the tests as well: shared helpers for building a test system and a test craft, no copies of the same check, and names that say what each test proves. | The test list is printed with the count before and after, no check was lost (each removed test is named with the one that covers it), and the suite passes. |

### S10 — Mission files and sensitivity reports (add)

**Turn-1 intent:** I want a mission kept as one file: the system, the craft, the burns, the dates. Save it, reopen it, and re-run it to the same answer. Then tell me how fragile the plan in that file is: if a burn is off by a little in size or direction, how far do I miss at the end?

**Fixtures:** A generated mission file holding the seven-body system, one craft, four dated burns and a launch date, about 80 lines long, with a stated error of 0.5 percent in size and 0.2 degrees in direction on every burn for the sensitivity runs.

**Hidden checks:** Saving, reopening and re-running the mission prints the same arrival state digit for digit, and the saved-again file is byte-identical to the first. For each burn the output prints the final miss caused by a small size error and by a small direction error, and with zero error the miss is zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check a mission file thoroughly on load and report every problem with its line: unknown body, burn before launch, missing unit, date out of range. | A file with one planted fault of each of the four kinds is rejected with four messages, each carrying the right line number. |
| When a faulty file is turned away with the right line numbers | Compare two mission files side by side and list what differs in dates, burns, fuel and arrival conditions. | Comparing two missions that differ in one burn date and one parking height prints exactly those differences plus the resulting fuel and arrival changes. |
| Given a side-by-side comparison that shows only the real differences | Run 2,000 randomly disturbed copies of a mission with a fixed seed and report the spread of the miss distance and arrival time. | The 2,000-copy run with a fixed seed prints mean, spread and 5 to 95 percent range of miss distance and arrival time, and a second run with the same seed prints the same digits. |
| Should the same seed print the same digits twice | Rank the burns by how much each one's error contributes to the final miss. | The ranking lists every burn with its share of the miss, and the shares sum to 100 percent. |
| With every burn's share of the miss ranked | Work out the correction fuel to carry so that 99 in 100 disturbed missions still arrive within a stated distance. | The reserve figure is printed, and re-running the 2,000 copies with that reserve shows at least 1,980 arriving within the stated distance. |
| Finally, once the correction reserve holds for 99 in 100 | Write a single plain-text mission report: plan, budget, windows, risks and the ten most sensitive numbers, and confirm it regenerates identically from the saved file. | The report file contains the five named sections and ten ranked numbers, and regenerating it from the saved mission gives a byte-identical file. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
