# particle-fluid-sandbox — Particle fluid sandbox

## Persona

Simulation teacher who tests each change on small tank setups with textbook answers and reports the numbers that came out.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I teach simulation and I need a 2D particle-based liquid sandbox that students run from the command line, with results judged from numbers and saved files rather than by watching. Particle liquids are touchy: they blow up when the time step is too big, lose volume, leak through walls and clump at the surface. I need tens of thousands of particles at a reasonable speed, and measurements such as depth, pressure at a point and flow rate that can be compared with textbook answers. The product needs neighbour search, pressure and viscosity, boundaries and obstacles, stable time-stepping, two liquids of different density, surface tension, inflow and outflow, measurement probes, scenario files with replay, and scale and conservation reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Particles and neighbours search** (add) | Start with particles that have position, velocity and mass, and a fast way to find all neighbours within a radius. Fill a box with 20,000 particles and time the search. | The run prints the total number of neighbour pairs found within the radius and the search time, and the search is faster than testing every pair on the same data. | A generated box of 20,000 particles at seeded random positions with velocity and mass, plus a clumped layout with 80 percent of the particles in one corner. | See S1 | None new |
| 2 | **Pressure and viscosity** (add) | Now make it a liquid: pressure that pushes particles apart when squeezed, and viscosity. Drop a block of liquid into a tank with simple walls and tell me the depth once it settles and how long that took. | The printed settled depth is within 5 percent of 0.32 m, the depth that the block's volume gives in the tank, and the time at which motion energy fell below the stated limit is printed. | A generated block of 4,000 liquid particles, 0.4 m wide and 0.8 m tall, dropped into a 1 m wide tank with simple walls. | See S2 | None new |
| 3 | **Boundaries and obstacles** (add) | Give me proper solid boundaries: walls at any angle, and circles and many-sided obstacles inside the tank. Nothing may leak. Run a dam break against an obstacle and count escaped particles. | After 5 simulated seconds the printed count of particles outside the tank or inside an obstacle is zero. | A generated tank with one sloped wall, one circle and one five-sided obstacle, and a dam-break column of 6,000 particles released against the obstacle. | See S3 | None new |
| 4 | **Stable time-stepping** (add) | Runs blow up when the step is too large. Choose the time step automatically from particle speeds, forces and viscosity, and tell me the step sizes used. | The run finishes with no not-a-number values, and prints the smallest, largest and average step size used together with the count of steps. | A generated dam-break scene of 5,000 particles with a fast tap added to force high speeds, and a sloshing tank scene of 4,000 particles. | See S4 | None new |
| 5 | **Two liquids with different density** (add) | I want two liquids, such as oil over water: different densities and viscosities that do not mix. Start them stirred together and show they separate by reporting the average height of each. | The printed average height of the light liquid starts about equal to the heavy one and ends above it, with the two averages separated by about half the total depth. | A generated tank with 3,000 light particles and 3,000 heavy particles at a density ratio of 0.8 to 1, placed at seeded random positions mixed together. | See S5 | None new |
| 6 | **Surface tension** (add) | Add surface tension. A square blob with no gravity should pull itself into a circle; report how round it gets and how long that takes. | The printed roundness measure, the smallest over the largest distance from the centre to the edge, rises from about 0.7 towards 1, and the time it first passes 0.95 is printed. | A generated square blob of 2,500 particles with no gravity, plus round drops of three radii and a thin liquid thread of 3,000 particles. | See S6 | None new |
| 7 | **Inflow and outflow** (add) | I need taps and drains: a source that pours liquid in at a set rate and an opening that lets it leave. Fill a tank from a tap and report volume over time against the rate I set. | The table of volume in the tank each second against rate times time shows the measured volume within the stated percentage at every row. | A generated empty tank 1 m wide with a tap set to pour 2 litres per second for 10 seconds, plus a full tank with a bottom hole and an open channel 4 m long. | See S7 | None new |
| 8 | **Measurement probes** (add) | Students need instruments: probes placed in the tank that record pressure, speed and depth at a point over time into a table file. | The table file has one row per recorded time and a pressure, speed and depth column for each probe, and in the still tank each pressure is within the stated percentage of density times gravity times probe depth. | A generated still tank of 5,000 particles 0.5 m deep with three point probes at set depths, plus a wave scene with a paddle and four surface stations. | See S8 | None new |
| 9 | **Scenario files and replays** (add) | A lesson should be a text file: tank shape, liquids, obstacles, taps, probes and run time. Load a scenario, run it and write results into a folder. Write five lesson scenarios. | Each of the five scenarios loads and runs to its end time and writes a results folder holding its probe tables and a summary file. | Five written lesson scenario files (dam break, still tank, draining tank, floating block, oil over water) of 2,000 to 6,000 particles each, and a faulty copy with 3 planted mistakes. | See S9 | None new |
| 10 | **Scale and conservation reports** (add) | Finally I want to know how far this scales and how far it can be trusted: run 10,000, 50,000 and 200,000 particles and report time per step, memory, and how well mass, momentum and energy are kept. | The table has one row per size with time per step, memory used, and the change in total mass, momentum and energy over the run. | Three generated dam-break scenes of 10,000, 50,000 and 200,000 particles each run for 500 steps, plus a sloshing scene for a 100,000-step run. | See S10 | None new |

