# ray-tracer-with-scene-language — Ray tracer with scene language

## Persona

Graphics student who tests each change on realistic scenes and reports what happened.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a graphics student and I need my own ray tracer that reads a scene written in a small text language and writes the picture to an image file. The hard parts are the ones that quietly go wrong: rays that hit their own surface, speckled shadows, mirrors that bounce forever, meshes with tens of thousands of triangles that take all night, and noise from sampled lighting that never quite settles. Since I judge results from numbers, every picture has to be checkable by pixel statistics and by comparison with stored reference images. The product needs a scene language with clear error messages, shapes and meshes, materials, lights and textures, a speed-up structure, sampled soft lighting, a tiled renderer that can stop and resume, and comparison and noise reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Rays, spheres and image output** (add) | I want to shoot rays from a camera at a few spheres and get a picture written to a plain uncompressed image file. Make a sample scene of five spheres at 640 by 480 and tell me the average brightness and how many pixels each sphere covers. | The image file has 640 by 480 pixels, the printed average brightness matches a value recomputed from the saved file, and the five per-sphere pixel counts plus background add up to 307,200. | A generated scene of five spheres of different radii and flat colours in front of a fixed camera, rendered at 640 by 480. | See S1 | None new |
| 2 | **Scene description language** (add) | I do not want scenes built into the program. Give me a small text language for camera, image size and shapes, and render the five-sphere scene from a scene file with the same pixel numbers as before. | Rendering from the scene file gives the same average brightness and the same five per-sphere pixel counts as the built-in scene, and the two image files are byte-identical. | A generated scene file describing the same five spheres, camera and 640 by 480 image size as the first session. | See S2 | None new |
| 3 | **Materials and lights** (add) | Everything is flat-coloured so far. Add point lights and matte and shiny surfaces, described in the scene file, and report the brightest and darkest pixel on each sphere in a test scene. | The report lists a brightest and darkest pixel value per sphere, the shiny spheres peak higher than the matte ones, and each sphere's darkest pixel is on the side away from the lights. | A generated scene of four spheres, two matte and two shiny, lit by two point lights at known positions. | See S3 | None new |
| 4 | **Shadows and reflections** (add) | Lights currently shine through everything. Add shadows and mirror reflections, and report in a test scene how many pixels are in shadow and how many show a reflection. | The report gives a non-zero count of shadowed pixels and of reflection pixels, and the shadowed floor pixels equal the ambient-only brightness. | A generated scene of a floor, three spheres, one mirror sphere and one point light placed so each sphere casts a shadow on the floor. | See S4 | None new |
| 5 | **Triangles and meshes** (add) | I need more than spheres. Add triangles and loading of triangle meshes from a plain-text mesh file, generate a sample mesh of about 5,000 triangles, and render it with the pixel coverage reported. | The loader reports the triangle and corner counts in the file, and the render reports a mesh pixel coverage within 2 percent of a sphere of the same radius. | A generated plain-text mesh file of a bumpy ball with about 5,000 triangles, plus a scene placing it in front of the camera. | See S5 | None new |
| 6 | **Acceleration structure** (add) | The mesh scene tests every ray against every triangle. Build a tree of bounding boxes so rays skip most of the scene, and show the picture is identical while triangle tests per ray drop. | The two image files are byte-identical, and the printed triangle tests per ray drop from about 5,000 to under 100. | The 5,000-triangle generated mesh scene from the previous session, rendered once by brute force and once with the box tree. | See S6 | None new |
| 7 | **Textures and procedural patterns** (add) | Surfaces are single-coloured. Add textures: image files wrapped onto shapes and patterns worked out by formula such as checks, stripes and a smooth random noise, and report the colour counts on a checked ground plane. | The report counts ground pixels of each check colour, the two counts sum to the total ground pixels, and no other colour appears on the plane. | A generated 64 by 64 image texture of numbered colour blocks and a scene with a two-colour checked ground plane under a fixed camera. | See S7 | None new |
| 8 | **Soft lighting by sampling** (add) | Shadows have razor edges and nothing lights anything else. Add area lights with soft shadows using many random samples per pixel, with a seed, and report the width of the soft edge in pixels for a test scene. | The report prints the soft edge width in pixels measured along one row from full shadow to full light, it is more than 5 pixels, and the same seed gives a byte-identical file. | A generated scene with a square area light above a floor and a block that casts a shadow, rendered with 64 samples per pixel and a fixed seed. | See S8 | None new |
| 9 | **Parallel tiles and resume** (add) | Good pictures now take many minutes. Split the image into tiles rendered on all processor cores, and show the result is the same picture bit for bit as the single-core run, with both times. | The single-core and all-core image files are byte-identical and both times are printed, with the all-core time shorter on a machine with more than one core. | The soft-lighting test scene at 640 by 480, set up with 32 by 32 pixel tiles and a fixed seed. | See S9 | None new |
| 10 | **Render comparison and noise reports** (add) | I need to know when a change breaks a picture. Add a compare command that takes two image files and reports the largest difference, the average difference and how many pixels differ beyond a tolerance. | The compare command reports the known largest difference, the matching average difference and exactly 100 pixels beyond the tolerance. | Two generated 320 by 240 image files that are identical except for a 10 by 10 block changed by a known amount. | See S10 | None new |

