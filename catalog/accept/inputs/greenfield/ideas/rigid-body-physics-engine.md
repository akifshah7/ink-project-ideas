# rigid-body-physics-engine — Rigid-body physics engine

## Persona

Game-physics programmer who tests each change on small scenes with known answers and reports the numbers that came out.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am a game-physics programmer and I need my own 2D rigid-body engine that runs without any display and is judged by numbers, not by eye. The hard problems are well known: stacks that jitter or sink, fast objects that pass through thin walls, joints that drift apart, and results that differ from one run to the next. Everything has to be checkable from printed traces and saved files: positions, speeds, energy and depth of overlap. The product needs bodies and integration, collision detection for several shapes, contact resolution with friction and bounce, joints and motors, stable stacking, a broad phase for thousands of bodies, sleeping and continuous collision, scene files with replay, and determinism and energy reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Bodies and integration** (add) | I want bodies with mass, position, angle, velocity and spin that move under gravity and applied forces with a fixed time step. Print a trace of a thrown ball and compare it with the exact formula. | The printed trace gives position per step next to the exact formula, and the largest difference over the flight is under the stated tolerance. | A generated test scene with one 1 kg ball thrown at 10 m/s at 45 degrees, stepped 600 times at 1/240 s, plus a table of 12 shapes with known mass and spin resistance. | See S1 | None new |
| 2 | **Collision detection for shapes** (add) | Detect when shapes touch: circles, boxes at any angle and convex many-sided shapes. For each touching pair give me the contact points, the direction and the depth of overlap. | For all 60 pairs the printed touching or not touching answer is right, and contact points, direction and depth match the expected values within the stated tolerance. | A table of 60 hand-worked shape pairs (circles, boxes at angles and convex shapes of 3 to 8 corners) with expected contact points, direction and depth, plus 10,000 generated random pairs. | See S2 | None new |
| 3 | **Contact resolution** (add) | Now make touching bodies push apart instead of passing through each other: a box dropped on the ground should stop and rest. Print the resting height and the remaining overlap. | The printed resting height of the box centre is 0.5 m within the stated tolerance, the remaining overlap is under the stated limit, and the final speed is near zero. | A generated scene with a 1 m box dropped from 3 m onto fixed ground and run for 2,000 steps, plus 1,000 generated random two-body collisions in empty space. | See S3 | None new |
| 4 | **Friction and restitution** (add) | Add friction and bounciness per material. A box on a slope should stay put below the slip angle and slide above it, and a dropped ball should bounce to the height the bounce factor predicts. | With friction 0.5 the box moves less than a millimetre on a 20-degree slope and slides on a 35-degree slope, and each ball's first bounce height equals the bounce factor squared times 2 m within the stated tolerance. | A generated set of scenes: a box on slopes from 5 to 45 degrees with 5 friction values, and a ball dropped from 2 m with bounce factors 0.2, 0.5 and 0.8. | See S4 | None new |
| 5 | **Joints and motors** (add) | I need joints: a hinge, a fixed-distance link, a slider and a weld. Build a pendulum and a chain and print how far the joint anchors drift apart. | The printed largest gap between joint anchors for the pendulum and the chain stays under the stated limit over the run, and the welded pair keeps its relative angle. | Generated scenes of a 1 m pendulum on a hinge, a 30-link chain with a 50 kg weight on the end, a slider and a welded pair, each run for 5,000 steps. | See S5 | None new |
| 6 | **Stacking stability** (add) | Stack ten boxes and let them sit for a simulated minute. I want numbers: how far the stack moved, the deepest overlap, and whether it fell. | After a simulated minute the report prints the top box's sideways movement and the deepest overlap, both under the stated limits, and says the stack did not fall. | Generated scenes of a stack of ten 1 m boxes, a 30-high stack, a 210-box pyramid, circles between walls, a brick wall, two leaning towers and a wedge-block arch. | See S6 | None new |
| 7 | **Broad-phase for many bodies** (add) | With thousands of bodies, testing every pair is too slow. Add a first pass that finds only nearby pairs, and time a scene of 5,000 bodies. | The timing output prints the number of nearby pairs found and the time per step with the first pass against testing every pair, and the first pass is faster. | A generated scene of 5,000 mixed circles and boxes scattered in a large area, plus crowded-corner, mixed-size and 20,000-body pile scenes. | See S7 | None new |
| 8 | **Sleeping and continuous collision** (add) | Bodies at rest should go to sleep and cost nothing until something disturbs them. And fast small bodies must not pass through thin walls: fire a bullet at a thin plate and show from the trace that it hits. | The count of sleeping bodies rises to the full number once the pile settles and time per step drops, and the bullet's trace shows a hit event with its position never beyond the plate. | A generated pile of 2,000 boxes left to settle, a stack of 20 sleeping boxes, and a 1 cm bullet fired at 300 m/s at a 2 cm plate, plus 1,000 generated bullets inside a thin-walled box. | See S8 | None new |
| 9 | **Scene files and replay** (add) | I want to describe a scene in a text file (bodies, shapes, materials, joints, settings), load it, run it, and save the full state at any step so that it reopens and carries on identically. | The scene loads and runs 1,000 steps, and a state saved at step 400, reopened and run 600 more steps gives the same position fingerprint as the unbroken run. | A generated scene file with 50 bodies, 4 materials, 6 joints and settings, a faulty copy with 5 planted mistakes, a script of 40 timed inputs, and a 10,000-body scene. | See S9 | None new |
| 10 | **Determinism and energy reports** (add) | I want proof that the same scene gives bit-identical results on every run, and reports of total energy and momentum over time for my test scenes. | Five runs of every scene print the same fingerprint of all positions and speeds, and a table of total energy and momentum every 100 steps is written per scene. | A generated set of 30 test scenes (stacks, chains, pendulums, piles and bouncing balls) of 10 to 2,000 bodies each, run for 2,000 steps. | See S10 | None new |