## Session plans

### S1 — Particles and neighbours search (add)

**Turn-1 intent:** Start with particles that have position, velocity and mass, and a fast way to find all neighbours within a radius. Fill a box with 20,000 particles and time the search.

**Fixtures:** A generated box of 20,000 particles at seeded random positions with velocity and mass, plus a clumped layout with 80 percent of the particles in one corner.

**Hidden checks:** The run prints the total number of neighbour pairs found within the radius and the search time, and the search is faster than testing every pair on the same data.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the search against testing every pair on random and on clumped layouts and report any difference. | On 10 random and 10 clumped layouts of 5,000 particles the neighbour lists equal those from testing every pair, with zero differences printed. |
| If the search slows badly when particles pile into one corner | Make it cope with uneven crowding and with a tank much bigger than the liquid in it. | The timing table shows the search time on the corner-clumped layout and in a tank 100 times larger than the liquid stays within a stated multiple of the even layout. |
| Once crowding is handled | Add smoothing weight functions and estimate density at each particle; in a regular block it should match the target within a stated percentage, printed for the middle and the edges. | In a regular block of 10,000 particles the printed density is within the stated percentage of the target in the middle, and the shortfall at the edges is printed separately. |
| Once density matches | Keep particles ordered in memory by grid cell so neighbours sit near each other, and report the speed-up. | The report prints search and density time before and after ordering particles by grid cell, with the after time lower and the same pair count. |
| Once ordering helps | Let particles be added and removed during a run while each keeps a stable id. | After 2,000 particles are removed and 3,000 added during a run, every remaining particle keeps its id and no id appears twice in the saved state. |
| Once ids are stable | Use several processor cores for search and density with identical results, and print a table for 1, 2, 4 and 8 cores. | The table for 1, 2, 4 and 8 cores prints the time for each, and the neighbour and density fingerprints are identical in all four rows. |

### S2 — Pressure and viscosity (add)

**Turn-1 intent:** Now make it a liquid: pressure that pushes particles apart when squeezed, and viscosity. Drop a block of liquid into a tank with simple walls and tell me the depth once it settles and how long that took.

**Fixtures:** A generated block of 4,000 liquid particles, 0.4 m wide and 0.8 m tall, dropped into a 1 m wide tank with simple walls.

