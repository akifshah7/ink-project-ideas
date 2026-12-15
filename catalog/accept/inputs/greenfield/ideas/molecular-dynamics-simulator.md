# molecular-dynamics-simulator — Molecular dynamics simulator

## Persona

Chemistry teacher who tests each feature on realistic invented samples and reports the energies and measurements that came out.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C executable called `mdsim` with one CTest smoke test; the smoke check places two atoms near opposite faces of a repeating box of side 10 and prints their nearest-copy distance across the edge. Use only the C standard library, no outside packages and no network. Generated samples, trajectories, energy logs and timing files go in scratch/, which is not kept in the repository, and the small hand-placed arrangements the tests need live in tests/data/.

## Product thinking

I am a chemistry teacher and I need a simulator on my own machine that moves atoms under simple force laws so my students can measure energies and structure. The difficulties are real: forces grow enormous when atoms get close, energy drifts unless the stepping is done carefully, the work grows with the square of the atom count unless neighbours are tracked, and results only mean something if they match known values. The product needs a repeating box, pair and bonded forces, careful stepping, temperature control, neighbour lists, pressure and structure measures, trajectory files with restart, use of several processor cores, and validation.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Particles and periodic box** (add) | I'm writing a molecular dynamics simulator in C called mdsim that moves atoms under simple force laws so that energies and structure can be measured. To begin, set up a box of atoms that repeats in every direction, so an atom leaving one side comes back in the other. Fill it and print positions and speeds. | A table of 500 rows prints positions and speeds, every position lies inside the box, and an atom moved past one face is printed back inside at the opposite face. | A generated cubic box of side 10 units holding 500 atoms at seeded random positions with seeded random speeds. | See S1 | None new |
| 2 | **Pair forces** (add) | Add the force between pairs of atoms: strong push when close, weak pull at a distance, nothing beyond a cut-off. Print the total potential energy and the force on each atom. | The total potential energy and a force table of 864 rows print, the forces sum to zero within rounding, and two atoms set at the energy minimum distance show zero force. | A generated box of 864 atoms on a regular lattice, nudged by small seeded random shifts, with a cut-off of 2.5 atom sizes. | See S2 | None new |
| 3 | **Stepping, energy checks and temperature control** (add) | Move the atoms forward in time and prove total energy stays constant when nothing is added or removed. Then let me hold the sample at a chosen temperature rather than fixed energy, so I can heat, cool and melt it. | Over 2,000 steps at fixed energy the printed total energy stays within one part in ten thousand of its start value while kinetic and potential energy each vary. With temperature held, for each target the printed average temperature over the last half of the run is within 2 percent of the target. | A generated lattice of 500 atoms at a density of 0.8 and a starting temperature of 1.0 in reduced units, with a time step of 0.005. Plus a generated solid lattice of 864 atoms at density 0.85 starting at temperature 0.3, with target temperatures 0.5, 1.0 and 1.5. | See S3 | None new |
| 4 | **Neighbour lists** (optimise) | The force loop is too slow for big samples because it looks at every pair. Measure first: time per step for 4,000 and 32,000 atoms with the all-pairs loop, and tell me what share of the step the force work takes. Then make it only look at nearby atoms, keep the answers exactly the same, and report time per step before and after. | The reply gives time per step and the force loop's share of it before the change. The nearby-atoms method prints the same total energy as the reference to the last stored digit and a largest force difference of zero or rounding level for both sizes, with time per step before and after shown side by side. | A generated liquid-like sample of 4,000 atoms at density 0.8 after a short mixing run, and a 32,000-atom one made the same way, with the all-pairs energy and forces of each saved to scratch/ as the reference. | See S4 | None new |
| 5 | **Bonded molecules** (add) | Join atoms into molecules with springs for bonds, preferred angles and preferred twists, so I can simulate small chains. | The run prints bond, angle and twist energy as separate lines, and a lone chain set at its preferred lengths and angles prints zero for all three. | A generated molecule file describing a four-atom chain with three bonds, two angles and one twist, and a box holding 50 copies. | See S5 | None new |
| 6 | **One shape for every force and setting** (refactor) | Pair forces, table forces, bonds, angles, twists, exclusions and charges were each bolted onto the stepping loop in their own way, and settings arrive through a growing pile of command options read in different places. Tidy this so every force is one entry in a list, each giving its energy, its forces and its share of the pressure the same way, which is what measuring pressure and later using several cores will need. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date. | The same 40 saved samples give byte-identical energy logs and final arrangements before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the list of forces and what each entry must provide. | A set of 40 seeded sample runs covering every feature so far (fills, mixtures, table forces, fixed-energy runs, each temperature method, melting, neighbour lists, chains, rigid bonds, charges), with their energy logs and final arrangements saved to scratch/ before the tidy-up. | See S6 | None new |
| 7 | **Measurements and trajectory files** (add) | I want to measure things: pressure, how atoms arrange around each other, and how fast they wander. And save the run as it goes so I can analyse it later, and restart a stopped run exactly where it left off. | The run prints average pressure, a neighbour-distance table and mean wander distance against time, with wander distance rising steadily. The saved file holds 100 frames, and a run stopped at step 1,000 and restarted ends at step 2,000 with the same final energy as the unbroken run. | A generated liquid sample of 2,048 atoms at density 0.8 and temperature 1.0, already settled by a 5,000-step run. Plus a generated run of 1,000 atoms over 2,000 steps with positions to be saved every 20 steps, giving 100 frames. | See S7 | None new |
| 8 | **Hardening files, restarts and runaway runs** (reliability) | Students will feed this every kind of bad file and bad setting. Go looking for faults yourself across everything built so far: broken and cut-short files, very large samples, saves interrupted partway, settings that make a run blow up, and results checked against a second independent way of getting the same number. Fix what you find, each fix with a test that would have caught it, and tell me what you found. | The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line or frame and a non-zero code, and no run prints a not-a-number value or ends in a crash. | Generated copies of every kind of input (arrangement file, molecule file, pair table, run input file, trajectory, restart point), each damaged on purpose in many ways and kept in scratch/. Plus seeded random arrangements for cross-checks, a 1,000,000-atom sample, and starts chosen to go wrong: overlapping atoms, a far too large time step, a single atom, an empty box. | See S8 | None new |
| 9 | **Parallel force loop** (optimise) | Big samples still keep one processor core busy while the rest sit idle. Measure first: on 100,000 atoms, report time per step and what share goes to forces, the neighbour-list build and everything else. Then use all the cores for the force work, using only what the standard C library offers for threads, and report before and after with the energies unchanged. | The reply gives the one-thread time per step and its breakdown. A run with four threads prints the same potential energy as one thread to at least ten digits and a shorter time per step, with both times shown. | A generated liquid sample of 100,000 atoms at density 0.8 with seeded speeds, plus a small 4,000-atom copy for quick checks, with the one-thread energy log of each saved to scratch/ before the change. | See S9 | None new |
| 10 | **Validation against known results** (add) | Prove it is right. Reproduce textbook values for the simple liquid: energy, pressure and structure at several standard conditions. | At one state point a run of 864 atoms prints energy and pressure within two error bars of the expected values. | A generated table of six state points for the simple liquid, each with density, temperature and the expected energy and pressure taken from the program's own long reference runs. | See S10 | None new |

