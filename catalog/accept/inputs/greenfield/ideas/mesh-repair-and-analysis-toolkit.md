# mesh-repair-and-analysis-toolkit — Mesh repair and analysis toolkit

## Persona

3D printing technician who tests on realistic generated meshes with planted defects and reports the measured numbers and any errors that came back.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I prepare 3D models for printing and far too many of the files I get are broken: holes, flipped faces, surfaces that pass through each other, walls too thin to print. I need a tool that loads a triangle mesh, tells me exactly what is wrong, fixes what it can, and measures the result. The hard parts are meshes that are only a loose pile of triangles with no shared corners, edges shared by three or more faces, filling holes that are not flat, and finding intersecting triangles among millions without checking every pair. The product needs readers and writers for common text and binary mesh layouts, a connected structure, defect detection, hole filling, self-intersection repair, simplification, smoothing, thickness and overhang checks, volume and mass figures, and batch reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Mesh file formats** (add) | I need to get meshes in and out. Read and write a plain text triangle list and a binary triangle list where each triangle carries its own three corners and a facing direction, and make a few sample shapes yourself, a cube, a ball and a ring, to test with; print triangle counts and the bounding box. | Each shape written and read back in both layouts prints the same triangle count, and the bounding boxes print as 1 by 1 by 1 for the cube and 2 by 2 by 2 for the ball. | Three generated shapes: a unit cube of 12 triangles, a ball of 1,280 triangles with radius 1 and a ring of 2,048 triangles. | See S1 | None new |
| 2 | **Topology structure** (add) | A pile of loose triangles is no use for repair. Join corners that sit at the same place and build a structure that knows, for each edge, which faces meet there, and for each corner, which faces surround it; print counts of corners, edges and faces. | The cube prints 8 corners, 18 edges and 12 faces, and for all three shapes every edge reports exactly 2 faces. | The generated cube, ball and ring saved as loose triangles, each corner repeated in every triangle that uses it. | See S2 | None new |
| 3 | **Hole and edge defect detection** (add) | Tell me what is wrong with a mesh. Find open edges that belong to only one face and group them into hole loops, find edges shared by three or more faces, and plant these defects in sample shapes to prove they are found. | The output reports 3 hole loops whose edge counts match the cuts, and 1 edge on the cube shared by more than 2 faces. | The generated ball with 3 holes cut by removing 1, 6 and 20 triangles, plus a cube with 2 extra faces glued onto one edge. | See S3 | None new |
| 4 | **Hole filling** (add) | Now close the holes. Fill each hole loop with new triangles, starting with small and nearly flat holes, and show the mesh is watertight afterward. | After filling, detection reports zero open edges on both meshes, and the cube's volume prints as 1.0. | The generated cube with 2 triangles removed from one side, and the ball with 4 small holes of 3 to 8 edges. | See S4 | None new |
| 5 | **Self-intersection repair** (add) | Find where the surface passes through itself. Test triangles against each other using a spatial lookup so it does not take forever, list the intersecting pairs, and try it on two overlapping balls saved as one mesh. | The output lists a non-zero number of intersecting triangle pairs, and every listed pair has one triangle from each ball. | Two generated balls of radius 1 with centres 1.0 apart, saved together as one mesh of 2,560 triangles. | See S5 | None new |
| 6 | **Simplification** (add) | Many files have far more triangles than needed. Reduce the count to a target by collapsing edges, picking the ones that change the shape least, and report how far the new surface is from the old. | Asking for 2,000 triangles gives a mesh with 2,000 within a few, and the printed largest distance from the old surface is under 1 percent of the bounding box size. | A generated ball of 20,480 triangles with radius 1 and a bumpy surface of 50,000 triangles. | See S6 | None new |
| 7 | **Smoothing and remeshing** (add) | Scanned models are bumpy and their triangles are uneven. Add smoothing that removes small bumps, and report the change in volume and the roughness before and after. | The output prints roughness before and after with the after figure lower, and the change in volume as a percentage. | A generated ball of 5,120 triangles with seeded random bumps of up to 2 percent of the radius added to every corner. | See S7 | None new |
| 8 | **Thickness and overhang analysis** (add) | Tell me whether it will print. Measure wall thickness all over the model by shooting a line inward from each face to the far wall, and flag regions thinner than a chosen minimum. | Printed thickness is 2.0 within 5 percent on the normal walls, and the faces flagged under a 1.0 minimum all lie in the thinned patch. | A generated hollow box 40 by 30 by 20 with 2.0 walls, one of which is thinned to 0.6 over a patch. | See S8 | None new |
| 9 | **Volume and mass properties** (add) | I quote jobs by material. Compute the volume and surface area of a closed mesh, check them against known formulas for the sample shapes, and turn volume into mass for a given material density. | The cube prints volume 1 and area 6 exactly, the ball and ring are within 1 percent of their formulas, and each mass equals volume times density. | The generated unit cube, a ball of radius 1 with 20,480 triangles and a ring with radii 2 and 0.5, with a density of 1.25 grams per cubic centimetre. | See S9 | None new |
| 10 | **Batch reports** (add) | I get folders of files. Run the full check on every mesh in a folder, apply the safe repairs, save the fixed files alongside, and write one report listing each file with its defects, what was fixed and its final measurements. | The report has 12 rows with each file's defects, fixes and final volume, a fixed copy sits beside each repaired file, and the fixed copies pass detection. | A generated folder of 12 mesh files: 4 clean, 3 with holes, 2 with flipped faces, 2 with repeated faces and 1 with a self-intersection. | See S10 | None new |

