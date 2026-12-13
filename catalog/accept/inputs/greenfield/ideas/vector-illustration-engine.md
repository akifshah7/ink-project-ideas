# vector-illustration-engine — Vector illustration engine

## Persona

Technical illustrator who tries each change on generated drawings with known areas and lengths and reports the pixel counts, checksums and measurements the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, vecdraw, prints its name and runs a first smoke check: it builds a square of side 10 in memory and prints area 100 and perimeter 40. Use only the Rust standard library, no outside crates and no network. Generated drawings, exported image files and measurement reports all go under scratch/, which is not kept in the repository.

## Product thinking

I am a technical illustrator and I need a program that turns drawings written as text into exact, repeatable image files, so that a diagram can be kept under version control and rebuilt at any size. The hard part is the geometry: curves must be measured and filled accurately, thick outlines must turn corners cleanly, and joining or cutting two shapes must give a correct new outline even when edges touch or overlap. It needs its own text format for shapes and paths with curves, transforms and nested groups, a filler with smooth edges, strokes with joins, caps and dashes, joining, intersecting and cutting of shapes, gradients, opacity and clipping, and export to plain image files at any scale with measured results I can check.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Drawing format, shapes and curved paths** (add) | I want to write a drawing as a text file and have the program understand it. Design a readable format with rectangles, circles, ellipses, polygons and free paths made of straight lines and curves with one or two control points, each shape with a name and a fill colour. Read a file, list the shapes, and print for each its bounding box, its outline length and its enclosed area. | The listing prints 12 shapes, the square prints area 100 and length 40 exactly, the circle's area and length are within 0.01 percent of the formulas, and the path that traces the circle with four curves is within 0.1 percent of the same figures. | A generated drawing of 12 shapes whose measurements are known from formulas: squares, rectangles, a circle of radius 5, an ellipse of 4 by 3, a regular hexagon, and paths that trace the same square and circle with lines and curves. | See S1 | None new |
| 2 | **Filled export to image files** (add) | Now turn a drawing into pixels. Export to a plain pixel-map image file at a chosen width, height and scale, filling each shape in its colour in file order, with smooth edges so that a pixel half covered by a shape gets half its colour. Print a checksum of the image and the total coverage of each shape so I can check it against its area. | The whole-pixel square covers exactly 100 pixels fully and none partly, the half-offset square has edge pixels at half value with total coverage still 100.0, the circle's summed coverage is within 0.1 percent of its area, and two exports of the same file have the same checksum. | The 12-shape drawing from the first session, plus a generated drawing of one black square of side 10 on white placed at whole and at half-pixel offsets, and a circle of radius 50 on a 200 by 200 page. | See S2 | None new |
| 3 | **Filling poster-sized drawings in less time** (optimise) | My real drawings have tens of thousands of shapes and go out at poster size, so measure before more is built on the filler. Generate a drawing of 50,000 small shapes and one of a few huge curved shapes, export each at 8,000 by 8,000, and time reading, curve flattening, filling and writing, with peak memory. Tell me where the time and memory go, improve the worst, and report before and after numbers with the image checksums unchanged. | The output prints read, flatten, fill and write times and peak memory for both drawings before and after with a breakdown by part, the worst figures are lower after, and the checksums of both exports equal the saved ones. | A generated drawing of 50,000 seeded small polygons and circles, another of 20 large overlapping curved shapes with 5,000 curve pieces each, both exported at 8,000 by 8,000 with checksums saved in scratch/ before any change. | See S3 | None new |
| 4 | **Transforms, groups and reusable symbols** (add) | I build diagrams out of repeated parts. Add moving, scaling, rotating, skewing and mirroring to the format, on a single shape or on a named group of shapes, with groups inside groups, and let me define a part once and place it many times. Measurements and exports must reflect the transforms exactly. | The square scaled by 2 and 3 prints area 6, rotated by 45 degrees its bounding box is the square root of 2 wide within 0.0001, the 24 placed teeth print 24 times the area of one, and the nested group's corner lands on the point worked out by hand in a test. | A generated drawing of a gear tooth defined once and placed 24 times around a circle by rotation, a group nested 4 deep with a known combined transform, and the unit square under each single transform. | See S4 | None new |
| 5 | **Strokes with joins, caps and dashes** (add) | Outlines matter as much as fills in technical work. Draw the outline of any shape or open path with a chosen width, with corners that can be sharp, rounded or cut off, ends that can be flat, round or squared, and dash patterns. Work each stroke out as an outline shape of its own so it can be filled, measured and exported like anything else. | The line of length 100 and width 4 with flat ends prints stroke area 400 and with round ends 400 plus the area of a circle of radius 2, the circle's stroke area is within 0.1 percent of the ring formula, and the square with sharp corners prints the outer square minus the inner square exactly. | A generated set of open and closed paths with known stroke areas: a straight line of length 100, a square of side 50, a circle of radius 40 and a zigzag with angles from 10 to 170 degrees. | See S5 | None new |
| 6 | **Reader and geometry made robust** (reliability) | Before I build shape combining on top of this, go looking for faults yourself in everything so far and fix what you find, each with a test that would have caught it. Start with the numbers: compare every area, length and coverage sum the program prints against a second, independent way of getting it, such as counting many sample points or a very fine export, over thousands of seeded random shapes including self-crossing, tiny, huge and nearly flat ones. Tell me what you found. | For all 5,000 shapes the printed area agrees with the independent estimate within its stated error, the output lists each fault found with its seed and the test added for it, and the measurements from the earlier sessions are unchanged unless a listed fault explains the difference. | 5,000 generated shapes from fixed seeds: polygons of 3 to 200 corners, curved paths, shapes with holes, strokes of every join and cap, each under a random transform, with sizes from a thousandth of a unit to a million units. | See S6 | None new |
| 7 | **Joining, intersecting and cutting shapes** (add) | This is the part I need most. Given two shapes, work out the outline of both together, of only where they overlap, of the first with the second cut away, and of the parts where exactly one covers. The result must be a clean shape with no self-crossings that I can fill, stroke and measure like any other, including when the inputs have holes or several separate parts. | The two squares print joined area 175, overlap 25, cut 75 and exactly-one 150; the two circles' overlap is within 0.1 percent of the lens formula; and for all 500 random pairs joined plus overlap equals the sum of the two areas within rounding. | Generated pairs with known answers: two squares of side 10 offset by 5 in each direction, two circles of radius 5 with centres 5 apart, a square with a square hole against a bar crossing it, and 500 seeded random polygon pairs. | See S7 | None new |
| 8 | **Shared geometry beneath every operation** (refactor) | Measuring, filling, stroking, the point queries and shape combining each carry their own way of holding a path, their own curve flattening and their own code for where two edges cross, and the tolerances differ between them. Next I want gradients, clipping and layout helpers, and I do not want a sixth copy. Tidy it so there is one path description, one flattener with one tolerance rule and one set of edge-crossing and inside tests that all of them use. Nothing may change in the results: save a fixed set of exports and reports first, then show the whole test suite passes and the same runs give byte for byte the same files. Bring the notes on how the program is organised up to date. | The whole test suite passes, the images and printed reports of the 60 runs are byte-identical before and after, and the output shows one path description, one flattener and one set of crossing tests used by every operation. | A fixed set of 60 runs saved in scratch/ before the tidy-up starts: measurements, exports at 3 scales, strokes of every kind, point queries and combined shapes on the generated drawings, with every image and printed report kept. | See S8 | None new |
| 9 | **Gradients, opacity and clipping** (add) | Flat colour is not enough for shaded diagrams. Add fills that run smoothly between colours along a line or outward from a centre, with any number of colour stops, opacity for whole groups, and clipping so that a group is only drawn inside a given shape. Everything must still be checkable by numbers. | The strip's pixel values rise steadily from 0 to 255 with no step larger than 2 levels, the disc's value at half radius equals the middle stop within 2 levels, and the clipped checkerboard's summed coverage is within 0.2 percent of the circle's area. | A generated drawing of a 256 by 1 strip filled with a black to white gradient, a disc with a centred gradient of 3 stops, a group of two overlapping half-opaque squares, and a checkerboard clipped by a circle of radius 50. | See S9 | None new |
| 10 | **Layout helpers, pages and batch export** (add) | To finish, I need the working conveniences around a drawing. Add alignment and even spacing of named shapes, dimension lines that measure and label a distance with built-in stroke digits, several pages in one file, and a batch command that exports every page of every drawing in a folder at a list of scales with a report. Let the program also write a drawing back out in its own format so edits made by commands can be saved. | Aligning the 10 rectangles to the left prints one shared left coordinate, spacing them evenly prints 9 equal gaps, the batch run writes 150 images for 3 scales with a report of 150 rows, and a drawing written out and read back exports with the same checksum. | A generated folder of 20 drawings with 1 to 4 pages each, 50 pages in all, one drawing of 10 scattered rectangles for alignment, and a plate drawing with 6 distances to dimension. | See S10 | None new |

