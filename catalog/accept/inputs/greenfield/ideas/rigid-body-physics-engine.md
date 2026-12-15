# rigid-body-physics-engine — Rigid-body physics engine

## Persona

Game-physics programmer who asks for each change to be tried on small scenes with known answers and judges it by the numbers that are reported back.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C++ executable called `rigid2d` with a CTest smoke test. The smoke test runs `rigid2d info`, which opens no display and prints the name, a version number and the line `world: 0 bodies, step 1/240 s, gravity 9.81 m/s^2 down`. Use only the C++ standard library, with no network access at any point. Scene files written along the way are kept in `scenes/`; traces, recordings, saved states and benchmark results go in `scratch/`, which is not kept in the repository.

## Product thinking

I am a game-physics programmer and I need my own 2D rigid-body engine that runs without any display and is judged by numbers, not by eye. The hard problems are well known: stacks that jitter or sink, fast objects that pass through thin walls, joints that drift apart, and results that differ from one run to the next. Everything has to be checkable from printed traces and saved files: positions, speeds, energy and depth of overlap. The product needs bodies and integration, collision detection for several shapes, contact resolution with friction and bounce, joints and motors, stable stacking, a broad phase for thousands of bodies, sleeping and continuous collision, scene files with replay, and determinism and energy reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Bodies and integration** (add) | The goal here is a 2D rigid-body physics engine in C++ called rigid2d that runs without any display and is checked by numbers from printed traces and saved files. To begin, I want bodies with mass, position, angle, velocity and spin that move under gravity and applied forces with a fixed time step. Print a trace of a thrown ball and compare it with the exact formula. | The printed trace gives position per step next to the exact formula, and the largest difference over the flight is under the stated tolerance. | A generated test scene with one 1 kg ball thrown at 10 m/s at 45 degrees, stepped 600 times at 1/240 s, plus a table of 12 shapes with known mass and spin resistance. | See S1 | None new |
| 2 | **Collision detection for shapes** (add) | Detect when shapes touch: circles, boxes at any angle and convex many-sided shapes. For each touching pair give me the contact points, the direction and the depth of overlap. | For all 60 pairs the printed touching or not touching answer is right, and contact points, direction and depth match the expected values within the stated tolerance. | A table of 60 hand-worked shape pairs (circles, boxes at angles and convex shapes of 3 to 8 corners) with expected contact points, direction and depth, plus 10,000 generated random pairs. | See S2 | None new |
| 3 | **Contact resolution with friction and bounce** (add) | Now make touching bodies push apart instead of passing through each other: a box dropped on the ground should stop and rest, with the resting height and the remaining overlap printed. Add friction and bounciness per material as well: a box on a slope should stay put below the slip angle and slide above it, and a dropped ball should bounce to the height the bounce factor predicts. | The printed resting height of the box centre is 0.5 m within the stated tolerance, the remaining overlap is under the stated limit and the final speed is near zero; with friction 0.5 the box moves less than a millimetre on a 20-degree slope and slides on a 35-degree slope; and each ball's first bounce height equals the bounce factor squared times 2 m within the stated tolerance. | A generated scene with a 1 m box dropped from 3 m onto fixed ground and run for 2,000 steps; a box on slopes from 5 to 45 degrees with 5 friction values; a ball dropped from 2 m with bounce factors 0.2, 0.5 and 0.8; plus 1,000 generated random two-body collisions in empty space, kept for later. | See S3 | None new |
| 4 | **Joints and motors** (add) | I need joints: a hinge, a fixed-distance link, a slider and a weld. Build a pendulum and a chain and print how far the joint anchors drift apart. | The printed largest gap between joint anchors for the pendulum and the chain stays under the stated limit over the run, and the welded pair keeps its relative angle. | Generated scenes of a 1 m pendulum on a hinge, a 30-link chain with a 50 kg weight on the end, a slider and a welded pair, each run for 5,000 steps. | See S4 | None new |
| 5 | **One solver for contacts and joints** (refactor) | Contacts, friction and each kind of joint are solved by their own separate code, each with its own loop, its own values carried between steps and its own position correction. Next I want to work on stacking, which means changing the order of solving, the number of passes and the size of the steps, and as things stand that would have to be done in half a dozen places. Tidy this up so that every contact and every joint is handed to one solving loop in one form. Behaviour must not change: the whole test suite passes and saved scenes give exactly the same numbers. Bring the notes on how the program is organised up to date. | The same 40 scenes give byte-identical traces and the same position fingerprints at every 100th step before and after the tidy-up, the whole test suite passes, and the organisation notes describe the one form that contacts and joints share and the one loop that solves them. | A saved set of 40 scenes from the work so far (thrown ball, dropped box, slopes, bouncing balls, pendulum, 30-link chain, slider, welded pair, vehicle), each with its printed trace and a fingerprint of all positions every 100 steps, saved before the tidy-up. | See S5 | None new |
| 6 | **Stacking stability** (add) | Stack ten boxes and let them sit for a simulated minute. I want numbers: how far the stack moved, the deepest overlap, and whether it fell. | After a simulated minute the report prints the top box's sideways movement and the deepest overlap, both under the stated limits, and says the stack did not fall. | Generated scenes of a stack of ten 1 m boxes, a 30-high stack, a 210-box pyramid, circles between walls, a brick wall, two leaning towers and a wedge-block arch. | See S6 | None new |
| 7 | **Speed with thousands of bodies** (optimise) | With thousands of bodies, testing every pair is too slow. Measure a scene of 5,000 bodies first and show me where the time of a step goes. Then add a first pass that finds only nearby pairs, and give me the time per step before and after with exactly the same motion. | The timing output prints the time per part of a step for the 5,000-body scene before any change, then the number of nearby pairs found and the time per step with the first pass against testing every pair; the first pass is faster; and the positions after 500 steps have the same fingerprint both ways. | A generated scene of 5,000 mixed circles and boxes scattered in a large area, plus crowded-corner, mixed-size and 20,000-body pile scenes, with position fingerprints from the test-every-pair version saved first. | See S7 | None new |
| 8 | **Sleeping and continuous collision** (add) | Bodies at rest should go to sleep and cost nothing until something disturbs them. And fast small bodies must not pass through thin walls: fire a bullet at a thin plate and show from the trace that it hits. | The count of sleeping bodies rises to the full number once the pile settles and time per step drops, and the bullet's trace shows a hit event with its position never beyond the plate. | A generated pile of 2,000 boxes left to settle, a stack of 20 sleeping boxes, and a 1 cm bullet fired at 300 m/s at a 2 cm plate, plus 1,000 generated bullets inside a thin-walled box. | See S8 | None new |
| 9 | **Scene files, replay, determinism and energy reports** (add) | I want to describe a scene in a text file (bodies, shapes, materials, joints, settings), load it, run it, and save the full state at any step so that it reopens and carries on identically. On top of that I want proof that the same scene gives bit-identical results on every run, and reports of total energy and momentum over time for my test scenes. | The scene loads and runs 1,000 steps, and a state saved at step 400, reopened and run 600 more steps gives the same position fingerprint as the unbroken run; five runs of every one of the 30 test scenes print the same fingerprint of all positions and speeds; and a table of total energy and momentum every 100 steps is written per scene. | A generated scene file with 50 bodies, 4 materials, 6 joints and settings, a faulty copy with 5 planted mistakes and a script of 40 timed inputs; plus a generated set of 30 test scenes (stacks, chains, pendulums, piles and bouncing balls) of 10 to 2,000 bodies each, run for 2,000 steps. | See S9 | None new |
| 10 | **Fault hunting with random scenes and extreme values** (reliability) | Before a game is built on this, go looking for faults yourself. Run thousands of small random scenes and check every step for values that are not numbers, runaway speeds, deep overlaps, bodies getting out through walls and energy appearing from nowhere. Save each failing scene as a scene file, find the cause, fix it and keep the scene as a test. Tell me what you found. | The run prints the number of scenes tried and the number failing each check, before and after the fixes, with none failing afterwards; every scene that failed is kept as a scene file and as a test that now passes; and the reply lists each fault found with its cause. | 5,000 generated small random scenes of 2 to 40 bodies with mixed shapes, materials and joints inside a closed box, each run for 1,000 steps, and a folder in which failing scenes are saved as scene files. | See S10 | None new |