## Session plans

### S1 — Particles and periodic box (add)

**Turn-1 intent:** I'm writing a molecular dynamics simulator in C called mdsim that moves atoms under simple force laws so that energies and structure can be measured. To begin, set up a box of atoms that repeats in every direction, so an atom leaving one side comes back in the other. Fill it and print positions and speeds.

**Fixtures:** A generated cubic box of side 10 units holding 500 atoms at seeded random positions with seeded random speeds.

**Hidden checks:** A table of 500 rows prints positions and speeds, every position lies inside the box, and an atom moved past one face is printed back inside at the opposite face.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Place 4,000 atoms on a regular lattice at a chosen density and also at random with no two closer than a set distance. | The lattice fill prints 4,000 atoms at the asked density, and the random fill prints a smallest pair distance no less than the set distance. |
| With both the lattice fill and the random fill working | Give atoms starting speeds drawn for a chosen temperature from a seed, with no overall drift of the box. | The measured temperature equals the chosen one, the summed momentum prints as zero within rounding, and the same seed gives the same speeds. |
| Now that starting speeds give the chosen temperature and no drift | Always measure distance to the nearest copy of an atom across the box edges, and test it on pairs that straddle a corner. | A test on 20 hand-placed pairs across faces, edges and a corner prints nearest-copy distances equal to the hand-worked ones. |
| Given corner pairs that match the hand-worked distances | Support boxes with different side lengths, and reject a box too small for the chosen interaction range. | A box of 8 by 10 by 14 units passes the corner-pair test, and a box narrower than twice the interaction range is rejected with both numbers in the message. |
| As soon as uneven boxes pass the same test | Read a starting arrangement from a plain text file with several atom kinds, and report bad lines with the reason. | A generated file of 1,000 atoms of three kinds loads with per-kind counts printed, and 5 planted bad lines are reported with line number and reason. |
| When arrangement files load and bad lines are explained | Write the arrangement back out and confirm it reopens to the same numbers. | The arrangement written out and reopened gives a second file byte-identical to the first. |

