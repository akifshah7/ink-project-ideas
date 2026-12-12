# software-3d-rasteriser — Software 3D rasteriser

## Persona

Graphics engineer who tests each change on realistic meshes and reports what happened.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am a graphics engineer and I want a complete triangle-drawing pipeline of my own that turns meshes into image files with no graphics hardware involved. The difficulty is in the exact rules: which pixels on a shared edge belong to which triangle, depth values that fight each other, triangles that cross behind the camera, and texture values that swim unless they are corrected for perspective. I check everything from pixel counts, checksums and stored reference images. The product needs line and triangle drawing, a depth buffer, a camera, clipping, lighting, texturing, replaceable per-corner and per-pixel shading steps, shadow maps, mesh and scene loading, and frame statistics with regression images.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Lines and triangles** (add) | I want to draw lines and filled triangles into a picture in memory and save it as a plain uncompressed image file. Draw a test pattern at 800 by 600 and report how many pixels each shape filled. | The saved image file is 800 by 600, and the printed pixel count for each triangle is within 1 percent of its worked-out area and for each line equals its longer axis length plus one. | A generated test pattern of 12 lines and 8 filled triangles with known corner positions on an 800 by 600 picture. | See S1 | None new |
| 2 | **Depth buffer** (add) | Triangles currently overwrite each other in drawing order. Add a depth value per pixel so nearer surfaces win, and show two crossing triangles produce the same picture whichever is drawn first. | The pictures from both drawing orders are byte-identical, and each colour's pixel count matches the worked-out split along the crossing line. | Two generated crossing triangles of different colours that pass through each other along a known line, at 800 by 600. | See S2 | None new |
| 3 | **Camera and transforms** (add) | I want to work in real 3D coordinates. Add move, turn and scale for objects, a camera with position, target and field of view, and perspective projection, then draw a cube and report where its eight corners land on screen. | The printed screen positions of the eight corners match hand-worked values within half a pixel. | A generated unit cube at the origin and a camera at a known position looking at it with a 60 degree field of view. | See S3 | None new |
| 4 | **Clipping** (add) | Triangles that cross behind the camera turn into garbage. Cut triangles against the near plane and the other view limits properly, and show a floor plane running under the camera draws with the right pixel count. | The floor's filled pixel count matches the count worked out from the horizon row within 1 percent, and no pixel above the horizon is touched. | A generated floor plane of two large triangles that extends from behind the camera to the far distance. | See S4 | None new |
| 5 | **Lighting and shading** (add) | Everything is still flat-coloured. Add lights with matte and shiny surface response, worked out per corner first, and report the brightest and darkest pixel on a lit ball. | The report prints the brightest and darkest pixel on the ball, with the brightest on the side facing the light and the darkest equal to the ambient level. | A generated ball of 2,000 triangles with one white light above and to the right of the camera. | See S5 | None new |
| 6 | **Texture mapping** (add) | I want pictures on surfaces. Add texture positions per corner and image lookups per pixel, generate a checked test texture, and show a tilted wall samples the right texture pixels at ten probe points. | For all ten probe points the printed texture pixel that was read equals the expected one. | A generated 64 by 64 checked texture with 8 pixel squares and a tilted wall with ten probe points at known texture positions. | See S6 | None new |
| 7 | **Programmable shading stages** (add) | I am tired of changing the core for every new look. Let me supply my own per-corner step and per-pixel step as small pieces that the pipeline calls, with my own values carried between them, and redo the lit textured ball this way with identical pixels. | The two image files are byte-identical, and a test confirms the carried values reach the per-pixel step. | The lit textured ball scene from earlier sessions, drawn once by the built-in path and once through user-supplied per-corner and per-pixel steps. | See S7 | None new |
| 8 | **Shadow maps** (add) | Nothing casts a shadow yet. Draw the scene's depth from the light's point of view and use it to shadow the main picture, then report shadowed pixel counts for a ball over a floor. | The report prints the shadowed floor pixel count, within 5 percent of the ellipse area the ball's size and light angle predict, and the shadowed pixels are darker than lit floor. | A generated ball floating over a large floor with one sun light at a 45 degree angle and a 1024 by 1024 shadow map. | See S8 | None new |
| 9 | **Mesh loading and scene files** (add) | I want to stop building scenes in code. Read triangle meshes from a plain-text mesh file and describe whole scenes, with objects, materials, lights and camera, in a text scene file, then render a generated scene of 20 objects from files alone. | The scene renders with no built-in scene code, the loader reports 20 objects and their triangle totals, and the picture matches the same scene built in code byte for byte. | A generated set of five plain-text mesh files and one scene file placing 20 objects with four materials, two lights and a camera. | See S9 | None new |
| 10 | **Frame statistics and regression images** (add) | I need to know when a change breaks or slows the pipeline. Print statistics for each frame, such as triangles in, cut, skipped and drawn, pixels shaded, pixels rejected by depth, and time in each stage, and save them to a file. | A statistics file is written with triangles in, cut, skipped and drawn, pixels shaded and rejected, and time per stage, and triangles in equals cut plus skipped plus drawn whole. | The 20-object generated scene from the previous session, rendered at 800 by 600 with statistics on. | See S10 | None new |

