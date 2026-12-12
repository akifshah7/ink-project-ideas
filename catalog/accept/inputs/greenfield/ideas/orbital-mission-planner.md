# orbital-mission-planner — Orbital mission planner

## Persona

Space-systems student who tries each feature on realistic invented missions and reports what the output actually said.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a space-systems student and I need a planner I can run on my own machine to work through mission design exercises for an invented planetary system. Orbits are hard to get right: small step errors pile up over hundreds of revolutions, angles wrap, near-circular and near-flat orbits break the usual formulas, and the pull of several bodies at once has no neat answer. The product needs an orbit propagator, conversions between position-and-speed and orbit shape, transfer and launch-window search, swing-bys, a fuel and staging budget, saved mission files, and reports that say how sensitive a plan is to small errors.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Two-body orbits** (add) | Make up a small planetary system with a star, four planets and a couple of moons, and let me put a craft in orbit around one body and step it forward in time. Print position, speed and total energy at chosen times. | Printed rows at ten chosen times show position, speed and total energy, with energy the same to at least six digits and the craft back at its start point after one period. | A generated system file with one star, four planets and two moons (masses, radii, starting positions and speeds) plus one craft in a 7,000 km circular orbit around the second planet. | See S1 | None new |
| 2 | **Orbital elements and conversions** (add) | I want to describe an orbit by its shape instead of raw position and speed: size, stretch, tilt, the direction it points, and where the craft is along it. Convert both ways. | Converting a sample state to the six shape values and back prints the original position and speed to within one part in a billion. | A seeded set of 2,000 random orbits around one generated planet, each given as position and speed, covering stretch from 0 to 0.95 and tilt from 0 to 180 degrees. | See S2 | None new |
| 3 | **Multi-body integration** (add) | Now let every body pull on the craft and on each other at once, so I can see what really happens over a long flight. | A one-year run prints the state of every body and the craft at monthly marks, and total energy and total spin of the system stay constant to the printed tolerance. | The generated seven-body system from session one plus a craft on a slow path that passes within 50,000 km of the third planet. | See S3 | None new |
| 4 | **Transfer manoeuvres** (add) | Plan the engine burns to move a craft from one circular orbit to another around the same body, and tell me the speed change and the travel time. | The plan prints two burns with their speed changes and the travel time, and the numbers match the hand-worked values for those two radii to four digits. | A generated planet with a craft in a 7,000 km circular orbit and a target circular orbit at 42,000 km, plus a table of 200 orbit-size ratios from 1.5 to 60. | See S4 | None new |
| 5 | **Launch windows** (add) | For a trip from one planet to another, search a range of leaving dates and arrival dates and tell me the cheapest combinations. | A coarse 20 by 20 search prints the five cheapest date pairs with their costs, and the cheapest lies near the half-ellipse transfer time between the two orbits. | Two generated planets on circular orbits at 1.0 and 1.6 distance units and a search range of 800 leaving days by 800 arrival days. | See S5 | None new |
| 6 | **Gravity assists** (add) | Let me use a close pass by a planet to bend the path and gain speed without burning fuel. Tell me how much turn and speed I get for a given pass height. | For each pass the output prints turn angle and speed gained in the star's frame, speed relative to the planet is equal coming in and going out, and turn falls as pass height rises. | A generated planet of known mass and radius with a set of 20 incoming paths at different arrival speeds and pass heights from 500 km to 100,000 km. | See S6 | None new |
| 7 | **Fuel and staging budget** (add) | Turn a list of burns into a fuel budget: given engine efficiency and dry mass, tell me how much propellant each burn needs and what mass is left. | A table prints propellant used and mass left after each burn, and the starting mass over final mass equals the value from the rocket equation to five digits. | A generated burn list of six burns totalling 4.2 km/s for a craft with 1,200 kg dry mass and an engine of stated exhaust speed. | See S7 | None new |
| 8 | **Perturbations** (add) | Real orbits are not clean. Add the small extra effects: a slightly flattened planet, thin upper air that drags, and light pressure from the star. | A 30-day run with each effect on by itself prints a non-zero position shift for each, and with all three off the path matches the clean two-body result. | A generated flattened planet with a thin-air table of density at 20 heights and a craft of 500 kg and 4 square metres in a 400 km orbit tilted 51 degrees. | See S8 | None new |
| 9 | **Mission files and comparison** (add) | I want a mission kept as one file: the system, the craft, the burns, the dates. Save it, reopen it, and re-run it to the same answer. | Saving, reopening and re-running the mission prints the same arrival state digit for digit, and the saved-again file is byte-identical to the first. | A generated mission file holding the seven-body system, one craft, four dated burns and a launch date, about 80 lines long. | See S9 | None new |
| 10 | **Error and sensitivity reports** (add) | Tell me how fragile a plan is. If a burn is off by a little in size or direction, how far do I miss at the end? | For each burn the output prints the final miss caused by a small size error and by a small direction error, and with zero error the miss is zero. | The saved four-burn mission from session nine with a stated error of 0.5 percent in size and 0.2 degrees in direction on every burn. | See S10 | None new |