## Session plans

### S1 — Mesh file formats (add)

**Turn-1 intent:** I need to get meshes in and out. Read and write a plain text triangle list and a binary triangle list where each triangle carries its own three corners and a facing direction, and make a few sample shapes yourself, a cube, a ball and a ring, to test with; print triangle counts and the bounding box.

**Fixtures:** Three generated shapes: a unit cube of 12 triangles, a ball of 1,280 triangles with radius 1 and a ring of 2,048 triangles.

**Hidden checks:** Each shape written and read back in both layouts prints the same triangle count, and the bounding boxes print as 1 by 1 by 1 for the cube and 2 by 2 by 2 for the ball.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a text layout that lists corners once and then faces by corner number, including faces with more than three corners, which you should split. | An indexed-layout cube with 6 four-corner faces loads as 8 corners and 12 triangles. |
| If a cut-off or damaged file crashes the reader | Report what is wrong and at which byte or line, and load what can be trusted if I ask for that. | A binary file cut off mid-triangle reports the byte offset, a text file with a bad number reports the line, and the trusted-part option loads the whole triangles before it. |
| Once the indexed layout loads | Tell the text and binary layouts apart by content, not file name, including a binary file that happens to begin with the text keyword. | A binary file whose header begins with the text keyword is still detected as binary and loads with the right triangle count. |
| Once layouts are told apart | Convert between all layouts and show that a round trip keeps every corner position within a stated tolerance. | The output prints the largest corner shift after each round trip between layouts, all at or under the stated tolerance. |
| If a file with two million triangles takes more than a few seconds to load | Speed up reading and writing and print times and memory. | The output prints read and write times and memory for a generated two-million-triangle ball, before and after. |
| Once large files load quickly | Add a shape generator with more test bodies: a tube, a gear-like disc, a bumpy surface, and a hollow box with wall thickness. | Each new body, tube, gear-like disc, bumpy surface and hollow box, prints a triangle count and bounding box matching its asked sizes. |

### S2 — Topology structure (add)

**Turn-1 intent:** A pile of loose triangles is no use for repair. Join corners that sit at the same place and build a structure that knows, for each edge, which faces meet there, and for each corner, which faces surround it; print counts of corners, edges and faces.

**Fixtures:** The generated cube, ball and ring saved as loose triangles, each corner repeated in every triangle that uses it.