## Session plans

### S1 — Bodies and integration (add)

**Turn-1 intent:** The goal here is a 2D rigid-body physics engine in C++ called rigid2d that runs without any display and is checked by numbers from printed traces and saved files. To begin, I want bodies with mass, position, angle, velocity and spin that move under gravity and applied forces with a fixed time step. Print a trace of a thrown ball and compare it with the exact formula.

**Fixtures:** A generated test scene with one 1 kg ball thrown at 10 m/s at 45 degrees, stepped 600 times at 1/240 s, plus a table of 12 shapes with known mass and spin resistance.

**Hidden checks:** The printed trace gives position per step next to the exact formula, and the largest difference over the flight is under the stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add forces applied at a point off centre, and check the spin of a pushed bar against the hand-calculated value. | For a bar pushed at its end for a set time, the printed spin matches the hand-calculated value within the stated tolerance. |
| Should the error against the formula grow quickly | Compare two or three stepping methods over 10,000 steps, print an energy table and keep the one that behaves best. | The energy table for two or three stepping methods over 10,000 steps prints the drift of each, and the kept method has the smallest drift. |
| With a stepping method chosen | Work out mass, centre and resistance to spinning from shape and density for circles, boxes and many-sided shapes, and check against the known formulas. | Mass, centre and resistance to spinning computed for the 12 circles, boxes and many-sided shapes match the known formulas to within a small stated error. |
| Now that mass and spin resistance match the formulas | Add bodies made of several shapes fixed together, with the centre of mass away from the body's origin. | A body made of two boxes fixed in an L reports the hand-worked centre of mass away from its origin, and with no forces it spins about that point in the trace. |
| Given bodies made of several shapes | Add fixed bodies, bodies moved by a script, damping of motion and spin, and a gravity scale per body. | The trace shows a fixed body never moving, a scripted body following its path exactly, a damped body's speed falling by the expected factor, and a body with gravity scale zero keeping its height. |
| Before moving on, provided fixed, scripted and damped bodies behave | Reject bad input clearly: zero or negative mass, values that are not numbers, and shapes whose corners are in the wrong order or cross themselves. | Bodies with zero mass, negative mass, a not-a-number value, corners in the wrong order and a self-crossing outline are each refused with a message naming the problem. |