## Session plans

### S1 — Lines and triangles (add)

**Turn-1 intent:** I want to draw lines and filled triangles into a picture in memory and save it as a plain uncompressed image file. Draw a test pattern at 800 by 600 and report how many pixels each shape filled.

**Fixtures:** A generated test pattern of 12 lines and 8 filled triangles with known corner positions on an 800 by 600 picture.

**Hidden checks:** The saved image file is 800 by 600, and the printed pixel count for each triangle is within 1 percent of its worked-out area and for each line equals its longer axis length plus one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Apply a strict rule for pixels on a shared edge so two triangles side by side never both fill or both skip a pixel, and prove it on a fan of 360 thin triangles by counting each pixel's hits. | A hit-count buffer for a full fan of 360 thin triangles shows every pixel inside the fan hit exactly once, with zero pixels hit twice or missed. |
| If thin or tiny triangles lose pixels | Use sub-pixel precise corner positions and report coverage for 1,000 random small triangles against an exact area sum. | For 1,000 seeded random small triangles the total filled pixel count is within 1 percent of the exact summed area. |
| Once fill rules hold | Blend colours across a triangle from its three corners and print the colour at the centre and at each edge midpoint against hand-worked values. | The printed colour at the centre and at the three edge midpoints of a red, green and blue cornered triangle matches the hand-worked blends within one colour step. |
| If lines at steep and shallow slopes differ | Make lines in all eight directions step consistently and draw the same pixels from either end, with a test over 500 random lines. | A test over 500 seeded random lines reports zero lines whose pixel set differs when drawn from the other end. |
| Once lines and triangles are right | Add smoothed edges by sampling each pixel at several points and resolving to one colour, and report partly covered pixel counts at 1, 4 and 16 samples. | The count of partly covered pixels on a test triangle is printed at 1, 4 and 16 samples, zero at 1 sample and growing with more. |
| If shapes hang off the picture edge | Cut drawing to the picture bounds and to an optional rectangle I set, with no writes outside, checked by guard rows around the picture memory. | Shapes drawn half outside the picture and outside a set rectangle leave every guard-row value unchanged and no pixel written outside the rectangle. |

### S2 — Depth buffer (add)

**Turn-1 intent:** Triangles currently overwrite each other in drawing order. Add a depth value per pixel so nearer surfaces win, and show two crossing triangles produce the same picture whichever is drawn first.

**Fixtures:** Two generated crossing triangles of different colours that pass through each other along a known line, at 800 by 600.

