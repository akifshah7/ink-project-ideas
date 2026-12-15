# lens-system-designer — Lens system designer

## Persona

Optics hobbyist who tries each feature on realistic lens prescriptions with known answers and reports the numbers that came back.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake C++ executable named lensdesign with one CTest smoke test: `lensdesign selfcheck` sends a single ray along the axis of a built-in one-element lens and prints the surface count and the ray's height at the image plane, which must be zero. Use only the C++ standard library, with no network access. Generated prescriptions, glass catalogues and timing data go in scratch/, which is not kept in the repository; the small saved designs that tests compare against live in tests/data/.

## Product thinking

I am an optics hobbyist who designs small camera and telescope lenses at home, and I need a command-line tool that traces rays through a lens prescription and helps me improve the design. The hard parts are real: rays that miss a surface or reflect totally inside the glass, colours that focus at different places, the stop that decides which rays get through at all, and an optimiser that must improve image sharpness without producing lenses too thin to make. The product needs a prescription format, an exact ray tracer, first-order and aberration calculations, a glass catalogue with dispersion, spot and vignetting analysis, an optimiser, tolerance runs, design files with variants, and written performance reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Surfaces and ray tracing** (add) | Let's put together lensdesign, a lens system designer in C++: a command-line tool that traces rays through a lens prescription for small camera and telescope lenses and helps improve the design. To begin, I want to type in a lens as a list of surfaces (radius, thickness, glass index, clear diameter) and trace a ray through it, printing where the ray hits each surface and its direction afterwards. Make a sample two-element lens and show the trace for an on-axis ray and a tilted one. | The trace prints one line per surface for each ray with hit point and outgoing direction; the on-axis ray keeps height zero at all 4 surfaces and each direction vector has length 1 to six decimals. | A generated two-element lens of 4 surfaces (radii, thicknesses, glass indexes 1.52 and 1.62, clear diameter 20 mm) plus two rays: one along the axis and one tilted by 5 degrees starting 3 mm off the axis. | See S1 | None new |
| 2 | **First-order numbers and aberration measures** (add) | For any lens I enter, work out the first-order numbers: focal length, back focal distance, the principal plane positions, and where the image of an object at a given distance falls. Check them against a thin-lens case I can verify by hand. This session should also get as far as the classic third-order image faults, so I can tell which one dominates a design. | For the thin case the printed focal length is 100 mm within 0.01 mm and the image of an object 200 mm away falls 200 mm behind the lens; back focal distance and both principal plane positions are printed for both samples. | A generated thin-lens case (two surfaces with radii +100 and -100 mm, index 1.5, thickness 0.001 mm) and a thick two-element sample of 4 surfaces, with object distances of 200 mm and 1,000 mm. | See S2 | None new |
| 3 | **Spot and vignetting analysis** (add) | I want to know how sharp the image is and how much light gets there. Trace a bundle of rays from a field point through the full aperture and report the spot at the image plane: the centre, the root-mean-square radius and the largest radius. Later in this session one surface becomes the aperture stop and the clear diameters start cutting rays off. | The output gives the spot centre, RMS radius and largest radius in mm, with RMS no larger than the largest radius; a perfect parabolic mirror test case gives an RMS radius below 1e-9 mm on the axis. | A generated single lens of focal length 100 mm at f/4 and one field point 5 degrees off the axis, traced with a bundle of 1,000 rays filling the aperture. | See S3 | None new |
| 4 | **Hardening the tracer and the analyses** (reliability) | Before I build more on top of this, go looking for faults yourself in what exists so far: tracing, first-order numbers, the aberration table, spots and vignetting. Feed it awkward prescriptions (zero thickness, two flat surfaces touching, a radius smaller than the clear diameter, the stop on the first or the last surface, a single surface, an empty list, text where a number belongs) and fix whatever breaks, each fix with a test that would have caught it. Tell me what you found. | Every one of the 40 awkward prescriptions gives either a clean result or a one-line message naming the surface and the reason, none prints NaN or inf or ends abnormally, the reply lists each fault found beside the test added for it, and the whole test suite passes. | A generated folder scratch/awkward/ of at least 40 awkward prescriptions, each with a one-line note of the expected outcome (a clean result, or a refusal naming the surface and the reason), plus the earlier samples as a control group. | See S4 | None new |
| 5 | **Glass catalogue with dispersion** (add) | So far each glass has one index. I need a glass catalogue where the index depends on wavelength, so I can trace red, green and blue light separately. Make an invented catalogue of about forty glasses with dispersion coefficients and let surfaces refer to glasses by name. | The catalogue loads with a count of 40, and tracing the same ray at 656, 588 and 486 nm prints three different refracted directions, with blue bent more than red at every surface. | An invented catalogue file of 40 glasses with made-up names, three dispersion coefficients each and a valid wavelength range, plus the two-element sample rewritten to refer to glasses by name. | See S5 | None new |
| 6 | **Tidying how a design is held and measured** (refactor) | The code that holds a lens and the code that measures it have grown piece by piece: each analysis reads the surfaces in its own way and sets up its own rays, and glasses were bolted on afterwards. Before the optimiser arrives, pull this into one description of a design and one way to measure it, so that changing any single value (a radius, a gap, a glass) and measuring again is one simple call. Nothing I could observe from the outside may change. | The same 40 runs give byte-identical output after the tidy-up, the whole test suite passes, the notes on how the program is organised are brought up to date, and a short test shows one radius being changed and the spot measured again in a single call. | 40 saved outputs in scratch/before/: 8 generated designs times 5 commands (trace, first-order numbers, aberration table, spot table, vignetting table), captured before the tidy-up starts. | See S6 | None new |
| 7 | **Optimisation of curvatures** (add) | Now improve a design for me. Let me mark some radii as free, and adjust them to make the spots smallest over all fields and colours while holding the focal length at a target. | The run prints the score before and after, the final score is lower, and the final focal length is 50 mm within 0.01 mm; only the 4 free radii differ from the starting file. | A generated three-element starting design of 6 surfaces with 4 radii marked free, 3 fields, 3 wavelengths and a target focal length of 50 mm, deliberately started with poor curvatures. | See S7 | None new |
| 8 | **Tolerance analysis** (add) | A design is only good if it survives being made. Let me give making errors for radius, thickness, index, tilt and sideways shift of each element, and tell me how much the image gets worse. | The output gives the nominal spot RMS and a worse-case figure with all errors applied, the second is larger, and setting every error to zero returns the nominal value exactly. | The three-element sample with a generated tolerance file of 30 entries (radius, thickness, index, tilt and sideways shift for each of the 3 elements and their gaps) and a nominal spot RMS for reference. | See S8 | None new |
| 9 | **Speed pass on tracing, search and trials** (optimise) | The wide search and the tolerance trials now do an enormous number of traces. Measure before changing anything: on a ten-surface lens, time a bulk trace of 1 million rays, a 200-start search and a 2,000-lens tolerance trial, and tell me where the time goes inside each. Then make them faster and give me before and after numbers, with every result unchanged. | The reply gives a breakdown of where the time went in each of the three jobs, before and after times with each job faster, and the three result tables are byte-identical to the saved ones. | A generated ten-surface lens with 3 fields, 3 wavelengths, 6 free values and a 50-entry tolerance file in scratch/speed/, the three timed jobs, and their result tables saved before the pass. | See S9 | None new |
| 10 | **Design files, variants and performance reports** (add) | I need to keep my work and show it. Save a full design to a readable text file (surfaces, glasses, stop, fields, wavelengths, free values and limits) and reopen it with every number intact. From a saved design I then want one command that writes the whole performance report. | Saving, reopening and saving again gives two byte-identical files, and the focal length and spot RMS computed after reopening equal the originals to the last printed digit. | A generated full design of 8 surfaces using 3 named glasses, a stop, 3 fields, 3 wavelengths, 4 free values and 5 limits, to be saved as a text file. | See S10 | None new |