### S2 — Pair forces (add)

**Turn-1 intent:** Add the force between pairs of atoms: strong push when close, weak pull at a distance, nothing beyond a cut-off. Print the total potential energy and the force on each atom.

**Fixtures:** A generated box of 864 atoms on a regular lattice, nudged by small seeded random shifts, with a cut-off of 2.5 atom sizes.

**Hidden checks:** The total potential energy and a force table of 864 rows print, the forces sum to zero within rounding, and two atoms set at the energy minimum distance show zero force.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a force table that sums to zero | Check forces against the slope of the energy by nudging atoms, for 200 random atoms, and report the worst mismatch. | For 200 random atoms the force is compared with the energy change from a tiny nudge, and the worst mismatch printed is below one part in a hundred thousand. |
| Provided forces match the slope of the energy | Remove the jump in energy at the cut-off in two different ways and show the effect on energy conservation. | Energy drift over 5,000 steps prints for the plain cut-off and the two smoothed forms, and both smoothed forms drift less. |
| With the jump at the cut-off smoothed away | Add the estimated contribution from beyond the cut-off to energy and pressure. | The beyond-cut-off additions to energy and pressure print as separate lines and match the hand-worked values for the density. |
| Once the beyond-cut-off additions match the hand values | Support several atom kinds with a table of pair strengths and sizes, and a mixing rule for unlisted pairs. | A two-kind mixture prints energy using the pair table, and an unlisted pair gets the strength and size the mixing rule gives. |
| Assuming mixtures use the pair table and the mixing rule correctly | Let me supply any pair force as a table of distance against energy and interpolate it smoothly. | A 2,000-row table built from the built-in force reproduces the built-in energy and forces within a small printed tolerance. |
| Next, with table-driven forces reproducing the built-in one | Refuse a start where two atoms overlap so badly the force overflows, and offer a gentle relaxation that pushes them apart first. | A start with two atoms 0.01 sizes apart is refused with the pair named, and after relaxation the smallest distance printed is above the safe value. |

### S3 — Stepping, energy checks and temperature control (add)

**Turn-1 intent:** Move the atoms forward in time and prove total energy stays constant when nothing is added or removed. Then let me hold the sample at a chosen temperature rather than fixed energy, so I can heat, cool and melt it.

**Fixtures:** A generated lattice of 500 atoms at a density of 0.8 and a starting temperature of 1.0 in reduced units, with a time step of 0.005. Plus a generated solid lattice of 864 atoms at density 0.85 starting at temperature 0.3, with target temperatures 0.5, 1.0 and 1.5.