**Hidden checks:** The printed settled depth is within 5 percent of 0.32 m, the depth that the block's volume gives in the tank, and the time at which motion energy fell below the stated limit is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check still-water pressure: at rest it should grow with depth as density times gravity times depth; print measured against expected at five depths. | The table of measured against expected pressure at five depths in still water shows each within the stated percentage of density times gravity times depth. |
| If the settled liquid is squeezed at the bottom or keeps jiggling | Tune the pressure response so density stays within 1 percent of the target, and report the largest compression. | The report prints the largest compression in the settled liquid, under 1 percent, and a remaining speed under the stated limit. |
| Once it is nearly incompressible | Offer a second pressure method that repeats a correction until density is constant, and compare the two for cost, compression and largest stable step. | The comparison table for the two pressure methods prints cost per step, largest compression and largest stable step for each. |
| Once the comparison prints | Check viscosity on known cases: flow between two plates with one moving gives a straight-line speed profile, and flow driven by a steady push gives a curved profile with a predicted peak. | The speed profile between a fixed and a moving plate fits a straight line within the stated error, and the pushed flow's peak speed is within the stated percentage of the predicted value. |
| Once the profiles match | Fix particles clumping into pairs, which shows as uneven spacing: measure how regular the spacing is and improve it. | The printed spacing measure, the spread of nearest-neighbour distances, is smaller after the fix and the count of particle pairs closer than half the spacing is near zero. |
| Once spacing is regular | Check that a free blob with no gravity keeps its momentum and its spin, and report the drift. | For a free spinning blob over 2,000 steps with no gravity, the printed drift in total momentum and in spin is under the stated tolerance. |

### S3 — Boundaries and obstacles (add)

**Turn-1 intent:** Give me proper solid boundaries: walls at any angle, and circles and many-sided obstacles inside the tank. Nothing may leak. Run a dam break against an obstacle and count escaped particles.

**Fixtures:** A generated tank with one sloped wall, one circle and one five-sided obstacle, and a dam-break column of 6,000 particles released against the obstacle.

**Hidden checks:** After 5 simulated seconds the printed count of particles outside the tank or inside an obstacle is zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Fix the density error near walls, where particles see fewer neighbours, so pressure on the tank floor matches the weight of the liquid above. | The printed total pressure force on the tank floor in still water is within the stated percentage of the weight of the liquid. |
| If particles stick to walls or stack in layers along them | Offer slipping and non-slipping walls, with the measured speed profile next to the wall for each. | The measured speed next to the wall is printed for both settings, near zero for the non-slipping wall and near the flow speed for the slipping wall. |
| Once wall behaviour can be chosen | Report the total force and turning force of the liquid on each obstacle; a submerged obstacle should feel an upward push equal to the weight of liquid it displaces. | For a fully submerged circle the printed upward force is within the stated percentage of the weight of liquid it displaces, and the sideways force is near zero. |
| Once that push matches | Add obstacles moving on a scripted path, such as a paddle or a lifting gate, without leaks at speed. | With a paddle on a scripted path and a gate lifting at 2 m/s, the escaped and inside-obstacle counts stay at zero for the whole run. |
| Once moving obstacles hold | Add a free rigid body pushed by the liquid: a lighter block should float at the predicted depth and a heavier one should sink. | A block at half the liquid's density settles with half its height under the surface within the stated tolerance, and a block at twice the density ends on the floor. |
| Once floating depth matches | Handle sharp corners and walls thinner than the particle spacing: fire 500 fast particles at them and report that none crossed from either side. | The report for 500 fast particles fired at sharp corners and a wall thinner than the spacing, from both sides, prints zero crossings. |

### S4 — Stable time-stepping (add)

**Turn-1 intent:** Runs blow up when the step is too large. Choose the time step automatically from particle speeds, forces and viscosity, and tell me the step sizes used.

**Fixtures:** A generated dam-break scene of 5,000 particles with a fast tap added to force high speeds, and a sloshing tank scene of 4,000 particles.