## Session plans

### S1 — Surfaces and ray tracing (add)

**Turn-1 intent:** Let's put together lensdesign, a lens system designer in C++: a command-line tool that traces rays through a lens prescription for small camera and telescope lenses and helps improve the design. To begin, I want to type in a lens as a list of surfaces (radius, thickness, glass index, clear diameter) and trace a ray through it, printing where the ray hits each surface and its direction afterwards. Make a sample two-element lens and show the trace for an on-axis ray and a tilted one.

**Fixtures:** A generated two-element lens of 4 surfaces (radii, thicknesses, glass indexes 1.52 and 1.62, clear diameter 20 mm) plus two rays: one along the axis and one tilted by 5 degrees starting 3 mm off the axis.

**Hidden checks:** The trace prints one line per surface for each ray with hit point and outgoing direction; the on-axis ray keeps height zero at all 4 surfaces and each direction vector has length 1 to six decimals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add flat surfaces and surfaces with a conic constant, and show a parabolic mirror bringing parallel rays to one point within a tiny error. | A parabolic mirror sample with 21 parallel rays prints axis crossing points that all agree within 1e-9 of the focal length, and a flat surface leaves ray heights unchanged across it. |
| With the conic case working | Handle rays that miss a surface or fall outside its clear diameter, and report which surface stopped the ray and why instead of printing bad numbers. | A ray aimed past the edge of surface 2 and a ray that misses a steeply curved surface each print a failure line naming the surface number and the reason (outside clear diameter, no intersection) with no NaN in the output. |
| Now that missed rays are reported | Detect total internal reflection at a steep glass-to-air surface and report it as its own failure kind with the angle involved. | A ray hitting a glass-to-air surface at 60 degrees in index 1.52 glass prints a total-internal-reflection failure with the incidence angle and the critical angle of about 41.1 degrees. |
| Given failure lines that explain themselves | Add mirrors, so that a ray can reverse direction, and trace a two-mirror telescope sample from end to end. | The two-mirror telescope sample traces 5 parallel rays that all reach the image plane, with the direction's axis component changing sign at each mirror and the focus spread below 1e-6 mm. |
| As soon as mirrors trace correctly | Let me trace a whole fan or grid of several thousand rays from one field point and print a summary table of how many passed and where they landed. | A grid run of at least 5,000 rays prints a table whose passed and stopped counts add up to the number launched, with the stopped rays split by surface and the landing points given as min, max and mean. |
| Should the large ray grid take more than a moment | Speed up the bulk trace and report the rays per second before and after on a ten-surface lens with 100,000 rays. | The timing run on a generated ten-surface lens with 100,000 rays prints rays per second before and after, the second figure is higher, and a checksum of landing points is equal in both runs. |