## Session plans

### S1 — Bodies and integration (add)

**Turn-1 intent:** I want bodies with mass, position, angle, velocity and spin that move under gravity and applied forces with a fixed time step. Print a trace of a thrown ball and compare it with the exact formula.

**Fixtures:** A generated test scene with one 1 kg ball thrown at 10 m/s at 45 degrees, stepped 600 times at 1/240 s, plus a table of 12 shapes with known mass and spin resistance.

**Hidden checks:** The printed trace gives position per step next to the exact formula, and the largest difference over the flight is under the stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add forces applied at a point off centre, and check the spin of a pushed bar against the hand-calculated value. | For a bar pushed at its end for a set time, the printed spin matches the hand-calculated value within the stated tolerance. |
| If the error against the formula grows quickly | Compare two or three stepping methods over 10,000 steps, print an energy table and keep the one that behaves best. | The energy table for two or three stepping methods over 10,000 steps prints the drift of each, and the kept method has the smallest drift. |
| Once a stepping method is chosen | Work out mass, centre and resistance to spinning from shape and density for circles, boxes and many-sided shapes, and check against the known formulas. | Mass, centre and resistance to spinning computed for the 12 circles, boxes and many-sided shapes match the known formulas to within a small stated error. |
| Once those match | Add bodies made of several shapes fixed together, with the centre of mass away from the body's origin. | A body made of two boxes fixed in an L reports the hand-worked centre of mass away from its origin, and with no forces it spins about that point in the trace. |
| Once combined bodies work | Add fixed bodies, bodies moved by a script, damping of motion and spin, and a gravity scale per body. | The trace shows a fixed body never moving, a scripted body following its path exactly, a damped body's speed falling by the expected factor, and a body with gravity scale zero keeping its height. |
| Once those work | Reject bad input clearly: zero or negative mass, values that are not numbers, and shapes whose corners are in the wrong order or cross themselves. | Bodies with zero mass, negative mass, a not-a-number value, corners in the wrong order and a self-crossing outline are each refused with a message naming the problem. |

### S2 — Collision detection for shapes (add)

**Turn-1 intent:** Detect when shapes touch: circles, boxes at any angle and convex many-sided shapes. For each touching pair give me the contact points, the direction and the depth of overlap.

**Fixtures:** A table of 60 hand-worked shape pairs (circles, boxes at angles and convex shapes of 3 to 8 corners) with expected contact points, direction and depth, plus 10,000 generated random pairs.

