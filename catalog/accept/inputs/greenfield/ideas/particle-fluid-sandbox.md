# particle-fluid-sandbox — Particle fluid sandbox

## Persona

Simulation teacher who asks for each change to be tried on small tank setups with textbook answers and judges it by the numbers that are reported back.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C++ executable called `tanklab` with a CTest smoke test. The smoke test runs `tanklab info`, which opens no display and prints the name, a version number and the line `tank: 0 particles, 0 walls, time 0.000 s`. Use only the C++ standard library, with no network access at any point. Lesson scenario files written along the way are kept in `lessons/`; generated particle layouts, result folders, saved states and recordings go in `scratch/`, which is not kept in the repository.

## Product thinking

I teach simulation and I need a 2D particle-based liquid sandbox that students run from the command line, with results judged from numbers and saved files rather than by watching. Particle liquids are touchy: they blow up when the time step is too big, lose volume, leak through walls and clump at the surface. I need tens of thousands of particles at a reasonable speed, and measurements such as depth, pressure at a point and flow rate that can be compared with textbook answers. The product needs neighbour search, pressure and viscosity, boundaries and obstacles, stable time-stepping, two liquids of different density, surface tension, inflow and outflow, measurement probes, scenario files with replay, and scale and conservation reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Particles and neighbours search** (add) | What I want is a 2D particle-based liquid sandbox in C++ called tanklab, run from the command line, with results judged from numbers and saved files. Start with particles that have position, velocity and mass, and a fast way to find all neighbours within a radius. Fill a box with 20,000 particles and time the search. | The run prints the total number of neighbour pairs found within the radius and the search time, and the search is faster than testing every pair on the same data. | A generated box of 20,000 particles at seeded random positions with velocity and mass, plus a clumped layout with 80 percent of the particles in one corner. | See S1 | None new |
| 2 | **Pressure and viscosity** (add) | Now make it a liquid: pressure that pushes particles apart when squeezed, and viscosity. Drop a block of liquid into a tank with simple walls and tell me the depth once it settles and how long that took. | The printed settled depth is within 5 percent of 0.32 m, the depth that the block's volume gives in the tank, and the time at which motion energy fell below the stated limit is printed. | A generated block of 4,000 liquid particles, 0.4 m wide and 0.8 m tall, dropped into a 1 m wide tank with simple walls. | See S2 | None new |
| 3 | **Boundaries and obstacles** (add) | Give me proper solid boundaries: walls at any angle, and circles and many-sided obstacles inside the tank. Nothing may leak. Run a dam break against an obstacle and count escaped particles. | After 5 simulated seconds the printed count of particles outside the tank or inside an obstacle is zero. | A generated tank with one sloped wall, one circle and one five-sided obstacle, and a dam-break column of 6,000 particles released against the obstacle. | See S3 | None new |
| 4 | **One pass over neighbours for every force** (refactor) | Density, pressure, viscosity and the wall forces each run their own loop over neighbours with their own copy of the weight functions, and the values held per particle live in several separate lists that have to be kept in step by hand. I am about to ask for automatic time steps, a second liquid and surface tension, each of which adds forces and values per particle, so tidy this first: one pass over neighbour pairs that any force can join, and one place that owns the values per particle. Results must not change at all: the whole test suite passes and saved runs give the same numbers. Bring the notes on how the program is organised up to date. | The same 30 runs print byte-identical measures and the same state fingerprints at every 100th step before and after the tidy-up, the whole test suite passes, and the organisation notes describe the one pass over neighbour pairs and how a new force joins it. | A saved set of 30 short runs from the work so far (neighbour counts on random and clumped layouts, the settling block, still water, the two plate flows, the free spinning blob, the dam break against an obstacle, the paddle and the floating block), each with its printed measures and a fingerprint of the state every 100 steps, saved before the tidy-up. | See S4 | None new |
| 5 | **Stable time-stepping** (add) | Runs blow up when the step is too large. Choose the time step automatically from particle speeds, forces and viscosity, and tell me the step sizes used. | The run finishes with no not-a-number values, and prints the smallest, largest and average step size used together with the count of steps. | A generated dam-break scene of 5,000 particles with a fast tap added to force high speeds, and a sloshing tank scene of 4,000 particles. | See S5 | None new |
| 6 | **Two liquids and surface tension** (add) | I want two liquids, such as oil over water: different densities and viscosities that do not mix. Start them stirred together and show they separate by reporting the average height of each. Add surface tension as well: a square blob with no gravity should pull itself into a circle; report how round it gets and how long that takes. | The printed average height of the light liquid starts about equal to the heavy one and ends above it, with the two averages separated by about half the total depth; and the blob's printed roundness measure, the smallest over the largest distance from the centre to the edge, rises from about 0.7 towards 1, with the time it first passes 0.95 printed. | A generated tank with 3,000 light particles and 3,000 heavy particles at a density ratio of 0.8 to 1, placed at seeded random positions mixed together; a generated square blob of 2,500 particles with no gravity; plus round drops of three radii. | See S6 | None new |
| 7 | **Inflow and outflow** (add) | I need taps and drains: a source that pours liquid in at a set rate and an opening that lets it leave. Fill a tank from a tap and report volume over time against the rate I set. | The table of volume in the tank each second against rate times time shows the measured volume within the stated percentage at every row. | A generated empty tank 1 m wide with a tap set to pour 2 litres per second for 10 seconds, plus a full tank with a bottom hole and an open channel 4 m long. | See S7 | None new |
| 8 | **Scale to hundreds of thousands of particles** (optimise) | Classes will want bigger tanks, so find out how far this scales. Run dam breaks of 10,000, 50,000 and 200,000 particles for 500 steps and report time per step and memory, broken down by part of the step, before changing anything. Then speed up the worst parts and show me before and after, with the final state of each run unchanged. | The table has one row per size with time per step, memory used and the share of time in each part of the step, before and after; time per step is lower at every size afterwards; and each final state fingerprint equals the one saved first. | Three generated dam-break scenes of 10,000, 50,000 and 200,000 particles each run for 500 steps, with the final state fingerprint of each saved before any change. | See S8 | None new |
| 9 | **Probes, scenario files and replay** (add) | Students need instruments: probes placed in the tank that record pressure, speed and depth at a point over time into a table file. And a lesson should be a text file: tank shape, liquids, obstacles, taps, probes and run time, which is loaded, run and written out as a results folder. Write five lesson scenarios. | The probe table file has one row per recorded time and a pressure, speed and depth column for each probe, and in the still tank each pressure is within the stated percentage of density times gravity times probe depth; and each of the five scenarios loads and runs to its end time and writes a results folder holding its probe tables and a summary file. | A generated still tank of 5,000 particles 0.5 m deep with three point probes at set depths, and a wave scene with a paddle and four surface stations; plus five written lesson scenario files (dam break, still tank, draining tank, floating block, oil over water) of 2,000 to 6,000 particles each, and a faulty copy with 3 planted mistakes. | See S9 | None new |
| 10 | **Conservation, limits and fault hunting** (reliability) | Before students rely on the numbers, go looking for faults yourself and tell me how far the results can be trusted. For every lesson scenario and for the three dam-break sizes, follow total mass, momentum, energy and volume through the run and find where any of them drifts further than the physics allows. Then run a couple of thousand small random tanks and check every step for values that are not numbers, particles outside the tank or inside an obstacle, and liquid volume shrinking. Fix what you find, keep each failing setup as a test, and tell me what you found. | A table gives the change in total mass, momentum, energy and volume over each lesson scenario and each dam-break size, with mass exactly constant in every closed tank; after the fixes the 2,000 random tanks finish with zero not-a-number values, zero escaped particles and zero particles inside obstacles; every tank that failed is kept as a scenario file and as a test that now passes; and the reply lists each fault found with its cause. | The five lesson scenarios, the three dam-break scenes of 10,000, 50,000 and 200,000 particles, a sloshing scene for a 100,000-step run, and 2,000 generated small random tanks with mixed walls, obstacles, liquids and taps, each run for 2,000 steps. | See S10 | None new |