### S2 — First-order numbers and aberration measures (add)

**Turn-1 intent:** For any lens I enter, work out the first-order numbers: focal length, back focal distance, the principal plane positions, and where the image of an object at a given distance falls. Check them against a thin-lens case I can verify by hand. This session should also get as far as the classic third-order image faults, so I can tell which one dominates a design.

**Fixtures:** A generated thin-lens case (two surfaces with radii +100 and -100 mm, index 1.5, thickness 0.001 mm) and a thick two-element sample of 4 surfaces, with object distances of 200 mm and 1,000 mm.

**Hidden checks:** For the thin case the printed focal length is 100 mm within 0.01 mm and the image of an object 200 mm away falls 200 mm behind the lens; back focal distance and both principal plane positions are printed for both samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the hand-check case matches | Compute the entrance and exit pupil positions and sizes from the stop surface, and the working f-number. | With a 10 mm stop placed at the thin lens the output gives entrance and exit pupil diameters of 10 mm at the lens and a working f-number of 10 for an object at infinity. |
| With pupils reported | Compare the paraxial focus with the focus found by real rays close to the axis, and report the difference so I can trust both calculations. | A table lists paraxial focus and the focus of real rays at heights 0.01, 0.1 and 1 mm, and the difference shrinks towards zero as the height shrinks, staying below 1e-4 mm at 0.01 mm. |
| Now that the two focus calculations agree | Handle a lens with no focus (an afocal pair such as a beam expander) and report its angular magnification instead of an infinite focal length. | A generated beam expander made of 50 mm and 150 mm lenses 200 mm apart is reported as afocal with angular magnification 1/3 (or -1/3 by the stated sign rule) and no focal length figure is printed as a huge number. |
| Next, with the first-order numbers trusted | Tell me which kind of image fault dominates a design. For each surface and for the whole lens, compute the five classic third-order faults: spherical, coma, astigmatism, field curvature and distortion. Use a generated three-element lens of 6 surfaces with a stop, and a single plano-convex lens as the simple case. | A table prints five coefficients for each of the 6 surfaces and a total row, and each total equals the sum of its column within rounding; reversing the plano-convex lens changes the spherical figure by the expected factor of roughly four. |
| Provided every column adds up to its total | Check the spherical figure against the real-ray focus shift between the edge and the centre of the aperture for a single lens, and show both numbers side by side. | For the single lens the output shows the third-order longitudinal spherical value beside the real-ray focus shift between a 0.1 mm and a 10 mm ray height, with the same sign and within 20 percent of each other. |
| Where the third-order and real-ray figures agree in sign and rough size | Give a plain-words verdict per design that names the largest fault and the surface contributing most to it. | For each of three generated designs the verdict line names a fault and a surface that match the largest absolute total and the largest contributor in that design's coefficient table. |

