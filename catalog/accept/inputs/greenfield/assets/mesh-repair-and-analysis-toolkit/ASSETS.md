# mesh-repair-and-analysis-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three generated shapes: a unit cube of 12 triangles, a ball of 1,280 triangles with radius 1 and a ring of 2,048 triangles. |
| 2 | The generated cube, ball and ring saved as loose triangles, each corner repeated in every triangle that uses it. |
| 3 | A generated ball of two million triangles saved in the text, binary and indexed layouts in scratch/, plus the cube, ball and ring to confirm that nothing else changed. |
| 4 | The generated ball with 3 holes cut by removing 1, 6 and 20 triangles, a cube with 2 extra faces glued onto one edge, and a cube with 2 triangles removed from one side. |
| 5 | Two generated balls of radius 1 with centres 1.0 apart, saved together as one mesh of 2,560 triangles. |
| 6 | A generated folder in scratch/ of at least 120 broken mesh files from a fixed seed, 40 in each layout, each damaged in one named way with the message expected. |
| 7 | A generated ball of 20,480 triangles with radius 1 and a bumpy surface of 50,000 triangles. Plus a generated ball of 5,120 triangles with seeded random bumps of up to 2 percent of the radius added to every corner. |
| 8 | A fixed set of 60 runs saved in scratch/ before the tidy-up starts: detection, hole filling, cutting, outer skin, simplifying, smoothing and remeshing on the sample shapes and their damaged versions, with every written mesh and printed report kept. |
| 9 | A generated hollow box 40 by 30 by 20 with 2.0 walls, one of which is thinned to 0.6 over a patch. Plus the generated unit cube, a ball of radius 1 with 20,480 triangles and a ring with radii 2 and 0.5, with a density of 1.25 grams per cubic centimetre. |
| 10 | A generated folder of 12 mesh files: 4 clean, 3 with holes, 2 with flipped faces, 2 with repeated faces and 1 with a self-intersection. |
