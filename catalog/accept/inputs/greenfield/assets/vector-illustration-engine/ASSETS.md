# vector-illustration-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated drawing of 12 shapes whose measurements are known from formulas: squares, rectangles, a circle of radius 5, an ellipse of 4 by 3, a regular hexagon, and paths that trace the same square and circle with lines and curves. |
| 2 | The 12-shape drawing from the first session, plus a generated drawing of one black square of side 10 on white placed at whole and at half-pixel offsets, and a circle of radius 50 on a 200 by 200 page. |
| 3 | A generated drawing of 50,000 seeded small polygons and circles, another of 20 large overlapping curved shapes with 5,000 curve pieces each, both exported at 8,000 by 8,000 with checksums saved in scratch/ before any change. |
| 4 | A generated drawing of a gear tooth defined once and placed 24 times around a circle by rotation, a group nested 4 deep with a known combined transform, and the unit square under each single transform. |
| 5 | A generated set of open and closed paths with known stroke areas: a straight line of length 100, a square of side 50, a circle of radius 40 and a zigzag with angles from 10 to 170 degrees. |
| 6 | 5,000 generated shapes from fixed seeds: polygons of 3 to 200 corners, curved paths, shapes with holes, strokes of every join and cap, each under a random transform, with sizes from a thousandth of a unit to a million units. |
| 7 | Generated pairs with known answers: two squares of side 10 offset by 5 in each direction, two circles of radius 5 with centres 5 apart, a square with a square hole against a bar crossing it, and 500 seeded random polygon pairs. |
| 8 | A fixed set of 60 runs saved in scratch/ before the tidy-up starts: measurements, exports at 3 scales, strokes of every kind, point queries and combined shapes on the generated drawings, with every image and printed report kept. |
| 9 | A generated drawing of a 256 by 1 strip filled with a black to white gradient, a disc with a centred gradient of 3 stops, a group of two overlapping half-opaque squares, and a checkerboard clipped by a circle of radius 50. |
| 10 | A generated folder of 20 drawings with 1 to 4 pages each, 50 pages in all, one drawing of 10 scattered rectangles for alignment, and a plate drawing with 6 distances to dimension. |
