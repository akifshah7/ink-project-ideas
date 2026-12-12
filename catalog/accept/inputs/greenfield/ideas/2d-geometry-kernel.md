# 2d-geometry-kernel — 2D geometry kernel

## Persona

CAD tool builder who tests on realistic and deliberately awkward shapes and reports the measured numbers and any errors that came back.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I build drawing and design tools and I need a flat-shape geometry core I can trust. It has to combine, cut, grow and triangulate polygons and never crash or give nonsense when the input is awkward. The hard parts are rounding errors that make a point seem to be on both sides of a line, shapes that touch at a single point or share an edge, edges that overlap exactly, and thin slivers; these break simple methods. The product needs exact yes-or-no tests, a polygon model with holes, intersection finding, the combining operations, offsetting, triangulation, hulls and nearest queries, arcs and curves, careful handling of broken input, and a test collection with accuracy reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Points, segments and robust predicates** (add) | Start with the basics I can rely on: points, segments, and a test that says whether three points turn left, turn right or are in line, which must be right even when the points are almost in line. Show it on cases where plain arithmetic gets the wrong answer. | The exact test gives the right left, right or in-line answer on all 1,000 triples, and the output counts the near-in-line cases where plain arithmetic answers wrongly. | A generated set of 1,000 point triples, 400 of them exactly in line or off the line by the smallest possible step, plus 600 ordinary ones. | See S1 | None new |
| 2 | **Polygon model** (add) | Now polygons. I need outlines with any number of holes, several separate pieces in one shape, and the basic measures: area with sign, perimeter, centre of area, and whether a point is inside. | Printed signed area, perimeter and centre of area match hand-worked values for the simple shapes, and 1,000 test points get the right inside answer. | A generated set of 30 polygons: squares, L shapes, a 200-corner star, 5 with one to three holes, and 4 with two separate pieces. | See S2 | None new |
| 3 | **Intersection finding** (add) | Given thousands of segments, find every place where two cross or touch, without comparing every pair. Use a sweep across the plane, and check the results against the slow every-pair method on smaller inputs. | On the 300-segment subset the sweep's list of crossing and touching pairs equals the every-pair method's list exactly, and the count for 5,000 is printed. | A generated set of 5,000 random short segments in a 1,000 by 1,000 square, plus a 300-segment subset for cross-checking. | See S3 | None new |
| 4 | **Union, difference and intersection** (add) | The main event: combine two polygons with union, intersection, difference and either-but-not-both. Print the result shapes and check that the areas add up as they should. | For each pair the printed areas satisfy union plus intersection equals A plus B, and difference plus intersection equals A, within a tiny stated tolerance. | A generated set of 40 polygon pairs: overlapping squares, a star over a circle-like 64-corner shape, nested and disjoint pairs. | See S4 | None new |
| 5 | **Offsetting** (add) | I need to grow and shrink shapes by a distance. Offset a polygon outward and inward, with square, round and cut-off corner styles, and check the result by measuring distances from sample points on the new outline to the old one. | For 500 sample points on each new outline the measured distance to the old outline equals the offset within the stated error for round corners, and the rectangle's outward square offset area matches the formula. | A generated set of 12 polygons, convex and dented, including a 100 by 60 rectangle and an L shape, offset by distances of 2, 5 and 10. | See S5 | None new |
| 6 | **Triangulation** (add) | Split polygons into triangles. Handle outlines with holes, and check that the triangle areas sum to the polygon area and that no triangle lies outside the shape. | For every polygon the triangle areas sum to the polygon area within a tiny tolerance, the triangle count equals corners plus twice the holes minus 2, and each triangle's centre tests as inside. | A generated set of 25 polygons from 4 to 2,000 corners, 8 of them with holes. | See S6 | None new |
| 7 | **Convex hull and nearest queries** (add) | Add the common questions about point sets and shapes: the convex hull of a large point set, the closest pair of points, and the distance between two polygons. | Every point tests on or inside the printed hull, the closest pair matches an every-pair check on a 3,000-point subset, and the polygon distance prints 12.5. | A generated set of 200,000 random points, plus two 500-corner polygons a known distance of 12.5 apart. | See S7 | None new |
| 8 | **Curves and arcs** (add) | Real drawings have arcs and smooth curves. Add circular arcs and curves defined by control points as edges of an outline, with exact length and area for arcs, and conversion to straight pieces within a chosen error. | The circle's printed length is 62.8319 and area 314.1593 to 4 decimal places, and every straight-piece version stays within the chosen error of the true edge at 1,000 sample points. | A generated set of 15 outlines with arc and curve edges, including a full circle of radius 10 made of 4 arcs and a rounded rectangle. | See S8 | None new |
| 9 | **Degenerate input handling** (add) | Now be hard on it. Build a generator of nasty inputs: zero-area polygons, repeated points, spikes that go out and back, outlines that touch themselves, huge and tiny coordinates. Run every operation on them and report anything that crashes, hangs or returns an invalid shape. | The report lists every operation with counts of clean results, clear errors, crashes, hangs and invalid results across the 500 inputs. | A generated set of 500 nasty inputs from a fixed seed: zero-area polygons, repeated points, out-and-back spikes, self-touching outlines, and coordinates from 1e-12 to 1e12. | See S9 | None new |
| 10 | **Test corpus and accuracy reports** (add) | Gather it all into a collection of test shapes with known answers and a report. Include several hundred cases, simple through nasty, each with expected areas or counts, and print pass, fail and the worst error. | The run prints 300 cases with pass and fail counts and the worst error, and a case with a planted wrong expected area shows as a fail. | A generated collection of 300 test cases with stored expected areas or counts, from unit squares up to the nasty inputs. | See S10 | None new |