### S3 — Spot and vignetting analysis (add)

**Turn-1 intent:** I want to know how sharp the image is and how much light gets there. Trace a bundle of rays from a field point through the full aperture and report the spot at the image plane: the centre, the root-mean-square radius and the largest radius. Later in this session one surface becomes the aperture stop and the clear diameters start cutting rays off.

**Fixtures:** A generated single lens of focal length 100 mm at f/4 and one field point 5 degrees off the axis, traced with a bundle of 1,000 rays filling the aperture.

**Hidden checks:** The output gives the spot centre, RMS radius and largest radius in mm, with RMS no larger than the largest radius; a perfect parabolic mirror test case gives an RMS radius below 1e-9 mm on the axis.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report spots for several field angles in one run, as a table from the centre of the picture to the corner. | One run prints a table with 5 field angles from 0 to 20 degrees, each with centre, RMS and largest radius, in one row per field. |
| With the field table printing | Find the image plane position that gives the smallest spot, for one field and as a best compromise over all fields. | The reported best plane position gives a smaller RMS than planes 0.05 mm either side of it, both for the single field and for the all-fields average. |
| Once best focus is found | Real lenses cut off some light. Let me mark one surface as the aperture stop, and for every field point find the rays that actually get through, taking every clear diameter into account. Use a generated three-element lens with surface 4 as the stop and clear diameters chosen so the corner field is clipped, 5 fields from 0 to 25 degrees and 2,000 rays each. | For each field the output gives rays launched and rays passed; the on-axis field passes every ray inside the stop and the 25 degree field passes fewer, and no passed ray exceeds any clear radius in the per-surface height table. |
| Given launched and passed counts for every field | Aim rays properly: for each field find the chief ray that passes through the centre of the stop, even when the stop is buried in the middle of the lens. | For each field the chief ray's height at the stop surface is printed and is below 1e-8 mm, including on a sample with the stop buried between elements. |
| When ray aiming converges | Report the share of light lost at each field angle and name the surface that clips it. | A table lists the lost share per field angle with the clipping surface named, the shares rise with angle, and the named surface is the one with the most stopped rays in the raw counts. |
| Following the vignetting table | Compute relative brightness from the centre to the corner of the picture, including the natural fall-off with angle. | The brightness table starts at 1.000 for the centre and falls towards the corner, and for an unclipped thin-lens sample the values follow the fourth power of the cosine of the field angle within 2 percent. |

### S4 — Hardening the tracer and the analyses (reliability)

**Turn-1 intent:** Before I build more on top of this, go looking for faults yourself in what exists so far: tracing, first-order numbers, the aberration table, spots and vignetting. Feed it awkward prescriptions (zero thickness, two flat surfaces touching, a radius smaller than the clear diameter, the stop on the first or the last surface, a single surface, an empty list, text where a number belongs) and fix whatever breaks, each fix with a test that would have caught it. Tell me what you found.

**Fixtures:** A generated folder scratch/awkward/ of at least 40 awkward prescriptions, each with a one-line note of the expected outcome (a clean result, or a refusal naming the surface and the reason), plus the earlier samples as a control group.