## Session plans

### S1 — Drawing format, shapes and curved paths (add)

**Turn-1 intent:** I want to write a drawing as a text file and have the program understand it. Design a readable format with rectangles, circles, ellipses, polygons and free paths made of straight lines and curves with one or two control points, each shape with a name and a fill colour. Read a file, list the shapes, and print for each its bounding box, its outline length and its enclosed area.

**Fixtures:** A generated drawing of 12 shapes whose measurements are known from formulas: squares, rectangles, a circle of radius 5, an ellipse of 4 by 3, a regular hexagon, and paths that trace the same square and circle with lines and curves.

**Hidden checks:** The listing prints 12 shapes, the square prints area 100 and length 40 exactly, the circle's area and length are within 0.01 percent of the formulas, and the path that traces the circle with four curves is within 0.1 percent of the same figures.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the formula shapes measure correctly | Add arcs to paths: a piece of a circle or ellipse from the current point to a new point with given radii, a tilt and the choice of the long or short way round, and measure them the same way. | A path of two half-circle arcs of radius 5 prints the full circle's area and length within 0.01 percent, and the long-way and short-way arcs between the same two points print different lengths that add up to the full ellipse. |
| With arcs in paths | Turn curves into short straight pieces only as finely as a stated tolerance needs, more pieces where the curve bends sharply and fewer where it is nearly flat, and print how many pieces each shape took. | At a tolerance of 0.01 the circle prints a piece count and a largest gap from the true curve no bigger than 0.01, and halving the tolerance raises the count by roughly the square root of two, not by double. |
| When a file has a mistake in it | Report the line and column, what was expected and what was found, and carry on to report up to ten mistakes in one run so I can fix them together. | A generated drawing with 5 planted mistakes prints 5 messages each with the right line and column, and writes no output file. |
| Should a path cross over itself | Report it, and give the enclosed area under both ways of deciding what is inside: counting crossings as odd or even, and counting the direction of windings. | A five-pointed star drawn in one stroke prints a self-crossing note with 5 crossing points, and its area under the two rules differs by exactly the area of the inner pentagon worked out in a test. |
| Now that both inside rules exist | Allow shapes with holes: a path may have several closed parts, and the direction each is drawn decides whether it adds or removes. | A square of side 10 with a square hole of side 4 prints area 84 and a total outline length of 56, and reversing the hole's direction under the winding rule prints area 100. |
| Given shapes, curves and holes | Add point queries: is a given point inside a named shape, and which is the nearest point on its outline and how far away. | For 1,000 seeded points around the circle the inside answer agrees with the distance-from-centre test every time, and the printed nearest distance is within 0.001 of the exact figure. |