## Session plans

### S1 — Points, segments and robust predicates (add)

**Turn-1 intent:** Start with the basics I can rely on: points, segments, and a test that says whether three points turn left, turn right or are in line, which must be right even when the points are almost in line. Show it on cases where plain arithmetic gets the wrong answer.

**Fixtures:** A generated set of 1,000 point triples, 400 of them exactly in line or off the line by the smallest possible step, plus 600 ordinary ones.

**Hidden checks:** The exact test gives the right left, right or in-line answer on all 1,000 triples, and the output counts the near-in-line cases where plain arithmetic answers wrongly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a test for whether a point is inside, on or outside the circle through three others, with the same guarantee. | On 500 generated cases with a fourth point exactly on or one tiny step off the circle, the test answers inside, on or outside correctly for all. |
| If the exact tests are many times slower than plain arithmetic | Try the quick sum first and fall back to the exact one only when the result is too close to call, and print how often the fallback is used. | The output prints both timings and the share of calls that fall back to the exact test, with answers identical to the always-exact version on 100,000 triples. |
| Once the circle test is exact | Add segment against segment: no contact, crossing at a point, touching at an end, or overlapping along a stretch, with each case named. | A test of 40 hand-built segment pairs gets the named case right for each: no contact, crossing, touching at an end, or overlapping. |
| Once segment cases are named | Work out the crossing point and state how far off the rounded result can be; add distance from a point to a segment. | Computed crossing points on 1,000 pairs differ from the exact fraction answer by no more than the stated bound, and point-to-segment distances match 10 hand-worked cases. |
| If coordinates of very different sizes, such as 1e-9 and 1e9, give wrong answers | Fix it or reject them with a clear stated limit. | Inputs mixing 1e-9 and 1e9 either give answers matching an exact check or are refused with a message stating the limit. |
| Once limits are stated | Add a text format for points and segments, and a command that reads a file of 100000 segments and prints the bounding box and length statistics. | For a generated file of 100,000 segments the printed bounding box and the shortest, longest and average length match values from a separate test script. |

### S2 — Polygon model (add)

**Turn-1 intent:** Now polygons. I need outlines with any number of holes, several separate pieces in one shape, and the basic measures: area with sign, perimeter, centre of area, and whether a point is inside.

**Fixtures:** A generated set of 30 polygons: squares, L shapes, a 200-corner star, 5 with one to three holes, and 4 with two separate pieces.