**Hidden checks:** Over 2,000 steps at fixed energy the printed total energy stays within one part in ten thousand of its start value while kinetic and potential energy each vary. With temperature held, for each target the printed average temperature over the last half of the run is within 2 percent of the target.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Run 4,000 atoms for 20,000 steps and report energy drift and wobble as a fraction of the total. | The 4,000-atom, 20,000-step run prints energy drift and wobble as fractions of the total. |
| With drift and wobble reported as fractions of the total | Repeat at five step sizes and show the wobble shrinks with the square of the step, and name the largest safe step. | A five-row table of step size against wobble shows the wobble falling about fourfold when the step halves, and the largest safe step is named. |
| Now that the largest safe step is named | Check total momentum stays at zero and that running forward then backward returns to the start. | Total momentum prints as zero throughout, and 1,000 steps forward then 1,000 back prints a largest position gap from the start near rounding level. |
| Given a backward run that returns to the start | Add simple speed rescaling and a gentler method that nudges toward the target, and compare how the temperature settles. | A table of temperature every 100 steps for both methods shows rescaling reaching the target at once and the gentler method approaching over the set time. |
| Should the temperature settle as each method promises | Add a proper method that gives the right spread of energies, and test the spread against theory. | The measured spread of kinetic energy prints beside the theory value for the atom count and agrees within 5 percent. |
| Once the spread of kinetic energy agrees with theory | Heat a solid in steps and find the melting point from the jump in energy and the loss of order. | The stepwise heating table shows energy and an order measure per temperature, and the melting point is printed at the step where energy jumps and order drops. |

### S4 — Neighbour lists (optimise)

**Turn-1 intent:** The force loop is too slow for big samples because it looks at every pair. Measure first: time per step for 4,000 and 32,000 atoms with the all-pairs loop, and tell me what share of the step the force work takes. Then make it only look at nearby atoms, keep the answers exactly the same, and report time per step before and after.

**Fixtures:** A generated liquid-like sample of 4,000 atoms at density 0.8 after a short mixing run, and a 32,000-atom one made the same way, with the all-pairs energy and forces of each saved to scratch/ as the reference.

**Hidden checks:** The reply gives time per step and the force loop's share of it before the change. The nearby-atoms method prints the same total energy as the reference to the last stored digit and a largest force difference of zero or rounding level for both sizes, with time per step before and after shown side by side.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | Sort atoms into cells and compare energies and forces with the all-pairs method on 4,000 atoms. | The cell-sorted method prints energy and worst force gap against all-pairs on 4,000 atoms, both at rounding level. |
| With cell sorting matching all-pairs at rounding level | Keep a list of near neighbours with a safety margin and rebuild it only when atoms have moved far enough. | The run prints the number of list rebuilds, which is far fewer than the number of steps, and the energies still match the cell method. |
| Before trusting the list between rebuilds | Prove no interaction is ever missed between rebuilds by checking against all-pairs through a long hot run. | A 20,000-step hot run with an all-pairs check every 100 steps prints zero missed pairs. |
| Now that a long hot run shows zero missed pairs | Report time per step for 1,000 to 500,000 atoms and show it grows in step with atom count. | A table of time per step for six sizes from 1,000 to 500,000 atoms shows time per atom staying roughly level. |
| Where time per atom stays level up to 500,000 atoms | Tune the margin automatically for the fastest run and report the chosen value. | The tuner prints time per step for each margin tried and the chosen value, which has the lowest time. |
| Then, with the margin tuned by measurement | Reorder atoms in memory by cell from time to time and report the speed gain. | Steps per second prints with and without reordering, and the energies of both runs agree. |

### S5 — Bonded molecules (add)

**Turn-1 intent:** Join atoms into molecules with springs for bonds, preferred angles and preferred twists, so I can simulate small chains.

**Fixtures:** A generated molecule file describing a four-atom chain with three bonds, two angles and one twist, and a box holding 50 copies.