### S2 — Collision detection for shapes (add)

**Turn-1 intent:** Detect when shapes touch: circles, boxes at any angle and convex many-sided shapes. For each touching pair give me the contact points, the direction and the depth of overlap.

**Fixtures:** A table of 60 hand-worked shape pairs (circles, boxes at angles and convex shapes of 3 to 8 corners) with expected contact points, direction and depth, plus 10,000 generated random pairs.

**Hidden checks:** For all 60 pairs the printed touching or not touching answer is right, and contact points, direction and depth match the expected values within the stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Add capsule shapes and chains of edges for ground, and avoid catching on the inner corners where two ground edges meet. | Capsule pairs match 10 hand-worked cases, and a box sliding along a ground chain of 20 edges logs no contact direction pointing against its motion at the joins. |
| Whenever contact points jump around between steps for a resting box | Keep contact points consistent from step to step, each with an id that persists. | For a box resting on ground over 500 steps, the printed contact ids stay the same every step and each contact point moves less than a small stated distance. |
| With contact ids steady from step to step | Add the closest distance between two shapes that do not touch, checked against hand-worked cases. | The closest distance for 20 separated pairs matches the hand-worked values within the stated tolerance. |
| As soon as closest distances match the hand-worked cases | Add ray casts and swept-shape casts against every shape, returning the first hit point, direction and how far along it happened. | Ray casts and swept-shape casts against each shape kind return the first hit point, direction and fraction along the path matching 30 worked cases, and a miss is reported as no hit. |
| Now that ray and swept-shape casts return the first hit | Add questions such as all shapes overlapping a region or a point, with categories so that some shapes ignore each other. | A region question over a scene of 200 shapes returns the same ids as a check of every shape, and shapes in categories set to ignore each other never appear as a touching pair. |
| Next, with region questions and categories in place | Test 10,000 random pairs against a slow but obviously right method and report disagreements, including nearly parallel edges and shapes that barely touch. | The report on 10,000 random pairs prints the number of disagreements with the slow method, zero or within tolerance, with the nearly parallel and barely touching cases counted separately. |

