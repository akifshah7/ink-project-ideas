# software-3d-rasteriser — Software 3D rasteriser

## Persona

Graphics engineer who wants each change proven on realistic meshes, with the pixel counts and checksums written out in the reply.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C++ executable called `raster` with a CTest smoke test; the smoke check fills one triangle into an 8 by 8 picture in memory and prints its filled pixel count. Use only the C++ standard library, with no outside packages and no network. Generated meshes, textures and rendered frames go in `scratch/`, which is not kept in the repository, and the small regression scenes with their stored reference pictures live in `regress/`.

## Product thinking

I am a graphics engineer and I want a complete triangle-drawing pipeline of my own that turns meshes into image files with no graphics hardware involved. The difficulty is in the exact rules: which pixels on a shared edge belong to which triangle, depth values that fight each other, triangles that cross behind the camera, and texture values that swim unless they are corrected for perspective. I check everything from pixel counts, checksums and stored reference images. The product needs line and triangle drawing, a depth buffer, a camera, clipping, lighting, texturing, replaceable per-corner and per-pixel shading steps, shadow maps, mesh and scene loading, and frame statistics with regression images.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Lines and triangles** (add) | I want a software 3D rasteriser in C++ called raster, a complete triangle-drawing pipeline that turns meshes into image files with no graphics hardware involved. To begin, I want to draw lines and filled triangles into a picture in memory and save it as a plain uncompressed image file. Draw a test pattern at 800 by 600 and report how many pixels each shape filled. | The saved image file is 800 by 600, and the printed pixel count for each triangle is within 1 percent of its worked-out area and for each line equals its longer axis length plus one. | A generated test pattern of 12 lines and 8 filled triangles with known corner positions on an 800 by 600 picture. | See S1 | None new |
| 2 | **Depth buffer** (add) | Triangles currently overwrite each other in drawing order. Add a depth value per pixel so nearer surfaces win, and show two crossing triangles produce the same picture whichever is drawn first. | The pictures from both drawing orders are byte-identical, and each colour's pixel count matches the worked-out split along the crossing line. | Two generated crossing triangles of different colours that pass through each other along a known line, at 800 by 600. | See S2 | None new |
| 3 | **Camera, transforms and clipping** (add) | I want to work in real 3D coordinates. Add move, turn and scale for objects, a camera with position, target and field of view, and perspective projection, and cut triangles against the near plane and the other view limits properly so that ones crossing behind the camera do not turn into garbage. Draw a cube and report where its eight corners land on screen, then show a floor plane running under the camera draws with the right pixel count. | The printed screen positions of the eight cube corners match hand-worked values within half a pixel, the floor's filled pixel count matches the count worked out from the horizon row within 1 percent, and no pixel above the horizon is touched. | A generated unit cube at the origin with a camera at a known position looking at it with a 60 degree field of view, plus a generated floor plane of two large triangles that extends from behind the camera to the far distance. | See S3 | None new |
| 4 | **Lighting and texture mapping** (add) | Everything is still flat-coloured. Add lights with matte and shiny surface response, worked out per corner first, and pictures on surfaces: texture positions per corner and image lookups per pixel. Report the brightest and darkest pixel on a lit ball, and show a tilted wall samples the right pixels of a generated checked texture at ten probe points. | The report prints the brightest and darkest pixel on the ball, with the brightest on the side facing the light and the darkest equal to the ambient level, and for all ten probe points the printed texture pixel that was read equals the expected one. | A generated ball of 2,000 triangles with one white light above and to the right of the camera, plus a generated 64 by 64 checked texture with 8 pixel squares and a tilted wall with ten probe points at known texture positions. | See S4 | None new |
| 5 | **Splitting the drawing path into clear stages** (refactor) | The path from a triangle to pixels has grown into one long tangle: moving corners, cutting, filling, depth testing, lighting and texture lookups are woven through each other, with near-copies for per-corner and per-pixel lighting. Tidy it into separate stages with a clear hand-over between them (corners, cutting, set-up, filling, pixel colour, write) so that the next thing I want, swapping in my own shading steps, means replacing one stage instead of editing the core. Behaviour must not change: the whole test suite passes and every saved scene gives the identical image. Bring the notes on how the program is organised up to date. | All 40 saved scenes give byte-identical colour and depth images before and after, the full test suite passes, and the organisation notes name each stage, what it receives and what it hands on. | A generated set of 40 saved scenes covering lines, the 360-triangle fan, crossing triangles, see-through layers, cut floors, every light kind and every texture mode, each with the checksums of its colour and depth images recorded before the tidy-up. | See S5 | None new |
| 6 | **Programmable shading stages** (add) | I am tired of changing the core for every new look. Let me supply my own per-corner step and per-pixel step as small pieces that the pipeline calls, with my own values carried between them, and redo the lit textured ball this way with identical pixels. | The two image files are byte-identical, and a test confirms the carried values reach the per-pixel step. | The lit textured ball scene from earlier sessions, drawn once by the built-in path and once through user-supplied per-corner and per-pixel steps. | See S6 | None new |
| 7 | **Hardening the drawing rules** (reliability) | Time for a hardening round on everything drawn so far. Go looking for faults yourself, starting with the exact rules: throw large numbers of seeded random triangle sets at the fill rule, including slivers, zero-area triangles, corners exactly on pixel centres and enormous coordinates, and check that neighbours never both fill or both skip a pixel and that nothing is ever written outside the picture. Fix what you find, each with a test that would have caught it, and tell me what you found. | Across the 2,000 tilings the hit-count buffer shows zero pixels hit twice or missed, the guard rows are untouched in every case, no run crashes or hangs, and the reply lists each fault found with the name of its new test. | Generated seeded sets: 2,000 random tilings of the whole picture by triangles in which each pixel should be hit exactly once, 10,000 sliver and zero-area triangles, and triangles with coordinates up to a billion, all drawn into a picture with guard rows around it. | See S7 | None new |
| 8 | **Shadow maps** (add) | Nothing casts a shadow yet. Draw the scene's depth from the light's point of view and use it to shadow the main picture, then report shadowed pixel counts for a ball over a floor. | The report prints the shadowed floor pixel count, within 5 percent of the ellipse area the ball's size and light angle predict, and the shadowed pixels are darker than lit floor. | A generated ball floating over a large floor with one sun light at a 45 degree angle and a 1024 by 1024 shadow map. | See S8 | None new |
| 9 | **Scene files, frame statistics and regression images** (add) | I want to stop building scenes in code, and I need to know when a change breaks the picture. Read triangle meshes from a plain-text mesh file and describe whole scenes, with objects, materials, lights and camera, in a text scene file, then render a generated scene of 20 objects from files alone. Print statistics for the frame, such as triangles in, cut, skipped and drawn, pixels shaded, pixels rejected by depth and time in each stage, and save them to a file. | The loader reports 20 objects and their triangle totals, the picture matches the same scene built in code byte for byte, and a statistics file is written in which triangles in equals cut plus skipped plus drawn whole, alongside pixels shaded and rejected and time per stage. | A generated set of five plain-text mesh files and one scene file placing 20 objects with four materials, two lights and a camera, rendered at 800 by 600 with statistics on. | See S9 | None new |
| 10 | **Speed pass on a million-triangle scene** (optimise) | Large scenes have become slow. Measure first: generate a scene of a million triangles spread over 5,000 scattered objects at 1920 by 1080, render it with frame statistics on, and tell me where the time goes stage by stage, loading included. Then make the slowest stage faster and report the before and after times with the picture unchanged. | The reply gives time per stage before the change, names the slowest stage and what was done to it, and shows the before and after frame times with an identical picture checksum. | A generated scene of 5,000 scattered objects totalling a million triangles with textures, two lights and a shadow map, rendered at 1920 by 1080, with the checksum of its picture recorded before any change. | See S10 | None new |