### S2 — Filled export to image files (add)

**Turn-1 intent:** Now turn a drawing into pixels. Export to a plain pixel-map image file at a chosen width, height and scale, filling each shape in its colour in file order, with smooth edges so that a pixel half covered by a shape gets half its colour. Print a checksum of the image and the total coverage of each shape so I can check it against its area.

**Fixtures:** The 12-shape drawing from the first session, plus a generated drawing of one black square of side 10 on white placed at whole and at half-pixel offsets, and a circle of radius 50 on a 200 by 200 page.

**Hidden checks:** The whole-pixel square covers exactly 100 pixels fully and none partly, the half-offset square has edge pixels at half value with total coverage still 100.0, the circle's summed coverage is within 0.1 percent of its area, and two exports of the same file have the same checksum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After coverage matches the areas | Honour both inside rules and holes in the filler, and show the star and the square with a hole filled each way with their coverage printed. | The star's summed coverage under each rule is within 0.2 percent of the areas printed in the first session, and the square with a hole sums to 84 within 0.1. |
| With both rules filling properly | Add colours with transparency and put each shape over what is beneath it in proportion to its opacity, doing the mixing in linear light and not on the stored values, with a flag to compare. | A half-opaque white square over black prints a stored mid value near 188 with linear mixing and near 128 with the flag off, and the checksum differs between the two. |
| Next, for size and scale | Let me export the same drawing at any scale and at a crop to a named shape's bounding box plus a margin, and print the pixel size and the scale used. | Exports at scales 1, 2 and 4 print coverage sums in the ratio 1 to 4 to 16 within 0.1 percent, and the crop to the circle with a margin of 10 is 120 by 120 pixels at scale 1. |
| Should thin slivers and tiny shapes vanish or flicker between scales | Check coverage for shapes narrower than a pixel: a line-like rectangle 0.1 wide and a dot of radius 0.2 must each contribute exactly their area however they sit on the grid. | For 200 seeded positions the summed coverage of the thin rectangle and the dot equals their areas within 1 percent, and no pixel value is negative or above full. |
| Once coverage is exact at every size | Write a second image file kind, a grey one with a separate opacity map, and a reader for both kinds so that tests can load an image back and compare two images pixel by pixel. | An exported image read back equals the pixels in memory, and the compare command on two exports of different drawings prints the count of differing pixels and the largest difference. |
| Given a compare command | Add a measure command for images: the count of pixels of each colour, the bounding box of non-background pixels, and the centre of mass of a named colour. | For the circle image the centre of mass prints within 0.05 of the circle's centre, the bounding box is 100 by 100 within one pixel, and the colour counts add up to 40,000. |