### S3 — Contact resolution with friction and bounce (add)

**Turn-1 intent:** Now make touching bodies push apart instead of passing through each other: a box dropped on the ground should stop and rest, with the resting height and the remaining overlap printed. Add friction and bounciness per material as well: a box on a slope should stay put below the slip angle and slide above it, and a dropped ball should bounce to the height the bounce factor predicts.

**Fixtures:** A generated scene with a 1 m box dropped from 3 m onto fixed ground and run for 2,000 steps; a box on slopes from 5 to 45 degrees with 5 friction values; a ball dropped from 2 m with bounce factors 0.2, 0.5 and 0.8; plus 1,000 generated random two-body collisions in empty space, kept for later.

**Hidden checks:** The printed resting height of the box centre is 0.5 m within the stated tolerance, the remaining overlap is under the stated limit and the final speed is near zero; with friction 0.5 the box moves less than a millimetre on a 20-degree slope and slides on a 35-degree slope; and each ball's first bounce height equals the bounce factor squared times 2 m within the stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Should the resting box sink into the ground or jitter | Add gentle position correction with a small allowed overlap, and report the deepest overlap and leftover speed over 2,000 steps. | The report over 2,000 steps prints the deepest overlap and the leftover speed of the resting box, both under the stated limits. |
| With the box resting quietly | Solve all contacts together over several passes and start each step from the last step's result; show how fast it settles with 1, 4 and 10 passes. | The table for 1, 4 and 10 passes prints the number of steps until a 5-box pile is at rest, with fewer steps for more passes and fewer again with the carried-over start. |
| After the carried-over start settles piles faster | Add contact events (begin, continuing, end, with hit strength) written to a log file, and sensor shapes that report overlap but do not push. | The event log for a dropped ball holds one begin, a run of continuing lines and one end per bounce with a hit strength, and a sensor shape logs overlap while the ball's path through it is unchanged. |
| Now that slopes and bounces match the opening check | Measure the slip angle for several friction values and compare with the formula; do the same for how far a pushed box slides. | The table of measured slip angle against the formula for 5 friction values, and of sliding distance for a pushed box, shows errors under the stated percentage. |
| Where a resting ball keeps making tiny bounces | Add a speed threshold below which bounce is ignored. | The event log for a ball left on the ground shows no new bounce after it drops below the speed threshold, and its height stays constant. |
| Given calm resting contact | Add rolling: a ball on a slope should roll without slipping at the predicted acceleration; then add rolling resistance. | A ball rolling down a slope shows the predicted acceleration with rim speed equal to centre speed, and with rolling resistance on level ground it stops within the predicted distance. |

### S4 — Joints and motors (add)

**Turn-1 intent:** I need joints: a hinge, a fixed-distance link, a slider and a weld. Build a pendulum and a chain and print how far the joint anchors drift apart.

**Fixtures:** Generated scenes of a 1 m pendulum on a hinge, a 30-link chain with a 50 kg weight on the end, a slider and a welded pair, each run for 5,000 steps.