## Session plans

### S1 — Particles and neighbours search (add)

**Turn-1 intent:** What I want is a 2D particle-based liquid sandbox in C++ called tanklab, run from the command line, with results judged from numbers and saved files. Start with particles that have position, velocity and mass, and a fast way to find all neighbours within a radius. Fill a box with 20,000 particles and time the search.

**Fixtures:** A generated box of 20,000 particles at seeded random positions with velocity and mass, plus a clumped layout with 80 percent of the particles in one corner.

**Hidden checks:** The run prints the total number of neighbour pairs found within the radius and the search time, and the search is faster than testing every pair on the same data.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check the search against testing every pair on random and on clumped layouts and report any difference. | On 10 random and 10 clumped layouts of 5,000 particles the neighbour lists equal those from testing every pair, with zero differences printed. |
| Should the search slow badly when particles pile into one corner | Make it cope with uneven crowding and with a tank much bigger than the liquid in it. | The timing table shows the search time on the corner-clumped layout and in a tank 100 times larger than the liquid stays within a stated multiple of the even layout. |
| With uneven crowding handled | Add smoothing weight functions and estimate density at each particle; in a regular block it should match the target within a stated percentage, printed for the middle and the edges. | In a regular block of 10,000 particles the printed density is within the stated percentage of the target in the middle, and the shortfall at the edges is printed separately. |
| Now that density matches the target in a regular block | Keep particles ordered in memory by grid cell so neighbours sit near each other, and report the speed-up. | The report prints search and density time before and after ordering particles by grid cell, with the after time lower and the same pair count. |
| Given particles ordered by grid cell | Let particles be added and removed during a run while each keeps a stable id. | After 2,000 particles are removed and 3,000 added during a run, every remaining particle keeps its id and no id appears twice in the saved state. |
| As soon as ids stay stable through adding and removing | Use several processor cores for search and density with identical results, and print a table for 1, 2, 4 and 8 cores. | The table for 1, 2, 4 and 8 cores prints the time for each, and the neighbour and density fingerprints are identical in all four rows. |