**Hidden checks:** The run finishes with no not-a-number values, and prints the smallest, largest and average step size used together with the count of steps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect a run going wrong (speeds or densities far out of bounds, values that are not numbers), stop with a clear report of when and where, and save the last good state. | A run forced to blow up with a fixed large step stops with a report of the time, the particle and its position, and the saved last good state loads and holds only sensible values. |
| If the automatic step becomes tiny and the run crawls | Report which limit is holding the step down and which particle causes it, with an optional speed cap and a count of how often it was used. | The report names which limit (speed, force or viscosity) held the step down most often and the particle id responsible, and with the speed cap on prints how many times it was used. |
| Once the cause is reported | Compare stepping methods on a sloshing tank: swing time and decay over 20 swings, and keep the best. | The table of swing time and decay over 20 swings of the sloshing tank for each stepping method is printed, with the kept method named. |
| Once a method is chosen | Give output at exact times whatever the step size, so runs with different step limits can be compared frame by frame. | Two runs with different step limits both write frames at exactly 0.05-second marks, shown by the frame times in the output files. |
| Once frames line up | Run a convergence study: the same dam break at three particle sizes and three step limits, with a table of front position over time against the shallow-water estimate. | The convergence table prints the front position over time for three particle sizes and three step limits against the shallow-water estimate, with the error smaller at the finest size. |
| Once the study prints | Save the full state and continue later to an identical result, including when the step size was changing. | A run saved at 1.3 seconds and continued gives the same state fingerprint at 3 seconds as an unbroken run, with the step size changing across the save point. |

### S5 — Two liquids with different density (add)

**Turn-1 intent:** I want two liquids, such as oil over water: different densities and viscosities that do not mix. Start them stirred together and show they separate by reporting the average height of each.

**Fixtures:** A generated tank with 3,000 light particles and 3,000 heavy particles at a density ratio of 0.8 to 1, placed at seeded random positions mixed together.

**Hidden checks:** The printed average height of the light liquid starts about equal to the heavy one and ends above it, with the two averages separated by about half the total depth.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Fix the density estimate where light and heavy particles are neighbours, so there is no false gap or pressure spike; print pressure down through both layers against expected. | The table of pressure down through both settled layers against expected shows each within the stated percentage, with no jump at the boundary larger than the stated amount. |
| If the boundary between them is noisy or stray particles stay trapped | Sharpen the boundary and report the number of stray particles over time. | The printed count of stray particles, those sitting inside the other layer, falls over time to under the stated number. |
| Once the layers are clean | Put the heavy liquid on top: the boundary should become unstable; measure how fast a small ripple grows and compare with the textbook rate. | With the heavy liquid on top and a small planted ripple, the measured growth rate of the ripple height is within the stated percentage of the textbook rate. |
| Once growth is measured | Let a bubble of light liquid rise through heavy liquid and report its rise speed and its width-to-height ratio. | The bubble report prints a steady rise speed and a width-to-height ratio at the end, with the bubble's particle count unchanged. |
| Once the bubble works | Keep density ratios up to 1 to 1,000 stable and report the step size needed. | Runs at density ratios 1 to 10, 1 to 100 and 1 to 1,000 finish without blowing up, and the step size needed for each is printed. |
| Once high ratios run | Add optional slow mixing: a dissolved quantity such as salt that spreads between neighbours, keeps its total, and changes density. | With mixing on, the printed total of the dissolved quantity stays constant within rounding, its spread across particles shrinks over time, and density changes with it. |

### S6 — Surface tension (add)

**Turn-1 intent:** Add surface tension. A square blob with no gravity should pull itself into a circle; report how round it gets and how long that takes.

**Fixtures:** A generated square blob of 2,500 particles with no gravity, plus round drops of three radii and a thin liquid thread of 3,000 particles.

**Hidden checks:** The printed roundness measure, the smallest over the largest distance from the centre to the edge, rises from about 0.7 towards 1, and the time it first passes 0.95 is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare the pressure inside a round drop with the formula, tension over radius, for three drop sizes. | The table of inside pressure for three drop sizes against tension over radius shows each within the stated percentage. |
| If a drop at rest shows false swirling currents | Reduce them and report the largest speed in a drop that should be still. | The largest speed in a drop that should be still is printed before and after, with the after value lower and under the stated limit. |
| Once the drop is quiet | Stretch a drop and release it; measure the swing time of the wobble against theory. | The measured swing time of a stretched and released drop, taken from its width over time, is within the stated percentage of theory. |
| Once the wobble matches | Add a contact-angle setting on walls: a drop on the floor should settle to that angle; measure it for 30, 90 and 150 degrees. | The measured contact angle of a drop settled on the floor is within the stated number of degrees of 30, 90 and 150 for the three settings. |
| Once angles match | Show liquid climbing a narrow gap between two plates and compare the height with the formula. | The printed height reached by liquid between two close plates is within the stated percentage of the formula. |
| Once climbing matches | Handle break-up and merging: a thin thread should split into drops, counted and sized, and two colliding drops should merge with volume kept. | The thread run prints the number and sizes of the drops formed, and two colliding drops end as one group of particles with total volume within 1 percent of the sum. |