**Hidden checks:** The printed largest gap between joint anchors for the pendulum and the chain stays under the stated limit over the run, and the welded pair keeps its relative angle.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add limits to the hinge and slider, and motors with a target speed and a maximum turning force. | A hinge with limits never goes past them in the trace, and a motor reaches its target speed under a light load and stalls below it when the load needs more than the maximum turning force. |
| Should a 30-link chain stretch or shake | Reduce the drift and report the largest gap over 5,000 steps with a heavy weight on the end. | The report for the 30-link chain with the heavy weight prints the largest gap over 5,000 steps before and after, with the after value under the stated limit. |
| With the chain holding its length | Add springs: a soft distance link with a frequency and damping setting, checked against the formula for swing time and decay. | A mass on a soft link set to 2 swings per second shows the swing time and decay per swing matching the formula within the stated tolerance. |
| Now that springs match the formula | Add a wheel joint with suspension, a gear link between two hinges and a pulley; build a small vehicle that drives over bumps and check the distance travelled. | The vehicle scene prints the distance travelled over a bumpy track in 10 simulated seconds within tolerance of wheel speed times time, and the gear link keeps the two hinge angles in the set ratio. |
| As soon as the vehicle covers the expected distance | Let joints break above a set force, and report the force each joint carries; a hanging weight should read its own weight. | The force report for a hanging 10 kg weight reads about 98 newtons, and a joint set to break at 50 newtons is logged as broken while one set to 200 newtons holds. |
| Given joint forces that read right | Compare the swing time of a pendulum for small and large swings against reference values over 100 swings and report energy drift. | The table of swing time for small and large swings against reference values over 100 swings shows errors under the stated percentage, with energy drift printed. |

### S5 — One solver for contacts and joints (refactor)

**Turn-1 intent:** Contacts, friction and each kind of joint are solved by their own separate code, each with its own loop, its own values carried between steps and its own position correction. Next I want to work on stacking, which means changing the order of solving, the number of passes and the size of the steps, and as things stand that would have to be done in half a dozen places. Tidy this up so that every contact and every joint is handed to one solving loop in one form. Behaviour must not change: the whole test suite passes and saved scenes give exactly the same numbers. Bring the notes on how the program is organised up to date.

**Fixtures:** A saved set of 40 scenes from the work so far (thrown ball, dropped box, slopes, bouncing balls, pendulum, 30-link chain, slider, welded pair, vehicle), each with its printed trace and a fingerprint of all positions every 100 steps, saved before the tidy-up.

**Hidden checks:** The same 40 scenes give byte-identical traces and the same position fingerprints at every 100th step before and after the tidy-up, the whole test suite passes, and the organisation notes describe the one form that contacts and joints share and the one loop that solves them.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 scenes give the same fingerprints | The step is one very long function. Break it into stages (apply forces, find contacts, solve, move bodies, write events) with clear inputs and outputs, so a stage can be timed or replaced on its own. | The 40 scenes still give the same fingerprints, and a new option prints the time spent in each stage of the step for the 30-link chain scene. |
| With the step in clear stages | Which test runs for which pair of shapes is decided by long chains of cases, repeated for touching, closest distance and casts. Put it in one table of shape pairs, so a new shape is one row. | The 60 hand-worked pairs, the 20 closest distances and the 30 cast cases give the same printed values before and after, and the notes show the steps for adding a shape. |
| Where bodies, shapes and joints point at each other by place in a list | Give them stable ids, so that removing one body can never leave a joint or a contact pointing at the wrong thing. | The 40 scenes give the same fingerprints, and a new test that removes bodies from the middle of a jointed scene shows every remaining joint still attached to its original bodies. |
| Next, for the small numbers scattered through the code | Allowed overlap, the bounce speed threshold, the number of passes and the other tuning values are written as bare numbers in many places. Gather them into one named set of settings that a command can print, keeping every value as it is. | The settings command prints every tuning value with its name, the 40 scenes give the same fingerprints with the defaults, and a search of the code reported in the reply finds no bare tuning numbers left in the solver. |
| Given vector arithmetic written out by hand all over the place | Use one small set of vector and rotation helpers everywhere, taking care that the order of the arithmetic, and so every result, stays exactly the same. | The 40 scenes give the same fingerprints bit for bit, and the test suite passes with the hand-written copies gone. |
| Before stacking is started | The tests build their scenes with copied code. Give them one shared scene builder, group the tests by area, and say how long the suite takes before and after. | The same number of tests pass before and after, the reply gives the suite's run time both times, and the test list shows the tests grouped by area. |