### S3 — Filling poster-sized drawings in less time (optimise)

**Turn-1 intent:** My real drawings have tens of thousands of shapes and go out at poster size, so measure before more is built on the filler. Generate a drawing of 50,000 small shapes and one of a few huge curved shapes, export each at 8,000 by 8,000, and time reading, curve flattening, filling and writing, with peak memory. Tell me where the time and memory go, improve the worst, and report before and after numbers with the image checksums unchanged.

**Fixtures:** A generated drawing of 50,000 seeded small polygons and circles, another of 20 large overlapping curved shapes with 5,000 curve pieces each, both exported at 8,000 by 8,000 with checksums saved in scratch/ before any change.

**Hidden checks:** The output prints read, flatten, fill and write times and peak memory for both drawings before and after with a breakdown by part, the worst figures are lower after, and the checksums of both exports equal the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the slowest stage is faster | Look at how each shape visits pixels. If a small shape still walks rows outside its own bounding box, or a big one tests every edge on every row, keep only the edges that cross the current row and say what changed. | The output prints fill time per shape for the 50,000-shape drawing before and after, the figure after is lower, and the checksum is unchanged. |
| Next, for memory at poster size | Print the bytes held per pixel while exporting, and cut the peak by filling in horizontal bands and writing each band out as it completes. | The output prints peak memory at 8,000 by 8,000 before and after, the figure after is less than half, and the written file is byte-identical. |
| Should flattening dominate on the curved drawing | Tie the number of straight pieces to the export scale so that a curve is never cut finer than a fraction of a pixel, and measure the pieces and the time before and after. | The output prints piece counts and flatten time before and after at scales 1 and 8, the counts at scale 1 are lower after, and the largest pixel difference against the old image is zero or one level and is stated. |
| With one core busy and the others idle | Fill the bands on several threads using only what the language provides, with the result exactly the same whatever the thread count. | The output prints fill time with 1, 2, 4 and 8 threads, the time falls as threads rise, and the checksum is identical for every thread count. |
| Where writing the file takes longer than filling it | Time the writer on its own, say whether it writes pixel by pixel, and make it write in large blocks. | The output prints write time for the 8,000 by 8,000 image before and after, the time after is lower, and the file is byte-identical. |
| Provided the checksums still match | Add a timing command that prints these stage figures for any drawing and size, and save today's figures to a file for later sessions to compare against. | The timing command prints read, flatten, fill and write times with peak memory for a named drawing, and a test reads the saved figures file back. |

### S4 — Transforms, groups and reusable symbols (add)

**Turn-1 intent:** I build diagrams out of repeated parts. Add moving, scaling, rotating, skewing and mirroring to the format, on a single shape or on a named group of shapes, with groups inside groups, and let me define a part once and place it many times. Measurements and exports must reflect the transforms exactly.

**Fixtures:** A generated drawing of a gear tooth defined once and placed 24 times around a circle by rotation, a group nested 4 deep with a known combined transform, and the unit square under each single transform.