**Hidden checks:** Every one of the 40 awkward prescriptions gives either a clean result or a one-line message naming the surface and the reason, none prints NaN or inf or ends abnormally, the reply lists each fault found beside the test added for it, and the whole test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the awkward-prescription round is reported | Check the tracer against an independent way of working out the same answer: write a separate small trace for rays in the plane of the axis that uses angles and trigonometry instead of vectors, keep it in the tests only, and compare the two on many random rays. Fix any disagreement and tell me which side was wrong. | On 5 generated lenses with 1,000 random in-plane rays each, the two traces agree on every surface height and final angle within 1e-10, the count of compared rays is printed, and any earlier disagreement is listed with its fix and test. |
| With the two traces agreeing | Test the physics rules that must always hold: a ray traced forwards and then sent back along its final direction must return to its starting point, and every ray from a point to its perfect image through a parabolic or elliptical mirror must travel the same optical path. Add these as permanent tests. | The reversed trace returns to the starting point within 1e-9 mm for 500 rays on each of 4 samples, the equal-path test shows a spread below 1e-9 mm on both mirror samples, and both are in the test suite. |
| Next, for prescriptions with extreme numbers | Try radii from a thousandth of a millimetre to a billion millimetres, rays that only just graze a surface, and ray heights of a trillionth of a millimetre. Scaling a whole lens by a thousand should scale every length in the results by a thousand and leave angles alone. Fix any loss of accuracy you find. | A scaling test on 6 samples prints lengths that scale by 1,000 to at least 10 digits and angles unchanged, the grazing-ray cases each give a result or a named failure with no NaN, and the reply states which formulas were rewritten for accuracy. |
| Should any analysis still accept nonsense settings | Go through every command's options and refuse the impossible ones with a clear message: a ray count of zero or below, no field points, a wavelength of zero, a field angle of 90 degrees or more, an f-number of zero, an object placed inside the lens. | A table of at least 20 bad option values across the commands shows each one refused with a message naming the option and the allowed range and a failure exit code, with a test for each. |
| Given clean results on the small cases | Push the size: a generated 200-surface system and a spot run of 2 million rays. Make sure counts still add up and memory stays within a stated bound instead of growing with the ray count where it need not. | The 200-surface trace completes with passed plus stopped equal to launched, the 2-million-ray spot run prints its peak memory and stays under the stated bound, and its RMS agrees with a 200,000-ray run within 1 percent. |
| Before moving on, provided the fault list has stopped growing | Add a seeded random tester that makes thousands of valid random lenses and checks the rules that must hold for all of them: direction vectors of length 1, passed plus stopped equal to launched, aberration columns summing to their totals, RMS radius never above the largest radius. It should print the seed and the lens for any case that fails. | A run over 5,000 random lenses with a fixed seed prints the number of lenses and rules checked and zero failures, a deliberately broken rule in a test build is caught with the seed and lens printed, and a shorter fixed-seed run is part of the test suite. |

### S5 — Glass catalogue with dispersion (add)

**Turn-1 intent:** So far each glass has one index. I need a glass catalogue where the index depends on wavelength, so I can trace red, green and blue light separately. Make an invented catalogue of about forty glasses with dispersion coefficients and let surfaces refer to glasses by name.

**Fixtures:** An invented catalogue file of 40 glasses with made-up names, three dispersion coefficients each and a valid wavelength range, plus the two-element sample rewritten to refer to glasses by name.

