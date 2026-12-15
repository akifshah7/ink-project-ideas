# mesh-repair-and-analysis-toolkit — Mesh repair and analysis toolkit

## Persona

3D printing technician who tests on realistic generated meshes with planted defects and reports the measured numbers and any errors that came back.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder holds a Cargo binary project, meshmend, with src/main.rs. Its first smoke check prints the project name and the triangle count and bounding box of a built-in unit cube: 12 triangles and 1 by 1 by 1. Use only the Rust standard library, with no outside crates and no network access. Generated meshes, damaged copies and reports go in scratch/, which is not kept in the repository.

## Product thinking

I prepare 3D models for printing and far too many of the files I get are broken: holes, flipped faces, surfaces that pass through each other, walls too thin to print. I need a tool that loads a triangle mesh, tells me exactly what is wrong, fixes what it can, and measures the result. The hard parts are meshes that are only a loose pile of triangles with no shared corners, edges shared by three or more faces, filling holes that are not flat, and finding intersecting triangles among millions without checking every pair. The product needs readers and writers for common text and binary mesh layouts, a connected structure, defect detection, hole filling, self-intersection repair, simplification, smoothing, thickness and overhang checks, volume and mass figures, and batch reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Mesh file formats** (add) | I need a mesh repair and analysis toolkit in Rust called meshmend, which loads a triangle mesh meant for 3D printing, says exactly what is wrong, fixes what it can and measures the result. First, I need to get meshes in and out. Read and write a plain text triangle list and a binary triangle list where each triangle carries its own three corners and a facing direction, and make a few sample shapes yourself, a cube, a ball and a ring, to test with; print triangle counts and the bounding box. | Each shape written and read back in both layouts prints the same triangle count, and the bounding boxes print as 1 by 1 by 1 for the cube and 2 by 2 by 2 for the ball. | Three generated shapes: a unit cube of 12 triangles, a ball of 1,280 triangles with radius 1 and a ring of 2,048 triangles. | See S1 | None new |
| 2 | **Topology structure** (add) | A pile of loose triangles is no use for repair. Join corners that sit at the same place and build a structure that knows, for each edge, which faces meet there, and for each corner, which faces surround it; print counts of corners, edges and faces. | The cube prints 8 corners, 18 edges and 12 faces, and for all three shapes every edge reports exactly 2 faces. | The generated cube, ball and ring saved as loose triangles, each corner repeated in every triangle that uses it. | See S2 | None new |
| 3 | **Speed and memory pass on loading and joining** (optimise) | Real files run to millions of triangles, so before building repairs on top, measure. Generate a ball of two million triangles, time reading it in each layout, writing it, and joining its corners into the connected structure, and print the peak memory for each. Tell me where the time and memory go, improve the worst, and report before and after numbers with the counts and the written files unchanged. | The output prints read, write and join times and peak memory for two million triangles before and after with a breakdown by part, the worst figures are lower after, and the corner, edge and face counts and the written files are identical. | A generated ball of two million triangles saved in the text, binary and indexed layouts in scratch/, plus the cube, ball and ring to confirm that nothing else changed. | See S3 | None new |
| 4 | **Defect detection and hole filling** (add) | Tell me what is wrong with a mesh. Find open edges that belong to only one face and group them into hole loops, find edges shared by three or more faces, and plant these defects in sample shapes to prove they are found. Then close the holes: fill each hole loop with new triangles, starting with small and nearly flat holes, and show the mesh is watertight afterward. | The output reports 3 hole loops on the ball whose edge counts match the cuts, and 1 edge on the first cube shared by more than 2 faces. After filling, detection reports zero open edges on the ball and on the opened cube, and that cube's volume prints as 1.0. | The generated ball with 3 holes cut by removing 1, 6 and 20 triangles, a cube with 2 extra faces glued onto one edge, and a cube with 2 triangles removed from one side. | See S4 | None new |
| 5 | **Self-intersection repair** (add) | Find where the surface passes through itself. Test triangles against each other using a spatial lookup so it does not take forever, list the intersecting pairs, and try it on two overlapping balls saved as one mesh. | The output lists a non-zero number of intersecting triangle pairs, and every listed pair has one triangle from each ball. | Two generated balls of radius 1 with centres 1.0 apart, saved together as one mesh of 2,560 triangles. | See S5 | None new |
| 6 | **Hardening round on readers and repairs** (reliability) | The files I am sent are broken in ways nobody plans for, so go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with the readers: every way a text, binary or indexed mesh file can be cut short, padded, mislabelled or filled with nonsense, such as a triangle count that does not match the file length, corner numbers that point nowhere, values that are not numbers, or an empty file. Each must give a clear message saying what and where, never a crash and never a mesh quietly built from rubbish. Tell me what you found. | Every broken file gives a message naming the byte or line with no crash, the output lists each fault found next to the test added for it, and the clean sample shapes still load with the same counts. | A generated folder in scratch/ of at least 120 broken mesh files from a fixed seed, 40 in each layout, each damaged in one named way with the message expected. | See S6 | None new |
| 7 | **Simplification, smoothing and remeshing** (add) | Many files have far more triangles than needed. Reduce the count to a target by collapsing edges, picking the ones that change the shape least, and report how far the new surface is from the old. Then, because scanned models are bumpy, add smoothing that removes small bumps, and report the change in volume and the roughness before and after. | Asking for 2,000 triangles gives a mesh with 2,000 within a few, and the printed largest distance from the old surface is under 1 percent of the bounding box size. For the bumpy ball the output prints roughness before and after smoothing with the after figure lower, and the change in volume as a percentage. | A generated ball of 20,480 triangles with radius 1 and a bumpy surface of 50,000 triangles. Plus a generated ball of 5,120 triangles with seeded random bumps of up to 2 percent of the radius added to every corner. | See S7 | None new |
| 8 | **Tidy-up of mesh editing and the spatial lookup** (refactor) | Hole filling, cutting, simplifying and remeshing each change the mesh in their own way: each adds and removes faces by hand and then patches up the edge and corner tables as it sees fit, and three of them carry their own copy of a box lookup for finding nearby triangles. Next I want thickness and overhang checks, which need that lookup again and need to shoot lines through the mesh. Tidy it so there is one small set of mesh edits, add a face, remove a face, collapse, split and flip an edge, that keeps the tables right, and one spatial lookup that everything shares. Nothing may change in the results: save the outputs of a fixed set of runs first, then show the whole test suite passes and the same runs write byte for byte the same files. Bring the notes on how the program is organised up to date. | The whole test suite passes, the written meshes and printed reports of the 60 runs are byte-identical before and after, and the output shows one set of mesh edits and one spatial lookup used by every operation. | A fixed set of 60 runs saved in scratch/ before the tidy-up starts: detection, hole filling, cutting, outer skin, simplifying, smoothing and remeshing on the sample shapes and their damaged versions, with every written mesh and printed report kept. | See S8 | None new |
| 9 | **Thickness, overhang and mass figures** (add) | Tell me whether it will print. Measure wall thickness all over the model by shooting a line inward from each face to the far wall, and flag regions thinner than a chosen minimum. I also quote jobs by material: compute the volume and surface area of a closed mesh, check them against known formulas for the sample shapes, and turn volume into mass for a given material density. | Printed thickness is 2.0 within 5 percent on the normal walls, and the faces flagged under a 1.0 minimum all lie in the thinned patch. The cube prints volume 1 and area 6 exactly, the ball and ring are within 1 percent of their formulas, and each mass equals volume times density. | A generated hollow box 40 by 30 by 20 with 2.0 walls, one of which is thinned to 0.6 over a patch. Plus the generated unit cube, a ball of radius 1 with 20,480 triangles and a ring with radii 2 and 0.5, with a density of 1.25 grams per cubic centimetre. | See S9 | None new |
| 10 | **Batch reports** (add) | I get folders of files. Run the full check on every mesh in a folder, apply the safe repairs, save the fixed files alongside, and write one report listing each file with its defects, what was fixed and its final measurements. | The report has 12 rows with each file's defects, fixes and final volume, a fixed copy sits beside each repaired file, and the fixed copies pass detection. | A generated folder of 12 mesh files: 4 clean, 3 with holes, 2 with flipped faces, 2 with repeated faces and 1 with a self-intersection. | See S10 | None new |