## Session plans

### S1 — Two-body orbits (add)

**Turn-1 intent:** Make up a small planetary system with a star, four planets and a couple of moons, and let me put a craft in orbit around one body and step it forward in time. Print position, speed and total energy at chosen times.

**Fixtures:** A generated system file with one star, four planets and two moons (masses, radii, starting positions and speeds) plus one craft in a 7,000 km circular orbit around the second planet.

**Hidden checks:** Printed rows at ten chosen times show position, speed and total energy, with energy the same to at least six digits and the craft back at its start point after one period.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run a craft for 1,000 revolutions and report how far energy and the orbit period drift, then add a better stepping method that keeps the drift under a stated limit. | The 1,000-revolution report prints energy and period drift for the old and the new stepping method, and the new method's drift is below the limit named in the output. |
| If the energy drift is reported | Add an exact closed-form way to jump to any time on an ellipse and compare it with the stepped result at 500 sample times. | A comparison over 500 sample times prints the largest position gap between the closed-form jump and the stepped path, and it is under the stated tolerance. |
| Once the two methods agree | Handle escape paths too, where the craft is fast enough never to come back, and report the leaving speed far from the body. | For a craft started above escape speed, the printed far-away speed matches the value worked out from its energy to six digits. |
| If escape paths work | Detect when a path dips below the body's surface and stop there with the time, place and speed of impact. | A path aimed below the surface stops early and prints impact time, place and speed, with the impact distance equal to the body's radius. |
| Once impact is detected | Let me give times in seconds, hours, days or orbit periods, and reject bad input such as a negative mass or a craft starting at the body's centre with a clear message. | The same run given in seconds, hours, days and periods prints identical states, and a negative mass or a start at the centre exits with a named error and a non-zero code. |
| If bad input is rejected cleanly | Save a propagated path of several thousand points to a file, reopen it, and confirm the reopened numbers match to the last printed digit. | A saved path of 5,000 points reloads and a text comparison of the printed original and reloaded tables shows no differing line. |

### S2 — Orbital elements and conversions (add)

**Turn-1 intent:** I want to describe an orbit by its shape instead of raw position and speed: size, stretch, tilt, the direction it points, and where the craft is along it. Convert both ways.

**Fixtures:** A seeded set of 2,000 random orbits around one generated planet, each given as position and speed, covering stretch from 0 to 0.95 and tilt from 0 to 180 degrees.