**Hidden checks:** The square scaled by 2 and 3 prints area 6, rotated by 45 degrees its bounding box is the square root of 2 wide within 0.0001, the 24 placed teeth print 24 times the area of one, and the nested group's corner lands on the point worked out by hand in a test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the nested corner lands where expected | Keep circles and arcs exact under transforms where that is possible: a rotated circle is still a circle, and a circle scaled unevenly becomes an ellipse, not a pile of straight pieces made too early. | A circle scaled by 2 and 1 then rotated prints the ellipse's area within 0.01 percent, and exported at scale 16 its edge is as smooth as an ellipse written directly, with a largest pixel difference of at most one level. |
| With curves exact under transforms | Add repeat helpers to the format: place a part in a row, a grid, or around a circle a given number of times with a step, without my writing each placement out. | A grid repeat of 10 by 8 prints 80 placed shapes whose bounding box matches the step sizes, and the circular repeat of 24 gives the same checksum as the 24 hand-written placements. |
| When a part refers to itself or to a name that does not exist | Report both clearly with the line number, and for self-reference name the chain of parts that forms the loop. | A drawing where part A places B and B places A prints the chain A, B, A with line numbers, a missing name prints the nearest existing name as a hint, and no image is written. |
| Should I want to know where something ended up | Add a query that prints the final position, combined transform and bounding box of any named shape or placement in page coordinates, and the reverse: which shapes cover a given page point, topmost first. | The query for the seventh gear tooth prints a rotation of 90 degrees and the hand-worked tip position within 0.0001, and the point query at a spot covered by 3 shapes lists those 3 in order. |
| Now that placements can be queried | Let parts take settings such as a size or a colour that each placement can set, so one definition gives many variants. | One bolt part placed with 3 sizes and 2 colours prints 6 shapes with areas in the square of the size ratios, and the image has the expected pixel counts of each colour. |
| Given parts with settings | Add a flatten command that writes a new drawing file with every transform applied and every placement expanded to plain shapes, so the result needs no groups to read. | The flattened gear drawing has no groups or parts, lists 24 plain tooth paths, and exports with the same checksum as the original. |

### S5 — Strokes with joins, caps and dashes (add)

**Turn-1 intent:** Outlines matter as much as fills in technical work. Draw the outline of any shape or open path with a chosen width, with corners that can be sharp, rounded or cut off, ends that can be flat, round or squared, and dash patterns. Work each stroke out as an outline shape of its own so it can be filled, measured and exported like anything else.

**Fixtures:** A generated set of open and closed paths with known stroke areas: a straight line of length 100, a square of side 50, a circle of radius 40 and a zigzag with angles from 10 to 170 degrees.

**Hidden checks:** The line of length 100 and width 4 with flat ends prints stroke area 400 and with round ends 400 plus the area of a circle of radius 2, the circle's stroke area is within 0.1 percent of the ring formula, and the square with sharp corners prints the outer square minus the inner square exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After stroke areas match the formulas | Limit how far a sharp corner may stick out: beyond a set ratio of point length to width, cut the corner off instead, and print which corners were cut. | On the zigzag with a limit of 4, the corners sharper than about 29 degrees are printed as cut off and the wider ones stay pointed, matching the angles worked out in a test. |
| With the corner limit working | Add dash patterns given as a list of on and off lengths with a starting offset, running continuously around corners and along curves by true length. | A pattern of 10 on and 5 off along the line of length 100 prints 7 dashes with a total on length of 70, and around the circle the summed dash length equals two thirds of the outline within 1 percent. |
| Where a stroke is wider than the curve is tight | Handle the inside of tight bends properly so the outline does not fold over itself and leave holes or double-covered patches when filled. | A circle of radius 3 stroked at width 10 fills as a solid disc of radius 8 with summed coverage within 0.5 percent of that area and no pixel above full coverage. |
| Should the stroke need to sit inside or outside the shape | Offer centred, inside-only and outside-only strokes for closed shapes, and print the area of each. | For the square of side 50 at width 4 the inside, centred and outside strokes print areas of 736, 800 and 864 plus the corner pieces stated in a test, and inside plus outside at half width each sums to centred. |
| Now that strokes can be placed on either side | Add arrowheads and other end markers: a small shape placed at the start or end of an open path, turned to follow its direction and scaled with the stroke width. | An arrow on a line at 30 degrees prints the marker's tip at the line's end within 0.001 and its rotation as 30 degrees, and the marker's area scales with the square of the width. |
| Given strokes on every kind of path | Keep stroke width fixed or scaled under transforms as I choose: a hairline that stays one pixel at any export scale, or a line that thickens with its group. | A fixed-width stroke exported at scales 1 and 4 covers pixels in the ratio 1 to 4 within 2 percent, while the scaled one covers in the ratio 1 to 16. |

### S6 — Reader and geometry made robust (reliability)