## Session plans

### S1 — Mesh file formats (add)

**Turn-1 intent:** I need a mesh repair and analysis toolkit in Rust called meshmend, which loads a triangle mesh meant for 3D printing, says exactly what is wrong, fixes what it can and measures the result. First, I need to get meshes in and out. Read and write a plain text triangle list and a binary triangle list where each triangle carries its own three corners and a facing direction, and make a few sample shapes yourself, a cube, a ball and a ring, to test with; print triangle counts and the bounding box.

**Fixtures:** Three generated shapes: a unit cube of 12 triangles, a ball of 1,280 triangles with radius 1 and a ring of 2,048 triangles.

**Hidden checks:** Each shape written and read back in both layouts prints the same triangle count, and the bounding boxes print as 1 by 1 by 1 for the cube and 2 by 2 by 2 for the ball.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a text layout that lists corners once and then faces by corner number, including faces with more than three corners, which you should split. | An indexed-layout cube with 6 four-corner faces loads as 8 corners and 12 triangles. |
| Whenever a cut-off or damaged file could crash the reader | Report what is wrong and at which byte or line, and load what can be trusted if I ask for that. | A binary file cut off mid-triangle reports the byte offset, a text file with a bad number reports the line, and the trusted-part option loads the whole triangles before it. |
| With the indexed layout loading | Tell the text and binary layouts apart by content, not file name, including a binary file that happens to begin with the text keyword. | A binary file whose header begins with the text keyword is still detected as binary and loads with the right triangle count. |
| Now that layouts are told apart | Convert between all layouts and show that a round trip keeps every corner position within a stated tolerance. | The output prints the largest corner shift after each round trip between layouts, all at or under the stated tolerance. |
| Next, for a quick look at any file | Add a summary command for any mesh file: which layout it is, triangle count, bounding box, total surface area, and the shortest and longest edge. | For the unit cube the summary prints 12 triangles, a 1 by 1 by 1 box, area 6, shortest edge 1 and longest edge 1.4142 in every layout. |
| As soon as the summary works | Add a shape generator with more test bodies: a tube, a gear-like disc, a bumpy surface, and a hollow box with wall thickness. | Each new body, tube, gear-like disc, bumpy surface and hollow box, prints a triangle count and bounding box matching its asked sizes. |