**Hidden checks:** Converting a sample state to the six shape values and back prints the original position and speed to within one part in a billion.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Convert 2,000 random orbits there and back and report the worst round-trip error. | The round-trip run over 2,000 orbits prints the worst position and speed error and the index of the orbit that caused it. |
| If round-trip error is large for some orbits | Fix the special cases: perfectly circular, perfectly flat, and both at once, where some angles have no meaning, and say which angles were set by convention. | Tests for a circular, a flat and a circular-and-flat orbit pass, and the output names which angles were set to zero by convention in each case. |
| Once the special cases are handled | Add the three ways of measuring where the craft is along the orbit and convert between them, including for very stretched orbits where the simple method converges slowly. | A table for stretch 0.1, 0.9 and 0.999 shows the three along-orbit angles converting there and back within tolerance, with the iteration count printed for each. |
| If the stretched orbits converge | Report closest and farthest distance, period, and speed at both ends for any orbit, and flag orbits whose closest point is under the surface. | The printed closest distance, farthest distance, period and end speeds match hand-worked values for a test orbit, and an orbit dipping under the surface carries a flag. |
| Once those figures print | Let me express an orbit around a moon in the frame of its planet or of the star and convert between them at a given date. | A moon orbit converted to the planet frame, then the star frame, then back at one date prints the starting values again within tolerance. |
| If the frame change works | Read a text file of 500 orbits in either description, convert them all, and list the lines that could not be read with the reason. | A generated 500-line file with 12 planted bad lines converts 488 orbits and lists the 12 line numbers each with a reason. |

### S3 — Multi-body integration (add)

**Turn-1 intent:** Now let every body pull on the craft and on each other at once, so I can see what really happens over a long flight.

**Fixtures:** The generated seven-body system from session one plus a craft on a slow path that passes within 50,000 km of the third planet.

**Hidden checks:** A one-year run prints the state of every body and the craft at monthly marks, and total energy and total spin of the system stay constant to the printed tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run the whole invented system for 100 years and report drift in total energy and total spin, with the step size used. | The 100-year report prints step size, energy drift and spin drift, each as a fraction of the starting total. |
| If the drift is too large or the run is slow | Add a step size that shrinks during close passes and grows in open space, and report how many steps it took against the fixed-step run. | A side-by-side line shows the step counts of the fixed-step and changing-step runs, with the changing-step run using fewer steps for an equal or smaller energy drift. |
| Once the changing step works | Detect close approaches between the craft and any body and list each with time, distance and relative speed. | The close-approach list has one row per pass with time, distance and relative speed, and the planted 50,000 km pass appears in it within 1 percent. |
| If close approaches are listed | Work out each body's region of dominant pull and report when the craft crosses from one region to another. | The crossing log shows the craft entering and leaving the third planet's region at times that bracket the listed close approach. |
| Once region crossings are reported | Find the five balance points of a planet and its star, and test whether a craft placed at each one stays or wanders off over 50 orbits. | Five balance points print with coordinates where the net pull measured in the turning frame is near zero, and each has a stays or wanders verdict with the distance drifted after 50 orbits. |
| If the balance points are found | Let me stop a long run, save its full state, reopen it later and continue, and show the continued run matches an uninterrupted one. | A run stopped at year 5, saved and continued to year 10 prints final states identical digit for digit to an uninterrupted 10-year run. |

### S4 — Transfer manoeuvres (add)

**Turn-1 intent:** Plan the engine burns to move a craft from one circular orbit to another around the same body, and tell me the speed change and the travel time.

**Fixtures:** A generated planet with a craft in a 7,000 km circular orbit and a target circular orbit at 42,000 km, plus a table of 200 orbit-size ratios from 1.5 to 60.

