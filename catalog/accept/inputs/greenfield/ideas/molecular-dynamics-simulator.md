# molecular-dynamics-simulator — Molecular dynamics simulator

## Persona

Chemistry teacher who tests each feature on realistic invented samples and reports the energies and measurements that came out.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I am a chemistry teacher and I need a simulator on my own machine that moves atoms under simple force laws so my students can measure energies and structure. The difficulties are real: forces grow enormous when atoms get close, energy drifts unless the stepping is done carefully, the work grows with the square of the atom count unless neighbours are tracked, and results only mean something if they match known values. The product needs a repeating box, pair and bonded forces, careful stepping, temperature control, neighbour lists, pressure and structure measures, trajectory files with restart, use of several processor cores, and validation.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Particles and periodic box** (add) | Set up a box of atoms that repeats in every direction, so an atom leaving one side comes back in the other. Fill it and print positions and speeds. | A table of 500 rows prints positions and speeds, every position lies inside the box, and an atom moved past one face is printed back inside at the opposite face. | A generated cubic box of side 10 units holding 500 atoms at seeded random positions with seeded random speeds. | See S1 | None new |
| 2 | **Pair forces** (add) | Add the force between pairs of atoms: strong push when close, weak pull at a distance, nothing beyond a cut-off. Print the total potential energy and the force on each atom. | The total potential energy and a force table of 864 rows print, the forces sum to zero within rounding, and two atoms set at the energy minimum distance show zero force. | A generated box of 864 atoms on a regular lattice, nudged by small seeded random shifts, with a cut-off of 2.5 atom sizes. | See S2 | None new |
| 3 | **Integration and energy checks** (add) | Move the atoms forward in time and prove total energy stays constant when nothing is added or removed. | Over 2,000 steps the printed total energy stays within one part in ten thousand of its start value while kinetic and potential energy each vary. | A generated lattice of 500 atoms at a density of 0.8 and a starting temperature of 1.0 in reduced units, with a time step of 0.005. | See S3 | None new |
| 4 | **Temperature control** (add) | Let me hold the sample at a chosen temperature rather than fixed energy, so I can heat, cool and melt it. | For each target the printed average temperature over the last half of the run is within 2 percent of the target. | A generated solid lattice of 864 atoms at density 0.85 starting at temperature 0.3, with target temperatures 0.5, 1.0 and 1.5. | See S4 | None new |
| 5 | **Neighbour lists** (add) | The force loop is too slow for big samples. Only look at nearby atoms, and keep the answers exactly the same. | The nearby-atoms method prints the same total energy as the reference to the last stored digit and a largest force difference of zero or rounding level, with a lower time per step. | A generated liquid-like sample of 4,000 atoms at density 0.8 after a short mixing run, with the all-pairs energy and forces saved as the reference. | See S5 | None new |
| 6 | **Bonded molecules** (add) | Join atoms into molecules with springs for bonds, preferred angles and preferred twists, so I can simulate small chains. | The run prints bond, angle and twist energy as separate lines, and a lone chain set at its preferred lengths and angles prints zero for all three. | A generated molecule file describing a four-atom chain with three bonds, two angles and one twist, and a box holding 50 copies. | See S6 | None new |
| 7 | **Pressure and structure measures** (add) | I want to measure things: pressure, how atoms arrange around each other, and how fast they wander. | The run prints average pressure, a neighbour-distance table and mean wander distance against time, with wander distance rising steadily. | A generated liquid sample of 2,048 atoms at density 0.8 and temperature 1.0, already settled by a 5,000-step run. | See S7 | None new |
| 8 | **Trajectory files and restart** (add) | Save the run as it goes so I can analyse it later, and restart a stopped run exactly where it left off. | The saved file holds 100 frames, and a run stopped at step 1,000 and restarted ends at step 2,000 with the same final energy as the unbroken run. | A generated run of 1,000 atoms over 2,000 steps with positions to be saved every 20 steps, giving 100 frames. | See S8 | None new |
| 9 | **Parallel force loop** (add) | Use all the processor cores in my machine for the force work, using only what the standard C library offers for threads. | A run with four threads prints the same potential energy as one thread to at least ten digits and a shorter time per step. | A generated liquid sample of 100,000 atoms at density 0.8 with seeded speeds, plus a small 4,000-atom copy for quick checks. | See S9 | None new |
| 10 | **Validation against known results** (add) | Prove it is right. Reproduce textbook values for the simple liquid: energy, pressure and structure at several standard conditions. | At one state point a run of 864 atoms prints energy and pressure within two error bars of the expected values. | A generated table of six state points for the simple liquid, each with density, temperature and the expected energy and pressure taken from the program's own long reference runs. | See S10 | None new |