### S2 — Topology structure (add)

**Turn-1 intent:** A pile of loose triangles is no use for repair. Join corners that sit at the same place and build a structure that knows, for each edge, which faces meet there, and for each corner, which faces surround it; print counts of corners, edges and faces.

**Fixtures:** The generated cube, ball and ring saved as loose triangles, each corner repeated in every triangle that uses it.

**Hidden checks:** The cube prints 8 corners, 18 edges and 12 faces, and for all three shapes every edge reports exactly 2 faces.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Join corners that are almost at the same place within a tolerance, and report how many were merged at several tolerances. | With corners nudged by up to 0.0001 the output prints the merged count at 3 tolerances, and at the middle one the cube is back to 8 corners. |
| Where joining with a tolerance collapses thin triangles to nothing | Remove those and report them instead of leaving zero-area faces behind. | A mesh with 5 planted thin triangles reports 5 removed and a rerun finds zero faces of zero area. |
| With near corners merged | Split the mesh into separate connected bodies and print the size and bounding box of each. | A file holding the cube, ball and ring apart from each other lists 3 bodies with the right face counts and bounding boxes. |
| Having listed the bodies | Check and fix facing: make all faces of a body agree, then make them point outward, and report how many were flipped. | A ball with 100 faces flipped at random reports 100 flipped, and its signed volume is positive afterward. |
| So that joining need not be repeated every time | Save the joined structure in the indexed layout and load it back straight into the structure without joining again, with a check that the two agree. | The cube saved from the joined structure has 8 corners and 12 faces in the indexed layout, and loading it back gives the same counts and the same table of which faces meet at each edge. |
| Following a clean save and reload | Compute the number of handles of each body, like the hole through a ring, from the counts, and check it on the sample shapes. | The printed handle count is 0 for the cube and ball and 1 for the ring. |

### S3 — Speed and memory pass on loading and joining (optimise)

**Turn-1 intent:** Real files run to millions of triangles, so before building repairs on top, measure. Generate a ball of two million triangles, time reading it in each layout, writing it, and joining its corners into the connected structure, and print the peak memory for each. Tell me where the time and memory go, improve the worst, and report before and after numbers with the counts and the written files unchanged.

**Fixtures:** A generated ball of two million triangles saved in the text, binary and indexed layouts in scratch/, plus the cube, ball and ring to confirm that nothing else changed.