**Turn-1 intent:** Before I build shape combining on top of this, go looking for faults yourself in everything so far and fix what you find, each with a test that would have caught it. Start with the numbers: compare every area, length and coverage sum the program prints against a second, independent way of getting it, such as counting many sample points or a very fine export, over thousands of seeded random shapes including self-crossing, tiny, huge and nearly flat ones. Tell me what you found.

**Fixtures:** 5,000 generated shapes from fixed seeds: polygons of 3 to 200 corners, curved paths, shapes with holes, strokes of every join and cap, each under a random transform, with sizes from a thousandth of a unit to a million units.

**Hidden checks:** For all 5,000 shapes the printed area agrees with the independent estimate within its stated error, the output lists each fault found with its seed and the test added for it, and the measurements from the earlier sessions are unchanged unless a listed fault explains the difference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the areas agree with the independent estimate | Turn to the file reader. Go through every way a drawing file can be malformed: a number that is not a number, a path that never starts, a curve missing a control point, unclosed groups, colours out of range, a file cut off mid-shape, a file of nothing but spaces. Each needs a message with line and column, not a crash. | A generated folder of 150 broken drawings each gives a message naming line and column with no crash and no output image, and the clean drawings still load with the same shape counts. |
| Next, for shapes that are barely shapes | Try the degenerate cases everywhere: a path of one point, a polygon with all corners in a line, a zero-width stroke, a zero-length dash, a scale of zero, a circle of radius zero, two corners in exactly the same place. Each must give a valid empty result or a clear message. | A test runs measuring, filling and stroking on 60 such inputs, each returns zero area or a clear message, and no export contains a not-a-number pixel or a pixel outside the range. |
| Whenever an export could be cut off halfway | Make sure a half-written image never sits under the final name: write to a temporary name and swap when complete, and prove it by stopping the write at several points in a test. | A test stops the export at 5 points, each time any earlier image under that name is intact and readable, and no partial file is left under the final name. |
| With writes made safe | Check that results do not depend on things they should not: moving a whole drawing by a whole number of pixels must move the image exactly, mirroring it must mirror the image, and the thread count must not change a byte. | For 200 seeded drawings the shifted export equals the original shifted, the mirrored export equals the original mirrored within one level, and 1 and 8 threads give identical checksums. |
| In case very large coordinates lose accuracy | Place a small detailed part a million units from the origin, export a crop of it, and compare with the same part at the origin. Find where accuracy is lost and fix it. | The crop exported at a million units away differs from the one at the origin by at most one level in any pixel, and the test names the step that lost accuracy before the fix. |
| Having covered numbers, files and odd shapes | Check the stroke outlines on their own: for thousands of seeded paths, sample points and confirm each is inside the stroke exactly when it is within half the width of the path, allowing for joins and caps. | Across 1,000 seeded paths and 200 sample points each, the stroke's inside answer agrees with the distance rule except within a stated hair of the edge, and each case that disagreed before the fixes is a named test. |

### S7 — Joining, intersecting and cutting shapes (add)

**Turn-1 intent:** This is the part I need most. Given two shapes, work out the outline of both together, of only where they overlap, of the first with the second cut away, and of the parts where exactly one covers. The result must be a clean shape with no self-crossings that I can fill, stroke and measure like any other, including when the inputs have holes or several separate parts.

**Fixtures:** Generated pairs with known answers: two squares of side 10 offset by 5 in each direction, two circles of radius 5 with centres 5 apart, a square with a square hole against a bar crossing it, and 500 seeded random polygon pairs.

**Hidden checks:** The two squares print joined area 175, overlap 25, cut 75 and exactly-one 150; the two circles' overlap is within 0.1 percent of the lens formula; and for all 500 random pairs joined plus overlap equals the sum of the two areas within rounding.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the four results add up for random pairs | Handle the awkward meetings: shapes that share a whole edge, touch at one corner, or lie exactly on top of each other. Joined squares that share an edge must become one rectangle with no slit down the middle. | Two side-by-side squares join into one outline of 4 corners with area 200, two identical squares overlap to the same square, and two squares touching at a corner join into a result with 2 parts or one pinched outline as the output states. |
| With shared edges handled | Make combining work on curved shapes without losing the curves where they are untouched: the result of cutting a circle with a square should keep true arcs on the uncut side. | A circle with a quarter cut away prints three quarters of the circle's area within 0.01 percent, and the written result contains an arc for the surviving side, not hundreds of short lines. |
| Once curves survive combining | Let the format describe a combined shape built from others by name, nested as deep as I like, such as a plate made of a rectangle joined with two circles and with four holes cut out. | The plate drawing prints an area equal to the hand-worked figure in a test within 0.01 percent, lists 1 outer outline and 4 holes, and exports with summed coverage matching that area. |
| Should many shapes need joining at once | Join a whole list in one pass, not pair by pair, and show the result is the same either way. | Joining 1,000 seeded overlapping circles in one pass gives the same area as joining them one at a time within rounding, and the output prints the time for each way. |
| Now that lists of shapes combine | Add tidying built on the same machinery: turn any self-crossing path into a clean outline under either inside rule, and turn a stroke into a plain filled shape. | The one-stroke star tidied under the winding rule prints 10 corners and the full star area, under the odd-even rule 5 separate points, and a stroked square turned into a shape has the stroke area printed in the strokes session. |
| Given clean outlines everywhere | Add growing and shrinking of a shape by a distance, with rounded or sharp corners, where shrinking may split a shape into parts or make it vanish. | A square of side 10 grown by 1 with round corners prints area 140 plus pi within 0.01 percent, shrunk by 2 prints 36, and a dumbbell shape shrunk past its bar width prints 2 parts. |