### S2 — Pressure and viscosity (add)

**Turn-1 intent:** Now make it a liquid: pressure that pushes particles apart when squeezed, and viscosity. Drop a block of liquid into a tank with simple walls and tell me the depth once it settles and how long that took.

**Fixtures:** A generated block of 4,000 liquid particles, 0.4 m wide and 0.8 m tall, dropped into a 1 m wide tank with simple walls.

**Hidden checks:** The printed settled depth is within 5 percent of 0.32 m, the depth that the block's volume gives in the tank, and the time at which motion energy fell below the stated limit is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Check still-water pressure: at rest it should grow with depth as density times gravity times depth; print measured against expected at five depths. | The table of measured against expected pressure at five depths in still water shows each within the stated percentage of density times gravity times depth. |
| Where the settled liquid is squeezed at the bottom or keeps jiggling | Tune the pressure response so density stays within 1 percent of the target, and report the largest compression. | The report prints the largest compression in the settled liquid, under 1 percent, and a remaining speed under the stated limit. |
| With compression held under 1 percent | Offer a second pressure method that repeats a correction until density is constant, and compare the two for cost, compression and largest stable step. | The comparison table for the two pressure methods prints cost per step, largest compression and largest stable step for each. |
| Now that the two pressure methods are compared | Check viscosity on known cases: flow between two plates with one moving gives a straight-line speed profile, and flow driven by a steady push gives a curved profile with a predicted peak. | The speed profile between a fixed and a moving plate fits a straight line within the stated error, and the pushed flow's peak speed is within the stated percentage of the predicted value. |
| After both plate-flow profiles match | Fix particles clumping into pairs, which shows as uneven spacing: measure how regular the spacing is and improve it. | The printed spacing measure, the spread of nearest-neighbour distances, is smaller after the fix and the count of particle pairs closer than half the spacing is near zero. |
| Next, with spacing regular | Check that a free blob with no gravity keeps its momentum and its spin, and report the drift. | For a free spinning blob over 2,000 steps with no gravity, the printed drift in total momentum and in spin is under the stated tolerance. |