**Hidden checks:** The pictures from both drawing orders are byte-identical, and each colour's pixel count matches the worked-out split along the crossing line.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the picture is the same in both orders | Save the depth values as their own image file with the near and far range reported, so I can check them by numbers. | A depth image file is written, and the printed nearest and farthest depth values match the known depths of the test triangles. |
| If surfaces at nearly the same depth flicker in a striped pattern | Report how many pixels flip between two almost touching sheets, and add a depth offset setting that settles it. | The count of pixels that flip between two nearly touching sheets is printed as non-zero without the offset and zero with it. |
| Once depth works | Let me choose the test, such as nearer, nearer-or-equal or always, and turn depth writing off, each shown on a three-layer test. | A three-layer test prints the winning layer at a probe pixel for each depth test choice and with depth writing off, each matching the expected layer. |
| If depth across a tilted triangle is uneven | Interpolate depth correctly for perspective and compare sampled values against exact values along a tilted plane at 20 points. | Depth sampled at 20 points along a tilted plane is printed beside the exact values with the largest error under one part in 10,000. |
| Once tests can be chosen | Add see-through triangles blended over what is behind them, sorted back to front, and report the blended colour for three stacked layers against the worked answer. | The blended colour of three stacked see-through layers at a probe pixel matches the hand-worked value within one colour step, whatever order they were submitted in. |
| If a full-screen stack of layers is slow | Draw 200 full-screen triangles front to back and back to front, and report pixels shaded versus pixels rejected and the time for each order. | For 200 full-screen triangles the report shows far more pixels rejected than shaded in front-to-back order, the reverse in back-to-front order, and a time for each. |

### S3 — Camera and transforms (add)

**Turn-1 intent:** I want to work in real 3D coordinates. Add move, turn and scale for objects, a camera with position, target and field of view, and perspective projection, then draw a cube and report where its eight corners land on screen.

**Fixtures:** A generated unit cube at the origin and a camera at a known position looking at it with a 60 degree field of view.

**Hidden checks:** The printed screen positions of the eight corners match hand-worked values within half a pixel.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the corners land where expected | Add a flat projection with no perspective and show the same cube's corners under both projections. | The eight corner positions are printed under both projections, and under the flat one the near and far faces land on the same pixels. |
| If the cube is mirrored or upside down | State and document which way each axis points and the winding of front faces, and fix the picture to match. | A written axis and winding statement is matched by a test where a marker placed up and to the right of centre lands in the upper-right quarter of the picture. |
| Once the camera is right | Skip triangles facing away from the camera, with a setting for which winding is the front, and report the triangles skipped on a 2,000-triangle ball. | The report shows about half of the 2,000 ball triangles skipped, and the picture is byte-identical to the one drawn with skipping off. |
| If transforms chain correctly | Let objects have parents so a turning arm carries a hand and fingers, three levels deep, and print world positions against hand-worked numbers. | World positions of the arm, hand and fingertip after set turns are printed and match hand-worked numbers to four decimal places. |
| Once nested objects work | Turn surface directions correctly under uneven scaling and show a squashed ball's directions are still square to its surface at 50 sample points. | At 50 sample points on a squashed ball the angle between the turned direction and the true surface direction is printed and stays under 0.01 degrees. |
| If I change the picture shape | Keep proportions correct at wide and tall picture sizes, and report the on-screen width and height of a unit ball at three shapes. | The on-screen width and height of a unit ball are printed for wide, square and tall pictures, and width equals height in pixels in all three. |

### S4 — Clipping (add)

**Turn-1 intent:** Triangles that cross behind the camera turn into garbage. Cut triangles against the near plane and the other view limits properly, and show a floor plane running under the camera draws with the right pixel count.

**Fixtures:** A generated floor plane of two large triangles that extends from behind the camera to the far distance.

**Hidden checks:** The floor's filled pixel count matches the count worked out from the horizon row within 1 percent, and no pixel above the horizon is touched.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the floor draws correctly | Report how many triangles were kept whole, cut into pieces or thrown away, on a scene where the camera sits inside a 10,000-triangle room. | With the camera inside a generated 10,000-triangle room the report gives counts kept whole, cut and thrown away that sum to 10,000. |
| If colours or depths jump at a cut edge | Carry all per-corner values through the cut exactly and compare pixel values across a cut edge with an uncut reference. | Colour and depth along a cut edge differ from an uncut reference render by at most one colour step and one part in 10,000 in depth. |
| Once cutting is right | Leave a guard band so triangles only slightly off screen are not cut but simply limited when filling, and report cut counts before and after. | The count of cut triangles is printed before and after the guard band and is lower after, with the picture unchanged. |
| If a corner lands exactly on the camera plane | Handle the divide-by-zero cases safely, and test with 10,000 random triangles around the camera with no bad numbers in the output. | A test of 10,000 seeded random triangles around the camera finishes with zero not-a-number or infinite values in the colour and depth buffers. |
| Once random triangles pass | Skip whole objects whose bounding box lies outside the view, and report objects skipped in a scene of 5,000 scattered objects. | In a generated scene of 5,000 scattered objects the report counts objects skipped, and the picture is byte-identical to the one with skipping off. |
| If lines are also drawn in 3D | Cut 3D lines against the view the same way and draw a wire outline of the room from inside it with the segment counts reported. | The wire outline of the room drawn from inside reports segments kept, cut and dropped that sum to the room's edge count. |