## Session plans

### S1 — Rays, spheres and image output (add)

**Turn-1 intent:** I want to shoot rays from a camera at a few spheres and get a picture written to a plain uncompressed image file. Make a sample scene of five spheres at 640 by 480 and tell me the average brightness and how many pixels each sphere covers.

**Fixtures:** A generated scene of five spheres of different radii and flat colours in front of a fixed camera, rendered at 640 by 480.

**Hidden checks:** The image file has 640 by 480 pixels, the printed average brightness matches a value recomputed from the saved file, and the five per-sphere pixel counts plus background add up to 307,200.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me place the camera anywhere with a look-at point, an up direction and a field of view, and show that a sphere centred in view covers the pixel count the geometry predicts. | A test prints the pixel count of a centred sphere beside the count worked out from its radius, distance and field of view, and the two agree within 1 percent. |
| If the coverage counts look right | Handle the camera sitting inside a sphere and spheres behind the camera, and report for each case what the picture contains. | Output for the inside-sphere case reports every pixel covered by that sphere and the behind-camera case reports zero pixels for it, with no crash or bad numbers. |
| Once the camera cases are handled | Add a ground plane and a sky gradient for rays that miss, and report the share of sky, ground and sphere pixels. | The printed shares of sky, ground and sphere pixels sum to 100 percent and the top image row is all sky while the bottom row is all ground. |
| If sphere edges are jagged in the pixel counts | Shoot several rays per pixel at fixed sub-pixel positions and report how the count of partly covered edge pixels changes from 1 to 16 rays. | The report lists the count of partly covered edge pixels at 1, 4 and 16 rays, with zero at 1 ray and a non-zero count of in-between values at 16. |
| Once the image file is written | Add a second output format with 16 bits per channel, read both formats back in, and confirm the pixels match what was written. | A round-trip test writes both formats, reads each back and reports zero pixel differences against the values held in memory. |
| If bad sizes or values are given | Reject zero or negative image sizes, zero-radius spheres and a camera whose up direction lines up with its view direction, each with a message that says what to change. | Each of the three bad inputs exits with a non-zero code and a message naming the bad value and the fix, and no image file is written. |

### S2 — Scene description language (add)

**Turn-1 intent:** I do not want scenes built into the program. Give me a small text language for camera, image size and shapes, and render the five-sphere scene from a scene file with the same pixel numbers as before.

**Fixtures:** A generated scene file describing the same five spheres, camera and 640 by 480 image size as the first session.

**Hidden checks:** Rendering from the scene file gives the same average brightness and the same five per-sphere pixel counts as the built-in scene, and the two image files are byte-identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the scene file renders the same numbers | Add comments, named values I can reuse, and simple arithmetic in numbers, and show a scene that uses all three. | A sample scene with comments, three named values and arithmetic such as 2*3+1 loads, and a dump of the parsed scene shows the worked-out numbers. |
| If a mistake in the file gives a vague error | Report the line and column, the word that was found and what was expected, and show the messages for six different mistakes. | Six generated broken scene files each produce a message with the correct line, column, found word and expected item, checked by a test against known positions. |
| Once errors point to the right place | Add repeat blocks so I can write a 30 by 30 grid of spheres in a few lines, and report the 900 spheres that were created. | A scene using nested repeat blocks in under ten lines reports exactly 900 spheres created, with the first and last positions printed. |
| If the grid scene loads | Add grouping with move, turn and scale applied to everything inside, nested three levels deep, and print the final position of each sphere in a small test scene. | The printed final positions of the spheres in a three-level nested group scene match hand-worked coordinates to six decimal places. |
| Once groups work | Let one scene file include another, catch a file that includes itself, and report the chain of files in the error. | A scene that includes another renders the combined shapes, and a self-including file fails with a message listing the chain of file names. |
| If the included scene renders | Add a command that reads a scene and writes it back out in a tidy standard layout, and show that the rewritten file renders the identical picture. | The tidy command's output file renders to a picture byte-identical to the original, and running tidy on its own output changes nothing. |