**Hidden checks:** The catalogue loads with a count of 40, and tracing the same ray at 656, 588 and 486 nm prints three different refracted directions, with blue bent more than red at every surface.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report the colour focus shift along the axis and the colour size difference at the edge of the field for a single lens. | For a single 100 mm lens the output gives an axial focus shift between red and blue of roughly focal length divided by the glass's dispersion number, and a nonzero image height difference at the field edge. |
| With colours focusing at different places as expected | Compute each glass's mid-spectrum index and its dispersion number from the formula, and print the catalogue sorted so I can pick pairs. | The sorted table lists all 40 glasses with mid-spectrum index and dispersion number, the sort column is in order, and one row recomputed by hand from the coefficients matches to five decimals. |
| Now that the catalogue table prints | Given a target focal length, design a two-glass cemented pair that brings red and blue to the same focus, and show the remaining colour error. | The designed pair has the target focal length within 0.1 mm, its red and blue foci agree within 0.01 mm, and the leftover green focus offset is printed. |
| Given a colour-corrected pair that works | Reject an unknown glass name or a wavelength outside a glass's valid range with a message that names the surface and the glass. | A design naming a glass that does not exist and one traced at 2,500 nm each stop with a message containing the surface number and the glass name, and exit with a failure code. |
| When bad glass input is explained | Let me load my own catalogue file, merge it with the built-in one, and report duplicate names and broken lines with line numbers. | Loading a generated user file of 12 lines with 2 duplicate names and 2 broken lines reports the 2 duplicates and the 2 line numbers, and the merged count equals 40 plus the 8 new good entries. |
| Assuming catalogue loading works | Make the spot analysis colour-aware, with weights per wavelength, and report the combined spot and each colour's own spot. | The colour-aware spot run prints one row per wavelength plus a combined row, and the combined RMS recomputed from the per-colour landing points with the given weights matches. |

### S6 — Tidying how a design is held and measured (refactor)

**Turn-1 intent:** The code that holds a lens and the code that measures it have grown piece by piece: each analysis reads the surfaces in its own way and sets up its own rays, and glasses were bolted on afterwards. Before the optimiser arrives, pull this into one description of a design and one way to measure it, so that changing any single value (a radius, a gap, a glass) and measuring again is one simple call. Nothing I could observe from the outside may change.

**Fixtures:** 40 saved outputs in scratch/before/: 8 generated designs times 5 commands (trace, first-order numbers, aberration table, spot table, vignetting table), captured before the tidy-up starts.

**Hidden checks:** The same 40 runs give byte-identical output after the tidy-up, the whole test suite passes, the notes on how the program is organised are brought up to date, and a short test shows one radius being changed and the spot measured again in a single call.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved outputs match | The spot, vignetting and ray-fan code each build their own bundle of rays. Make one ray-bundle maker that all of them use, with the grid, ring and seeded random patterns in one place. | The reply names the places that built ray bundles before and the single place that does now, the 40 saved outputs are still byte-identical, and the seeded random pattern gives the same landing points as before. |
| With one ray-bundle maker in place | Ray failures (outside clear diameter, no intersection, total internal reflection) are reported by text assembled in several places. Give them one list of failure kinds and one piece of code that words the message. | Every failure message in the saved outputs is unchanged, a test walks the list of failure kinds and shows each has a message, and the notes state where a new failure kind would be added. |
| Now that failure wording lives in one place | Tidy the command line: one table of commands and their options, with the help text and the option checks produced from that table rather than written out per command. | The help output lists every command and option, an unknown option gives the same style of message from every command, and the 40 saved outputs still match. |
| Where tables are printed | Each table formats its own numbers. Move number and unit formatting into one helper so every table agrees on digits and units, without changing a single printed character today. | The 40 saved outputs are byte-identical, the helper has its own tests for rounding and very small and very large values, and no analysis file formats numbers by itself any more, as shown by a listing in the reply. |
| Given a design description that is easy to change | Let any value in a design be read and set by a plain name such as the radius of surface 3 or the second air gap, as an internal tool for the optimiser and tolerance work to come. Existing commands must behave exactly as before. | A test reads and sets every radius, thickness and glass of a 6-surface design by name and gets each value back, a wrong name is refused with a message, and the saved outputs are unchanged. |
| Before the optimiser work starts, provided everything still matches | Split the source files that have grown too long, arrange the tests by area to match, and rewrite the notes on how the program is organised so they list each part, what it owns and what it may call. | No source file is longer than 600 lines, the test count is the same or higher and all pass, the 40 saved outputs match, and the notes list each part with a one-line purpose. |

### S7 — Optimisation of curvatures (add)

**Turn-1 intent:** Now improve a design for me. Let me mark some radii as free, and adjust them to make the spots smallest over all fields and colours while holding the focal length at a target.

**Fixtures:** A generated three-element starting design of 6 surfaces with 4 radii marked free, 3 fields, 3 wavelengths and a target focal length of 50 mm, deliberately started with poor curvatures.