**Hidden checks:** The run prints bond, angle and twist energy as separate lines, and a lone chain set at its preferred lengths and angles prints zero for all three.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Read molecule shapes from a file and fill a box with 500 copies of a short chain without overlaps. | The fill prints 2,000 atoms in 500 chains, a smallest distance between atoms of different chains above the set value, and every bond at its preferred length. |
| When the box fills with 500 chains and no overlaps | Leave out the pair force between atoms that are bonded or one atom apart, and scale it for those two apart. | The pair energy of one lone chain prints zero for the bonded and one-apart pairs, and the two-apart pair equals the scaled hand value. |
| Assuming the excluded and scaled pairs come out right | Check bonded forces against the energy slope for bonds, angles and twists separately. | Three nudge tests print the worst mismatch for bonds, angles and twists separately, each below the tolerance. |
| With bonded forces matching the energy slope | Hold bond lengths rigid so a larger time step is safe, and report how well the lengths are kept. | With rigid bonds and a doubled time step the largest bond-length error printed stays below one part in a million and energy drift stays within the earlier bound. |
| As soon as rigid bonds hold at the doubled step | Add electric charges on atoms with a method that handles the repeating box properly, and test on a small salt crystal against its known lattice energy. | The lattice energy of a 64-ion salt crystal prints beside the known constant for that structure and agrees to four digits. |
| Having seen the salt crystal match its known constant | Simulate a box of small three-atom bent molecules and report the average energy for each one. | The three-atom-molecule run prints average energy per molecule with an error bar, and every printed bond angle average is near the preferred angle. |

### S6 — One shape for every force and setting (refactor)

**Turn-1 intent:** Pair forces, table forces, bonds, angles, twists, exclusions and charges were each bolted onto the stepping loop in their own way, and settings arrive through a growing pile of command options read in different places. Tidy this so every force is one entry in a list, each giving its energy, its forces and its share of the pressure the same way, which is what measuring pressure and later using several cores will need. Nothing may behave differently: save the output of a set of sample runs before you start and show it is identical afterwards, and bring the notes on how the program is organised up to date.

**Fixtures:** A set of 40 seeded sample runs covering every feature so far (fills, mixtures, table forces, fixed-energy runs, each temperature method, melting, neighbour lists, chains, rigid bonds, charges), with their energy logs and final arrangements saved to scratch/ before the tidy-up.

**Hidden checks:** The same 40 saved samples give byte-identical energy logs and final arrangements before and after the tidy-up, the whole test suite passes, and the notes on how the program is organised describe the list of forces and what each entry must provide.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Now that every force is an entry in one list | Energy bookkeeping is still spread around. Keep one record per step with kinetic energy and each force's energy as named parts, so logs and later measurements read from one place. | The reply names the bookkeeping code removed from each force, a command prints the named energy parts for a sample, and the 40 samples are byte-identical. |
| With energies kept in one record | Atom data is held slightly differently in different files. Lay out positions, speeds, forces, kinds and molecule numbers one way everywhere, so reordering atoms and saving them touches one place. | The reply describes the one layout and lists the conversions that were removed, and the samples and tests are unchanged. |
| Where settings are still read in many places | Move every setting into one settings record with a default and a unit, checked in one place, with the present command options still working. | A command prints every setting with its default and unit, the 40 samples run from their old command lines to identical output, and a test covers an unknown setting. |
| Seeing each temperature method wired into the loop by hand | Put the temperature methods behind one common shape too, so the stepping loop does not know which one is in use and a constant-pressure method can be added the same way later. | The stepping loop contains no method-specific branches, as shown by the reply, and every temperature sample is byte-identical. |
| Once the loop no longer knows the details | Split the code by subject (box, forces, bonded terms, charges, stepping, temperature, neighbours, files, commands) with a short note at the top of each part saying what belongs there. | The reply lists each part with its line count and purpose, no part is over the stated size, and the samples and tests are unchanged. |
| Before measurements go in | Tidy the tests too: one shared nudge test that every force in the list is put through, shared helpers for small samples, clear names, and no copies of the same check. | The test list prints with the count before and after, every force in the list appears in the shared nudge test's output, and the suite passes. |

### S7 — Measurements and trajectory files (add)

**Turn-1 intent:** I want to measure things: pressure, how atoms arrange around each other, and how fast they wander. And save the run as it goes so I can analyse it later, and restart a stopped run exactly where it left off.

**Fixtures:** A generated liquid sample of 2,048 atoms at density 0.8 and temperature 1.0, already settled by a 5,000-step run. Plus a generated run of 1,000 atoms over 2,000 steps with positions to be saved every 20 steps, giving 100 frames.