### S3 — Materials and lights (add)

**Turn-1 intent:** Everything is flat-coloured so far. Add point lights and matte and shiny surfaces, described in the scene file, and report the brightest and darkest pixel on each sphere in a test scene.

**Fixtures:** A generated scene of four spheres, two matte and two shiny, lit by two point lights at known positions.

**Hidden checks:** The report lists a brightest and darkest pixel value per sphere, the shiny spheres peak higher than the matte ones, and each sphere's darkest pixel is on the side away from the lights.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a far-away sun light and a spotlight with a cone and a soft edge, and report the lit pixel count under the spotlight against the size the cone predicts. | The lit pixel count under the spotlight on a flat floor is within 3 percent of the circle area the cone angle predicts, and a sun-lit plane has one even brightness. |
| If brightness clips to white | Keep full-range brightness while rendering and add an exposure setting and a display curve when saving, then report how many pixels are clipped before and after. | The report shows a non-zero clipped pixel count before the exposure change and a lower count after, and the unclipped stored values exceed 1.0 in the bright areas. |
| Once exposure works | Make light fall off with distance and show the measured brightness at 1, 2 and 4 units from a light against the inverse-square prediction. | Measured brightness at 1, 2 and 4 units is printed beside the inverse-square values, in the ratio 16 to 4 to 1 within 1 percent. |
| If highlights look wrong on the far side | Make sure surfaces facing away from a light receive nothing from it, including the highlight, and add a test scene that proves it by pixel values. | A test scene's pixels on the far side of a sphere have exactly zero contribution from that light, highlight included, checked by reading pixel values. |
| Once materials are in the scene file | Add named materials that many shapes share and that can be based on another material with a few changes, with a clear error for an unknown name. | A scene where ten shapes share one named material and one derived material loads with the right values printed, and an unknown material name gives an error with its line. |
| If a scene has dozens of lights | Render a scene with 64 lights and 200 spheres, report the time, and skip lights whose contribution at a point is too small to matter with a stated threshold. | The 64-light, 200-sphere render prints its time and lights skipped at the stated threshold, and the largest pixel difference against the no-skip render is under that threshold. |

### S4 — Shadows and reflections (add)

**Turn-1 intent:** Lights currently shine through everything. Add shadows and mirror reflections, and report in a test scene how many pixels are in shadow and how many show a reflection.

**Fixtures:** A generated scene of a floor, three spheres, one mirror sphere and one point light placed so each sphere casts a shadow on the floor.

**Hidden checks:** The report gives a non-zero count of shadowed pixels and of reflection pixels, and the shadowed floor pixels equal the ambient-only brightness.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If shadowed surfaces show dark speckles | Fix rays hitting the surface they start from, and report the count of speckle pixels on a large lit sphere before and after. | The speckle pixel count on a large lit sphere is printed as non-zero before the fix and exactly zero after. |
| If the opening check passes | Put two mirrors facing each other, limit the number of bounces with a setting, and report the render time and average brightness at depth 1, 4 and 16. | Renders of two facing mirrors at depth 1, 4 and 16 all finish, with times and average brightness printed and brightness changing less from 4 to 16 than from 1 to 4. |
| Once bounce depth is limited | Add see-through glass that bends rays, including the case where light cannot leave the glass and reflects inside instead, and report how many rays took each path. | The ray report lists counts for bent, reflected and inside-reflected rays on a glass sphere scene, all three non-zero and adding up to the total glass hits. |
| If glass renders | Make glass reflect more at shallow angles than head-on, and print the reflected share at 0, 45 and 85 degrees for a test surface. | The printed reflected share rises from about 4 percent at 0 degrees to over 60 percent at 85 degrees for glass with bending index 1.5. |
| Once glass casts a shadow | Let see-through objects cast tinted, lighter shadows rather than black ones, and report the shadow brightness under a clear and a coloured glass ball. | Shadow brightness under the clear ball is above that under a black ball and below unshadowed floor, and under the coloured ball the shadow's colour channels follow the glass tint. |
| If deep bounces are slow | Stop following a ray when its remaining contribution falls under a threshold, and report rays traced and the largest pixel difference against the full render. | The report shows fewer rays traced with the cut-off on, and the largest pixel difference against the full render is below the stated threshold. |