## Session plans

### S1 — Particles and periodic box (add)

**Turn-1 intent:** Set up a box of atoms that repeats in every direction, so an atom leaving one side comes back in the other. Fill it and print positions and speeds.

**Fixtures:** A generated cubic box of side 10 units holding 500 atoms at seeded random positions with seeded random speeds.

**Hidden checks:** A table of 500 rows prints positions and speeds, every position lies inside the box, and an atom moved past one face is printed back inside at the opposite face.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Place 4,000 atoms on a regular lattice at a chosen density and also at random with no two closer than a set distance. | The lattice fill prints 4,000 atoms at the asked density, and the random fill prints a smallest pair distance no less than the set distance. |
| If both fillings work | Give atoms starting speeds drawn for a chosen temperature from a seed, with no overall drift of the box. | The measured temperature equals the chosen one, the summed momentum prints as zero within rounding, and the same seed gives the same speeds. |
| Once starting speeds are set | Always measure distance to the nearest copy of an atom across the box edges, and test it on pairs that straddle a corner. | A test on 20 hand-placed pairs across faces, edges and a corner prints nearest-copy distances equal to the hand-worked ones. |
| If corner pairs are right | Support boxes with different side lengths, and reject a box too small for the chosen interaction range. | A box of 8 by 10 by 14 units passes the corner-pair test, and a box narrower than twice the interaction range is rejected with both numbers in the message. |
| Once odd boxes work | Read a starting arrangement from a plain text file with several atom kinds, and report bad lines with the reason. | A generated file of 1,000 atoms of three kinds loads with per-kind counts printed, and 5 planted bad lines are reported with line number and reason. |
| If files load | Write the arrangement back out and confirm it reopens to the same numbers. | The arrangement written out and reopened gives a second file byte-identical to the first. |

### S2 — Pair forces (add)

**Turn-1 intent:** Add the force between pairs of atoms: strong push when close, weak pull at a distance, nothing beyond a cut-off. Print the total potential energy and the force on each atom.

**Fixtures:** A generated box of 864 atoms on a regular lattice, nudged by small seeded random shifts, with a cut-off of 2.5 atom sizes.

**Hidden checks:** The total potential energy and a force table of 864 rows print, the forces sum to zero within rounding, and two atoms set at the energy minimum distance show zero force.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check forces against the slope of the energy by nudging atoms, for 200 random atoms, and report the worst mismatch. | For 200 random atoms the force is compared with the energy change from a tiny nudge, and the worst mismatch printed is below one part in a hundred thousand. |
| If forces match the energy slope | Remove the jump in energy at the cut-off in two different ways and show the effect on energy conservation. | Energy drift over 5,000 steps prints for the plain cut-off and the two smoothed forms, and both smoothed forms drift less. |
| Once the cut-off is smooth | Add the estimated contribution from beyond the cut-off to energy and pressure. | The beyond-cut-off additions to energy and pressure print as separate lines and match the hand-worked values for the density. |
| If the long-range estimate prints | Support several atom kinds with a table of pair strengths and sizes, and a mixing rule for unlisted pairs. | A two-kind mixture prints energy using the pair table, and an unlisted pair gets the strength and size the mixing rule gives. |
| Once mixtures work | Let me supply any pair force as a table of distance against energy and interpolate it smoothly. | A 2,000-row table built from the built-in force reproduces the built-in energy and forces within a small printed tolerance. |
| If tables work | Refuse a start where two atoms overlap so badly the force overflows, and offer a gentle relaxation that pushes them apart first. | A start with two atoms 0.01 sizes apart is refused with the pair named, and after relaxation the smallest distance printed is above the safe value. |

### S3 — Integration and energy checks (add)

**Turn-1 intent:** Move the atoms forward in time and prove total energy stays constant when nothing is added or removed.