**Hidden checks:** Printed signed area, perimeter and centre of area match hand-worked values for the simple shapes, and 1,000 test points get the right inside answer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check a polygon for faults: an outline that crosses itself, a hole outside its outline, holes that overlap, repeated points, each reported with its location. | Four planted faulty polygons, one self-crossing, one with a hole outside, one with overlapping holes and one with a repeated point, are each reported with the fault's location. |
| If point-inside gives the wrong answer for a point exactly on an edge or level with a corner | Give a three-way answer of inside, outside or on the edge, and check it on those cases. | Points placed exactly on edges, on corners and level with corners get the right three-way answer in 60 test cases. |
| Once the fault checks are in place | Put polygons in a standard form: fixed winding direction, no repeated or in-line points, a fixed starting point, so two equal shapes compare as equal. | Two copies of one shape with different start point, direction and extra in-line points compare equal after putting both in the standard form. |
| Once the standard form exists | Add a text file format for shapes with holes and pieces, and read and write a file of 2000 shapes exactly. | A generated file of 2000 shapes is read and written back with identical bytes. |
| If point-inside over 100000 points against a 50000-corner polygon is slow | Build a lookup aid and print the time. | The output prints the time for 100,000 points against a 50,000-corner polygon with and without the lookup aid, with identical answers. |
| Once point lookups are fast | Add moving, turning, scaling and mirroring with a note on when mirroring flips the winding, and bounding boxes for every shape. | Area is unchanged after moving and turning, scales by the square of the factor, winding is reported as flipped after mirroring, and each printed bounding box contains all corners. |

### S3 — Intersection finding (add)

**Turn-1 intent:** Given thousands of segments, find every place where two cross or touch, without comparing every pair. Use a sweep across the plane, and check the results against the slow every-pair method on smaller inputs.

**Fixtures:** A generated set of 5,000 random short segments in a 1,000 by 1,000 square, plus a 300-segment subset for cross-checking.

**Hidden checks:** On the 300-segment subset the sweep's list of crossing and touching pairs equals the every-pair method's list exactly, and the count for 5,000 is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle the awkward cases: many segments through one point, upright segments, shared end points, and overlapping stretches. | Hand-built cases with 10 segments through one point, upright segments, shared end points and overlaps each report the expected pairs once. |
| If the sweep misses or doubles crossings on those cases | Fix the ordering rules and add each failing case to the checks. | Each formerly failing case is now a named test that passes, and the sweep's pair count equals the every-pair count on all of them. |
| Once awkward cases are right | Cut all segments at their crossings to give a clean set where segments meet only at ends. | After cutting, a rerun of the crossing finder reports contact only at segment ends, and the total length is unchanged. |
| Once the segments are cut | Round the crossing points to a grid in a way that never creates new crossings, and prove it on a dense example. | After rounding to the grid on a dense 2,000-segment example, a full every-pair check finds zero crossings other than at shared ends. |
| If 200000 segments with few crossings take more than a few seconds | Speed it up and print the time and crossing count. | The output prints the time and crossing count for 200,000 segments, under the few-second limit. |
| Once the sweep is fast | Build the map of faces, edges and corners from the cut segments, and print the counts and a check of the counting rule that links them. | The printed counts satisfy corners minus edges plus faces equals 1 plus the number of connected parts, and a 3 by 3 grid of lines gives 4 inner faces. |

### S4 — Union, difference and intersection (add)

**Turn-1 intent:** The main event: combine two polygons with union, intersection, difference and either-but-not-both. Print the result shapes and check that the areas add up as they should.

**Fixtures:** A generated set of 40 polygon pairs: overlapping squares, a star over a circle-like 64-corner shape, nested and disjoint pairs.