### S7 — Inflow and outflow (add)

**Turn-1 intent:** I need taps and drains: a source that pours liquid in at a set rate and an opening that lets it leave. Fill a tank from a tap and report volume over time against the rate I set.

**Fixtures:** A generated empty tank 1 m wide with a tap set to pour 2 litres per second for 10 seconds, plus a full tank with a bottom hole and an open channel 4 m long.

**Hidden checks:** The table of volume in the tank each second against rate times time shows the measured volume within the stated percentage at every row.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Drain a tank through a hole in the bottom: outflow speed should follow the square root of depth; report it and the time to empty. | The table of outflow speed against depth while draining follows the square root of depth within the stated percentage, and the time to empty is printed next to the predicted time. |
| If the inflow comes in pulses or new particles overlap | Smooth the inflow with a speed profile and hold the rate within 1 percent. | The inflow rate measured over each tenth of a second stays within 1 percent of the set rate, and no new particle is created closer than half the spacing to another. |
| Once inflow is steady | Build an open channel with inflow at one end and outflow at the other that reaches a steady depth without waves bouncing back from the outlet. | The printed channel depth at three stations stays steady within the stated percentage over the last 5 seconds, with the size of any wave returning from the outlet printed. |
| Once the channel is steady | Add wrap-around sides, where liquid leaving on the right re-enters on the left, with neighbour search working across the seam. | With wrap-around sides the particle count stays constant, and neighbour lists for particles near the seam equal those from testing every pair with wrapped distances. |
| Once wrap-around works | Put a round obstacle in the channel: report the drag force and, at higher speed, the frequency of the side-to-side force. | The report prints the average drag force on the round obstacle and, at the higher speed, the main frequency of the side-to-side force taken from its record over time. |
| Once that frequency is measured | Add an inlet that holds a pressure instead of a rate, and a pump region that pushes liquid; a loop of two tanks should reach balance. | The measured pressure at the pressure inlet stays within the stated percentage of its setting, and the two tanks in the pumped loop reach levels that stop changing, as printed. |

### S8 — Measurement probes (add)

**Turn-1 intent:** Students need instruments: probes placed in the tank that record pressure, speed and depth at a point over time into a table file.

**Fixtures:** A generated still tank of 5,000 particles 0.5 m deep with three point probes at set depths, plus a wave scene with a paddle and four surface stations.

**Hidden checks:** The table file has one row per recorded time and a pressure, speed and depth column for each probe, and in the still tank each pressure is within the stated percentage of density times gravity times probe depth.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add line and area probes: flow rate through a line, speed profile along a line, and average density in a region. | The flow rate through a line across a channel is within the stated percentage of the tap rate, and the average density in a region is within the stated percentage of the target. |
| If probe readings are very noisy | Average over time and space with stated windows, and show the noise before and after on a still tank. | The spread of readings on the still tank is printed before and after averaging, with the after spread smaller and the windows stated. |
| Once readings are smooth | Add wave gauges: surface height over time at several stations, and from them wave speed and period, checked against the shallow-water speed. | The wave speed worked out from arrival times at the four stations is within the stated percentage of the shallow-water speed, and the period matches the paddle's. |
| Once wave speed matches | Write density, speed and pressure on a regular grid to a file and to a picture file with a colour scale, and check the grid's total mass equals the particles' total. | The grid file's total mass equals the particles' total within the stated tolerance, and the picture file has the expected size with pixel values lying on the stated colour scale. |
| Once grid output is checked | Record whole-tank measures every step: energy of motion, energy of height, energy lost to viscosity, centre of mass and total volume. | The per-step file holds the five whole-tank measures, and in a closed tank the energy of motion plus height plus the amount lost to viscosity stays constant within the stated tolerance. |
| Once those are recorded | Add probes fixed to a moving obstacle, and marked tracer particles with recorded paths, path lengths and a measure of mixing. | A probe fixed to a moving paddle reports positions following the paddle's path, and each tracer's recorded path length equals the sum of its step moves, with a mixing measure printed. |