**Fixtures:** A generated lattice of 500 atoms at a density of 0.8 and a starting temperature of 1.0 in reduced units, with a time step of 0.005.

**Hidden checks:** Over 2,000 steps the printed total energy stays within one part in ten thousand of its start value while kinetic and potential energy each vary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run 4,000 atoms for 20,000 steps and report energy drift and wobble as a fraction of the total. | The 4,000-atom, 20,000-step run prints energy drift and wobble as fractions of the total. |
| If drift is reported | Repeat at five step sizes and show the wobble shrinks with the square of the step, and name the largest safe step. | A five-row table of step size against wobble shows the wobble falling about fourfold when the step halves, and the largest safe step is named. |
| Once the safe step is named | Check total momentum stays at zero and that running forward then backward returns to the start. | Total momentum prints as zero throughout, and 1,000 steps forward then 1,000 back prints a largest position gap from the start near rounding level. |
| If the backward run returns | Use reduced units throughout and add a conversion to real units for a chosen element, printing both. | Temperature, energy, time step and box size print in both reduced and real units, and the real values match hand conversion for the chosen element. |
| Once units convert | Add an energy-lowering mode that settles a random start into a relaxed arrangement before the run. | From a random start the settling mode prints a falling energy each round and ends with the largest force below the set limit. |
| If settling works | Report steps per second, and write energies every so many steps to a log file in columns. | Steps per second prints at the end, and the log file has columns for step, kinetic, potential and total energy with one row per logging interval. |

### S4 — Temperature control (add)

**Turn-1 intent:** Let me hold the sample at a chosen temperature rather than fixed energy, so I can heat, cool and melt it.

**Fixtures:** A generated solid lattice of 864 atoms at density 0.85 starting at temperature 0.3, with target temperatures 0.5, 1.0 and 1.5.

**Hidden checks:** For each target the printed average temperature over the last half of the run is within 2 percent of the target.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add simple speed rescaling and a gentler method that nudges toward the target, and compare how the temperature settles. | A table of temperature every 100 steps for both methods shows rescaling reaching the target at once and the gentler method approaching over the set time. |
| If temperature settles | Add a proper method that gives the right spread of energies, and test the spread against theory. | The measured spread of kinetic energy prints beside the theory value for the atom count and agrees within 5 percent. |
| Once the energy spread is right | Add a random-kicks-and-friction method with a seed and confirm the same average results. | The seeded random-kick method prints average energy and pressure within error bars of the previous method, and the same seed repeats the digits. |
| If the methods agree | Heat a solid in steps and find the melting point from the jump in energy and the loss of order. | The stepwise heating table shows energy and an order measure per temperature, and the melting point is printed at the step where energy jumps and order drops. |
| Once melting is found | Cool a liquid quickly and slowly and report whether it orders or stays disordered. | Fast and slow cooling each print a final order measure and energy, with the slow run ending more ordered and lower in energy. |
| If cooling runs finish | Measure heat capacity two ways, from the energy slope and from energy wobble, and compare. | Heat capacity from the energy slope and from energy wobble print side by side with the percent gap between them. |

### S5 — Neighbour lists (add)

**Turn-1 intent:** The force loop is too slow for big samples. Only look at nearby atoms, and keep the answers exactly the same.

**Fixtures:** A generated liquid-like sample of 4,000 atoms at density 0.8 after a short mixing run, with the all-pairs energy and forces saved as the reference.

**Hidden checks:** The nearby-atoms method prints the same total energy as the reference to the last stored digit and a largest force difference of zero or rounding level, with a lower time per step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Sort atoms into cells and compare energies and forces with the all-pairs method on 4,000 atoms. | The cell-sorted method prints energy and worst force gap against all-pairs on 4,000 atoms, both at rounding level. |
| If the answers match | Keep a list of near neighbours with a safety margin and rebuild it only when atoms have moved far enough. | The run prints the number of list rebuilds, which is far fewer than the number of steps, and the energies still match the cell method. |
| Once the list rebuilds on need | Prove no interaction is ever missed between rebuilds by checking against all-pairs through a long hot run. | A 20,000-step hot run with an all-pairs check every 100 steps prints zero missed pairs. |
| If nothing is missed | Report time per step for 1,000 to 500,000 atoms and show it grows in step with atom count. | A table of time per step for six sizes from 1,000 to 500,000 atoms shows time per atom staying roughly level. |
| Once the growth is in step | Tune the margin automatically for the fastest run and report the chosen value. | The tuner prints time per step for each margin tried and the chosen value, which has the lowest time. |
| If tuning works | Reorder atoms in memory by cell from time to time and report the speed gain. | Steps per second prints with and without reordering, and the energies of both runs agree. |