### S3 — Boundaries and obstacles (add)

**Turn-1 intent:** Give me proper solid boundaries: walls at any angle, and circles and many-sided obstacles inside the tank. Nothing may leak. Run a dam break against an obstacle and count escaped particles.

**Fixtures:** A generated tank with one sloped wall, one circle and one five-sided obstacle, and a dam-break column of 6,000 particles released against the obstacle.

**Hidden checks:** After 5 simulated seconds the printed count of particles outside the tank or inside an obstacle is zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given zero escaped particles in the dam break | Fix the density error near walls, where particles see fewer neighbours, so pressure on the tank floor matches the weight of the liquid above. | The printed total pressure force on the tank floor in still water is within the stated percentage of the weight of the liquid. |
| Whenever particles stick to walls or stack in layers along them | Offer slipping and non-slipping walls, with the measured speed profile next to the wall for each. | The measured speed next to the wall is printed for both settings, near zero for the non-slipping wall and near the flow speed for the slipping wall. |
| With slipping and non-slipping walls to choose from | Report the total force and turning force of the liquid on each obstacle; a submerged obstacle should feel an upward push equal to the weight of liquid it displaces. | For a fully submerged circle the printed upward force is within the stated percentage of the weight of liquid it displaces, and the sideways force is near zero. |
| Now that the upward push on a submerged obstacle matches | Add obstacles moving on a scripted path, such as a paddle or a lifting gate, without leaks at speed. | With a paddle on a scripted path and a gate lifting at 2 m/s, the escaped and inside-obstacle counts stay at zero for the whole run. |
| Provided moving obstacles hold without leaks | Add a free rigid body pushed by the liquid: a lighter block should float at the predicted depth and a heavier one should sink. | A block at half the liquid's density settles with half its height under the surface within the stated tolerance, and a block at twice the density ends on the floor. |
| Before moving on, with the floating depth right | Handle sharp corners and walls thinner than the particle spacing: fire 500 fast particles at them and report that none crossed from either side. | The report for 500 fast particles fired at sharp corners and a wall thinner than the spacing, from both sides, prints zero crossings. |

### S4 — One pass over neighbours for every force (refactor)

**Turn-1 intent:** Density, pressure, viscosity and the wall forces each run their own loop over neighbours with their own copy of the weight functions, and the values held per particle live in several separate lists that have to be kept in step by hand. I am about to ask for automatic time steps, a second liquid and surface tension, each of which adds forces and values per particle, so tidy this first: one pass over neighbour pairs that any force can join, and one place that owns the values per particle. Results must not change at all: the whole test suite passes and saved runs give the same numbers. Bring the notes on how the program is organised up to date.

**Fixtures:** A saved set of 30 short runs from the work so far (neighbour counts on random and clumped layouts, the settling block, still water, the two plate flows, the free spinning blob, the dam break against an obstacle, the paddle and the floating block), each with its printed measures and a fingerprint of the state every 100 steps, saved before the tidy-up.