**Hidden checks:** The output prints read, write and join times and peak memory for two million triangles before and after with a breakdown by part, the worst figures are lower after, and the corner, edge and face counts and the written files are identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the worst part is faster | Look at the text layout on its own: time turning text into numbers on the way in and numbers into text on the way out, and speed up whichever costs more without changing a byte of the written file. | The output prints text read and write times for two million triangles before and after, the slower one is faster after, and the written text file is byte-identical. |
| Next, for joining near corners | Time the merge within a tolerance on the two-million-triangle ball with every corner nudged slightly, say how the search for nearby corners is done, and make it faster. | The output prints the tolerance-merge time before and after, the time after is lower, and the merged count and final corner count are the same. |
| Should the structure take several times the memory of the file it came from | Say what each table costs per triangle, pack the tables more tightly, and print the bytes per triangle before and after. | The output prints bytes per triangle for each table before and after, the total after is lower, and every edge still reports the same faces. |
| With the structure compact | Time splitting into bodies and fixing the facing on a file of 10,000 small separate bodies, and speed up the slower of the two. | The output prints both times before and after for 10,000 generated bodies, and the list of bodies and the count of flipped faces are unchanged. |
| Where the text reader holds the whole file in memory at once | Read it in blocks instead, and print the peak memory while loading the text layout before and after. | The output prints peak memory while loading the two-million-triangle text file before and after, the figure after is lower, and the loaded counts are the same. |
| Provided the counts still match | Add a timing command that prints these figures for any file, and save today's figures to a file so later work can be compared against them. | The timing command prints read, join and write times with peak memory for a named file, and a test reads the saved figures file back. |

### S4 — Defect detection and hole filling (add)

**Turn-1 intent:** Tell me what is wrong with a mesh. Find open edges that belong to only one face and group them into hole loops, find edges shared by three or more faces, and plant these defects in sample shapes to prove they are found. Then close the holes: fill each hole loop with new triangles, starting with small and nearly flat holes, and show the mesh is watertight afterward.

**Fixtures:** The generated ball with 3 holes cut by removing 1, 6 and 20 triangles, a cube with 2 extra faces glued onto one edge, and a cube with 2 triangles removed from one side.

**Hidden checks:** The output reports 3 hole loops on the ball whose edge counts match the cuts, and 1 edge on the first cube shared by more than 2 faces. After filling, detection reports zero open edges on the ball and on the opened cube, and that cube's volume prints as 1.0.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Find corners where two separate fans of faces touch only at a point, and faces that are repeated or have zero area. | Two cubes joined at a single corner report 1 pinch point, and planted 4 repeated and 3 zero-area faces are counted exactly. |
| Where hole loops come out tangled because two holes share a corner | Separate them properly and add that case to the checks. | A mesh where two holes share one corner reports 2 separate closed loops in a named check. |
| With pinch points found | Give an overall verdict: watertight or not, printable or not, with a numbered list of every defect and where it is. | The clean cube gets a watertight and printable verdict, and the damaged ball gets a not-watertight verdict with a numbered defect list giving positions. |
| Next, for the larger holes | Fill large curved holes with a patch that follows the bend of the surface around it instead of a flat lid. | A ball with a 200-triangle cap removed is filled so that every new corner's distance from the centre is within 3 percent of the radius. |
| In case a filled patch has needle-like triangles or folds over itself | Choose a better way to split the loop and add points inside the patch, and print the worst triangle shape before and after. | The output prints the worst triangle shape figure before and after, better after, and a self-intersection test on the patch finds none. |
| Now that curved patches look reasonable by the numbers | Fix edges shared by too many faces and pinch points by splitting them apart, then rerun detection to show a clean result. | A rerun of detection on the planted cube and two-cube cases reports zero over-shared edges and zero pinch points. |

### S5 — Self-intersection repair (add)

**Turn-1 intent:** Find where the surface passes through itself. Test triangles against each other using a spatial lookup so it does not take forever, list the intersecting pairs, and try it on two overlapping balls saved as one mesh.

**Fixtures:** Two generated balls of radius 1 with centres 1.0 apart, saved together as one mesh of 2,560 triangles.