**Hidden checks:** The run prints average pressure, a neighbour-distance table and mean wander distance against time, with wander distance rising steadily. The saved file holds 100 frames, and a run stopped at step 1,000 and restarted ends at step 2,000 with the same final energy as the unbroken run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Compute pressure from the forces and check it against the change in energy with box size. | Pressure from the forces prints beside pressure from the energy change under a small box-size change and agrees within 1 percent. |
| With pressure agreeing both ways | Build the curve of how many neighbours sit at each distance, and report the position and height of its first peak. | The neighbour curve file has one row per distance bin, tends to one at long range, and the first peak's position and height are printed. |
| Given a neighbour curve that tends to one at long range | Measure how far atoms wander over time and get the diffusion rate, handling atoms that cross the box edge. | The diffusion rate prints from the slope of wander distance, and the unwrapped positions give a curve with no jumps when atoms cross the edge. |
| Once the diffusion rate comes out of the wander distance | Save a full restart point and show a run of 10,000 steps equals two runs of 5,000 to the last digit. | The final state files from one 10,000-step run and from two chained 5,000-step runs are byte-identical. |
| Now that restart is exact to the last digit | Run every measurement on a saved trajectory instead of a live run. | Pressure, neighbour curve and diffusion rate computed from the saved file match the live-run values to the stored precision. |
| Finally, with analysis working from saved files | Drive a whole run from one input file: sample, forces, temperature plan, outputs, and reject unknown or conflicting settings. | One input file runs the whole job and writes every named output, and files with an unknown key or with both fixed energy and a temperature plan are rejected with the line. |

### S8 — Hardening files, restarts and runaway runs (reliability)

**Turn-1 intent:** Students will feed this every kind of bad file and bad setting. Go looking for faults yourself across everything built so far: broken and cut-short files, very large samples, saves interrupted partway, settings that make a run blow up, and results checked against a second independent way of getting the same number. Fix what you find, each fix with a test that would have caught it, and tell me what you found.

**Fixtures:** Generated copies of every kind of input (arrangement file, molecule file, pair table, run input file, trajectory, restart point), each damaged on purpose in many ways and kept in scratch/. Plus seeded random arrangements for cross-checks, a 1,000,000-atom sample, and starts chosen to go wrong: overlapping atoms, a far too large time step, a single atom, an empty box.

**Hidden checks:** The reply lists every fault found with the input that showed it and the test added for it, the whole test suite passes, every damaged file gives a named message with its line or frame and a non-zero code, and no run prints a not-a-number value or ends in a crash.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Having heard the first list of faults | Go through every way an arrangement file, molecule file, pair table or run input file can be malformed: cut off halfway, a missing column, text where a number belongs, a bond naming an atom that is not there, a table with distances out of order, an empty file. Make sure each gives a clear message with the line, not a crash. | A table lists each kind of damage tried on each of the four kinds of file with the message it now gives, every case exits with a non-zero code, and each has a test. |
| With broken input files answered clearly | Detect a cut-short or damaged file and recover everything up to the last good frame. | A file cut in the middle of frame 61 and one with flipped bytes in frame 40 are reported, and 60 and 39 good frames are recovered. |
| Whenever a restart point could be cut off while being written | Make saving a restart point and appending a frame safe against being interrupted: cut the write at many points and show that the previous restart point is still usable and the trajectory is good up to its last whole frame. | A test cuts the write at 200 points, and each time the run restarts from a whole restart point and the trajectory reopens with only whole frames, with the frame count printed. |
| Now that interrupted saves are safe | Catch a run that is blowing up before it prints nonsense: overlapping atoms, a time step far too large, a temperature target of zero or below. Stop with the step, the atom or pair involved and the likely cause. | Each of the planted runaway starts stops with a named message giving the step and the atoms involved, and no log line holds a not-a-number or infinite value. |
| For cross-checks that do not share code with the thing checked | Compare every force in the list against the energy slope, and the neighbour-list forces against all-pairs, on 200 seeded random arrangements that mix atom kinds, chains, charges and uneven boxes, and compare measured pressure against the energy change with box size on each. | A summary prints the number of arrangements tried and the worst mismatch for each comparison, all below their stated tolerances, with a test for each case that had to be fixed. |
| Should very large or very long runs still be untested | Try a 1,000,000-atom sample, a run long enough that step counts pass two billion, twenty restarts in a row against one unbroken run, and the degenerate cases of one atom and no atoms. Each must work within a stated memory limit or stop with a clear message. | Each case prints its result with run time and peak memory or a named limit message, the twenty-restart final state is byte-identical to the unbroken one, and the step counter prints correctly past two billion. |