### S5 — Triangles and meshes (add)

**Turn-1 intent:** I need more than spheres. Add triangles and loading of triangle meshes from a plain-text mesh file, generate a sample mesh of about 5,000 triangles, and render it with the pixel coverage reported.

**Fixtures:** A generated plain-text mesh file of a bumpy ball with about 5,000 triangles, plus a scene placing it in front of the camera.

**Hidden checks:** The loader reports the triangle and corner counts in the file, and the render reports a mesh pixel coverage within 2 percent of a sphere of the same radius.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Smooth the shading with per-corner directions from the file, work them out when the file has none, and report how the brightness jumps between neighbouring faces change. | The average brightness jump between neighbouring faces is printed for flat and smooth shading and is at least five times smaller when smoothed, with and without directions in the file. |
| If the mesh file has faces with more than three corners | Split four-sided and many-sided faces into triangles, handle negative index numbers, and report counts of each face kind read. | A generated mesh mixing three-, four- and six-sided faces with negative indices loads, and the printed counts per face kind and the resulting triangle total match the generator's. |
| Once mesh files load | Explain bad mesh files: an index past the end, a face with two corners, a number that is not a number, each with the file line. | Three generated bad mesh files each give an error naming the right file line and the problem, checked by a test. |
| If thin slivers or zero-area triangles appear | Skip zero-area triangles with a count in the report and make sure rays that hit exactly on a shared edge between two triangles never leak through. | The report counts the zero-area triangles skipped, and 100,000 rays aimed exactly at shared edges of a closed mesh all report a hit. |
| Once one mesh renders | Let the scene place the same mesh many times with different move, turn and scale without copying its triangles, and render 100 copies with memory use reported. | The 100-copy render reports 100 placements but triangle storage for one mesh, with memory use under twice the single-copy figure. |
| If a 5,000-triangle mesh is slow | Report rays per second and triangle tests per ray for the mesh scene so I have a baseline before any speed-up work. | The baseline report prints rays per second and triangle tests per ray, and tests per ray equals the triangle count for camera rays. |

### S6 — Acceleration structure (add)

**Turn-1 intent:** The mesh scene tests every ray against every triangle. Build a tree of bounding boxes so rays skip most of the scene, and show the picture is identical while triangle tests per ray drop.

**Fixtures:** The 5,000-triangle generated mesh scene from the previous session, rendered once by brute force and once with the box tree.

**Hidden checks:** The two image files are byte-identical, and the printed triangle tests per ray drop from about 5,000 to under 100.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the picture is identical and tests drop | Generate a 200,000-triangle scene, report build time, render time and tests per ray, and compare with the brute-force time on a small crop. | The 200,000-triangle generated scene prints build time, render time and tests per ray, and a 64 by 64 crop matches brute force exactly while taking far less time. |
| If some pixels differ from brute force | Find the cause, such as flat boxes around axis-aligned triangles or rays running along a box face, fix it, and add a check that compares both methods on 10,000 random rays. | A check of 10,000 seeded random rays reports zero disagreements in hit triangle and distance between the tree and brute force, including a scene of axis-aligned flat triangles. |
| Once the tree is correct | Choose where to split by estimated cost instead of the middle, and report tests per ray for both ways on three different scenes. | A table shows tests per ray for middle splits and cost-based splits on three generated scenes, with the cost-based figure lower or equal on each and pictures unchanged. |
| If placed copies of a mesh are used | Build one tree per mesh and a top tree over the placed copies, and render 1,000 copies of the 5,000-triangle mesh with memory and time reported. | The 1,000-copy render finishes with printed memory and time, memory stays near one mesh tree plus the top tree, and a crop matches a flattened-copy render. |
| Once large scenes render | Make shadow rays stop at the first thing they hit rather than finding the nearest, and report the saving in tests. | The report shows fewer triangle tests for shadow rays with early exit on, and the picture is byte-identical to the render without it. |
| If the build itself is slow on the large scene | Print a tree report with depth, leaf sizes and overlap, and add a setting for leaf size with the measured effect of three values. | The tree report prints depth, smallest, average and largest leaf sizes and an overlap figure, and a table gives build and render time for three leaf size settings. |