**Hidden checks:** The same 30 runs print byte-identical measures and the same state fingerprints at every 100th step before and after the tidy-up, the whole test suite passes, and the organisation notes describe the one pass over neighbour pairs and how a new force joins it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 30 runs give the same fingerprints | Straight walls, circles, many-sided obstacles and moving obstacles are each handled by special cases where particles meet solids. Give every solid shape the same few questions to answer (how far, which way, how fast is it moving here), so a new shape is one piece. | The dam break, paddle, lifting gate and floating block runs give the same fingerprints and zero escaped particles as before, and the notes show the steps for adding a solid shape. |
| With solids behind one set of questions | Target density, stiffness, smoothing radius and viscosity are written in several places, some of them twice. Put them in one named set of settings per liquid that a command can print, keeping every value as it is. | The settings command prints every value with its name, the 30 runs give the same fingerprints with the defaults, and the notes say where a liquid's settings live. |
| Where one long function does the whole step | Break the step into stages (search, density, forces, move, solids) with clear inputs and outputs, so each can be timed and tested on its own. | The 30 runs still give the same fingerprints, and a new option prints the time spent in each stage for the settling block. |
| Next, for the numbers that get reported | Depth, pressure at a point, force on an obstacle and energy are each summed up by their own code. Give them shared measuring helpers that use the same weight functions as the liquid itself. | Every printed measure in the 30 saved runs is byte-identical before and after, and the test suite passes with the duplicate sums gone. |
| Given work split across cores in two different ways | Search and density each divide their work between cores with their own code. Use one helper for both that always combines results in the same order. | The neighbour and density fingerprints are identical for 1, 2, 4 and 8 cores as before, and the notes name the one helper that divides work. |
| Before time-stepping is started | The tests set up their tanks and blocks with copied code. Give them one shared builder, group the tests by area, and say how long the suite takes before and after. | The same number of tests pass before and after, the reply gives the suite's run time both times, and the test list shows the tests grouped by area. |

### S5 — Stable time-stepping (add)

**Turn-1 intent:** Runs blow up when the step is too large. Choose the time step automatically from particle speeds, forces and viscosity, and tell me the step sizes used.

**Fixtures:** A generated dam-break scene of 5,000 particles with a fast tap added to force high speeds, and a sloshing tank scene of 4,000 particles.

**Hidden checks:** The run finishes with no not-a-number values, and prints the smallest, largest and average step size used together with the count of steps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Detect a run going wrong (speeds or densities far out of bounds, values that are not numbers), stop with a clear report of when and where, and save the last good state. | A run forced to blow up with a fixed large step stops with a report of the time, the particle and its position, and the saved last good state loads and holds only sensible values. |
| Should the automatic step become tiny and the run crawl | Report which limit is holding the step down and which particle causes it, with an optional speed cap and a count of how often it was used. | The report names which limit (speed, force or viscosity) held the step down most often and the particle id responsible, and with the speed cap on prints how many times it was used. |
| With the limiting cause reported | Compare stepping methods on a sloshing tank: swing time and decay over 20 swings, and keep the best. | The table of swing time and decay over 20 swings of the sloshing tank for each stepping method is printed, with the kept method named. |
| Now that a stepping method is chosen | Give output at exact times whatever the step size, so runs with different step limits can be compared frame by frame. | Two runs with different step limits both write frames at exactly 0.05-second marks, shown by the frame times in the output files. |
| As soon as frames line up at exact times | Run a convergence study: the same dam break at three particle sizes and three step limits, with a table of front position over time against the shallow-water estimate. | The convergence table prints the front position over time for three particle sizes and three step limits against the shallow-water estimate, with the error smaller at the finest size. |
| Following the convergence study | Save the full state and continue later to an identical result, including when the step size was changing. | A run saved at 1.3 seconds and continued gives the same state fingerprint at 3 seconds as an unbroken run, with the step size changing across the save point. |

### S6 — Two liquids and surface tension (add)

**Turn-1 intent:** I want two liquids, such as oil over water: different densities and viscosities that do not mix. Start them stirred together and show they separate by reporting the average height of each. Add surface tension as well: a square blob with no gravity should pull itself into a circle; report how round it gets and how long that takes.

**Fixtures:** A generated tank with 3,000 light particles and 3,000 heavy particles at a density ratio of 0.8 to 1, placed at seeded random positions mixed together; a generated square blob of 2,500 particles with no gravity; plus round drops of three radii.