### S6 — Stacking stability (add)

**Turn-1 intent:** Stack ten boxes and let them sit for a simulated minute. I want numbers: how far the stack moved, the deepest overlap, and whether it fell.

**Fixtures:** Generated scenes of a stack of ten 1 m boxes, a 30-high stack, a 210-box pyramid, circles between walls, a brick wall, two leaning towers and a wedge-block arch.

**Hidden checks:** After a simulated minute the report prints the top box's sideways movement and the deepest overlap, both under the stated limits, and says the stack did not fall.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Go to a 30-high stack and a pyramid with 20 boxes along the base, 210 in all, and report the same measures. | The same three measures are printed for the 30-high stack and the 210-box pyramid, with each reported as standing or fallen. |
| Should the tall stack sway or collapse | Improve the solving (order of contacts, more passes, solving a box's two contact points together) and show before and after. | A before and after table for the tall stack shows less sway and a smaller deepest overlap after the solving changes, with a standing result. |
| With tall stacks standing | Test hard cases: circles piled between walls, a brick-wall pattern, a leaning tower that should stand and one that should fall, judged by its centre of mass. | The hard-case report shows the circle pile and brick wall at rest, the tower whose centre of mass is over its base standing and the other fallen. |
| Now that the hard cases behave | Add smaller sub-steps as an option, and compare cost and steadiness against simply using more passes. | A table compares sub-steps against more passes at equal cost, giving time per step and sway for each on the 30-high stack. |
| Following the comparison of sub-steps against more passes | Build an arch of wedge blocks held up by friction that stands; remove the top block at a set time and report the collapse. | The arch report shows the blocks moving less than the stated limit before the set time, and after the top block is removed the remaining blocks' heights drop to near ground level. |
| Given an arch that stands and then falls on cue | Add a benchmark command that runs all these scenes and prints a score table, saved so later versions can be compared against it. | The benchmark command prints one score row per scene and writes a results file, and a second run prints the comparison against that file. |

### S7 — Speed with thousands of bodies (optimise)

**Turn-1 intent:** With thousands of bodies, testing every pair is too slow. Measure a scene of 5,000 bodies first and show me where the time of a step goes. Then add a first pass that finds only nearby pairs, and give me the time per step before and after with exactly the same motion.

**Fixtures:** A generated scene of 5,000 mixed circles and boxes scattered in a large area, plus crowded-corner, mixed-size and 20,000-body pile scenes, with position fingerprints from the test-every-pair version saved first.

**Hidden checks:** The timing output prints the time per part of a step for the 5,000-body scene before any change, then the number of nearby pairs found and the time per step with the first pass against testing every pair; the first pass is faster; and the positions after 500 steps have the same fingerprint both ways.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Before relying on the first pass | Prove it finds exactly the same pairs as testing all pairs on random scenes, including moving bodies and huge and tiny bodies together. | On 200 random scenes with moving, huge and tiny bodies, the set of pairs from the first pass equals the set from testing all pairs, with zero missing and zero extra printed. |
| Where timings get worse when bodies crowd into one corner or sizes vary widely | Make the first pass cope with crowding and mixed sizes, and compare two approaches on those scenes. | A table of time per step for two approaches on the crowded-corner and mixed-size scenes shows the chosen one stays within a stated multiple of the even scene. |
| With crowded scenes no slower than even ones | Give each body a slightly enlarged box so slow movers do not cause updates every step, and report updates per step. | The report prints structure updates per step before and after the enlarged boxes, with the after count lower on a slow-moving scene and the pairs found unchanged. |
| Now that updates per step have dropped | Make region questions and ray casts use the same structure, and time 10,000 ray casts. | Region questions and ray casts through the structure return the same results as a check of every body, and the time for 10,000 ray casts is printed. |
| As soon as casts through the structure are quick | Group touching bodies into islands and solve islands on separate processor cores, with the same result as one core. | The island count is printed, and positions after 1,000 steps solved on 1 core and on several cores have the same fingerprint. |
| Should 20,000 bodies falling into a pile run slower than real time | Print a table of time per part of the step and fix the worst part. | The table of time per part of the step for the 20,000-body pile is printed before and after, with the worst part reduced and the ratio to real time shown. |

### S8 — Sleeping and continuous collision (add)

**Turn-1 intent:** Bodies at rest should go to sleep and cost nothing until something disturbs them. And fast small bodies must not pass through thin walls: fire a bullet at a thin plate and show from the trace that it hits.

**Fixtures:** A generated pile of 2,000 boxes left to settle, a stack of 20 sleeping boxes, and a 1 cm bullet fired at 300 m/s at a 2 cm plate, plus 1,000 generated bullets inside a thin-walled box.

**Hidden checks:** The count of sleeping bodies rises to the full number once the pile settles and time per step drops, and the bullet's trace shows a hit event with its position never beyond the plate.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Put whole islands to sleep, and wake them correctly when touched, when a jointed partner moves, when support is removed or when a force is applied; test each. | Four tests show a sleeping island waking when touched, when a jointed partner moves, when its support is removed and when a force is applied, and staying asleep otherwise. |
| In case a settled pile never sleeps or keeps waking | Tune the rules and report the number of sleeping bodies over time for a settling pile of 2,000. | The printed count of sleeping bodies over time for the pile of 2,000 rises steadily to 2,000 and does not fall back afterwards. |
| With sleeping proven on the pile of 2,000 | For fast bodies against fixed shapes, work out the moment of first touch within the step, including a thin spinning bar. | For a fast circle and a thin spinning bar against fixed shapes, the printed moment of first touch within the step matches the worked value within tolerance. |
| Now that first-touch timing matches the worked value | Handle a fast body against another fast body for bodies that ask for it, and several hits within one step. | Two bullets fired at each other register a hit instead of passing through, and a bullet between two close walls logs two hits within one step. |
| Given fast pairs that register their hits | Stress it: 1,000 bullets at random speeds and angles inside a box of thin walls; none may escape, and report the cost. | The stress report for 1,000 bullets at random speeds and angles prints zero escaped and the extra time per step. |
| Assuming no bullet escapes the box | Removing a body from under a sleeping stack, changing gravity or moving a fixed body must wake everything that should wake. | Tests show the whole stack awake after its bottom box is removed, after gravity is changed and after the fixed ground is moved. |

### S9 — Scene files, replay, determinism and energy reports (add)

**Turn-1 intent:** I want to describe a scene in a text file (bodies, shapes, materials, joints, settings), load it, run it, and save the full state at any step so that it reopens and carries on identically. On top of that I want proof that the same scene gives bit-identical results on every run, and reports of total energy and momentum over time for my test scenes.

**Fixtures:** A generated scene file with 50 bodies, 4 materials, 6 joints and settings, a faulty copy with 5 planted mistakes and a script of 40 timed inputs; plus a generated set of 30 test scenes (stacks, chains, pendulums, piles and bouncing balls) of 10 to 2,000 bodies each, run for 2,000 steps.

**Hidden checks:** The scene loads and runs 1,000 steps, and a state saved at step 400, reopened and run 600 more steps gives the same position fingerprint as the unbroken run; five runs of every one of the 30 test scenes print the same fingerprint of all positions and speeds; and a table of total energy and momentum every 100 steps is written per scene.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Report mistakes in a scene file with line numbers: unknown names, missing values, joints that refer to bodies that do not exist. | The faulty scene file prints its 5 mistakes, each with a line number, covering an unknown name, a missing value and a joint naming a body that does not exist. |
| With scene file mistakes reported by line | Record a run with timed inputs (forces, new bodies, motor changes) and replay it to the same final state, checked by a fingerprint of all positions. | A recorded run with 40 timed inputs replays to the same position fingerprint as the first run. |
| Whenever a reopened state drifts away after a few hundred steps | Save everything that matters, including what the solver carries between steps and sleep timers, and prove that stop, save, reopen and continue equals an unbroken run. | Stop, save, reopen and continue at steps 100, 500 and 900 of a scene with resting contacts and sleeping bodies each end with the same fingerprint as the unbroken run. |
| Now that five runs print the same fingerprint | Give the same results whatever the number of cores and with or without compiler speed settings, and report any mismatch with the first differing step and body. | Fingerprints match for 1, 2, 4 and 8 cores and for builds with and without speed settings, and a planted mismatch is reported with the first differing step and body. |
| Should energy grow in any scene | Account for energy by part (contacts, joints, stepping), find which part adds it, and fix or cap it. | The energy account prints the change per step from contacts, joints and stepping, and after the fix no scene's total energy rises by more than the stated amount. |
| Given energy that behaves in every scene | Build a regression set of 30 scenes with stored fingerprints and measures, and a command that compares and prints what moved beyond tolerance. | The compare command against the stored set of 30 scenes prints all passing, and prints the scene and measure when one tolerance is deliberately exceeded. |

### S10 — Fault hunting with random scenes and extreme values (reliability)

**Turn-1 intent:** Before a game is built on this, go looking for faults yourself. Run thousands of small random scenes and check every step for values that are not numbers, runaway speeds, deep overlaps, bodies getting out through walls and energy appearing from nowhere. Save each failing scene as a scene file, find the cause, fix it and keep the scene as a test. Tell me what you found.

**Fixtures:** 5,000 generated small random scenes of 2 to 40 bodies with mixed shapes, materials and joints inside a closed box, each run for 1,000 steps, and a folder in which failing scenes are saved as scene files.

**Hidden checks:** The run prints the number of scenes tried and the number failing each check, before and after the fixes, with none failing afterwards; every scene that failed is kept as a scene file and as a test that now passes; and the reply lists each fault found with its cause.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the random scenes run clean | Push the sizes to extremes: a scene a million metres from the origin, a grain of sand beside a mountain, a mass ratio of ten thousand to one, shapes with almost no area and corners almost in a line. | Tests for each extreme end with no not-a-number value and overlap under the stated limit, or with a clear refusal naming the value that is out of range, and the reply says which extremes are supported and which are refused. |
| With extremes either handled or refused | Check the solver against laws it must obey, worked out independently: momentum in random two-body collisions in empty space, and total energy in a closed box of perfectly bouncy balls with no friction. | The report on the 1,000 random two-body collisions prints the worst momentum error, under the stated tolerance, and the energy of 50 perfectly bouncy balls in a closed box stays within the stated band over 20,000 steps. |
| Next, for files | Go through every way a scene file, a saved state or a recording can be malformed or cut off, and make sure each gives a clear message. A save that is interrupted must leave the earlier file intact. | Forty generated malformed and cut-off scene, state and recording files each give a message naming the file and the place with no crash report, and a save stopped at 20 different points leaves a file that is either the whole old state or the whole new one. |
| Should changing the world in the middle of a run leave something dangling | Remove bodies and joints while they are in contact or asleep, add a body inside another, and move a body by hand across the scene, at random moments in random scenes. | Two thousand random scenes with such changes at random steps run with no failed check, no contact or joint ever names a removed body, and bodies resting on a removed support are awake on the next step. |
| Given scenes that only run for a few thousand steps so far | Run the standard scenes for a million steps and look for slow trouble: joints drifting apart, a stack creeping sideways, counters running out and memory growing. | After a million steps the report prints the largest joint gap, the stack's sideways movement and the memory used at the start and the end for each standard scene, all within the stated limits. |
| Before calling it done | Put the proof of identical results under stress: random scenes run on different numbers of cores, saved and reopened at random steps, and replayed from recordings, all of which must agree. | For 500 random scenes the fingerprints from 1, 2, 4 and 8 cores, from a save and reopen at a random step and from a replay are all equal, and any mismatch found on the way is reported with its first differing step and body and then fixed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