### S7 — Textures and procedural patterns (add)

**Turn-1 intent:** Surfaces are single-coloured. Add textures: image files wrapped onto shapes and patterns worked out by formula such as checks, stripes and a smooth random noise, and report the colour counts on a checked ground plane.

**Fixtures:** A generated 64 by 64 image texture of numbered colour blocks and a scene with a two-colour checked ground plane under a fixed camera.

**Hidden checks:** The report counts ground pixels of each check colour, the two counts sum to the total ground pixels, and no other colour appears on the plane.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Read mesh texture positions from the mesh file and map an image onto the mesh, then check a few known points land on the expected image pixels. | Five known mesh points, projected to the picture, show the colour of the expected texture block, as printed by a probe test. |
| If the far part of the checked plane flickers between runs with different sample counts | Blend the texture over the area a pixel covers at distance, and report how much the far-row pixel values vary before and after. | The spread of far-row pixel values across renders at 1, 4 and 16 samples is printed and is at least four times smaller after area blending. |
| Once image textures work | Add smooth blending between texture pixels up close and repeat, mirror and clamp at the image edge, each shown with sampled values. | Sampled values at chosen texture positions are printed for blended lookup and for repeat, mirror and clamp at positions outside the image, matching hand-worked values. |
| If noise patterns render | Build layered noise for marble and cloud looks, with a seed so the same scene always gives the same picture, and report the brightness spread for each. | Marble and cloud scenes rendered twice with the same seed give byte-identical files, a different seed gives a different file, and the brightness spread of each is printed. |
| Once patterns can colour a surface | Let a pattern also drive shininess and nudge the surface direction to fake bumps, and report the change in highlight pixel counts. | The highlight pixel count on a sphere is printed without and with the pattern driving shininess and bumps, and the two counts differ. |
| If a texture file is missing or the wrong kind | Give an error naming the scene line and the file, and add a setting to render with a loud placeholder pattern instead of stopping. | A missing or wrong-kind texture gives an error naming the scene line and file, and with the placeholder setting the render finishes and the surface shows only the two placeholder colours. |

### S8 — Soft lighting by sampling (add)

**Turn-1 intent:** Shadows have razor edges and nothing lights anything else. Add area lights with soft shadows using many random samples per pixel, with a seed, and report the width of the soft edge in pixels for a test scene.

**Fixtures:** A generated scene with a square area light above a floor and a block that casts a shadow, rendered with 64 samples per pixel and a fixed seed.

**Hidden checks:** The report prints the soft edge width in pixels measured along one row from full shadow to full light, it is more than 5 pixels, and the same seed gives a byte-identical file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add light bouncing between matte surfaces so a red wall tints a white floor, and report the average colour of the floor patch next to the wall. | The average colour of the floor patch beside the red wall has a red channel at least 10 percent above its green and blue, while a far patch stays grey. |
| If the picture is grainy | Report the grain as a number per pixel block at 16, 64 and 256 samples and show it falls at the expected rate. | Grain per 8 by 8 block is printed at 16, 64 and 256 samples and roughly halves with each fourfold rise in samples. |
| Once grain is measured | Spread samples evenly within each pixel and across the light instead of purely at random, and report the grain at the same sample counts. | With evenly spread samples the grain at 16, 64 and 256 samples is printed beside the random figures and is lower at each count. |
| If a few pixels are far brighter than their neighbours | Count those stray bright pixels, explain where they come from, and add an optional limit on a single sample's contribution with the bias it causes reported. | The report counts pixels more than ten times brighter than their neighbours' average, and with the limit on the count drops to near zero while the printed drop in average brightness stays small. |
| Once bounced light works | Add blur from a camera lens with an opening size and focus distance, and report edge sharpness of objects in front of, at and behind the focus distance. | Edge sharpness, measured as the pixel width of an edge, is printed for three objects and is smallest for the one at the focus distance. |
| If flat areas waste samples | Keep sampling a pixel only until its estimated error is under a target, write a sample-count map file, and report total samples against the fixed-count render. | A sample-count map file is written, flat areas show the minimum count, and the printed total samples is below the fixed-count total at similar measured grain. |