### S8 — Shared geometry beneath every operation (refactor)

**Turn-1 intent:** Measuring, filling, stroking, the point queries and shape combining each carry their own way of holding a path, their own curve flattening and their own code for where two edges cross, and the tolerances differ between them. Next I want gradients, clipping and layout helpers, and I do not want a sixth copy. Tidy it so there is one path description, one flattener with one tolerance rule and one set of edge-crossing and inside tests that all of them use. Nothing may change in the results: save a fixed set of exports and reports first, then show the whole test suite passes and the same runs give byte for byte the same files. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set of 60 runs saved in scratch/ before the tidy-up starts: measurements, exports at 3 scales, strokes of every kind, point queries and combined shapes on the generated drawings, with every image and printed report kept.

**Hidden checks:** The whole test suite passes, the images and printed reports of the 60 runs are byte-identical before and after, and the output shows one path description, one flattener and one set of crossing tests used by every operation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical files after the first pass | Transforms are applied in several places and in slightly different order. Bring them to one part that every shape, stroke and placement goes through, with one clear rule for when curves stay exact. | The output shows one transform routine, and every measurement and checksum over the 60 saved runs is identical to before. |
| With one transform routine | The file reader builds shapes directly into whatever each feature wanted at the time. Make it produce one plain tree of the drawing that everything else walks, so a new kind of shape is added in one place. | The output shows the reader producing one tree, the 150 broken drawings from the hardening session give the same messages, and the 60 saved runs are byte-identical. |
| Where colour and mixing are handled inside the filler | Separate working out coverage from deciding the colour of a covered pixel, so that the next session can add new kinds of paint without touching coverage. | The output shows coverage and paint as two parts with a small boundary between them, and every exported image over the saved runs has the same checksum. |
| Now that the pieces are shared | Prove the tidy-up helps by adding a rounded rectangle as a new basic shape using only the shared parts, and tell me how many lines it took. | A rounded rectangle of 20 by 10 with corner radius 2 prints the area and length from the formula within 0.01 percent, fills, strokes and combines, and the line count of the addition is printed. |
| Before moving on, provided the saved runs still match | The command options have grown by copying. Read the common ones, input, output, size, scale and tolerance, in one place. The printed help must not change. | The printed help text and the output of every command over the saved runs are identical before and after. |
| Following the options tidy | Remove code that is no longer used and helpers that do the same job twice, and move the repeated shape-building in the tests into shared helpers without dropping a test. | The output lists the removed routines with line counts, the printed test count is no lower than before, and the 60 saved runs are byte-identical. |

### S9 — Gradients, opacity and clipping (add)

**Turn-1 intent:** Flat colour is not enough for shaded diagrams. Add fills that run smoothly between colours along a line or outward from a centre, with any number of colour stops, opacity for whole groups, and clipping so that a group is only drawn inside a given shape. Everything must still be checkable by numbers.

**Fixtures:** A generated drawing of a 256 by 1 strip filled with a black to white gradient, a disc with a centred gradient of 3 stops, a group of two overlapping half-opaque squares, and a checkerboard clipped by a circle of radius 50.