**Hidden checks:** For all 60 pairs the printed touching or not touching answer is right, and contact points, direction and depth match the expected values within the stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add capsule shapes and chains of edges for ground, and avoid catching on the inner corners where two ground edges meet. | Capsule pairs match 10 hand-worked cases, and a box sliding along a ground chain of 20 edges logs no contact direction pointing against its motion at the joins. |
| If contact points jump around between steps for a resting box | Keep contact points consistent from step to step, each with an id that persists. | For a box resting on ground over 500 steps, the printed contact ids stay the same every step and each contact point moves less than a small stated distance. |
| Once contacts are steady | Add the closest distance between two shapes that do not touch, checked against hand-worked cases. | The closest distance for 20 separated pairs matches the hand-worked values within the stated tolerance. |
| Once distance works | Add ray casts and swept-shape casts against every shape, returning the first hit point, direction and how far along it happened. | Ray casts and swept-shape casts against each shape kind return the first hit point, direction and fraction along the path matching 30 worked cases, and a miss is reported as no hit. |
| Once casts work | Add questions such as all shapes overlapping a region or a point, with categories so that some shapes ignore each other. | A region question over a scene of 200 shapes returns the same ids as a check of every shape, and shapes in categories set to ignore each other never appear as a touching pair. |
| Once those questions work | Test 10,000 random pairs against a slow but obviously right method and report disagreements, including nearly parallel edges and shapes that barely touch. | The report on 10,000 random pairs prints the number of disagreements with the slow method, zero or within tolerance, with the nearly parallel and barely touching cases counted separately. |

### S3 — Contact resolution (add)

**Turn-1 intent:** Now make touching bodies push apart instead of passing through each other: a box dropped on the ground should stop and rest. Print the resting height and the remaining overlap.

**Fixtures:** A generated scene with a 1 m box dropped from 3 m onto fixed ground and run for 2,000 steps, plus 1,000 generated random two-body collisions in empty space.

**Hidden checks:** The printed resting height of the box centre is 0.5 m within the stated tolerance, the remaining overlap is under the stated limit, and the final speed is near zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make an off-centre hit spin the body correctly; check a bar struck at its end against the worked answer for speed and spin afterwards. | For a free bar struck at its end, the printed speed and spin afterwards match the worked answer within the stated tolerance. |
| If the resting box sinks into the ground or jitters | Add gentle position correction with a small allowed overlap, and report the deepest overlap and leftover speed over 2,000 steps. | The report over 2,000 steps prints the deepest overlap and the leftover speed of the resting box, both under the stated limits. |
| Once resting is quiet | Solve all contacts together over several passes and start each step from the last step's result; show how fast it settles with 1, 4 and 10 passes. | The table for 1, 4 and 10 passes prints the number of steps until a 5-box pile is at rest, with fewer steps for more passes and fewer again with the carried-over start. |
| Once the carried-over start works | Handle very different masses, such as a heavy box resting on a light one, and report the overlap. | With a 100 kg box resting on a 1 kg box, the printed overlap after 2,000 steps stays under the stated limit. |
| Once unequal masses are stable | Add contact events (begin, continuing, end, with hit strength) written to a log file, and sensor shapes that report overlap but do not push. | The event log for a dropped ball holds one begin, a run of continuing lines and one end per bounce with a hit strength, and a sensor shape logs overlap while the ball's path through it is unchanged. |
| Once events are logged | Check that momentum is kept in 1,000 random two-body collisions in empty space and report the worst error. | The report on 1,000 random two-body collisions prints the worst momentum error, which is under the stated tolerance. |

### S4 — Friction and restitution (add)

**Turn-1 intent:** Add friction and bounciness per material. A box on a slope should stay put below the slip angle and slide above it, and a dropped ball should bounce to the height the bounce factor predicts.

**Fixtures:** A generated set of scenes: a box on slopes from 5 to 45 degrees with 5 friction values, and a ball dropped from 2 m with bounce factors 0.2, 0.5 and 0.8.