**Hidden checks:** The cube prints 8 corners, 18 edges and 12 faces, and for all three shapes every edge reports exactly 2 faces.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Join corners that are almost at the same place within a tolerance, and report how many were merged at several tolerances. | With corners nudged by up to 0.0001 the output prints the merged count at 3 tolerances, and at the middle one the cube is back to 8 corners. |
| If joining with a tolerance collapses thin triangles to nothing | Remove those and report them instead of leaving zero-area faces behind. | A mesh with 5 planted thin triangles reports 5 removed and a rerun finds zero faces of zero area. |
| Once near corners are merged | Split the mesh into separate connected bodies and print the size and bounding box of each. | A file holding the cube, ball and ring apart from each other lists 3 bodies with the right face counts and bounding boxes. |
| Once the bodies are listed | Check and fix facing: make all faces of a body agree, then make them point outward, and report how many were flipped. | A ball with 100 faces flipped at random reports 100 flipped, and its signed volume is positive afterward. |
| If building the structure for two million triangles is slow or memory-hungry | Tighten it up and print the time and memory. | The output prints build time and memory for two million triangles before and after. |
| Once the structure builds quickly | Compute the number of handles of each body, like the hole through a ring, from the counts, and check it on the sample shapes. | The printed handle count is 0 for the cube and ball and 1 for the ring. |

### S3 — Hole and edge defect detection (add)

**Turn-1 intent:** Tell me what is wrong with a mesh. Find open edges that belong to only one face and group them into hole loops, find edges shared by three or more faces, and plant these defects in sample shapes to prove they are found.

**Fixtures:** The generated ball with 3 holes cut by removing 1, 6 and 20 triangles, plus a cube with 2 extra faces glued onto one edge.

**Hidden checks:** The output reports 3 hole loops whose edge counts match the cuts, and 1 edge on the cube shared by more than 2 faces.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find corners where two separate fans of faces touch only at a point, and faces that are repeated or have zero area. | Two cubes joined at a single corner report 1 pinch point, and planted 4 repeated and 3 zero-area faces are counted exactly. |
| If hole loops come out tangled where two holes share a corner | Separate them properly and add that case to the checks. | A mesh where two holes share one corner reports 2 separate closed loops in a named check. |
| Once the pinch points are found | Describe each hole: number of edges, length round it, how flat it is, and rough size. | Each hole prints edge count, length round it, flatness and size, and the hole cut on the cube's flat side reports a flatness of zero. |
| Once holes are described | Find small stray bodies, such as specks of a few triangles, and bodies sitting fully inside others. | A speck of 4 triangles and a small ball placed inside a large ball are reported as 1 stray body and 1 body inside another. |
| If the same check is slow on a large mesh with thousands of small holes | Speed it up and print the time. | The output prints the detection time on a 500,000-triangle mesh with 3,000 planted holes, and the hole count is 3,000. |
| Once detection is fast | Give an overall verdict: watertight or not, printable or not, with a numbered list of every defect and where it is. | The clean cube gets a watertight and printable verdict, and the damaged ball gets a not-watertight verdict with a numbered defect list giving positions. |

### S4 — Hole filling (add)

**Turn-1 intent:** Now close the holes. Fill each hole loop with new triangles, starting with small and nearly flat holes, and show the mesh is watertight afterward.

**Fixtures:** The generated cube with 2 triangles removed from one side, and the ball with 4 small holes of 3 to 8 edges.