**Hidden checks:** For each pair the printed areas satisfy union plus intersection equals A plus B, and difference plus intersection equals A, within a tiny stated tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle polygons with holes and several pieces on both sides, including a result that has a hole inside an island inside a hole. | A hand-built case gives a result with a hole inside an island inside a hole, printed at 3 nesting levels with the expected area. |
| If shapes sharing an edge or touching at a corner give wrong or broken results | Fix those cases and state the rule for whether touching shapes join. | Two squares sharing an edge and two touching at a corner give valid results whose piece counts match the stated joining rule. |
| Once nested results are right | Combine many shapes at once: the union of 5000 overlapping rectangles and circles approximated by many-sided polygons. | The union of 5000 generated rectangles and many-sided circles is valid, and its area matches a count over a fine grid of sample points within 0.5 percent. |
| Once many-shape union works | Clean up a self-crossing outline into a valid shape under two fill rules, odd-even and non-zero. | A self-crossing figure-eight and a five-point star outline give the expected areas under odd-even and non-zero fill, with the star's centre filled only under non-zero. |
| If the results contain needle-thin slivers or near-repeated points | Offer a tidy-up with a tolerance and report what was removed and the change in area. | The tidy-up reports the number of slivers and near-repeated points removed and an area change below the tolerance times the perimeter. |
| Once results are tidy | Cut open lines by a polygon, keeping the inside or outside parts, and cut a polygon by a rectangle quickly. | The kept inside and outside parts of 100 cut lines sum to the original lengths, and the rectangle cut matches the general intersection in area. |

### S5 — Offsetting (add)

**Turn-1 intent:** I need to grow and shrink shapes by a distance. Offset a polygon outward and inward, with square, round and cut-off corner styles, and check the result by measuring distances from sample points on the new outline to the old one.

**Fixtures:** A generated set of 12 polygons, convex and dented, including a 100 by 60 rectangle and an L shape, offset by distances of 2, 5 and 10.

**Hidden checks:** For 500 sample points on each new outline the measured distance to the old outline equals the offset within the stated error for round corners, and the rectangle's outward square offset area matches the formula.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle shrinking where parts vanish or the shape splits into pieces, and where holes grow until they merge. | A dumbbell shape shrunk past its neck width yields 2 pieces, a thin bar vanishes fully, and two holes grown until they meet become 1 hole. |
| If inward offsets leave loops that turn back on themselves | Remove them properly and add the failing shape to the checks. | The formerly failing shape is a named test whose inward offset is valid with no self-crossings. |
| Once splitting and merging work | Offset open lines into bands with a width, with round, square or flat ends. | A band of width 4 around a 3-segment line has an area matching length times width plus the end-style term, for round, square and flat ends. |
| Once bands work | Limit sharp corners so a very pointed corner does not shoot out a long spike, with the limit as a setting. | A 5-degree corner offset with the limit set gives a tip no farther from the old corner than the limit times the distance. |
| If round corners use far too many or too few points | Choose the number from an allowed error and print the points used and the measured error. | The output prints the points used per round corner and the measured error, at or under the allowed error for 3 settings. |
| Once the error is controlled | Produce a stack of inward offsets at even spacing until nothing is left, as used for filling a pocket, and print the count and total length. | For the 100 by 60 rectangle at spacing 5 the printed count of inward offsets is 5 and the total length matches the hand-worked sum. |

### S6 — Triangulation (add)

**Turn-1 intent:** Split polygons into triangles. Handle outlines with holes, and check that the triangle areas sum to the polygon area and that no triangle lies outside the shape.

**Fixtures:** A generated set of 25 polygons from 4 to 2,000 corners, 8 of them with holes.

**Hidden checks:** For every polygon the triangle areas sum to the polygon area within a tiny tolerance, the triangle count equals corners plus twice the holes minus 2, and each triangle's centre tests as inside.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Improve the triangles so they are as well-shaped as the outline allows, using the circle test, and print the smallest angle before and after. | The output prints the smallest angle before and after, never lower after, and the areas still sum to the polygon area. |
| If triangulation fails on in-line points, touching holes or very thin parts | Fix each case and add it to the checks. | Cases with in-line points, a hole touching the outline and a 0.001-wide strip are named tests that pass the area and inside checks. |
| Once the triangles are well-shaped | Triangulate a loose set of 100000 points, and force chosen edges to appear in the result. | For 100,000 generated points no point lies inside any triangle's circle on a 5,000-triangle sample, and each of 50 forced edges appears in the result. |
| Once forced edges work | Add new points to refine the triangles until none has an angle below a chosen limit or an area above a chosen size. | After refining, the output prints the smallest angle and largest area, both within the chosen limits, with the added point count. |
| If refining never stops near a sharp corner of the input | Detect it and stop with a clear report of where. | An input with a 2-degree corner stops with a report naming that corner's position instead of running on. |
| Once refinement always stops | Report which triangles are neighbours, and split a polygon into a small number of convex pieces as another choice. | Every listed neighbour pair shares exactly two corners, and the convex pieces are all convex in a test with areas summing to the polygon area. |