**Hidden checks:** The printed average height of the light liquid starts about equal to the heavy one and ends above it, with the two averages separated by about half the total depth; and the blob's printed roundness measure, the smallest over the largest distance from the centre to the edge, rises from about 0.7 towards 1, with the time it first passes 0.95 printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Fix the density estimate where light and heavy particles are neighbours, so there is no false gap or pressure spike; print pressure down through both layers against expected. | The table of pressure down through both settled layers against expected shows each within the stated percentage, with no jump at the boundary larger than the stated amount. |
| In case the boundary between the liquids is noisy or stray particles stay trapped | Sharpen the boundary and report the number of stray particles over time. | The printed count of stray particles, those sitting inside the other layer, falls over time to under the stated number. |
| With the two layers clean | Keep density ratios up to 1 to 1,000 stable and report the step size needed. | Runs at density ratios 1 to 10, 1 to 100 and 1 to 1,000 finish without blowing up, and the step size needed for each is printed. |
| Now that the blob pulls itself round | Compare the pressure inside a round drop with the formula, tension over radius, for three drop sizes. | The table of inside pressure for three drop sizes against tension over radius shows each within the stated percentage. |
| Should a drop at rest show false swirling currents | Reduce them and report the largest speed in a drop that should be still. | The largest speed in a drop that should be still is printed before and after, with the after value lower and under the stated limit. |
| Given a quiet drop | Add a contact-angle setting on walls: a drop on the floor should settle to that angle; measure it for 30, 90 and 150 degrees. | The measured contact angle of a drop settled on the floor is within the stated number of degrees of 30, 90 and 150 for the three settings. |

### S7 — Inflow and outflow (add)

**Turn-1 intent:** I need taps and drains: a source that pours liquid in at a set rate and an opening that lets it leave. Fill a tank from a tap and report volume over time against the rate I set.

**Fixtures:** A generated empty tank 1 m wide with a tap set to pour 2 litres per second for 10 seconds, plus a full tank with a bottom hole and an open channel 4 m long.

**Hidden checks:** The table of volume in the tank each second against rate times time shows the measured volume within the stated percentage at every row.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Drain a tank through a hole in the bottom: outflow speed should follow the square root of depth; report it and the time to empty. | The table of outflow speed against depth while draining follows the square root of depth within the stated percentage, and the time to empty is printed next to the predicted time. |
| Whenever the inflow comes in pulses or new particles overlap | Smooth the inflow with a speed profile and hold the rate within 1 percent. | The inflow rate measured over each tenth of a second stays within 1 percent of the set rate, and no new particle is created closer than half the spacing to another. |
| With inflow held steady | Build an open channel with inflow at one end and outflow at the other that reaches a steady depth without waves bouncing back from the outlet. | The printed channel depth at three stations stays steady within the stated percentage over the last 5 seconds, with the size of any wave returning from the outlet printed. |
| Now that the channel keeps a steady depth | Add wrap-around sides, where liquid leaving on the right re-enters on the left, with neighbour search working across the seam. | With wrap-around sides the particle count stays constant, and neighbour lists for particles near the seam equal those from testing every pair with wrapped distances. |
| Assuming wrap-around sides keep the particle count | Put a round obstacle in the channel: report the drag force and, at higher speed, the frequency of the side-to-side force. | The report prints the average drag force on the round obstacle and, at the higher speed, the main frequency of the side-to-side force taken from its record over time. |
| Given a measured side-to-side frequency | Add an inlet that holds a pressure instead of a rate, and a pump region that pushes liquid; a loop of two tanks should reach balance. | The measured pressure at the pressure inlet stays within the stated percentage of its setting, and the two tanks in the pumped loop reach levels that stop changing, as printed. |

### S8 — Scale to hundreds of thousands of particles (optimise)