## Session plans

### S1 — Lines and triangles (add)

**Turn-1 intent:** I want a software 3D rasteriser in C++ called raster, a complete triangle-drawing pipeline that turns meshes into image files with no graphics hardware involved. To begin, I want to draw lines and filled triangles into a picture in memory and save it as a plain uncompressed image file. Draw a test pattern at 800 by 600 and report how many pixels each shape filled.

**Fixtures:** A generated test pattern of 12 lines and 8 filled triangles with known corner positions on an 800 by 600 picture.

**Hidden checks:** The saved image file is 800 by 600, and the printed pixel count for each triangle is within 1 percent of its worked-out area and for each line equals its longer axis length plus one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Apply a strict rule for pixels on a shared edge so two triangles side by side never both fill or both skip a pixel, and prove it on a fan of 360 thin triangles by counting each pixel's hits. | A hit-count buffer for a full fan of 360 thin triangles shows every pixel inside the fan hit exactly once, with zero pixels hit twice or missed. |
| Should thin or tiny triangles lose pixels | Use sub-pixel precise corner positions and report coverage for 1,000 random small triangles against an exact area sum. | For 1,000 seeded random small triangles the total filled pixel count is within 1 percent of the exact summed area. |
| With the fill rules holding on the fan | Blend colours across a triangle from its three corners and print the colour at the centre and at each edge midpoint against hand-worked values. | The printed colour at the centre and at the three edge midpoints of a red, green and blue cornered triangle matches the hand-worked blends within one colour step. |
| Where lines at steep and shallow slopes differ | Make lines in all eight directions step consistently and draw the same pixels from either end, with a test over 500 random lines. | A test over 500 seeded random lines reports zero lines whose pixel set differs when drawn from the other end. |
| Now that lines and triangles are right | Add smoothed edges by sampling each pixel at several points and resolving to one colour, and report partly covered pixel counts at 1, 4 and 16 samples. | The count of partly covered pixels on a test triangle is printed at 1, 4 and 16 samples, zero at 1 sample and growing with more. |
| For shapes that hang off the picture edge | Cut drawing to the picture bounds and to an optional rectangle I set, with no writes outside, checked by guard rows around the picture memory. | Shapes drawn half outside the picture and outside a set rectangle leave every guard-row value unchanged and no pixel written outside the rectangle. |

