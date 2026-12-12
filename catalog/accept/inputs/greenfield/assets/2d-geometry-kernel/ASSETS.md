# 2d-geometry-kernel fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 1,000 point triples, 400 of them exactly in line or off the line by the smallest possible step, plus 600 ordinary ones. |
| 2 | A generated set of 30 polygons: squares, L shapes, a 200-corner star, 5 with one to three holes, and 4 with two separate pieces. |
| 3 | A generated set of 5,000 random short segments in a 1,000 by 1,000 square, plus a 300-segment subset for cross-checking. |
| 4 | A generated set of 40 polygon pairs: overlapping squares, a star over a circle-like 64-corner shape, nested and disjoint pairs. |
| 5 | A generated set of 12 polygons, convex and dented, including a 100 by 60 rectangle and an L shape, offset by distances of 2, 5 and 10. |
| 6 | A generated set of 25 polygons from 4 to 2,000 corners, 8 of them with holes. |
| 7 | A generated set of 200,000 random points, plus two 500-corner polygons a known distance of 12.5 apart. |
| 8 | A generated set of 15 outlines with arc and curve edges, including a full circle of radius 10 made of 4 arcs and a rounded rectangle. |
| 9 | A generated set of 500 nasty inputs from a fixed seed: zero-area polygons, repeated points, out-and-back spikes, self-touching outlines, and coordinates from 1e-12 to 1e12. |
| 10 | A generated collection of 300 test cases with stored expected areas or counts, from unit squares up to the nasty inputs. |