### S7 — Convex hull and nearest queries (add)

**Turn-1 intent:** Add the common questions about point sets and shapes: the convex hull of a large point set, the closest pair of points, and the distance between two polygons.

**Fixtures:** A generated set of 200,000 random points, plus two 500-corner polygons a known distance of 12.5 apart.

**Hidden checks:** Every point tests on or inside the printed hull, the closest pair matches an every-pair check on a 3,000-point subset, and the polygon distance prints 12.5.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a search structure for points that answers nearest neighbour, the k nearest, and all within a radius, timed on a million points. | The output prints build and query times on a million points, and 1,000 nearest, k-nearest and radius answers match a slow scan. |
| If the hull is wrong when many points are in line or repeated | Fix it and state whether in-line points are kept on the hull. | A set with 1,000 points on one line and 500 repeats gives a hull matching the stated rule on in-line points, with no repeated corner. |
| Once the point search is fast | Build a search structure for boxes of shapes that answers which shapes overlap a window, and test it on 200000 shapes. | For 200,000 generated shape boxes, 500 window queries return the same sets as a slow scan, with times printed. |
| Once the box search works | Find the smallest enclosing circle and the smallest enclosing rectangle at any angle for a point set. | All points lie inside the printed circle and rectangle within tolerance, and for a set built from a turned 10 by 4 rectangle the printed area is 40. |
| If distance between two large polygons is slow | Use the search structures to speed it up and print the times. | The output prints polygon-distance times before and after for two 100,000-corner shapes, with the same distance. |
| Once polygon distance is quick | Compute the largest circle that fits inside a polygon and the point farthest from the outline, to within a stated tolerance. | For a 100 by 60 rectangle the largest inside circle prints radius 30 within the stated tolerance, and for an L shape the centre's measured distance to the outline equals the printed radius. |

### S8 — Curves and arcs (add)

**Turn-1 intent:** Real drawings have arcs and smooth curves. Add circular arcs and curves defined by control points as edges of an outline, with exact length and area for arcs, and conversion to straight pieces within a chosen error.

**Fixtures:** A generated set of 15 outlines with arc and curve edges, including a full circle of radius 10 made of 4 arcs and a rounded rectangle.

**Hidden checks:** The circle's printed length is 62.8319 and area 314.1593 to 4 decimal places, and every straight-piece version stays within the chosen error of the true edge at 1,000 sample points.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find crossings between line and arc, arc and arc, and line and curve, including touching cases. | A line through a circle gives 2 crossings, a tangent line 1 and a far line 0, and arc-arc and line-curve cases match 20 hand-worked answers. |
| If the straight-piece version uses too many points on gentle curves or too few on tight ones | Adapt to the bend and print the points used and the measured error. | The output prints points used and measured error for a gentle and a tight curve, with fewer points on the gentle one and both within the error. |
| Once the crossings are right | Run the combining operations on shapes with arc edges and keep arcs as arcs in the result wherever possible. | The union of two overlapping circles keeps arc edges, and its area equals the closed formula within a tiny tolerance. |
| Once arcs survive combining | Offset shapes with arcs so that the result has true arcs, and fit arcs to a run of points within a tolerance. | Offsetting a radius-10 circle by 3 gives arcs of radius 13, and an arc fitted to 50 points from a known circle recovers centre and radius within tolerance. |
| If an arc that is nearly a full circle or nearly straight gives wild numbers | Handle those ends of the range carefully and add checks. | Arcs spanning 359.999 degrees and arcs with a bulge of 1e-9 give length and area within a stated error of the limit values in named checks. |
| Once extreme arcs are handled | Add bounding boxes, nearest point and splitting at a given place for arcs and curves, and extend the file format to store them. | The bounding box of a half circle includes its top point, nearest-point and split results match hand-worked cases, and a file with arcs and curves is written and read back identically. |