**Hidden checks:** The output lists a non-zero number of intersecting triangle pairs, and every listed pair has one triangle from each ball.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Cut the intersecting triangles along the lines where they cross so the mesh has edges there. | After cutting, the mesh has a closed loop of new edges lying in the plane halfway between the centres, and the intersection search reports zero crossing pairs. |
| Unless triangles that only share an edge or corner are already left out | Exclude true neighbours and handle faces lying in the same plane as a separate, named case. | A single clean ball reports zero intersecting pairs, and two cubes with touching sides report a same-plane case under its own name. |
| With the cuts in | Remove the inside parts and keep only the outer skin, so two overlapping bodies become one clean body. | The outer skin is one watertight body whose volume is within 2 percent of the closed formula for two overlapping balls. |
| As soon as the outer skin is kept | Offer the other combinations of two bodies as well: the shared part only, and one with the other cut away. | The shared part and the cut-away result have volumes that, together with the union, satisfy A plus B equals union plus shared within 2 percent. |
| Should the search over a million triangles take more than several seconds | Improve the spatial lookup and print the time and the number of pair tests done. | The output prints the search time and number of pair tests on a million triangles, with pair tests far below the every-pair count. |
| Having made the search fast | Answer whether a point is inside the solid in a way that still works when the mesh has small gaps, and use it to check the results. | For 1,000 sample points the inside answer matches the distance-to-centre rule, and still matches after 10 triangles are removed from the mesh. |

### S6 — Hardening round on readers and repairs (reliability)

**Turn-1 intent:** The files I am sent are broken in ways nobody plans for, so go looking for faults yourself in everything built so far and fix what you find, each with a test that would have caught it. Start with the readers: every way a text, binary or indexed mesh file can be cut short, padded, mislabelled or filled with nonsense, such as a triangle count that does not match the file length, corner numbers that point nowhere, values that are not numbers, or an empty file. Each must give a clear message saying what and where, never a crash and never a mesh quietly built from rubbish. Tell me what you found.

**Fixtures:** A generated folder in scratch/ of at least 120 broken mesh files from a fixed seed, 40 in each layout, each damaged in one named way with the message expected.

**Hidden checks:** Every broken file gives a message naming the byte or line with no crash, the output lists each fault found next to the test added for it, and the clean sample shapes still load with the same counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the readers hold up | Turn to the repairs. Take the sample bodies, plant random holes, flipped faces, repeated faces and cracks from seed numbers, run detection and repair, and compare each result with the undamaged body. Any seed that does not come back watertight with the right volume is a fault to fix and keep as a test. | Across 1,000 seeded damaged shapes every repaired mesh passes detection and its volume is within 1 percent of the undamaged shape's, and the seeds that failed before the fixes are kept as tests. |
| Next, for the intersection search | Check the spatial lookup against the slow way: compare its list of intersecting pairs with an every-pair test on a couple of hundred small random meshes, including triangles that touch, lie in one plane or share only a corner. | On 200 seeded meshes of up to 2,000 triangles the two lists of intersecting pairs are identical, and each case that differed before the fixes is a named test. |
| Whenever a save could be cut off halfway | Make sure a half-written mesh never replaces a good one: write under a temporary name and swap it in when complete. Prove it by stopping the save at several points in a test. | A test stops the save at 5 different points in each layout, and each time the old file is still complete and loads, with no half-written file left under the final name. |
| With saves made safe | Try the shapes that are barely shapes: a single triangle, every triangle in one plane, triangles of zero area, a mesh that is all one hole, and coordinates from a billionth to a billion. Every operation must return a valid result or a clear message within a stated time. | A test runs every operation on 40 such inputs, and each returns a valid result or a clear message within the stated time, with no crash. |
| In case a result depends on the order the triangles happen to be stored in | Shuffle the triangles of each sample mesh and run detection and repair again. The defects found and the repaired volume must not depend on the order, and two runs on the same file must write the same bytes. | Each of 50 sample meshes gives the same defect counts and the same repaired volume to within rounding after shuffling, and two runs on the same file write byte-identical output. |
| Having covered files, repairs and odd shapes | Add a self-check of the connected structure that can run after any change: every edge's faces really contain that edge, every corner's faces really touch it, and the counts of corners, edges and faces fit the handle count of each closed body. Run it after every repair in the tests. | The self-check passes after every repair in the test suite, and a deliberately broken edge table planted in a test is caught and named. |

### S7 — Simplification, smoothing and remeshing (add)

**Turn-1 intent:** Many files have far more triangles than needed. Reduce the count to a target by collapsing edges, picking the ones that change the shape least, and report how far the new surface is from the old. Then, because scanned models are bumpy, add smoothing that removes small bumps, and report the change in volume and the roughness before and after.