### S5 — Lighting and shading (add)

**Turn-1 intent:** Everything is still flat-coloured. Add lights with matte and shiny surface response, worked out per corner first, and report the brightest and darkest pixel on a lit ball.

**Fixtures:** A generated ball of 2,000 triangles with one white light above and to the right of the camera.

**Hidden checks:** The report prints the brightest and darkest pixel on the ball, with the brightest on the side facing the light and the darkest equal to the ambient level.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Work lighting out per pixel as well, and compare highlight size and peak brightness between the per-corner and per-pixel methods on a coarse ball. | On a coarse 80-triangle ball the highlight pixel count and peak brightness are printed for both methods, and the per-pixel peak is higher. |
| If highlights look stretched or shift under perspective | Interpolate directions and positions with perspective correction and renormalise per pixel, and report the highlight centre against the predicted spot. | The measured highlight centre on a tilted plane is printed beside the predicted spot and is within 2 pixels after the correction. |
| Once per-pixel lighting works | Add point lights with distance fall-off, a sun light and a spotlight, up to 16 at once, with the lit pixel counts for each kind. | A scene with 16 lights renders, and lit pixel counts are printed for point, sun and spot lights, with the spot count matching its cone's footprint within 5 percent. |
| If bright areas clip | Keep full-range colour in the frame, add exposure and a display curve when saving, and report clipped pixel counts before and after. | The clipped pixel count is printed before and after exposure, lower after, and stored frame values above 1.0 are shown to exist. |
| Once several lights work | Add flat shading by face as a third option and two-sided lighting for open surfaces, with pixel checks for each. | With flat shading every pixel inside one face has the same colour, and with two-sided lighting the back of an open sheet is lit instead of black. |
| If a mesh has no surface directions | Work them out from the faces, smoothing across edges under an angle I set, and report how many corners were split on a cube and on a ball. | The report shows 24 corners after splitting on a cube at a 30 degree limit and no splits on the ball. |

### S6 — Texture mapping (add)

**Turn-1 intent:** I want pictures on surfaces. Add texture positions per corner and image lookups per pixel, generate a checked test texture, and show a tilted wall samples the right texture pixels at ten probe points.

**Fixtures:** A generated 64 by 64 checked texture with 8 pixel squares and a tilted wall with ten probe points at known texture positions.

**Hidden checks:** For all ten probe points the printed texture pixel that was read equals the expected one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If straight texture lines bend on the tilted wall | Correct the interpolation for perspective and report the probe error before and after. | The probe error in texture pixels is printed before and after the correction and falls to under half a texture pixel. |
| If the opening check passes | Add smooth blending between texture pixels and repeat, mirror and clamp at the edges, each with sampled values. | Sampled values midway between a black and a white texture pixel print as mid grey, and lookups at positions outside 0 to 1 return the hand-worked values for each edge mode. |
| Once lookups are right | Build a chain of half-size copies of each texture and choose the level by how fast the texture position changes across the screen, and report the level picked along a receding floor. | The chain for a 256 by 256 texture has nine levels, and the level picked along a receding floor is printed per row and never decreases with distance. |
| If the far floor still shimmers in the numbers | Blend between two levels and report the pixel-to-pixel variation in the far rows for nearest, single level and blended levels. | Pixel-to-pixel variation in the far rows is printed for the three modes and is lowest for blended levels. |
| Once levels work | Add textures with a see-through channel, with a cut-out threshold mode for things like fences, and report covered pixel counts. | Covered pixel counts for a fence texture are printed in blend and cut-out modes, and in cut-out mode every pixel is fully drawn or untouched. |
| If loading a texture fails | Read textures from the image formats this program writes, with a clear error for a missing or damaged file and a placeholder pattern in its place. | A texture written by the program loads back with identical pixels, and a missing or cut-short file gives a clear error and renders the placeholder's two colours. |