### S2 — Depth buffer (add)

**Turn-1 intent:** Triangles currently overwrite each other in drawing order. Add a depth value per pixel so nearer surfaces win, and show two crossing triangles produce the same picture whichever is drawn first.

**Fixtures:** Two generated crossing triangles of different colours that pass through each other along a known line, at 800 by 600.

**Hidden checks:** The pictures from both drawing orders are byte-identical, and each colour's pixel count matches the worked-out split along the crossing line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the same picture in both drawing orders | Save the depth values as their own image file with the near and far range reported, so I can check them by numbers. | A depth image file is written, and the printed nearest and farthest depth values match the known depths of the test triangles. |
| Whenever surfaces at nearly the same depth flip in a striped pattern | Report how many pixels flip between two almost touching sheets, and add a depth offset setting that settles it. | The count of pixels that flip between two nearly touching sheets is printed as non-zero without the offset and zero with it. |
| As soon as depth works | Let me choose the test, such as nearer, nearer-or-equal or always, and turn depth writing off, each shown on a three-layer test. | A three-layer test prints the winning layer at a probe pixel for each depth test choice and with depth writing off, each matching the expected layer. |
| In case depth across a tilted triangle is uneven | Interpolate depth correctly for perspective and compare sampled values against exact values along a tilted plane at 20 points. | Depth sampled at 20 points along a tilted plane is printed beside the exact values with the largest error under one part in 10,000. |
| Having made the depth test selectable | Add see-through triangles blended over what is behind them, sorted back to front, and report the blended colour for three stacked layers against the worked answer. | The blended colour of three stacked see-through layers at a probe pixel matches the hand-worked value within one colour step, whatever order they were submitted in. |
| Should a full-screen stack of layers be slow | Draw 200 full-screen triangles front to back and back to front, and report pixels shaded versus pixels rejected and the time for each order. | For 200 full-screen triangles the report shows far more pixels rejected than shaded in front-to-back order, the reverse in back-to-front order, and a time for each. |