**Hidden checks:** The run prints the score before and after, the final score is lower, and the final focal length is 50 mm within 0.01 mm; only the 4 free radii differ from the starting file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print the progress of the run: the score at each step, what changed, and why it stopped. | The progress log has one line per step with step number, score and the values changed, the score never rises between accepted steps, and the last line states the stop reason. |
| With the score dropping and the focal length holding | Let thicknesses and air gaps vary too, with limits such as a minimum edge thickness and a minimum centre thickness, and report any limit that ended up active. | With limits of 1 mm edge and 2 mm centre thickness the final design meets every limit when recomputed, and the report lists which limits are met exactly. |
| Now that limits are respected | Let me build the score from weighted parts (spot size per field, colour error, distortion, total length) and print each part's share before and after. | The before and after tables list each weighted part with its share, the shares in each table sum to 100 percent, and doubling one weight raises that part's share in a re-run. |
| Assuming the weighted score works | Guard against the run wandering into a lens that no ray can pass: recover from failed traces during the search instead of stopping with an error. | A run started from a design where a free radius can pass through a no-ray shape finishes with exit code 0, prints a count of failed trial traces above zero, and ends on a design that traces. |
| As soon as the run survives failed trial traces | Add a wider search that starts from many random variations of the starting design with a seed and keeps the best five results. | The wide search with a seed prints 5 results sorted by score, each with its start number, and the best is no worse than the single-start result. |
| Should the wide search take minutes | Speed it up and report the time for 200 starts on a three-element sample, with the same answer for the same seed. | The 200-start run prints its time before and after the speed-up, and two runs with the same seed give byte-identical result tables. |

### S8 — Tolerance analysis (add)

**Turn-1 intent:** A design is only good if it survives being made. Let me give making errors for radius, thickness, index, tilt and sideways shift of each element, and tell me how much the image gets worse.

**Fixtures:** The three-element sample with a generated tolerance file of 30 entries (radius, thickness, index, tilt and sideways shift for each of the 3 elements and their gaps) and a nominal spot RMS for reference.

**Hidden checks:** The output gives the nominal spot RMS and a worse-case figure with all errors applied, the second is larger, and setting every error to zero returns the nominal value exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Do a sensitivity table first: change one thing at a time by its error and list the twenty changes that hurt the spot size most. | The sensitivity table has 20 rows sorted by spot change from largest down, each naming the element, the kind of error and its size. |
| With the sensitivity table printing | Run a random trial of 2,000 built lenses with a seed and report the spread of spot size: the average, the worst, and the value that 90 percent of lenses beat. | The 2,000-lens trial prints average, worst and 90 percent values with average at or below the 90 percent value at or below the worst, and the same seed repeats the three numbers exactly. |
| Following the first random trial | Allow refocusing after the errors are applied, as a real builder would, and show how much that recovers. | With refocus allowed the same seed prints both sets of figures, and the refocused average and 90 percent values are no larger than the fixed-focus ones. |
| Provided tilted and shifted elements trace correctly | Show that a shifted element produces on-axis coma, by reporting the lopsidedness of the centre spot with and without the shift. | The centre-field spot shows a lopsidedness figure (centre offset or third moment) of zero within 1e-9 without the shift and clearly nonzero with a 0.1 mm shift of one element. |
| Having seen the off-centre effect in numbers | Tell me which single tolerance to tighten for the largest gain, and what the yield becomes against a spot size limit I give. | The report names one tolerance, shows the yield against a given spot limit before and after halving it, and no other single halving in the listed table gives a higher yield. |
| In case the 2,000-lens trial is slow | Make it faster and print the time, keeping results identical for the same seed. | The trial prints elapsed time before and after, and a hash of the 2,000 per-lens spot values is the same in both versions for the same seed. |

### S9 — Speed pass on tracing, search and trials (optimise)

**Turn-1 intent:** The wide search and the tolerance trials now do an enormous number of traces. Measure before changing anything: on a ten-surface lens, time a bulk trace of 1 million rays, a 200-start search and a 2,000-lens tolerance trial, and tell me where the time goes inside each. Then make them faster and give me before and after numbers, with every result unchanged.

**Fixtures:** A generated ten-surface lens with 3 fields, 3 wavelengths, 6 free values and a 50-entry tolerance file in scratch/speed/, the three timed jobs, and their result tables saved before the pass.