**Hidden checks:** With friction 0.5 the box moves less than a millimetre on a 20-degree slope and slides on a 35-degree slope, and each ball's first bounce height equals the bounce factor squared times 2 m within the stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Measure the slip angle for several friction values and compare with the formula; do the same for how far a pushed box slides. | The table of measured slip angle against the formula for 5 friction values, and of sliding distance for a pushed box, shows errors under the stated percentage. |
| If a resting ball keeps making tiny bounces | Add a speed threshold below which bounce is ignored. | The event log for a ball left on the ground shows no new bounce after it drops below the speed threshold, and its height stays constant. |
| Once resting is calm | Add rolling: a ball on a slope should roll without slipping at the predicted acceleration; then add rolling resistance. | A ball rolling down a slope shows the predicted acceleration with rim speed equal to centre speed, and with rolling resistance on level ground it stops within the predicted distance. |
| Once rolling matches | Define how two materials combine, and allow overrides per pair of materials in a table file. | With a table file overriding one pair of materials, the slip angle for that pair follows the table value while other pairs follow the combining rule. |
| Once combining works | Add surfaces that carry bodies along like a conveyor belt, and platforms that can be passed through from below only. | A box placed on a conveyor surface reaches the belt speed in the trace, and a body passes up through a one-way platform and then rests on it when it falls back. |
| Once those work | A box pushed high up should tip rather than slide; check the push height at which tipping starts against the predicted one. | A sweep of push heights on a tall box prints the height at which it first tips instead of slides, within the stated tolerance of the predicted height. |

### S5 — Joints and motors (add)

**Turn-1 intent:** I need joints: a hinge, a fixed-distance link, a slider and a weld. Build a pendulum and a chain and print how far the joint anchors drift apart.

**Fixtures:** Generated scenes of a 1 m pendulum on a hinge, a 30-link chain with a 50 kg weight on the end, a slider and a welded pair, each run for 5,000 steps.

**Hidden checks:** The printed largest gap between joint anchors for the pendulum and the chain stays under the stated limit over the run, and the welded pair keeps its relative angle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add limits to the hinge and slider, and motors with a target speed and a maximum turning force. | A hinge with limits never goes past them in the trace, and a motor reaches its target speed under a light load and stalls below it when the load needs more than the maximum turning force. |
| If a 30-link chain stretches or shakes | Reduce the drift and report the largest gap over 5,000 steps with a heavy weight on the end. | The report for the 30-link chain with the heavy weight prints the largest gap over 5,000 steps before and after, with the after value under the stated limit. |
| Once the chain holds | Add springs: a soft distance link with a frequency and damping setting, checked against the formula for swing time and decay. | A mass on a soft link set to 2 swings per second shows the swing time and decay per swing matching the formula within the stated tolerance. |
| Once springs match | Add a wheel joint with suspension, a gear link between two hinges and a pulley; build a small vehicle that drives over bumps and check the distance travelled. | The vehicle scene prints the distance travelled over a bumpy track in 10 simulated seconds within tolerance of wheel speed times time, and the gear link keeps the two hinge angles in the set ratio. |
| Once the vehicle runs | Let joints break above a set force, and report the force each joint carries; a hanging weight should read its own weight. | The force report for a hanging 10 kg weight reads about 98 newtons, and a joint set to break at 50 newtons is logged as broken while one set to 200 newtons holds. |
| Once joint forces are right | Compare the swing time of a pendulum for small and large swings against reference values over 100 swings and report energy drift. | The table of swing time for small and large swings against reference values over 100 swings shows errors under the stated percentage, with energy drift printed. |

### S6 — Stacking stability (add)

**Turn-1 intent:** Stack ten boxes and let them sit for a simulated minute. I want numbers: how far the stack moved, the deepest overlap, and whether it fell.

**Fixtures:** Generated scenes of a stack of ten 1 m boxes, a 30-high stack, a 210-box pyramid, circles between walls, a brick wall, two leaning towers and a wedge-block arch.