### S3 — Camera, transforms and clipping (add)

**Turn-1 intent:** I want to work in real 3D coordinates. Add move, turn and scale for objects, a camera with position, target and field of view, and perspective projection, and cut triangles against the near plane and the other view limits properly so that ones crossing behind the camera do not turn into garbage. Draw a cube and report where its eight corners land on screen, then show a floor plane running under the camera draws with the right pixel count.

**Fixtures:** A generated unit cube at the origin with a camera at a known position looking at it with a 60 degree field of view, plus a generated floor plane of two large triangles that extends from behind the camera to the far distance.

**Hidden checks:** The printed screen positions of the eight cube corners match hand-worked values within half a pixel, the floor's filled pixel count matches the count worked out from the horizon row within 1 percent, and no pixel above the horizon is touched.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Should the cube come out mirrored or upside down | State and document which way each axis points and the winding of front faces, and fix the picture to match. | A written axis and winding statement is matched by a test where a marker placed up and to the right of centre lands in the upper-right quarter of the picture. |
| After the corners land where expected | Skip triangles facing away from the camera, with a setting for which winding is the front, and report the triangles skipped on a 2,000-triangle ball. | The report shows about half of the 2,000 ball triangles skipped, and the picture is byte-identical to the one drawn with skipping off. |
| Assuming transforms chain correctly | Let objects have parents so a turning arm carries a hand and fingers, three levels deep, and print world positions against hand-worked numbers. | World positions of the arm, hand and fingertip after set turns are printed and match hand-worked numbers to four decimal places. |
| With the floor drawing correctly | Report how many triangles were kept whole, cut into pieces or thrown away, on a scene where the camera sits inside a 10,000-triangle room. | With the camera inside a generated 10,000-triangle room the report gives counts kept whole, cut and thrown away that sum to 10,000. |
| Where colours or depths jump at a cut edge | Carry all per-corner values through the cut exactly and compare pixel values across a cut edge with an uncut reference. | Colour and depth along a cut edge differ from an uncut reference render by at most one colour step and one part in 10,000 in depth. |
| When a corner lands exactly on the camera plane | Handle the divide-by-zero cases safely, and test with 10,000 random triangles around the camera with no bad numbers in the output. | A test of 10,000 seeded random triangles around the camera finishes with zero not-a-number or infinite values in the colour and depth buffers. |

### S4 — Lighting and texture mapping (add)

**Turn-1 intent:** Everything is still flat-coloured. Add lights with matte and shiny surface response, worked out per corner first, and pictures on surfaces: texture positions per corner and image lookups per pixel. Report the brightest and darkest pixel on a lit ball, and show a tilted wall samples the right pixels of a generated checked texture at ten probe points.

**Fixtures:** A generated ball of 2,000 triangles with one white light above and to the right of the camera, plus a generated 64 by 64 checked texture with 8 pixel squares and a tilted wall with ten probe points at known texture positions.

**Hidden checks:** The report prints the brightest and darkest pixel on the ball, with the brightest on the side facing the light and the darkest equal to the ambient level, and for all ten probe points the printed texture pixel that was read equals the expected one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Work lighting out per pixel as well, and compare highlight size and peak brightness between the per-corner and per-pixel methods on a coarse ball. | On a coarse 80-triangle ball the highlight pixel count and peak brightness are printed for both methods, and the per-pixel peak is higher. |
| In case straight texture lines bend on the tilted wall | Correct the interpolation for perspective and report the probe error before and after. | The probe error in texture pixels is printed before and after the correction and falls to under half a texture pixel. |
| Now that per-pixel lighting works | Add point lights with distance fall-off, a sun light and a spotlight, up to 16 at once, with the lit pixel counts for each kind. | A scene with 16 lights renders, and lit pixel counts are printed for point, sun and spot lights, with the spot count matching its cone's footprint within 5 percent. |
| With the probe points reading the right texture pixels | Add smooth blending between texture pixels and repeat, mirror and clamp at the edges, each with sampled values. | Sampled values midway between a black and a white texture pixel print as mid grey, and lookups at positions outside 0 to 1 return the hand-worked values for each edge mode. |
| Following correct lookups at the edges | Build a chain of half-size copies of each texture and choose the level by how fast the texture position changes across the screen, and report the level picked along a receding floor. | The chain for a 256 by 256 texture has nine levels, and the level picked along a receding floor is printed per row and never decreases with distance. |
| Whenever loading a texture fails | Read textures from the image formats this program writes, with a clear error for a missing or damaged file and a placeholder pattern in its place. | A texture written by the program loads back with identical pixels, and a missing or cut-short file gives a clear error and renders the placeholder's two colours. |