**Turn-1 intent:** Classes will want bigger tanks, so find out how far this scales. Run dam breaks of 10,000, 50,000 and 200,000 particles for 500 steps and report time per step and memory, broken down by part of the step, before changing anything. Then speed up the worst parts and show me before and after, with the final state of each run unchanged.

**Fixtures:** Three generated dam-break scenes of 10,000, 50,000 and 200,000 particles each run for 500 steps, with the final state fingerprint of each saved before any change.

**Hidden checks:** The table has one row per size with time per step, memory used and the share of time in each part of the step, before and after; time per step is lower at every size afterwards; and each final state fingerprint equals the one saved first.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first table shows where the time goes | Break the time down by part of the step and by number of cores, and fix the worst part. | The breakdown table gives time for each part of the step at 1, 2, 4 and 8 cores, and the worst part's time is lower in the after table. |
| Should 200,000 particles still be far from usable | Reuse neighbour lists for several steps with a safety margin and pack particle data more tightly; report before and after. | The before and after report for 200,000 particles shows lower time per step and memory with reused neighbour lists, and zero missed neighbours against a full search. |
| With neighbour lists reused | Look at memory on its own: report the bytes held per particle by each part, cut the largest, and say how many particles fit in a stated amount of memory. | The report prints bytes per particle by part before and after with the total lower, and a 1,000,000-particle scene loads and runs 10 steps within the stated memory limit. |
| Where the tank is much larger than the liquid in it | Make time and memory follow the amount of liquid and not the size of the tank, and show it with the same dam break placed in a tank a hundred times larger. | Time per step and memory for the 50,000-particle dam break in the tank a hundred times larger are within a stated multiple of the ordinary tank, with the same final fingerprint. |
| Next, for the pressure method that repeats a correction | Count how many repeats it needs per step, start each step from the previous step's answer, and report the repeats and the time saved. | The report prints average repeats per step and time per step before and after for the 50,000-particle scene, with both lower and the largest compression still under 1 percent. |
| Given runs that write frames and saved states as they go | Measure what share of a 200,000-particle run goes on writing frames and saved states, and make the files compact and quick to write while still reopening to an identical state. | The report gives the time and size per written frame before and after with both lower, and a state saved in the new form and continued gives the same fingerprint at the end as an unbroken run. |

### S9 — Probes, scenario files and replay (add)

**Turn-1 intent:** Students need instruments: probes placed in the tank that record pressure, speed and depth at a point over time into a table file. And a lesson should be a text file: tank shape, liquids, obstacles, taps, probes and run time, which is loaded, run and written out as a results folder. Write five lesson scenarios.

**Fixtures:** A generated still tank of 5,000 particles 0.5 m deep with three point probes at set depths, and a wave scene with a paddle and four surface stations; plus five written lesson scenario files (dam break, still tank, draining tank, floating block, oil over water) of 2,000 to 6,000 particles each, and a faulty copy with 3 planted mistakes.

**Hidden checks:** The probe table file has one row per recorded time and a pressure, speed and depth column for each probe, and in the still tank each pressure is within the stated percentage of density times gravity times probe depth; and each of the five scenarios loads and runs to its end time and writes a results folder holding its probe tables and a summary file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add line and area probes: flow rate through a line, speed profile along a line, and average density in a region. | The flow rate through a line across a channel is within the stated percentage of the tap rate, and the average density in a region is within the stated percentage of the target. |
| With line and area probes reading right | Add wave gauges: surface height over time at several stations, and from them wave speed and period, checked against the shallow-water speed. | The wave speed worked out from arrival times at the four stations is within the stated percentage of the shallow-water speed, and the period matches the paddle's. |
| Now that wave speed matches the shallow-water value | Record whole-tank measures every step: energy of motion, energy of height, energy lost to viscosity, centre of mass and total volume. | The per-step file holds the five whole-tank measures, and in a closed tank the energy of motion plus height plus the amount lost to viscosity stays constant within the stated tolerance. |
| Should a mistake in a scenario file go unreported | Report mistakes with line numbers: overlapping shapes, liquid placed inside an obstacle, a probe outside the tank. | The faulty scenario prints 3 mistakes with line numbers: two overlapping shapes, liquid placed inside an obstacle and a probe outside the tank. |
| Given lessons that load, run and write their results | Record particle positions per saved frame in a compact file; a replay command should recompute probe readings from the recording without simulating again, and jump to any frame. | Probe readings recomputed from the recording equal the tables from the live run, and jumping to frame 50 gives the same positions as reading the frames in order. |
| Following a replay that matches the live run | Add expected results inside a scenario, such as settled depth within 2 percent, so a lesson marks itself pass or fail. | A lesson expecting the settled depth within 2 percent prints pass, and the same lesson with a wrong expected value prints fail with the measured and expected numbers. |