**Hidden checks:** The reply gives a breakdown of where the time went in each of the three jobs, before and after times with each job faster, and the three result tables are byte-identical to the saved ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Use several processor cores for the bulk trace, the search starts and the trial lenses, using only what the language provides. The answer must not depend on how many cores are used. | Runs with 1, 2 and 8 workers print their times, the 8-worker time is clearly lower than the 1-worker time, and all three give byte-identical result tables for the same seed. |
| With several cores in use | Look at memory next. A spot run of 10 million rays should not hold every landing point at once when only the summary is wanted. Report peak memory before and after. | The 10-million-ray summary run prints peak memory before and after with the second figure at least five times lower, and its centre, RMS and largest radius equal the earlier values to the last printed digit. |
| Next, for the optimiser's inner loop | When only a late surface changes, the rays up to that surface are the same as last time. Reuse them, and count the surface intersections computed for one search run before and after. | The search on the ten-surface sample prints the number of surface intersections computed before and after, the second is lower by at least a third, and the final design file is byte-identical. |
| Should the glass index formula show up in the measurements | Work out each glass's index once per wavelength and keep it, instead of evaluating the dispersion formula for every ray at every surface. | The count of dispersion formula evaluations in a three-colour spot run drops from one per ray per surface to one per glass per wavelength, the time before and after is printed, and the output is unchanged. |
| Given faster search and trials | Add a timing command that runs the three jobs and prints each time with a checksum of its results, so a later change that slows things down or alters an answer is noticed. | The timing command prints three lines of job, time and checksum, the checksums equal those recorded in the saved file, and a test fails if a checksum differs. |
| Whenever a design has 60 surfaces or more | Print how the trace time grows for 10, 30, 60 and 120 surfaces at a fixed ray count, and fix anything that grows faster than the number of surfaces. | The table shows four rows of surfaces and time, the time per surface stays within 20 percent across the rows after the fix, and the reply names what was growing too fast. |

### S10 — Design files, variants and performance reports (add)

**Turn-1 intent:** I need to keep my work and show it. Save a full design to a readable text file (surfaces, glasses, stop, fields, wavelengths, free values and limits) and reopen it with every number intact. From a saved design I then want one command that writes the whole performance report.

**Fixtures:** A generated full design of 8 surfaces using 3 named glasses, a stop, 3 fields, 3 wavelengths, 4 free values and 5 limits, to be saved as a text file.

**Hidden checks:** Saving, reopening and saving again gives two byte-identical files, and the focal length and spot RMS computed after reopening equal the originals to the last printed digit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| As soon as the saved file reopens | Report mistakes in a hand-edited file with the line number and what was expected, and never half-load a broken design. | Six hand-broken copies (missing value, bad number, unknown key, stop on a surface that does not exist, repeated surface number, cut-off file) each give a message with line number and expected item, and no design object is returned. |
| With bad files explained | Support named variants inside one file, such as focus positions or a stopped-down setting, that override only some values of the base design. | A file with a base design and 3 named variants loads, each variant's listing differs from the base only in the overridden values, and an unknown variant name is refused. |
| Now that variants load | Add editing commands: scale the whole lens to a new focal length, reverse it end for end, insert or delete a surface, and swap a glass. | Scaling to 100 mm gives a focal length of 100 mm within 0.01, reversing twice returns the original file exactly, and insert-then-delete of a surface also returns the original. |
| Next, from a saved three-element design | Give me one command that writes a full report for a design: first-order numbers, spots per field and colour, the aberration table, brightness fall-off, and the tolerance summary, as a text file. | One command writes a text file that contains the five named sections in order, and the focal length and per-field spot RMS in the file match the values printed by the separate commands. |
| Given a report with all five sections | Add a pass or fail section that checks the design against a requirements file (focal length, f-number, spot size, distortion, length) and lists each miss. | With a generated requirements file of 5 lines where 2 are set to fail, the section prints overall FAIL and lists exactly those 2 misses with required and actual values. |
| When the requirements check works | Produce a side-by-side report for several designs or variants, ranked by a score I choose. | A report over 4 generated variants prints one column per design and a ranking, and the order matches sorting the chosen score column by hand. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