### S5 — Splitting the drawing path into clear stages (refactor)

**Turn-1 intent:** The path from a triangle to pixels has grown into one long tangle: moving corners, cutting, filling, depth testing, lighting and texture lookups are woven through each other, with near-copies for per-corner and per-pixel lighting. Tidy it into separate stages with a clear hand-over between them (corners, cutting, set-up, filling, pixel colour, write) so that the next thing I want, swapping in my own shading steps, means replacing one stage instead of editing the core. Behaviour must not change: the whole test suite passes and every saved scene gives the identical image. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated set of 40 saved scenes covering lines, the 360-triangle fan, crossing triangles, see-through layers, cut floors, every light kind and every texture mode, each with the checksums of its colour and depth images recorded before the tidy-up.

**Hidden checks:** All 40 saved scenes give byte-identical colour and depth images before and after, the full test suite passes, and the organisation notes name each stage, what it receives and what it hands on.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved scenes match exactly | Colour, depth, surface direction and texture position are each carried across a triangle by their own copy of nearly the same code. Replace the copies with one general way to carry any number of per-corner values across a triangle with the perspective correction built in. | The 40 checksums are unchanged, a test carries a made-up fifth value across a tilted triangle and matches exact values at 20 points within one part in 10,000, and the reply shows the copies that were removed. |
| With the stages separated | The colour picture, the depth values, the hit counts and the guard rows are each set up, cleared and saved by separate code. Give me one frame type with named layers, one way to clear and one way to save any layer as an image file. | Depth and colour image files for the 40 scenes are byte-identical before and after, the guard-row tests pass unchanged, and a new layer is added in a test with one declaration. |
| Next, for the switches scattered through the code | The depth test choice, face skipping, shading method, texture edge mode and cut rectangle are set through switches in several places. Gather them into one drawing-state record that is passed in explicitly and can be printed, so two draws in one frame can never leak settings into each other. | A command prints the full drawing state for a scene, a test draws two objects with opposite settings in both orders and gets the same picture, and the 40 checksums are unchanged. |
| Where lines and triangles repeat each other's code | Lines have their own cutting, depth testing and bounds checks that duplicate the triangle ones. Make both go through the same cutting and per-pixel write stages. | The 500 random-line test and the 3D wire-outline numbers are identical before and after, and the reply lists the duplicated functions that are gone. |
| Should vector and matrix helpers still be defined in more than one place | Move all vector and matrix work into one small maths module that follows the written axis and winding statement, with its own tests, and remove the private copies elsewhere. | Tests for the maths module check products, inverses and projections against hand-worked numbers, the eight cube corner positions print exactly as before, and a search shown in the reply finds no other definitions. |
| Before moving on, provided the pictures are unchanged throughout | Tidy the tests too: many build the same scenes by hand. Give them shared scene builders and one helper that draws and compares with a stored checksum, drop tests that duplicate each other, and report the test count and suite time before and after. | The reply lists test counts and suite time before and after, each removed test is named beside the test that covers the same thing, and the full suite passes. |

### S6 — Programmable shading stages (add)

**Turn-1 intent:** I am tired of changing the core for every new look. Let me supply my own per-corner step and per-pixel step as small pieces that the pipeline calls, with my own values carried between them, and redo the lit textured ball this way with identical pixels.