**Hidden checks:** After filling, detection reports zero open edges on both meshes, and the cube's volume prints as 1.0.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Fill large curved holes with a patch that follows the bend of the surface around it instead of a flat lid. | A ball with a 200-triangle cap removed is filled so that every new corner's distance from the centre is within 3 percent of the radius. |
| If a filled patch has needle-like triangles or folds over itself | Choose a better way to split the loop and add points inside the patch, and print the worst triangle shape before and after. | The output prints the worst triangle shape figure before and after, better after, and a self-intersection test on the patch finds none. |
| Once curved patches look reasonable by the numbers | Let me choose which holes to fill by size or by number, and leave the rest. | On a mesh with 5 holes, asking to fill only those under 10 edges leaves exactly the 2 larger ones open. |
| Once holes can be chosen | Bridge a gap between two separate open edges, such as a crack, by stitching them where they are close. | A cube with a planted crack 0.01 wide along one edge has zero open edges after stitching, and its volume stays within 0.1 percent of 1.0. |
| If a hole has an island of surface floating inside it | Join the island into the patch or report it clearly. | A hole holding a floating 6-triangle island is either closed with the island's faces kept in the mesh or reported with the island's position. |
| Once islands are handled | Fix edges shared by too many faces and pinch points by splitting them apart, then rerun detection to show a clean result. | A rerun of detection on the planted cube and two-cube cases reports zero over-shared edges and zero pinch points. |

### S5 — Self-intersection repair (add)

**Turn-1 intent:** Find where the surface passes through itself. Test triangles against each other using a spatial lookup so it does not take forever, list the intersecting pairs, and try it on two overlapping balls saved as one mesh.

**Fixtures:** Two generated balls of radius 1 with centres 1.0 apart, saved together as one mesh of 2,560 triangles.

**Hidden checks:** The output lists a non-zero number of intersecting triangle pairs, and every listed pair has one triangle from each ball.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Cut the intersecting triangles along the lines where they cross so the mesh has edges there. | After cutting, the mesh has a closed loop of new edges lying in the plane halfway between the centres, and the intersection search reports zero crossing pairs. |
| If triangles that only share an edge or corner are reported as intersecting | Exclude true neighbours and handle faces lying in the same plane as a separate, named case. | A single clean ball reports zero intersecting pairs, and two cubes with touching sides report a same-plane case under its own name. |
| Once the cuts are in | Remove the inside parts and keep only the outer skin, so two overlapping bodies become one clean body. | The outer skin is one watertight body whose volume is within 2 percent of the closed formula for two overlapping balls. |
| Once the outer skin is kept | Offer the other combinations of two bodies as well: the shared part only, and one with the other cut away. | The shared part and the cut-away result have volumes that, together with the union, satisfy A plus B equals union plus shared within 2 percent. |
| If the search over a million triangles takes more than several seconds | Improve the spatial lookup and print the time and the number of pair tests done. | The output prints the search time and number of pair tests on a million triangles, with pair tests far below the every-pair count. |
| Once the search is fast | Answer whether a point is inside the solid in a way that still works when the mesh has small gaps, and use it to check the results. | For 1,000 sample points the inside answer matches the distance-to-centre rule, and still matches after 10 triangles are removed from the mesh. |

### S6 — Simplification (add)

**Turn-1 intent:** Many files have far more triangles than needed. Reduce the count to a target by collapsing edges, picking the ones that change the shape least, and report how far the new surface is from the old.

**Fixtures:** A generated ball of 20,480 triangles with radius 1 and a bumpy surface of 50,000 triangles.

**Hidden checks:** Asking for 2,000 triangles gives a mesh with 2,000 within a few, and the printed largest distance from the old surface is under 1 percent of the bounding box size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me give an allowed error instead of a count, and stop when the next step would exceed it. | With an allowed error of 0.005 the result's measured error is at or under 0.005 and one more collapse would exceed it, as the output states. |
| If simplifying creates flipped faces, holes or edges shared by too many faces | Refuse the collapses that cause them and prove the result passes the defect checks. | The simplified meshes pass the defect checks with zero flipped faces, holes or over-shared edges. |
| Once the result stays clean | Keep sharp edges and corners sharp, and keep open borders in place. | A cube of 10,000 triangles reduced to 500 still has its 8 corner positions exactly, and an open sheet's border corners stay on the border line. |
| Once sharp features are kept | Measure the distance between the two surfaces properly, both ways, by sampling many points, and print the largest and average. | The output prints largest and average distance in both directions from 100,000 sample points, and for a ball each is close to the gap between flat faces and the true ball. |
| If reducing two million triangles to 50000 takes more than a minute | Speed it up and print the time. | The output prints the time for two million triangles down to 50,000, under a minute. |
| Once large reductions are fast | Add a quick rougher method that merges corners on a grid, and compare its time and error with the careful one. | The table shows time and error for the grid method and the careful method at the same triangle count, with the grid method faster. |