**Hidden checks:** The plan prints two burns with their speed changes and the travel time, and the numbers match the hand-worked values for those two radii to four digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the three-burn route through a far point and tell me for which orbit ratios it beats the two-burn route, checked over a table of 200 ratios. | The 200-ratio table shows both routes' total speed change per ratio, and the printed crossover ratio is the one row where the cheaper route changes. |
| If the comparison table prints | Add a tilt change, and find the cheapest way to split the tilt between the burns. | For a 28-degree tilt change the printed split costs less than putting the whole tilt on either burn, and a coarse sweep of splits in the output confirms it is the lowest. |
| Once the tilt split is found | Solve the general case: given a start place, an end place and a flight time, find the path that joins them, including paths that go more than once around. | For ten generated start, end and flight-time cases, flying the returned path with the two-body stepper lands within a small printed distance of the end place, including two multi-lap cases. |
| If the general solver gives a path | Replace instant burns with burns of real length at a given thrust and report how much extra speed change the slow burn costs. | The burn report prints instant and real-length speed change for three thrust levels, and the extra cost shrinks as thrust rises. |
| Once real-length burns are costed | Plan a meeting with a target craft in the same orbit but ahead or behind, using a waiting orbit, and report how many laps it takes. | For a target 40 degrees ahead, the plan prints the waiting-orbit size and lap count, and stepping both craft forward shows them within the stated distance at the meeting time. |
| If the meeting plan works | Reject impossible requests clearly, such as a zero flight time, start and end directly opposite with no plane given, or a path through the body. | Zero flight time, opposite points with no plane given, and a path through the body each exit with their own error message and a non-zero code. |

### S5 — Launch windows (add)

**Turn-1 intent:** For a trip from one planet to another, search a range of leaving dates and arrival dates and tell me the cheapest combinations.

**Fixtures:** Two generated planets on circular orbits at 1.0 and 1.6 distance units and a search range of 800 leaving days by 800 arrival days.

**Hidden checks:** A coarse 20 by 20 search prints the five cheapest date pairs with their costs, and the cheapest lies near the half-ellipse transfer time between the two orbits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Search a grid of at least 300 by 300 dates and report the ten best windows with leaving speed, arrival speed and trip time. | The 300 by 300 run prints ten windows sorted by cost, each with leaving speed, arrival speed and trip time, and the full grid count of 90,000 cells is stated. |
| If the grid search is slow | Speed it up so the full grid finishes in a few seconds, and report the time before and after. | The output prints grid time before and after the speed-up, the after time is under five seconds, and the ten best windows are unchanged. |
| Once the best windows are listed | Write the whole grid to a file as a table I can reload, and print a coarse text map of cost with the best cell marked. | The grid file reloads to the same 90,000 values, and the printed text map has exactly one cell carrying the best mark at the cheapest row and column. |
| If the grid file reloads | Work out how often the same window repeats and predict the next five, then check the prediction against a fresh search. | The five predicted window dates each fall within the stated number of days of the minimum found by a fresh search over that period. |
| Once the repeat interval is confirmed | Add limits: a ceiling on leaving speed, a ceiling on arrival speed, and a longest allowed trip, and report how many cells survive. | The limits report prints the surviving cell count, and every surviving cell in the saved file meets all three limits. |
| If the limits are applied | Include the climb out of a parking orbit at the start and capture into orbit at the end, so the total is in engine speed change rather than far-away speeds. | The total for the best window equals the sum of a printed climb-out burn and capture burn, both matching hand-worked values for the given parking heights. |

### S6 — Gravity assists (add)

**Turn-1 intent:** Let me use a close pass by a planet to bend the path and gain speed without burning fuel. Tell me how much turn and speed I get for a given pass height.

**Fixtures:** A generated planet of known mass and radius with a set of 20 incoming paths at different arrival speeds and pass heights from 500 km to 100,000 km.

**Hidden checks:** For each pass the output prints turn angle and speed gained in the star's frame, speed relative to the planet is equal coming in and going out, and turn falls as pass height rises.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find the pass height and side needed to link a given arrival path to a given leaving path, and say when no pass above the surface can do it. | Given a reachable pair of paths the solver prints a pass height and side that reproduce the leaving direction within tolerance, and an unreachable pair prints the reason with the height that would be needed. |
| If an impossible pass is explained | Allow a small burn at closest approach and find the least burn that makes the link work. | For the unreachable pair the powered pass prints a burn size, and a sweep of nearby burns in the output shows none smaller makes the link. |
| Once the powered pass works | Chain two or three swing-bys in a row and search dates for the cheapest full route to the outermost planet. | The chained search prints the best route with each pass date, height and the total speed change, and every pass height is above its planet's surface. |
| If the chained search finds a route | Compare the chained route with a direct transfer for the same target and report the saving in speed change and the cost in years. | A two-line comparison shows the speed change and trip years for the chained and the direct route with the saving and the extra years computed from them. |
| Once the comparison prints | Fly the best route through the full all-bodies integrator and report how far it misses each pass point. | The all-bodies run prints one miss distance per pass point, and the list has as many rows as the route has passes. |
| If the misses are reported | Add small correction burns between passes that bring each miss under a stated distance, and list them with their sizes. | The correction list prints each burn's time and size, and the re-flown route shows every miss below the stated distance. |