**Fixtures:** The lit textured ball scene from earlier sessions, drawn once by the built-in path and once through user-supplied per-corner and per-pixel steps.

**Hidden checks:** The two image files are byte-identical, and a test confirms the carried values reach the per-pixel step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical pixels through the user-supplied steps | Add three more looks as separate pieces: banded cartoon shading, a formula-driven stripe pattern, and a view that shows surface directions as colours. | Three image files are written, the cartoon one has at most four distinct brightness levels on the ball, the stripe one has two colours, and the direction view at the ball's centre pixel shows the facing-camera colour. |
| Should carrying extra values slow things down | Report time per frame with 2, 8 and 16 carried values and remove waste for values a look does not use. | Time per frame is printed for 2, 8 and 16 carried values, and a look using 2 of 16 declared values runs within 10 percent of the 2-value time. |
| Now that looks are swappable | Let a per-pixel step throw a pixel away, and show a dissolve effect with the kept pixel count for five threshold values. | The kept pixel count is printed for five threshold values and falls steadily from all of the ball's pixels to none. |
| For per-pixel steps that need neighbour information | Give the per-pixel step the rate of change of any carried value across the screen, and use it for the texture level choice instead of the built-in path. | The texture level chosen through the per-pixel rate of change matches the built-in choice at every row of the receding floor. |
| As soon as pixel throw-away works | Add a second pass over the finished frame for full-picture effects, with a blur and an edge outline as examples, and report measured edge pixel counts. | The blur pass lowers the largest neighbour difference in the frame, and the outline pass reports an edge pixel count close to the ball's outline length. |
| When a look reads a value the per-corner step never set | Catch the mismatch when the look is set up and name the missing value instead of drawing garbage. | Setting up a look that reads an unset value fails before any drawing with a message naming that value. |

### S7 — Hardening the drawing rules (reliability)

**Turn-1 intent:** Time for a hardening round on everything drawn so far. Go looking for faults yourself, starting with the exact rules: throw large numbers of seeded random triangle sets at the fill rule, including slivers, zero-area triangles, corners exactly on pixel centres and enormous coordinates, and check that neighbours never both fill or both skip a pixel and that nothing is ever written outside the picture. Fix what you find, each with a test that would have caught it, and tell me what you found.

**Fixtures:** Generated seeded sets: 2,000 random tilings of the whole picture by triangles in which each pixel should be hit exactly once, 10,000 sliver and zero-area triangles, and triangles with coordinates up to a billion, all drawn into a picture with guard rows around it.

**Hidden checks:** Across the 2,000 tilings the hit-count buffer shows zero pixels hit twice or missed, the guard rows are untouched in every case, no run crashes or hangs, and the reply lists each fault found with the name of its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the tilings come back with every pixel hit once | Write a slow reference filler that uses only exact whole-number arithmetic on sub-pixel positions, kept separate from the real one, and compare the two on 50,000 seeded random triangles for coverage, depth and blended colour. Fix every disagreement. | The comparison over 50,000 seeded triangles reports zero coverage differences, depth within one part in 10,000 and colour within one step, and prints the seed of any triangle that fails. |
| With filling agreeing with the reference | Do the same for cutting: for 5,000 seeded random triangles crossing the camera plane and the view edges, compare the drawn picture with one made the slow way by testing each pixel centre directly against the uncut triangle in 3D. | The cut pictures and the per-pixel-centre pictures for 5,000 seeded triangles differ in zero pixels, and colour and depth agree within one step and one part in 10,000. |
| For numbers that make no sense | Try positions that are not numbers or infinite, zero scale, a field of view of 0 or 180 degrees, a near limit beyond the far one and picture sizes of zero or billions of pixels. Each must give a clear message or a safe result, and no buffer may ever hold a value that is not a real number. | A test over 30 generated nonsense cases reports zero non-finite values in the colour and depth buffers, each refused case names the value at fault, and an oversized picture is refused before any memory is taken. |
| Whenever a texture file is damaged | Go through every way a texture file can be wrong: cut short at each possible point, a size that does not match the data, a zero size, a claimed size of billions, stray bytes at the end. Each gives a clear message and the placeholder, never a crash or a read past the data. | A generated folder of 50 damaged texture files each produces a message naming the file and the fault, every render finishes with the placeholder colours, and none crashes. |
| Should a user-supplied shading step misbehave | Feed the drawing path shading steps that return values that are not numbers, throw away every pixel, declare no carried values or more than the limit, or write outside their own values. The frame must stay sound and the report must say which step was at fault. | Tests with five misbehaving steps each finish with no non-finite pixel in the frame and guard values around the carried-value storage unchanged, and each prints a message naming the step. |
| Before moving on, provided saving is the last area untested | Look at saving: a missing folder, a path that is a folder, a write stopped halfway. An earlier good image must never be replaced by half a file, so write under a temporary name and swap it in when complete. Then add a seeded random scene tester that can replay any failure from its seed, and run 5,000 scenes. | Three failed-save tests each exit non-zero with the earlier image byte-identical afterwards, and the random tester reports 5,000 seeded scenes drawn with zero crashes and zero non-finite pixels. |