**Fixtures:** A generated ball of 20,480 triangles with radius 1 and a bumpy surface of 50,000 triangles. Plus a generated ball of 5,120 triangles with seeded random bumps of up to 2 percent of the radius added to every corner.

**Hidden checks:** Asking for 2,000 triangles gives a mesh with 2,000 within a few, and the printed largest distance from the old surface is under 1 percent of the bounding box size. For the bumpy ball the output prints roughness before and after smoothing with the after figure lower, and the change in volume as a percentage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Let me give an allowed error instead of a count, and stop when the next step would exceed it. | With an allowed error of 0.005 the result's measured error is at or under 0.005 and one more collapse would exceed it, as the output states. |
| Where simplifying creates flipped faces, holes or edges shared by too many faces | Refuse the collapses that cause them and prove the result passes the defect checks. | The simplified meshes pass the defect checks with zero flipped faces, holes or over-shared edges. |
| With the result staying clean | Keep sharp edges and corners sharp, and keep open borders in place. | A cube of 10,000 triangles reduced to 500 still has its 8 corner positions exactly, and an open sheet's border corners stay on the border line. |
| Turning to smoothing, now that sharp features survive simplifying | Use a smoothing method that does not shrink the model, and show the volume holding steady over 50 passes. | After 50 passes of the non-shrinking method the printed volume is within 1 percent of the start, while the plain method's volume has dropped by more. |
| Should smoothing round off edges that ought to stay sharp | Detect sharp edges by the angle between faces and keep them. | A bumpy cube smoothed with sharp-edge keeping still has 12 edges where the angle between faces is within 5 degrees of 90. |
| As soon as sharp edges are kept | Rebuild the mesh with even triangle size: split long edges, collapse short ones, flip edges for better shape, and slide corners along the surface. | After rebuilding to a target edge length, 95 percent of edges are within 30 percent of the target and the mesh is still watertight. |

### S8 — Tidy-up of mesh editing and the spatial lookup (refactor)

**Turn-1 intent:** Hole filling, cutting, simplifying and remeshing each change the mesh in their own way: each adds and removes faces by hand and then patches up the edge and corner tables as it sees fit, and three of them carry their own copy of a box lookup for finding nearby triangles. Next I want thickness and overhang checks, which need that lookup again and need to shoot lines through the mesh. Tidy it so there is one small set of mesh edits, add a face, remove a face, collapse, split and flip an edge, that keeps the tables right, and one spatial lookup that everything shares. Nothing may change in the results: save the outputs of a fixed set of runs first, then show the whole test suite passes and the same runs write byte for byte the same files. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set of 60 runs saved in scratch/ before the tidy-up starts: detection, hole filling, cutting, outer skin, simplifying, smoothing and remeshing on the sample shapes and their damaged versions, with every written mesh and printed report kept.

**Hidden checks:** The whole test suite passes, the written meshes and printed reports of the 60 runs are byte-identical before and after, and the output shows one set of mesh edits and one spatial lookup used by every operation.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical files after the first pass | The measuring code is scattered too: distance between two surfaces, volume, roughness and the triangle shape figure each exist in more than one place. Bring them into one part that every operation and report uses. | The output shows one routine for each measure, and every figure printed over the 60 saved runs is identical to before. |
| With one set of mesh edits | Each operation ends with its own private check that it left the mesh sound. Replace those with the one structure self-check, called the same way everywhere, and show it still catches a bad edit. | The output shows every operation calling the same self-check, a test with a deliberately wrong edit is caught, and the 60 saved runs are byte-identical. |
| Where the three file layouts repeat the same steps | Give the readers and writers one shared layer for telling layouts apart, reporting the byte or line of a fault, and applying the tolerance, so that a new layout would be a small addition. | Every file written from the saved runs is byte-identical before and after, and the broken files from the hardening round give the same messages. |
| Now that the pieces are shared | The command options have grown by copying. Read the common ones, input, output, layout and tolerance, in one place. The printed help must not change. | The printed help text and the output of every command over the saved runs are identical before and after. |
| Before moving on, provided the files still match | Hunt for code that is no longer used and helpers that do the same job twice, remove them, and tell me how many lines went and from where. | The output lists the removed routines with line counts, the test suite passes, and the 60 saved runs are byte-identical. |
| Following the clean-up | Do the same for the tests: many build the same damaged shapes and repeat the same checks. Move that into shared helpers without dropping any test, and print the test count before and after. | The printed test count after is no lower than before, every test passes, and the output names the shared helpers that replaced the repeated code. |