### S7 — Fuel and staging budget (add)

**Turn-1 intent:** Turn a list of burns into a fuel budget: given engine efficiency and dry mass, tell me how much propellant each burn needs and what mass is left.

**Fixtures:** A generated burn list of six burns totalling 4.2 km/s for a craft with 1,200 kg dry mass and an engine of stated exhaust speed.

**Hidden checks:** A table prints propellant used and mass left after each burn, and the starting mass over final mass equals the value from the rocket equation to five digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support several stages with their own engines, tank masses and drop points, and report mass after every event. | A three-stage run prints mass after every burn and every stage drop, and each drop lowers mass by exactly that stage's empty tank and engine mass. |
| If a stage runs dry before its burns finish | Say exactly which burn fails, by how much, and what the smallest fix would be. | With one stage given too little propellant, the output names the failing burn, the shortfall in metres per second and kilograms, and the smallest extra propellant that fixes it. |
| Once the shortfall is explained | Search for the split of propellant between two or three stages that puts the most payload at the target. | The search prints the best split and its payload, and a printed sweep around it shows no neighbouring split delivers more. |
| If the best split is found | Add reserves: a percentage margin on each burn, fuel that cannot be drained, and slow boil-off over the coast time. | With a 5 percent margin, 20 kg undrainable fuel and a stated boil-off rate, each appears as its own column and the propellant total equals the base need plus the three additions. |
| Once margins are included | Take a full mission plan from the earlier sessions and produce its budget in one step, with a line per burn. | One command on a saved transfer plan prints a budget with one line per burn, and the line count equals the number of burns in the plan file. |
| If the full-mission budget prints | Answer the reverse question: for a fixed launch mass, what is the largest payload, and which stage is the limit. | For a fixed launch mass the tool prints the largest payload and names the limiting stage, and adding one more kilogram of payload makes the forward budget fail at that stage. |

### S8 — Perturbations (add)

**Turn-1 intent:** Real orbits are not clean. Add the small extra effects: a slightly flattened planet, thin upper air that drags, and light pressure from the star.

**Fixtures:** A generated flattened planet with a thin-air table of density at 20 heights and a craft of 500 kg and 4 square metres in a 400 km orbit tilted 51 degrees.

**Hidden checks:** A 30-day run with each effect on by itself prints a non-zero position shift for each, and with all three off the path matches the clean two-body result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show how a flattened planet slowly turns the orbit plane and the orbit's long axis, and compare the measured rates with the textbook formula over 300 revolutions. | Over 300 revolutions the measured turning rates of the orbit plane and the long axis print beside the formula values and agree within 1 percent. |
| If the measured rates match | Find the tilt at which the plane turns exactly once per planet year for a given height. | The printed tilt gives a measured plane turning of one full turn per planet year within the stated tolerance when run for one year. |
| Once that orbit is found | Model drag with an air density that falls off with height and predict how many days a low craft lasts before it comes down. | The lifetime run prints the days until the craft falls below the stated height, and doubling the air density roughly halves the printed figure. |
| If the lifetime is predicted | Plan the regular small burns needed to hold height within a band for a year and add up their cost. | The upkeep plan lists each burn with its date and size, the logged height never leaves the band over the year, and the burn sizes sum to the printed total. |
| Once upkeep burns are costed | Add the pull of a moon and the star on a high orbit and report the long-term swing in stretch and tilt. | A ten-year high-orbit run prints the lowest and highest stretch and tilt reached, and with the moon and star pull off both stay constant. |
| If all effects run together | Let me switch each effect on and off by name and print a table of how much each one moves the craft after 30 days. | The table has one row per named effect with the 30-day shift in kilometres, and switching every effect off by name gives a zero row. |