### S6 — Bonded molecules (add)

**Turn-1 intent:** Join atoms into molecules with springs for bonds, preferred angles and preferred twists, so I can simulate small chains.

**Fixtures:** A generated molecule file describing a four-atom chain with three bonds, two angles and one twist, and a box holding 50 copies.

**Hidden checks:** The run prints bond, angle and twist energy as separate lines, and a lone chain set at its preferred lengths and angles prints zero for all three.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read molecule shapes from a file and fill a box with 500 copies of a short chain without overlaps. | The fill prints 2,000 atoms in 500 chains, a smallest distance between atoms of different chains above the set value, and every bond at its preferred length. |
| If the box fills | Leave out the pair force between atoms that are bonded or one atom apart, and scale it for those two apart. | The pair energy of one lone chain prints zero for the bonded and one-apart pairs, and the two-apart pair equals the scaled hand value. |
| Once exclusions are right | Check bonded forces against the energy slope for bonds, angles and twists separately. | Three nudge tests print the worst mismatch for bonds, angles and twists separately, each below the tolerance. |
| If bonded forces match | Hold bond lengths rigid so a larger time step is safe, and report how well the lengths are kept. | With rigid bonds and a doubled time step the largest bond-length error printed stays below one part in a million and energy drift stays within the earlier bound. |
| Once rigid bonds hold | Add electric charges on atoms with a method that handles the repeating box properly, and test on a small salt crystal against its known lattice energy. | The lattice energy of a 64-ion salt crystal prints beside the known constant for that structure and agrees to four digits. |
| If the crystal energy matches | Simulate a box of small three-atom bent molecules and report the average energy for each one. | The three-atom-molecule run prints average energy per molecule with an error bar, and every printed bond angle average is near the preferred angle. |

### S7 — Pressure and structure measures (add)

**Turn-1 intent:** I want to measure things: pressure, how atoms arrange around each other, and how fast they wander.

**Fixtures:** A generated liquid sample of 2,048 atoms at density 0.8 and temperature 1.0, already settled by a 5,000-step run.

**Hidden checks:** The run prints average pressure, a neighbour-distance table and mean wander distance against time, with wander distance rising steadily.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compute pressure from the forces and check it against the change in energy with box size. | Pressure from the forces prints beside pressure from the energy change under a small box-size change and agrees within 1 percent. |
| If pressure matches | Build the curve of how many neighbours sit at each distance, and report the position and height of its first peak. | The neighbour curve file has one row per distance bin, tends to one at long range, and the first peak's position and height are printed. |
| Once the neighbour curve prints | Measure how far atoms wander over time and get the diffusion rate, handling atoms that cross the box edge. | The diffusion rate prints from the slope of wander distance, and the unwrapped positions give a curve with no jumps when atoms cross the edge. |
| If diffusion is measured | Add the speed-memory curve and get the diffusion rate from it too, and compare. | The rate from the speed-memory curve prints beside the wander-distance rate with the percent gap. |
| Once the two rates agree | Hold pressure constant by letting the box breathe, and report the average density. | At constant pressure the printed average pressure matches the target within error and the average density is reported with the box-size range seen. |
| If constant pressure works | Give every average an honest error bar by grouping the run into blocks. | Every average prints with an error bar, and a table of error against block length shows it levelling off. |

### S8 — Trajectory files and restart (add)

**Turn-1 intent:** Save the run as it goes so I can analyse it later, and restart a stopped run exactly where it left off.

**Fixtures:** A generated run of 1,000 atoms over 2,000 steps with positions to be saved every 20 steps, giving 100 frames.