### S9 — Scenario files and replays (add)

**Turn-1 intent:** A lesson should be a text file: tank shape, liquids, obstacles, taps, probes and run time. Load a scenario, run it and write results into a folder. Write five lesson scenarios.

**Fixtures:** Five written lesson scenario files (dam break, still tank, draining tank, floating block, oil over water) of 2,000 to 6,000 particles each, and a faulty copy with 3 planted mistakes.

**Hidden checks:** Each of the five scenarios loads and runs to its end time and writes a results folder holding its probe tables and a summary file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes with line numbers: overlapping shapes, liquid placed inside an obstacle, a probe outside the tank. | The faulty scenario prints 3 mistakes with line numbers: two overlapping shapes, liquid placed inside an obstacle and a probe outside the tank. |
| Once errors are clear | Add sweeps: a scenario with a list of values, such as five viscosities, runs each and makes one comparison table. | A sweep over five viscosities writes five result folders and one comparison table with five rows. |
| If running a scenario twice gives slightly different numbers | Make results bit-identical on any number of cores, proved by a fingerprint. | The fingerprint of the final state is identical for two runs and for 1, 2, 4 and 8 cores. |
| Once runs repeat exactly | Record particle positions per saved frame in a compact file; a replay command should recompute probe readings from the recording without simulating again, and jump to any frame. | Probe readings recomputed from the recording equal the tables from the live run, and jumping to frame 50 gives the same positions as reading the frames in order. |
| Once replay works | Add expected results inside a scenario, such as settled depth within 2 percent, so a lesson marks itself pass or fail. | A lesson expecting the settled depth within 2 percent prints pass, and the same lesson with a wrong expected value prints fail with the measured and expected numbers. |
| Once lessons mark themselves | Add timed events in a scenario: open a gate at two seconds, turn a tap off, remove an obstacle, change the direction of gravity. | The probe tables show the effect of each timed event at its set time: flow past the gate starting at two seconds, the volume levelling off when the tap turns off, and the liquid's centre shifting after gravity changes direction. |

### S10 — Scale and conservation reports (add)

**Turn-1 intent:** Finally I want to know how far this scales and how far it can be trusted: run 10,000, 50,000 and 200,000 particles and report time per step, memory, and how well mass, momentum and energy are kept.

**Fixtures:** Three generated dam-break scenes of 10,000, 50,000 and 200,000 particles each run for 500 steps, plus a sloshing scene for a 100,000-step run.

**Hidden checks:** The table has one row per size with time per step, memory used, and the change in total mass, momentum and energy over the run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Break the time down by part of the step and by number of cores, and fix the worst part. | The breakdown table gives time for each part of the step at 1, 2, 4 and 8 cores, and the worst part's time is lower in the after table. |
| If 200,000 particles is far from usable | Reuse neighbour lists for several steps with a safety margin and pack particle data more tightly; report before and after. | The before and after report for 200,000 particles shows lower time per step and memory with reused neighbour lists, and zero missed neighbours against a full search. |
| Once it is faster | Track volume over a long sloshing run of 100,000 steps, report the drift and correct it. | The volume drift over 100,000 steps of sloshing is printed before and after the correction, with the after drift under the stated percentage. |
| Once volume holds | Gather every textbook check so far (still-water pressure, plate flows, draining, drop pressure, wave speed, floating) into one command with a table of measured, expected, error and pass or fail. | One command prints a table with a row for each textbook check giving measured, expected, error and pass or fail. |
| Once that table prints | Compare against stored results from the previous run and flag any loss of accuracy or speed. | The comparison against the stored previous results prints unchanged when nothing moved, and flags a check whose error or time was deliberately made worse. |
| Once that comparison works | Write a limits report: for particle count, density ratio, viscosity and speed, find where the simulation breaks and print safe ranges for students. | The limits report prints a safe range for particle count, density ratio, viscosity and speed, with the first value at which each sweep failed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