### S7 — Programmable shading stages (add)

**Turn-1 intent:** I am tired of changing the core for every new look. Let me supply my own per-corner step and per-pixel step as small pieces that the pipeline calls, with my own values carried between them, and redo the lit textured ball this way with identical pixels.

**Fixtures:** The lit textured ball scene from earlier sessions, drawn once by the built-in path and once through user-supplied per-corner and per-pixel steps.

**Hidden checks:** The two image files are byte-identical, and a test confirms the carried values reach the per-pixel step.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the pixels are identical | Add three more looks as separate pieces: banded cartoon shading, a formula-driven stripe pattern, and a view that shows surface directions as colours. | Three image files are written, the cartoon one has at most four distinct brightness levels on the ball, the stripe one has two colours, and the direction view at the ball's centre pixel shows the facing-camera colour. |
| If carrying extra values slows things down | Report time per frame with 2, 8 and 16 carried values and remove waste for values a look does not use. | Time per frame is printed for 2, 8 and 16 carried values, and a look using 2 of 16 declared values runs within 10 percent of the 2-value time. |
| Once looks are swappable | Let a per-pixel step throw a pixel away, and show a dissolve effect with the kept pixel count for five threshold values. | The kept pixel count is printed for five threshold values and falls steadily from all of the ball's pixels to none. |
| If per-pixel steps need neighbour information | Give the per-pixel step the rate of change of any carried value across the screen, and use it for the texture level choice instead of the built-in path. | The texture level chosen through the per-pixel rate of change matches the built-in choice at every row of the receding floor. |
| Once pixel throw-away works | Add a second pass over the finished frame for full-picture effects, with a blur and an edge outline as examples, and report measured edge pixel counts. | The blur pass lowers the largest neighbour difference in the frame, and the outline pass reports an edge pixel count close to the ball's outline length. |
| If a look reads a value the per-corner step never set | Catch the mismatch when the look is set up and name the missing value instead of drawing garbage. | Setting up a look that reads an unset value fails before any drawing with a message naming that value. |

### S8 — Shadow maps (add)

**Turn-1 intent:** Nothing casts a shadow yet. Draw the scene's depth from the light's point of view and use it to shadow the main picture, then report shadowed pixel counts for a ball over a floor.

**Fixtures:** A generated ball floating over a large floor with one sun light at a 45 degree angle and a 1024 by 1024 shadow map.

**Hidden checks:** The report prints the shadowed floor pixel count, within 5 percent of the ellipse area the ball's size and light angle predict, and the shadowed pixels are darker than lit floor.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If lit surfaces show striped self-shadowing | Add a depth offset that depends on surface slope and report wrongly shadowed pixels on a fully lit tilted plane before and after. | The count of wrongly shadowed pixels on a fully lit tilted plane is printed as non-zero before the slope offset and zero after. |
| If the shadow has detached from the base of the object | Tune the offset and add back-face drawing into the shadow map as an option, with the gap measured in pixels. | The gap between the base of a box and the start of its shadow is printed in pixels and is 1 pixel or less after tuning or with back-face drawing on. |
| Once shadows sit right | Soften the edges by averaging several nearby lookups and report the edge width in pixels at three settings. | The shadow edge width in pixels is printed at three settings and grows with the number of lookups averaged. |
| If the sun light covers a large scene poorly | Fit the shadow map tightly around what the camera can see and report shadow map pixels per screen pixel before and after. | Shadow map pixels per screen pixel is printed before and after fitting and rises by at least a factor of four on a large generated scene. |
| Once sun shadows are sharp enough | Add spotlight shadows with perspective and a shadow for two lights at once, with pixel counts for areas shadowed from one, the other and both. | Pixel counts are printed for areas shadowed from light one only, light two only and both, and the three plus lit pixels sum to the floor's pixel count. |
| If the shadow edge crawls when the camera moves slightly | Snap the shadow map to whole map-pixel steps and report how many shadow edge pixels change between two nearly identical camera positions. | The count of shadow edge pixels that change between two nearly identical camera positions is printed and drops to near zero with snapping. |