### S7 — Smoothing and remeshing (add)

**Turn-1 intent:** Scanned models are bumpy and their triangles are uneven. Add smoothing that removes small bumps, and report the change in volume and the roughness before and after.

**Fixtures:** A generated ball of 5,120 triangles with seeded random bumps of up to 2 percent of the radius added to every corner.

**Hidden checks:** The output prints roughness before and after with the after figure lower, and the change in volume as a percentage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Use a smoothing method that does not shrink the model, and show the volume holding steady over 50 passes. | After 50 passes of the non-shrinking method the printed volume is within 1 percent of the start, while the plain method's volume has dropped by more. |
| If smoothing rounds off edges that should stay sharp | Detect sharp edges by the angle between faces and keep them. | A bumpy cube smoothed with sharp-edge keeping still has 12 edges where the angle between faces is within 5 degrees of 90. |
| Once sharp edges are kept | Rebuild the mesh with even triangle size: split long edges, collapse short ones, flip edges for better shape, and slide corners along the surface. | After rebuilding to a target edge length, 95 percent of edges are within 30 percent of the target and the mesh is still watertight. |
| Once triangles are even | Print quality figures: the spread of edge lengths, smallest and largest angles, and the number of faces round each corner. | The printed figures include edge length spread, smallest and largest angle, and a count of corners by number of faces round them, mostly 6. |
| If rebuilding drifts away from the starting surface | Pull corners back onto the starting surface each pass and report the largest distance. | The output prints the largest distance from the starting surface per pass, staying under the stated limit. |
| Once drift is controlled | Make triangle size follow the bend, smaller where the surface curves tightly, and add a way to split every triangle into four for a finer mesh. | On a shape with a tight and a gentle region the average edge length printed for the tight region is smaller, and the four-way split gives exactly 4 times the faces. |

### S8 — Thickness and overhang analysis (add)

**Turn-1 intent:** Tell me whether it will print. Measure wall thickness all over the model by shooting a line inward from each face to the far wall, and flag regions thinner than a chosen minimum.

**Fixtures:** A generated hollow box 40 by 30 by 20 with 2.0 walls, one of which is thinned to 0.6 over a patch.

**Hidden checks:** Printed thickness is 2.0 within 5 percent on the normal walls, and the faces flagged under a 1.0 minimum all lie in the thinned patch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find overhangs: faces that slope past a chosen angle from upright for a given build direction, with total area and grouped regions. | For a generated T shape built upward the output reports the underside of the arms as overhang with an area matching the hand-worked figure, in 2 regions. |
| If thickness readings are wrong near sharp corners or where a line just grazes a face | Use a sturdier measure, such as the largest ball that fits, and compare the two. | The output prints both measures side by side for faces near a sharp corner, and the ball-fit measure stays within 10 percent of the true wall there. |
| Once overhangs are found | Estimate the support material needed: the volume beneath overhanging regions down to the bed or to the model itself. | The support volume for the T shape equals arm underside area times its height above the bed within 3 percent. |
| Once the support estimate exists | Search for the build direction that needs the least support, and print the top five with their numbers. | The top five directions are printed with support volume in rising order, and for the T shape the best one is upside down with zero support. |
| If thickness over a million faces is slow | Speed up the line tests with the spatial lookup and print the time. | The output prints thickness time for a million faces before and after, with flagged faces unchanged. |
| Once thickness is fast | Find other print troubles: narrow gaps between walls, enclosed hollows with no drain, and small islands that start in mid-air at some layer. | A model with a planted 0.3 gap, a sealed hollow and an island starting at height 12 reports all three with positions. |