### S9 — Mission files and comparison (add)

**Turn-1 intent:** I want a mission kept as one file: the system, the craft, the burns, the dates. Save it, reopen it, and re-run it to the same answer.

**Fixtures:** A generated mission file holding the seven-body system, one craft, four dated burns and a launch date, about 80 lines long.

**Hidden checks:** Saving, reopening and re-running the mission prints the same arrival state digit for digit, and the saved-again file is byte-identical to the first.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check a mission file thoroughly on load and report every problem with its line: unknown body, burn before launch, missing unit, date out of range. | A file with one planted fault of each of the four kinds is rejected with four messages, each carrying the right line number. |
| If bad files are explained | Compare two mission files side by side and list what differs in dates, burns, fuel and arrival conditions. | Comparing two missions that differ in one burn date and one parking height prints exactly those differences plus the resulting fuel and arrival changes. |
| Once two missions compare | Build a family of 200 variants from one mission by sweeping leaving date and parking height, run them all, and rank them. | The sweep writes a ranking file of 200 rows sorted by total speed change, each with its leaving date and parking height. |
| If the sweep is slow | Run the variants on several processor cores and confirm the ranking is identical to the one-core run. | The ranking file from the several-core run is byte-identical to the one-core file, and both run times are printed. |
| Once the ranking is stable | Keep a mission timeline: every burn, pass, region crossing and shadow period in time order, written to a text file. | The timeline file lists burns, passes, region crossings and shadow periods with non-decreasing times, and the burn count matches the mission file. |
| If the timeline is written | Open a mission saved by the earliest version of the file layout and bring it forward without losing anything. | A generated first-layout file opens, saves in the current layout and re-runs to the same arrival state as recorded with the old version. |

### S10 — Error and sensitivity reports (add)

**Turn-1 intent:** Tell me how fragile a plan is. If a burn is off by a little in size or direction, how far do I miss at the end?

**Fixtures:** The saved four-burn mission from session nine with a stated error of 0.5 percent in size and 0.2 degrees in direction on every burn.

**Hidden checks:** For each burn the output prints the final miss caused by a small size error and by a small direction error, and with zero error the miss is zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run 2,000 randomly disturbed copies of a mission with a fixed seed and report the spread of the miss distance and arrival time. | The 2,000-copy run with a fixed seed prints mean, spread and 5 to 95 percent range of miss distance and arrival time, and a second run with the same seed prints the same digits. |
| If the random runs are slow | Add a quick straight-line estimate of the same spread and compare it with the random runs. | The quick estimate's spread prints beside the random-run spread with the percent gap between them, and the gap is within the stated bound. |
| Once the two estimates are compared | Rank the burns by how much each one's error contributes to the final miss. | The ranking lists every burn with its share of the miss, and the shares sum to 100 percent. |
| If the ranking is clear | Work out the correction fuel to carry so that 99 in 100 disturbed missions still arrive within a stated distance. | The reserve figure is printed, and re-running the 2,000 copies with that reserve shows at least 1,980 arriving within the stated distance. |
| Once the correction reserve is sized | Add uncertainty in the starting position and in a planet's mass and show which matters more. | A table shows the miss caused by start-position error and by planet-mass error separately, with a line naming the larger. |
| If every source is included | Write a single plain-text mission report: plan, budget, windows, risks and the ten most sensitive numbers, and confirm it regenerates identically from the saved file. | The report file contains the five named sections and ten ranked numbers, and regenerating it from the saved mission gives a byte-identical file. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