**Hidden checks:** After a simulated minute the report prints the top box's sideways movement and the deepest overlap, both under the stated limits, and says the stack did not fall.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Go to a 30-high stack and a pyramid with 20 boxes along the base, 210 in all, and report the same measures. | The same three measures are printed for the 30-high stack and the 210-box pyramid, with each reported as standing or fallen. |
| If the tall stack sways or collapses | Improve the solving (order of contacts, more passes, solving a box's two contact points together) and show before and after. | A before and after table for the tall stack shows less sway and a smaller deepest overlap after the solving changes, with a standing result. |
| Once tall stacks stand | Test hard cases: circles piled between walls, a brick-wall pattern, a leaning tower that should stand and one that should fall, judged by its centre of mass. | The hard-case report shows the circle pile and brick wall at rest, the tower whose centre of mass is over its base standing and the other fallen. |
| Once those behave | Add smaller sub-steps as an option, and compare cost and steadiness against simply using more passes. | A table compares sub-steps against more passes at equal cost, giving time per step and sway for each on the 30-high stack. |
| Once the comparison prints | Build an arch of wedge blocks held up by friction that stands; remove the top block at a set time and report the collapse. | The arch report shows the blocks moving less than the stated limit before the set time, and after the top block is removed the remaining blocks' heights drop to near ground level. |
| Once the arch works | Add a benchmark command that runs all these scenes and prints a score table, saved so later versions can be compared against it. | The benchmark command prints one score row per scene and writes a results file, and a second run prints the comparison against that file. |

### S7 — Broad-phase for many bodies (add)

**Turn-1 intent:** With thousands of bodies, testing every pair is too slow. Add a first pass that finds only nearby pairs, and time a scene of 5,000 bodies.

**Fixtures:** A generated scene of 5,000 mixed circles and boxes scattered in a large area, plus crowded-corner, mixed-size and 20,000-body pile scenes.

**Hidden checks:** The timing output prints the number of nearby pairs found and the time per step with the first pass against testing every pair, and the first pass is faster.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove it finds exactly the same pairs as testing all pairs on random scenes, including moving bodies and huge and tiny bodies together. | On 200 random scenes with moving, huge and tiny bodies, the set of pairs from the first pass equals the set from testing all pairs, with zero missing and zero extra printed. |
| If timings get worse when bodies crowd into one corner or sizes vary widely | Make the first pass cope with crowding and mixed sizes, and compare two approaches on those scenes. | A table of time per step for two approaches on the crowded-corner and mixed-size scenes shows the chosen one stays within a stated multiple of the even scene. |
| Once crowded scenes are fine | Give each body a slightly enlarged box so slow movers do not cause updates every step, and report updates per step. | The report prints structure updates per step before and after the enlarged boxes, with the after count lower on a slow-moving scene and the pairs found unchanged. |
| Once updates drop | Make region questions and ray casts use the same structure, and time 10,000 ray casts. | Region questions and ray casts through the structure return the same results as a check of every body, and the time for 10,000 ray casts is printed. |
| Once casts are quick | Group touching bodies into islands and solve islands on separate processor cores, with the same result as one core. | The island count is printed, and positions after 1,000 steps solved on 1 core and on several cores have the same fingerprint. |
| If 20,000 bodies falling into a pile run slower than real time | Print a table of time per part of the step and fix the worst part. | The table of time per part of the step for the 20,000-body pile is printed before and after, with the worst part reduced and the ratio to real time shown. |

### S8 — Sleeping and continuous collision (add)

**Turn-1 intent:** Bodies at rest should go to sleep and cost nothing until something disturbs them. And fast small bodies must not pass through thin walls: fire a bullet at a thin plate and show from the trace that it hits.

**Fixtures:** A generated pile of 2,000 boxes left to settle, a stack of 20 sleeping boxes, and a 1 cm bullet fired at 300 m/s at a 2 cm plate, plus 1,000 generated bullets inside a thin-walled box.

**Hidden checks:** The count of sleeping bodies rises to the full number once the pile settles and time per step drops, and the bullet's trace shows a hit event with its position never beyond the plate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Put whole islands to sleep, and wake them correctly when touched, when a jointed partner moves, when support is removed or when a force is applied; test each. | Four tests show a sleeping island waking when touched, when a jointed partner moves, when its support is removed and when a force is applied, and staying asleep otherwise. |
| If a settled pile never sleeps or keeps waking | Tune the rules and report the number of sleeping bodies over time for a settling pile of 2,000. | The printed count of sleeping bodies over time for the pile of 2,000 rises steadily to 2,000 and does not fall back afterwards. |
| Once sleeping is reliable | For fast bodies against fixed shapes, work out the moment of first touch within the step, including a thin spinning bar. | For a fast circle and a thin spinning bar against fixed shapes, the printed moment of first touch within the step matches the worked value within tolerance. |
| Once first-touch timing works | Handle a fast body against another fast body for bodies that ask for it, and several hits within one step. | Two bullets fired at each other register a hit instead of passing through, and a bullet between two close walls logs two hits within one step. |
| Once fast pairs work | Stress it: 1,000 bullets at random speeds and angles inside a box of thin walls; none may escape, and report the cost. | The stress report for 1,000 bullets at random speeds and angles prints zero escaped and the extra time per step. |
| Once nothing escapes | Removing a body from under a sleeping stack, changing gravity or moving a fixed body must wake everything that should wake. | Tests show the whole stack awake after its bottom box is removed, after gravity is changed and after the fixed ground is moved. |

### S9 — Scene files and replay (add)

**Turn-1 intent:** I want to describe a scene in a text file (bodies, shapes, materials, joints, settings), load it, run it, and save the full state at any step so that it reopens and carries on identically.

**Fixtures:** A generated scene file with 50 bodies, 4 materials, 6 joints and settings, a faulty copy with 5 planted mistakes, a script of 40 timed inputs, and a 10,000-body scene.

**Hidden checks:** The scene loads and runs 1,000 steps, and a state saved at step 400, reopened and run 600 more steps gives the same position fingerprint as the unbroken run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes in a scene file with line numbers: unknown names, missing values, joints that refer to bodies that do not exist. | The faulty scene file prints its 5 mistakes, each with a line number, covering an unknown name, a missing value and a joint naming a body that does not exist. |
| Once errors are clear | Record a run with timed inputs (forces, new bodies, motor changes) and replay it to the same final state, checked by a fingerprint of all positions. | A recorded run with 40 timed inputs replays to the same position fingerprint as the first run. |
| If a reopened state drifts away after a few hundred steps | Save everything that matters, including what the solver carries between steps and sleep timers, and prove that stop, save, reopen and continue equals an unbroken run. | Stop, save, reopen and continue at steps 100, 500 and 900 of a scene with resting contacts and sleeping bodies each end with the same fingerprint as the unbroken run. |
| Once continuing is exact | Add reusable templates in scene files, such as a cart or a jointed figure, placed many times with position, angle and scale, and helpers for grids and stacks. | A cart template placed 10 times with different position, angle and scale gives 10 times the template's body count, and a grid helper of 5 by 4 creates 20 bodies at the expected positions. |
| Once templates work | Write a snapshot of any step as a plain image file and as a text listing, and confirm by counting coloured pixels that drawn areas match the shapes' areas. | The text listing of a step holds one line per body, and in the image file the number of pixels in each body's colour, times the area of one pixel, matches the shape's area within 2 percent. |
| Once snapshots are checked | Add a compact recording of every step of a 10,000-body scene that can jump to any step, with a size report. | The size report prints bytes per step for the 10,000-body recording, and jumping to step 3,000 gives the same fingerprint as running to that step. |

### S10 — Determinism and energy reports (add)

**Turn-1 intent:** I want proof that the same scene gives bit-identical results on every run, and reports of total energy and momentum over time for my test scenes.

**Fixtures:** A generated set of 30 test scenes (stacks, chains, pendulums, piles and bouncing balls) of 10 to 2,000 bodies each, run for 2,000 steps.

**Hidden checks:** Five runs of every scene print the same fingerprint of all positions and speeds, and a table of total energy and momentum every 100 steps is written per scene.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give the same results whatever the number of cores and with or without compiler speed settings, and report any mismatch with the first differing step and body. | Fingerprints match for 1, 2, 4 and 8 cores and for builds with and without speed settings, and a planted mismatch is reported with the first differing step and body. |
| If energy grows in any scene | Account for energy by part (contacts, joints, stepping), find which part adds it, and fix or cap it. | The energy account prints the change per step from contacts, joints and stepping, and after the fix no scene's total energy rises by more than the stated amount. |
| Once energy behaves | Build a regression set of 30 scenes with stored fingerprints and measures, and a command that compares and prints what moved beyond tolerance. | The compare command against the stored set of 30 scenes prints all passing, and prints the scene and measure when one tolerance is deliberately exceeded. |
| Once the set runs | Report accuracy against step size: run known-answer scenes at several step sizes and show the error shrinking. | The table of error against step size for the known-answer scenes shows the error falling as the step gets smaller. |
| Once that prints | Report speed: steps per second for standard scenes with time per part, saved to compare with earlier runs and flag slowdowns over 10 percent. | The speed report prints steps per second and time per part for the standard scenes, saves them, and flags a scene made deliberately 20 percent slower. |
| Once the reports exist | Add a random test run of thousands of small scenes checked for values that are not numbers, runaway speeds and deep overlaps, saving each failing scene as a scene file. | The random run prints the number of small scenes tried and failed, and each failing scene is saved as a scene file that fails again when loaded. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
