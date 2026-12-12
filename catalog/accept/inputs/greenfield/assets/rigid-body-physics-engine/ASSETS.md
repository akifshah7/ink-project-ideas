# rigid-body-physics-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated test scene with one 1 kg ball thrown at 10 m/s at 45 degrees, stepped 600 times at 1/240 s, plus a table of 12 shapes with known mass and spin resistance. |
| 2 | A table of 60 hand-worked shape pairs (circles, boxes at angles and convex shapes of 3 to 8 corners) with expected contact points, direction and depth, plus 10,000 generated random pairs. |
| 3 | A generated scene with a 1 m box dropped from 3 m onto fixed ground and run for 2,000 steps; a box on slopes from 5 to 45 degrees with 5 friction values; a ball dropped from 2 m with bounce factors 0.2, 0.5 and 0.8; plus 1,000 generated random two-body collisions in empty space, kept for later. |
| 4 | Generated scenes of a 1 m pendulum on a hinge, a 30-link chain with a 50 kg weight on the end, a slider and a welded pair, each run for 5,000 steps. |
| 5 | A saved set of 40 scenes from the work so far (thrown ball, dropped box, slopes, bouncing balls, pendulum, 30-link chain, slider, welded pair, vehicle), each with its printed trace and a fingerprint of all positions every 100 steps, saved before the tidy-up. |
| 6 | Generated scenes of a stack of ten 1 m boxes, a 30-high stack, a 210-box pyramid, circles between walls, a brick wall, two leaning towers and a wedge-block arch. |
| 7 | A generated scene of 5,000 mixed circles and boxes scattered in a large area, plus crowded-corner, mixed-size and 20,000-body pile scenes, with position fingerprints from the test-every-pair version saved first. |
| 8 | A generated pile of 2,000 boxes left to settle, a stack of 20 sleeping boxes, and a 1 cm bullet fired at 300 m/s at a 2 cm plate, plus 1,000 generated bullets inside a thin-walled box. |
| 9 | A generated scene file with 50 bodies, 4 materials, 6 joints and settings, a faulty copy with 5 planted mistakes and a script of 40 timed inputs; plus a generated set of 30 test scenes (stacks, chains, pendulums, piles and bouncing balls) of 10 to 2,000 bodies each, run for 2,000 steps. |
| 10 | 5,000 generated small random scenes of 2 to 40 bodies with mixed shapes, materials and joints inside a closed box, each run for 1,000 steps, and a folder in which failing scenes are saved as scene files. |