**Hidden checks:** The strip's pixel values rise steadily from 0 to 255 with no step larger than 2 levels, the disc's value at half radius equals the middle stop within 2 levels, and the clipped checkerboard's summed coverage is within 0.2 percent of the circle's area.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the strip rises steadily | Decide what happens beyond the ends of a gradient and offer three choices: hold the end colour, repeat, or reflect back and forth. Print sample values for each. | At a point one and a half gradient lengths along, the three choices print the end colour, the mid colour and the mid colour reached from the other direction as worked out in a test. |
| With the three end choices | Make gradients follow transforms: a gradient on a part that is rotated or stretched must rotate and stretch with it, and a centred gradient on an unevenly scaled circle becomes oval. | A left-to-right gradient on a square rotated 90 degrees prints values changing top to bottom, and the oval gradient's value at the end of each axis equals the last stop. |
| When a whole group is made half opaque | Draw the group to its own surface first and then fade it as one, so overlapping shapes inside do not show through each other, and print the difference from fading each shape separately. | For the two overlapping squares the overlap pixel under group opacity equals the non-overlap pixels, under per-shape opacity it is darker, and both values match the figures worked out in a test. |
| Should clipping leave rough edges | Clip with smooth coverage, not a hard pixel mask, and allow clips inside clips and a clip made from a combined shape. | The clipped circle's edge pixels take in-between values, a clip inside a clip prints summed coverage equal to the overlap area of the two clip shapes within 0.5 percent, and no pixel exceeds full coverage. |
| Now that clips nest | Add soft masks: use the brightness of one group to set the opacity of another, so a gradient can fade a drawing out. | A red square masked by a black to white strip prints red values rising left to right in step with the mask within 2 levels, and fully black mask pixels leave the background untouched. |
| Given gradients, masks and clips together | Add simple pattern fills: a small drawing repeated as a tile at a given spacing and angle to hatch or dot a region, as used in section drawings. | A 45-degree hatch at spacing 4 and line width 1 inside a 100 by 100 square prints summed coverage within 2 percent of a quarter of the square, and the hatch lines stay continuous across tile edges. |

### S10 — Layout helpers, pages and batch export (add)

**Turn-1 intent:** To finish, I need the working conveniences around a drawing. Add alignment and even spacing of named shapes, dimension lines that measure and label a distance with built-in stroke digits, several pages in one file, and a batch command that exports every page of every drawing in a folder at a list of scales with a report. Let the program also write a drawing back out in its own format so edits made by commands can be saved.

**Fixtures:** A generated folder of 20 drawings with 1 to 4 pages each, 50 pages in all, one drawing of 10 scattered rectangles for alignment, and a plate drawing with 6 distances to dimension.

**Hidden checks:** Aligning the 10 rectangles to the left prints one shared left coordinate, spacing them evenly prints 9 equal gaps, the batch run writes 150 images for 3 scales with a report of 150 rows, and a drawing written out and read back exports with the same checksum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After a written drawing reads back the same | Make the writer tidy and stable: numbers with only as many decimals as needed, a fixed order and indentation, so that writing an unchanged drawing twice gives identical text and small edits make small differences. | Reading and writing any of the 20 drawings twice gives byte-identical text the second time, and changing one shape's colour changes exactly one line. |
| With stable text output | Add dimension lines properly: extension lines, arrowheads, and the measured value drawn with simple line-built digits at a chosen number of decimals, updating if the shapes move. | A dimension between two holes 37.5 apart draws the digits 37.5, the dimension reads 40.0 after one hole is moved by 2.5, and the digit strokes cover a pixel count within 5 percent of the figure in a test. |
| When shapes should snap to each other | Add constraints by name in the format: this shape's centre on that one's centre, this edge a set distance from that edge, these three equally spaced, solved in order with a clear message when they contradict. | A drawing with 8 constraints prints the solved positions matching hand-worked values, and two contradicting constraints print both by line number. |
| Should two versions of a drawing need comparing | Add a difference command that lists shapes added, removed and changed by name with what changed, and exports an image marking the changed regions in a set colour. | For a generated pair differing by 1 added, 1 removed and 2 changed shapes the list has those 4 entries, and the marked image's coloured pixel count is non-zero only inside their bounding boxes. |
| Now that versions can be compared | Make the batch command skip pages whose drawing and settings have not changed since the last run, using a stored check value, and report what was redone. | A second batch run with nothing changed reports 0 of 150 redone, and after editing one drawing of 3 pages it reports 9 redone with the other images untouched. |
| Given a full batch report | Add a drawing check to the report: shapes outside the page, strokes thinner than a stated minimum at the smallest export scale, invisible shapes hidden under others, and unused parts. | A generated drawing with one of each problem planted prints 4 warnings naming the shapes, and the 20 clean drawings print none. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