### S10 — Conservation, limits and fault hunting (reliability)

**Turn-1 intent:** Before students rely on the numbers, go looking for faults yourself and tell me how far the results can be trusted. For every lesson scenario and for the three dam-break sizes, follow total mass, momentum, energy and volume through the run and find where any of them drifts further than the physics allows. Then run a couple of thousand small random tanks and check every step for values that are not numbers, particles outside the tank or inside an obstacle, and liquid volume shrinking. Fix what you find, keep each failing setup as a test, and tell me what you found.

**Fixtures:** The five lesson scenarios, the three dam-break scenes of 10,000, 50,000 and 200,000 particles, a sloshing scene for a 100,000-step run, and 2,000 generated small random tanks with mixed walls, obstacles, liquids and taps, each run for 2,000 steps.

**Hidden checks:** A table gives the change in total mass, momentum, energy and volume over each lesson scenario and each dam-break size, with mass exactly constant in every closed tank; after the fixes the 2,000 random tanks finish with zero not-a-number values, zero escaped particles and zero particles inside obstacles; every tank that failed is kept as a scenario file and as a test that now passes; and the reply lists each fault found with its cause.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the random tanks run clean | Track volume over a long sloshing run of 100,000 steps, report the drift and correct it. | The volume drift over 100,000 steps of sloshing is printed before and after the correction, with the after drift under the stated percentage. |
| With volume holding over a long run | Check everything against answers worked out independently: gather every textbook check so far (still-water pressure, plate flows, draining, drop pressure, wave speed, floating) into one command with a table of measured, expected, error and pass or fail, and chase down any row that fails. | One command prints a table with a row for each textbook check giving measured, expected, error and pass or fail, every row passes, and the reply names each row that failed at first and what was wrong. |
| Next, for files | Go through every way a scenario file, a saved state or a recording can be malformed or cut off, and make sure each gives a clear message. A results folder from a run that was stopped halfway must be marked as unfinished. | Forty generated malformed and cut-off scenario, state and recording files each give a message naming the file and the place with no crash report, and a run stopped at 20 different points leaves a results folder whose summary says it is unfinished. |
| Should two runs of one scenario differ in any digit | Make results bit-identical on any number of cores, across a save and continue at any moment and in a replay, proved by fingerprints. | For each of the five lesson scenarios the fingerprint of the final state is identical for two runs, for 1, 2, 4 and 8 cores and for a run saved and continued at three random times, and probe tables recomputed from the recording equal the live ones. |
| Given setups that students are bound to get wrong | Try the awkward setups: an empty tank, a single particle, a tank filled to the brim, no gravity, zero viscosity, an obstacle touching a wall, a tap placed inside an obstacle and a run time of zero. | Each of the eight awkward setups ends either in a sensible result or in a clear message naming the problem, shown by tests, with no not-a-number value in any of them. |
| Before handing it to a class | Write a limits report: for particle count, density ratio, viscosity and speed, find where the simulation breaks and print safe ranges for students, and warn when a scenario goes outside them. | The limits report prints a safe range for particle count, density ratio, viscosity and speed, with the first value at which each sweep failed, and loading a scenario outside a safe range prints a warning naming the value. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
