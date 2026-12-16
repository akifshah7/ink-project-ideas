# skeletal-animation-and-retargeting-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated biped skeleton of 52 joints with fingers, a generated quadruped of 38 joints, and 500 generated random poses per skeleton with the world position of every joint worked out by the generator through plain 4 by 4 matrix products. |
| 2 | A generated walk cycle of 52 joints and 2,400 frames at 60 frames per second built from smooth formulas so the exact pose at any time is known, a generated clip with fast spins of up to 900 degrees per second, and a text clip file of about 4 MB with one row per frame. |
| 3 | Generated edge-case rotations (identity, exact half-turns about every axis, angles of 1e-12, non-unit and zero quaternions), 60 malformed skeleton and clip files, a clip of 300 joints and 3,000 frames in binary (about 7 MB), and a clip of one frame and one of zero frames. |
| 4 | The 52-joint biped, a generated 12-joint tail chain, 5,000 generated reachable hand and foot targets made by posing the skeleton and recording where the end landed, and 500 unreachable targets beyond full extension. |
| 5 | Generated walk, run and idle clips of 52 joints with foot-down markers, the walk at 1.4 m per second with a 1.1 second cycle and the run at 3.5 m per second with a 0.7 second cycle, a generated upper-body wave clip, and a walk that turns 90 degrees over 3 seconds. |
| 6 | Fifty saved command lines covering every command so far with their saved outputs from before the session, and the complete test suite. |
| 7 | A generated walk of 1,800 frames with true contact intervals known, to which the generator adds foot slide of up to 4 cm per contact, ground penetration of up to 2 cm and float of up to 3 cm; a generated uneven ground given as a height grid; a clip of a character carrying a box with both hands. |
| 8 | A workload built in memory and discarded after the run: a 52-joint clip of 36,000 frames sampled at 100,000 random times, a four-clip blend over 36,000 frames, and foot clean-up over 36,000 frames; the saved outputs of the fifty earlier runs. |
| 9 | The 52-joint biped as source; three generated targets: one 20 per cent shorter with 30 per cent longer arms, one with 3 spine joints where the source has 5 and different joint names, and one whose rest pose has arms down where the source's are out to the sides; walk, run, reach and carry clips of 1,200 frames each with contact markers. |
| 10 | Walk, run, idle and reach clips of 52 joints and 3,600 frames each (about 1.5 MB each in the raw binary format), and a generated clip with long holds and sudden fast moves. |