### S8 — Shadow maps (add)

**Turn-1 intent:** Nothing casts a shadow yet. Draw the scene's depth from the light's point of view and use it to shadow the main picture, then report shadowed pixel counts for a ball over a floor.

**Fixtures:** A generated ball floating over a large floor with one sun light at a 45 degree angle and a 1024 by 1024 shadow map.

**Hidden checks:** The report prints the shadowed floor pixel count, within 5 percent of the ellipse area the ball's size and light angle predict, and the shadowed pixels are darker than lit floor.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| In case lit surfaces show striped self-shadowing | Add a depth offset that depends on surface slope and report wrongly shadowed pixels on a fully lit tilted plane before and after. | The count of wrongly shadowed pixels on a fully lit tilted plane is printed as non-zero before the slope offset and zero after. |
| Where the shadow has detached from the base of the object | Tune the offset and add back-face drawing into the shadow map as an option, with the gap measured in pixels. | The gap between the base of a box and the start of its shadow is printed in pixels and is 1 pixel or less after tuning or with back-face drawing on. |
| With shadows sitting right | Soften the edges by averaging several nearby lookups and report the edge width in pixels at three settings. | The shadow edge width in pixels is printed at three settings and grows with the number of lookups averaged. |
| Should the sun light cover a large scene poorly | Fit the shadow map tightly around what the camera can see and report shadow map pixels per screen pixel before and after. | Shadow map pixels per screen pixel is printed before and after fitting and rises by at least a factor of four on a large generated scene. |
| Now that sun shadows are sharp enough | Add spotlight shadows with perspective and a shadow for two lights at once, with pixel counts for areas shadowed from one, the other and both. | Pixel counts are printed for areas shadowed from light one only, light two only and both, and the three plus lit pixels sum to the floor's pixel count. |
| Whenever the shadow edge crawls between two nearly identical camera positions | Snap the shadow map to whole map-pixel steps and report how many shadow edge pixels change between two nearly identical camera positions. | The count of shadow edge pixels that change between two nearly identical camera positions is printed and drops to near zero with snapping. |

### S9 — Scene files, frame statistics and regression images (add)

**Turn-1 intent:** I want to stop building scenes in code, and I need to know when a change breaks the picture. Read triangle meshes from a plain-text mesh file and describe whole scenes, with objects, materials, lights and camera, in a text scene file, then render a generated scene of 20 objects from files alone. Print statistics for the frame, such as triangles in, cut, skipped and drawn, pixels shaded, pixels rejected by depth and time in each stage, and save them to a file.

**Fixtures:** A generated set of five plain-text mesh files and one scene file placing 20 objects with four materials, two lights and a camera, rendered at 800 by 600 with statistics on.