### S9 — Thickness, overhang and mass figures (add)

**Turn-1 intent:** Tell me whether it will print. Measure wall thickness all over the model by shooting a line inward from each face to the far wall, and flag regions thinner than a chosen minimum. I also quote jobs by material: compute the volume and surface area of a closed mesh, check them against known formulas for the sample shapes, and turn volume into mass for a given material density.

**Fixtures:** A generated hollow box 40 by 30 by 20 with 2.0 walls, one of which is thinned to 0.6 over a patch. Plus the generated unit cube, a ball of radius 1 with 20,480 triangles and a ring with radii 2 and 0.5, with a density of 1.25 grams per cubic centimetre.

**Hidden checks:** Printed thickness is 2.0 within 5 percent on the normal walls, and the faces flagged under a 1.0 minimum all lie in the thinned patch. The cube prints volume 1 and area 6 exactly, the ball and ring are within 1 percent of their formulas, and each mass equals volume times density.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Find overhangs: faces that slope past a chosen angle from upright for a given build direction, with total area and grouped regions. | For a generated T shape built upward the output reports the underside of the arms as overhang with an area matching the hand-worked figure, in 2 regions. |
| Where thickness readings go wrong near sharp corners or where a line just grazes a face | Use a sturdier measure, such as the largest ball that fits, and compare the two. | The output prints both measures side by side for faces near a sharp corner, and the ball-fit measure stays within 10 percent of the true wall there. |
| With overhangs found | Estimate the support material needed: the volume beneath overhanging regions down to the bed or to the model itself. | The support volume for the T shape equals arm underside area times its height above the bed within 3 percent. |
| Next, on the mass side | Compute the centre of mass and the resistance to spinning about each axis, with the main axes. | The cube's centre of mass prints at its centre, and the ball's resistance to spinning is equal about all three axes within 1 percent of the formula. |
| For a mesh that is not closed or has flipped faces | Refuse to give a volume, or give one with a clear warning and a figure for how unsure it is. | A ball with 10 triangles removed or 50 flipped is refused or given a volume with a warning and an uncertainty figure. |
| Now that balance figures are right | Slice the model at a list of heights and report the outline loops, enclosed area and length round the edge for each layer. | Slices of the ball at 9 heights each give one loop whose area and length match the circle formulas within 1 percent, and ring slices give 2 loops. |

### S10 — Batch reports (add)

**Turn-1 intent:** I get folders of files. Run the full check on every mesh in a folder, apply the safe repairs, save the fixed files alongside, and write one report listing each file with its defects, what was fixed and its final measurements.

**Fixtures:** A generated folder of 12 mesh files: 4 clean, 3 with holes, 2 with flipped faces, 2 with repeated faces and 1 with a self-intersection.

**Hidden checks:** The report has 12 rows with each file's defects, fixes and final volume, a fixed copy sits beside each repaired file, and the fixed copies pass detection.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Let a small settings file say which checks and repairs to run and the limits to use, such as minimum wall and overhang angle. | With a settings file turning off hole filling and setting minimum wall to 1.5, the report shows holes left open and thickness flags using 1.5. |
| In case one bad file stops the whole batch | Record the failure for that file, carry on, and give a count of failures at the end. | With one unreadable file added the run finishes, that file's row holds the error, and the final line says 1 failure of 13. |
| With settings files working | Write the report in two forms: a readable text summary and a table file suitable for a spreadsheet. | The text summary and the table file both have one line per mesh, and the table has a header row and the same number of columns in every row. |
| Having both report forms | Keep a record of each repair step taken on each file so the same repair can be replayed, and so I can see the mesh state after each step. | Replaying a file's recorded steps on the original gives a byte-identical fixed file, and a saved mesh state exists for each step. |
| Should a folder of 200 files take too long | Work on several files at once and skip files that have not changed since the last run. | A second run over 200 files with 5 changed reports 5 processed and 195 skipped, with both run times printed. |
| As soon as the batch is fast | Add a comparison mode that takes two versions of a model and reports what changed in volume, surface distance and defects. | Comparing a ball with a copy scaled by 1.1 prints a volume change of 33.1 percent, a largest surface distance of 0.1 times the radius and no change in defects. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