**Hidden checks:** The saved file holds 100 frames, and a run stopped at step 1,000 and restarted ends at step 2,000 with the same final energy as the unbroken run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write positions every so many steps to a compact file and to a plain text one, and reopen both. | The compact and the text file each reopen to 100 frames of 1,000 atoms, and the positions from the two agree to the text file's printed digits. |
| If both files reopen | Save a full restart point and show a run of 10,000 steps equals two runs of 5,000 to the last digit. | The final state files from one 10,000-step run and from two chained 5,000-step runs are byte-identical. |
| Once restart is exact | Detect a cut-short or damaged file and recover everything up to the last good frame. | A file cut in the middle of frame 61 and one with flipped bytes in frame 40 are reported, and 60 and 39 good frames are recovered. |
| If damaged files are handled | Run every measurement from the earlier session on a saved trajectory instead of a live run. | Pressure, neighbour curve and diffusion rate computed from the saved file match the live-run values to the stored precision. |
| Once offline analysis works | Store positions at lower precision to save space and report file size and the error introduced. | The lower-precision file's size prints beside the full one with the largest position error, which is below the stated bound. |
| If compression is reported | Drive a whole run from one input file: sample, forces, temperature plan, outputs, and reject unknown or conflicting settings. | One input file runs the whole job and writes every named output, and files with an unknown key or with both fixed energy and a temperature plan are rejected with the line. |

### S9 — Parallel force loop (add)

**Turn-1 intent:** Use all the processor cores in my machine for the force work, using only what the standard C library offers for threads.

**Fixtures:** A generated liquid sample of 100,000 atoms at density 0.8 with seeded speeds, plus a small 4,000-atom copy for quick checks.

**Hidden checks:** A run with four threads prints the same potential energy as one thread to at least ten digits and a shorter time per step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Split the force loop across threads and show energies match the one-thread run within rounding. | Energies and the worst force gap between the threaded and one-thread runs print at rounding level for 1, 2, 4 and 8 threads. |
| If results match | Report speed for 1, 2, 4 and 8 threads on 100,000 atoms and how close to ideal it gets. | A table of time per step and speed-up for 1, 2, 4 and 8 threads prints with the percent of ideal reached. |
| Once speed is reported | Find what is holding back the speed-up and remove it, reporting before and after. | The output names the measured bottleneck with its share of step time, and the speed-up table before and after shows the gain. |
| If speed-up improves | Make the threaded run give the same digits every time for the same seed and thread count. | Three runs with the same seed and thread count give byte-identical energy logs. |
| Once runs are repeatable | Spread the neighbour-list build and the measurements across threads too. | A timing breakdown shows the list build and the measurements also speeding up with threads, with results unchanged. |
| If everything is threaded | Fall back cleanly to one thread where threads are not available, and say so in the output. | Built with threads switched off, the program runs, prints a line saying it is using one thread, and gives the one-thread energies. |

### S10 — Validation against known results (add)

**Turn-1 intent:** Prove it is right. Reproduce textbook values for the simple liquid: energy, pressure and structure at several standard conditions.

**Fixtures:** A generated table of six state points for the simple liquid, each with density, temperature and the expected energy and pressure taken from the program's own long reference runs.

**Hidden checks:** At one state point a run of 864 atoms prints energy and pressure within two error bars of the expected values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run six standard state points and print a table of measured against expected values with error bars. | The table has six rows of measured value, expected value, error bar and a pass or fail mark for both energy and pressure. |
| If a state point disagrees | Find the cause and fix it, or explain which setting accounts for the gap. | For a state point made to fail by a short cut-off, the output names the setting and shows the gap closing when the long-range estimate is switched on. |
| Once the table agrees | Check a thin gas against the first correction to the ideal gas law. | At three low densities the measured pressure correction per density matches the first correction worked out by numeric integration of the pair energy within 3 percent. |
| If the gas check passes | Check a cold solid against its known lattice energy and vibration behaviour. | The cold lattice energy per atom matches the summed lattice value to five digits, and the mean wobble of atoms about their sites grows in step with temperature. |
| Once the solid check passes | Find the liquid and vapour densities that exist together at one temperature from a slab run. | The slab run prints two plateau densities from the density profile file, with the liquid value several times the vapour value and both steady over the last half of the run. |
| If coexistence is found | Bundle all of this into one self-test command with a short and a long mode and a pass or fail line for each check. | The self-test prints one pass or fail line per check in short and long mode, and the exit code is zero only when all pass. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