**Hidden checks:** The loader reports 20 objects and their triangle totals, the picture matches the same scene built in code byte for byte, and a statistics file is written in which triangles in equals cut plus skipped plus drawn whole, alongside pixels shaded and rejected and time per stage.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Handle mesh files with four-sided faces, missing texture positions, missing directions and negative indices, and report counts of each case. | A generated mesh with four-sided faces, missing texture positions, missing directions and negative indices loads, and the printed count of each case matches the generator's. |
| When a scene or mesh file has a mistake | Report the file, the line, what was found and what was expected, for eight different mistakes. | Eight generated broken files each give a message with the right file, line, found text and expected item, checked by a test. |
| Given files that load reliably | Let the scene file place the same mesh many times and include other scene files, with a self-including file caught and explained. | A scene placing one mesh 50 times and including a second scene file renders, and a self-including file fails with the chain of files in the message. |
| With statistics saved for the frame | Add a compare command for two image files reporting the largest and average difference and the count of differing pixels, plus a difference image. | Comparing two generated images that differ in a known 5 by 5 block reports 25 differing pixels and the known largest difference, and writes a difference image that is non-zero only there. |
| Following a compare command that finds the known block | Set up a folder of test scenes with stored reference pictures and one command that renders all of them and reports pass or fail with the worst pixel position for failures. | One command renders a generated folder of eight scenes and prints pass for each, and a changed scene prints fail with the position of its worst pixel. |
| Unless every scene must match to the last bit | Allow a per-scene tolerance, but keep exact matching for the fill-rule and depth tests, and show a one-pixel shift is still caught. | A scene with a tolerance passes after a one-step colour change, the fill-rule and depth tests still demand exact matches, and a one-pixel shift fails in both kinds. |

### S10 — Speed pass on a million-triangle scene (optimise)

**Turn-1 intent:** Large scenes have become slow. Measure first: generate a scene of a million triangles spread over 5,000 scattered objects at 1920 by 1080, render it with frame statistics on, and tell me where the time goes stage by stage, loading included. Then make the slowest stage faster and report the before and after times with the picture unchanged.

**Fixtures:** A generated scene of 5,000 scattered objects totalling a million triangles with textures, two lights and a shadow map, rendered at 1920 by 1080, with the checksum of its picture recorded before any change.

**Hidden checks:** The reply gives time per stage before the change, names the slowest stage and what was done to it, and shows the before and after frame times with an identical picture checksum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before and after numbers are in | Skip whole objects whose bounding box lies outside the view before any of their triangles are touched, and report objects skipped and the time saved on the same scene. | The report counts objects skipped out of 5,000, the frame time before and after is printed, and the picture is byte-identical to the one with skipping off. |
| Now that off-screen objects cost nothing | Split the frame into tiles drawn on several processor cores with the picture identical to the single-core result, and report times at 1, 2, 4 and 8 threads. | Times at 1, 2, 4 and 8 threads are printed for the million-triangle scene, and the picture checksum is the same at every thread count and equal to the recorded one. |
| Should loading take longer than drawing | Measure load time for the mesh files, merge identical corners when loading so shared corners are processed once, and add a compact saved form of a loaded mesh that reopens much faster and is rebuilt when the text file changes. | Corner counts before and after merging are printed, load time is printed for the text and compact forms with the compact one at least five times faster, touching a text file causes a rebuild, and the picture checksum is unchanged. |
| With loading out of the way | Look at the filling loop itself: report pixels filled per second, then reject whole blocks of pixels hidden behind nearer surfaces with a coarse depth check and step values along a row by adding instead of recomputing. | Pixels filled per second and pixels rejected by block are printed before and after, the fill rate rises, and both the colour and depth image checksums are unchanged. |
| For memory as well as time | Report peak memory for the million-triangle frame, say what takes the most, and shrink it, for example by not keeping per-corner values a look never reads and by sharing one mesh between its placed copies. | Peak memory before and after is printed with the largest users named, the after figure is lower, and the picture checksum is unchanged. |
| Before calling it done, provided the checksums still match | Keep the gains from slipping away: record time per stage for each regression scene in a history file and flag any scene that got more than 15 percent slower than its last recorded run. | The history file gains a time per scene on each run, and a scene slowed by more than 15 percent on purpose is flagged while the others are not. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