### S9 — Mesh loading and scene files (add)

**Turn-1 intent:** I want to stop building scenes in code. Read triangle meshes from a plain-text mesh file and describe whole scenes, with objects, materials, lights and camera, in a text scene file, then render a generated scene of 20 objects from files alone.

**Fixtures:** A generated set of five plain-text mesh files and one scene file placing 20 objects with four materials, two lights and a camera.

**Hidden checks:** The scene renders with no built-in scene code, the loader reports 20 objects and their triangle totals, and the picture matches the same scene built in code byte for byte.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle mesh files with four-sided faces, missing texture positions, missing directions and negative indices, and report counts of each case. | A generated mesh with four-sided faces, missing texture positions, missing directions and negative indices loads, and the printed count of each case matches the generator's. |
| If a scene or mesh file has a mistake | Report the file, the line, what was found and what was expected, for eight different mistakes. | Eight generated broken files each give a message with the right file, line, found text and expected item, checked by a test. |
| Once files load reliably | Merge identical corners when loading so shared corners are processed once, and report corners before and after on a 100,000-triangle generated mesh. | For a 100,000-triangle generated mesh the corner count is printed before and after merging, drops from 300,000 to about 50,000, and the render is unchanged. |
| If loading the large mesh is slow | Report load time, and add a compact saved form of a loaded mesh that reopens much faster and is rebuilt when the text file changes. | Load time is printed for the text file and the compact form with the compact one at least five times faster, and touching the text file causes a rebuild. |
| Once large meshes load quickly | Let the scene file place the same mesh many times and include other scene files, with a self-including file caught and explained. | A scene placing one mesh 50 times and including a second scene file renders, and a self-including file fails with the chain of files in the message. |
| If the scene file reopens | Add a command to write the loaded scene back out in tidy form and show it renders to the identical picture. | The written-back scene file renders to a byte-identical picture, and writing it out again gives the same text. |

### S10 — Frame statistics and regression images (add)

**Turn-1 intent:** I need to know when a change breaks or slows the pipeline. Print statistics for each frame, such as triangles in, cut, skipped and drawn, pixels shaded, pixels rejected by depth, and time in each stage, and save them to a file.

**Fixtures:** The 20-object generated scene from the previous session, rendered at 800 by 600 with statistics on.

**Hidden checks:** A statistics file is written with triangles in, cut, skipped and drawn, pixels shaded and rejected, and time per stage, and triangles in equals cut plus skipped plus drawn whole.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a compare command for two image files reporting the largest and average difference and the count of differing pixels, plus a difference image. | Comparing two generated images that differ in a known 5 by 5 block reports 25 differing pixels and the known largest difference, and writes a difference image that is non-zero only there. |
| Once compare works | Set up a folder of test scenes with stored reference pictures and one command that renders all of them and reports pass or fail with the worst pixel position for failures. | One command renders a generated folder of eight scenes and prints pass for each, and a changed scene prints fail with the position of its worst pixel. |
| If tiny rounding differences cause failures | Allow a per-scene tolerance, but keep exact matching for the fill-rule and depth tests, and show a one-pixel shift is still caught. | A scene with a tolerance passes after a one-step colour change, the fill-rule and depth tests still demand exact matches, and a one-pixel shift fails in both kinds. |
| If a large scene is slow | Split the frame into tiles drawn on several processor cores with the picture identical to the single-core result, and report times at 1, 2, 4 and 8 threads on a million-triangle scene. | Times at 1, 2, 4 and 8 threads are printed for a generated million-triangle scene, and the picture checksum is the same at every thread count. |
| Once statistics are saved per frame | Render a 120-frame camera path to numbered image files and write a table of statistics per frame, flagging frames whose time is far above the median. | 120 numbered image files and a 120-row statistics table are written, and a frame made slow on purpose is flagged. |
| If the reference set passes | Keep a history file of time per scene and flag any scene that got more than 15 percent slower than its last recorded run. | The history file gains a time per scene on each run, and a scene slowed by more than 15 percent on purpose is flagged while the others are not. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