### S9 — Degenerate input handling (add)

**Turn-1 intent:** Now be hard on it. Build a generator of nasty inputs: zero-area polygons, repeated points, spikes that go out and back, outlines that touch themselves, huge and tiny coordinates. Run every operation on them and report anything that crashes, hangs or returns an invalid shape.

**Fixtures:** A generated set of 500 nasty inputs from a fixed seed: zero-area polygons, repeated points, out-and-back spikes, self-touching outlines, and coordinates from 1e-12 to 1e12.

**Hidden checks:** The report lists every operation with counts of clean results, clear errors, crashes, hangs and invalid results across the 500 inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a repair command that turns a faulty polygon into the closest valid one and reports what it changed. | The repair command returns a shape that passes the fault check for each of 100 faulty inputs and prints what it removed or changed and the area change. |
| If any operation crashes or hangs on the nasty inputs | Fix each one or make it return a clear error, and keep the input as a permanent check. | A rerun of the 500 inputs reports zero crashes and zero hangs, and each formerly failing input exists as a saved test file. |
| Once repairs are reported | Give every operation a stated contract: what input it accepts, what it promises about the output, and a checker that verifies the promise. | The contract checker runs after each operation on 1,000 cases and reports zero broken promises, and a planted broken result is caught. |
| Once the contracts are checked | Add random testing that builds random shapes, runs operations, and checks rules such as A minus B plus A-and-B equals A in area. | The random test prints its seed and the number of cases run, 10,000, with zero failures of the area rules. |
| If a random test fails | Shrink the failing input to the smallest shape that still fails and save it to a file. | A planted bug makes a random test fail, and the saved failing file holds a shape of no more than 8 corners that still fails. |
| Once failures shrink to small cases | Handle input with values that are not numbers or are infinite, and files that are cut off or malformed, with errors that name the line. | Files with a not-a-number value, an infinite value, a cut-off last line and a missing bracket each give an error naming the line. |

### S10 — Test corpus and accuracy reports (add)

**Turn-1 intent:** Gather it all into a collection of test shapes with known answers and a report. Include several hundred cases, simple through nasty, each with expected areas or counts, and print pass, fail and the worst error.

**Fixtures:** A generated collection of 300 test cases with stored expected areas or counts, from unit squares up to the nasty inputs.

**Hidden checks:** The run prints 300 cases with pass and fail counts and the worst error, and a case with a planted wrong expected area shows as a fail.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add an accuracy report: for each operation, the largest and typical difference from the exact answer on cases where it is known. | The accuracy report has one row per operation with the largest and middle difference from the exact answer. |
| If the full collection takes more than a minute | Find the slow cases and speed up the operations behind them. | The output lists the 10 slowest cases with times before and after, and the whole collection runs in under a minute. |
| Once accuracy is reported | Add timing runs at growing sizes, from 1000 to a million corners, and report how time grows for each operation. | The timing table has rows from 1,000 to 1,000,000 corners per operation with a growth figure worked out from them. |
| Once timings are recorded | Save a baseline of results and timings and add a command that flags any change in answers or any slowdown beyond a margin. | The check command passes against a fresh baseline and flags a planted changed answer and a planted slowdown beyond the margin. |
| If results differ between an optimised and an unoptimised build | Find the cause and make them agree. | The result files from the optimised and the unoptimised build are identical for all 300 cases. |
| Once both builds agree | Write a final summary report in text listing every operation, its contract, its accuracy, its speed and any known limits. | The summary text file has one section per operation listing contract, accuracy, speed and limits, and the operation count equals the number implemented. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