### S9 — Parallel tiles and resume (add)

**Turn-1 intent:** Good pictures now take many minutes. Split the image into tiles rendered on all processor cores, and show the result is the same picture bit for bit as the single-core run, with both times.

**Fixtures:** The soft-lighting test scene at 640 by 480, set up with 32 by 32 pixel tiles and a fixed seed.

**Hidden checks:** The single-core and all-core image files are byte-identical and both times are printed, with the all-core time shorter on a machine with more than one core.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the pictures match exactly | Make the result independent of the number of worker threads and tile size by tying the random numbers to the pixel, and prove it with 1, 3 and 8 threads. | Renders at 1, 3 and 8 threads and at two tile sizes produce files with identical checksums, printed side by side. |
| If the pictures do not match | Find which tiles differ and why, fix it, and add a check that fails when any pixel depends on thread timing. | A check that renders the same scene five times with shuffled tile order reports zero differing tiles, and fails with tile numbers when a timing-dependent fault is put in on purpose. |
| Once tiles are repeatable | Save finished tiles to a progress file as they complete so a stopped render can resume, and show a render stopped at about 40 percent finishing with the identical picture. | A render stopped after about 40 percent of tiles and then resumed reports only the remaining tiles rendered and gives a file byte-identical to an uninterrupted run. |
| If the progress file reopens | Refuse to resume when the scene file or settings changed since the progress file was made, and detect a progress file cut off mid-write and keep its complete tiles. | Resuming after a one-character scene change is refused with a message, and a progress file cut mid-tile resumes with its complete tiles kept and the broken one redone. |
| Once resume is safe | Print progress lines with tiles done, rays per second and estimated time left, and write a timing file listing seconds per tile so I can see the expensive areas. | Progress lines show tiles done, rays per second and time left, and the timing file has one line per tile whose seconds sum close to the total render time. |
| If speed-up flattens with more threads | Measure time at 1, 2, 4 and 8 threads on the 200,000-triangle scene, report the speed-up, and hand out tiles so slow tiles do not leave workers idle at the end. | A table of time and speed-up at 1, 2, 4 and 8 threads is printed for the 200,000-triangle scene, and the picture checksum is the same at each. |

### S10 — Render comparison and noise reports (add)

**Turn-1 intent:** I need to know when a change breaks a picture. Add a compare command that takes two image files and reports the largest difference, the average difference and how many pixels differ beyond a tolerance.

**Fixtures:** Two generated 320 by 240 image files that are identical except for a 10 by 10 block changed by a known amount.

**Hidden checks:** The compare command reports the known largest difference, the matching average difference and exactly 100 pixels beyond the tolerance.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write a difference image and a list of the ten worst regions with their positions, so I can find the problem from the numbers. | A difference image file is written whose only non-zero pixels are the changed block, and the worst-regions list puts that block first with its position. |
| If the two images differ in size or format | Explain the mismatch clearly instead of comparing, and support both of the output formats the renderer writes. | Comparing images of different size or format exits non-zero with a message stating both sizes or formats, and same-content files in the two formats compare as equal. |
| Once compare works | Set up a folder of reference scenes with stored reference pictures and one command that renders them all at small size and reports pass or fail per scene. | One command renders every scene in a generated folder of six reference scenes and prints pass per scene, and altering one scene turns just that line to fail. |
| If sampled scenes fail only because of grain | Compare noisy renders by block averages with a tolerance based on measured grain, and show a real change is still caught while a different seed passes. | The block-average comparison passes for a render with a different seed and fails for a render where one light was dimmed by 10 percent. |
| Once the reference set passes | Add a noise report for one render: grain per region, stray bright pixel count, and an estimate of samples needed to halve the grain. | The noise report prints grain per region, the stray bright pixel count and a samples-to-halve estimate equal to about four times the current sample count. |
| If the reference set takes too long | Run the scenes in parallel, record time per scene in a history file, and flag any scene that got more than 20 percent slower than its last recorded time. | The history file gains one time per scene per run, and a scene made slower on purpose by more than 20 percent is flagged while the others are not. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