### S9 — Volume and mass properties (add)

**Turn-1 intent:** I quote jobs by material. Compute the volume and surface area of a closed mesh, check them against known formulas for the sample shapes, and turn volume into mass for a given material density.

**Fixtures:** The generated unit cube, a ball of radius 1 with 20,480 triangles and a ring with radii 2 and 0.5, with a density of 1.25 grams per cubic centimetre.

**Hidden checks:** The cube prints volume 1 and area 6 exactly, the ball and ring are within 1 percent of their formulas, and each mass equals volume times density.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compute the centre of mass and the resistance to spinning about each axis, with the main axes. | The cube's centre of mass prints at its centre, and the ball's resistance to spinning is equal about all three axes within 1 percent of the formula. |
| If the mesh is not closed or has flipped faces | Refuse to give a volume, or give one with a clear warning and a figure for how unsure it is. | A ball with 10 triangles removed or 50 flipped is refused or given a volume with a warning and an uncertainty figure. |
| Once balance figures are right | Check whether the model will stand on the bed without tipping in a given position, from the centre of mass and its footprint. | A tall box standing upright is reported stable, and an L shape with its centre of mass beyond its footprint is reported as tipping. |
| Once the tipping check works | Slice the model at a list of heights and report the outline loops, enclosed area and length round the edge for each layer. | Slices of the ball at 9 heights each give one loop whose area and length match the circle formulas within 1 percent, and ring slices give 2 loops. |
| If slicing 2000 layers of a large mesh is slow | Sort the triangles by height first and print the time. | The output prints the time to slice 2000 layers before and after sorting, with identical layer areas. |
| Once slicing is fast | Estimate print time and material for a hollow print with a given wall thickness and fill percentage, from the layer data. | For a 20 by 20 by 20 cube with 1.0 walls and 20 percent fill the printed material volume matches the hand-worked figure within 5 percent, with a print time. |

### S10 — Batch reports (add)

**Turn-1 intent:** I get folders of files. Run the full check on every mesh in a folder, apply the safe repairs, save the fixed files alongside, and write one report listing each file with its defects, what was fixed and its final measurements.

**Fixtures:** A generated folder of 12 mesh files: 4 clean, 3 with holes, 2 with flipped faces, 2 with repeated faces and 1 with a self-intersection.

**Hidden checks:** The report has 12 rows with each file's defects, fixes and final volume, a fixed copy sits beside each repaired file, and the fixed copies pass detection.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let a small settings file say which checks and repairs to run and the limits to use, such as minimum wall and overhang angle. | With a settings file turning off hole filling and setting minimum wall to 1.5, the report shows holes left open and thickness flags using 1.5. |
| If one bad file stops the whole batch | Record the failure for that file, carry on, and give a count of failures at the end. | With one unreadable file added the run finishes, that file's row holds the error, and the final line says 1 failure of 13. |
| Once settings files work | Write the report in two forms: a readable text summary and a table file suitable for a spreadsheet. | The text summary and the table file both have one line per mesh, and the table has a header row and the same number of columns in every row. |
| Once both report forms exist | Keep a record of each repair step taken on each file so the same repair can be replayed, and so I can see the mesh state after each step. | Replaying a file's recorded steps on the original gives a byte-identical fixed file, and a saved mesh state exists for each step. |
| If a folder of 200 files takes too long | Work on several files at once and skip files that have not changed since the last run. | A second run over 200 files with 5 changed reports 5 processed and 195 skipped, with both run times printed. |
| Once the batch is fast | Add a comparison mode that takes two versions of a model and reports what changed in volume, surface distance and defects. | Comparing a ball with a copy scaled by 1.1 prints a volume change of 33.1 percent, a largest surface distance of 0.1 times the radius and no change in defects. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