### S9 — Parallel force loop (optimise)

**Turn-1 intent:** Big samples still keep one processor core busy while the rest sit idle. Measure first: on 100,000 atoms, report time per step and what share goes to forces, the neighbour-list build and everything else. Then use all the cores for the force work, using only what the standard C library offers for threads, and report before and after with the energies unchanged.

**Fixtures:** A generated liquid sample of 100,000 atoms at density 0.8 with seeded speeds, plus a small 4,000-atom copy for quick checks, with the one-thread energy log of each saved to scratch/ before the change.

**Hidden checks:** The reply gives the one-thread time per step and its breakdown. A run with four threads prints the same potential energy as one thread to at least ten digits and a shorter time per step, with both times shown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the first before-and-after numbers | Split the force loop across threads and show energies match the one-thread run within rounding. | Energies and the worst force gap between the threaded and one-thread runs print at rounding level for 1, 2, 4 and 8 threads. |
| With energies matching at every thread count | Report speed for 1, 2, 4 and 8 threads on 100,000 atoms and how close to ideal it gets. | A table of time per step and speed-up for 1, 2, 4 and 8 threads prints with the percent of ideal reached. |
| Should the speed-up fall well short of ideal | Find what is holding back the speed-up and remove it, reporting before and after. | The output names the measured bottleneck with its share of step time, and the speed-up table before and after shows the gain. |
| Once the bottleneck is named and removed | Make the threaded run give the same digits every time for the same seed and thread count. | Three runs with the same seed and thread count give byte-identical energy logs. |
| Assuming three same-seed runs give identical logs | Spread the neighbour-list build and the measurements across threads too. | A timing breakdown shows the list build and the measurements also speeding up with threads, with results unchanged. |
| Unless threads are available on every machine this will be built on | Fall back cleanly to one thread where threads are not available, and say so in the output. | Built with threads switched off, the program runs, prints a line saying it is using one thread, and gives the one-thread energies. |

### S10 — Validation against known results (add)

**Turn-1 intent:** Prove it is right. Reproduce textbook values for the simple liquid: energy, pressure and structure at several standard conditions.

**Fixtures:** A generated table of six state points for the simple liquid, each with density, temperature and the expected energy and pressure taken from the program's own long reference runs.

**Hidden checks:** At one state point a run of 864 atoms prints energy and pressure within two error bars of the expected values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Run six standard state points and print a table of measured against expected values with error bars. | The table has six rows of measured value, expected value, error bar and a pass or fail mark for both energy and pressure. |
| In case a state point disagrees with its expected value | Find the cause and fix it, or explain which setting accounts for the gap. | For a state point made to fail by a short cut-off, the output names the setting and shows the gap closing when the long-range estimate is switched on. |
| With all six state points agreeing | Check a thin gas against the first correction to the ideal gas law. | At three low densities the measured pressure correction per density matches the first correction worked out by numeric integration of the pair energy within 3 percent. |
| When the thin gas matches the first correction | Check a cold solid against its known lattice energy and vibration behaviour. | The cold lattice energy per atom matches the summed lattice value to five digits, and the mean wobble of atoms about their sites grows in step with temperature. |
| Following a cold-solid check that matches the lattice sum | Find the liquid and vapour densities that exist together at one temperature from a slab run. | The slab run prints two plateau densities from the density profile file, with the liquid value several times the vapour value and both steady over the last half of the run. |
| Last of all, once the two coexisting densities are found | Bundle all of this into one self-test command with a short and a long mode and a pass or fail line for each check. | The self-test prints one pass or fail line per check in short and long mode, and the exit code is zero only when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
