# lens-system-designer — Lens system designer

## Persona

Optics hobbyist who tries each feature on realistic lens prescriptions with known answers and reports the numbers that came back.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I am an optics hobbyist who designs small camera and telescope lenses at home, and I need a command-line tool that traces rays through a lens prescription and helps me improve the design. The hard parts are real: rays that miss a surface or reflect totally inside the glass, colours that focus at different places, the stop that decides which rays get through at all, and an optimiser that must improve image sharpness without producing lenses too thin to make. The product needs a prescription format, an exact ray tracer, first-order and aberration calculations, a glass catalogue with dispersion, spot and vignetting analysis, an optimiser, tolerance runs, design files with variants, and written performance reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Surfaces and ray tracing** (add) | I want to type in a lens as a list of surfaces (radius, thickness, glass index, clear diameter) and trace a ray through it, printing where the ray hits each surface and its direction afterwards. Make a sample two-element lens and show the trace for an on-axis ray and a tilted one. | The trace prints one line per surface for each ray with hit point and outgoing direction; the on-axis ray keeps height zero at all 4 surfaces and each direction vector has length 1 to six decimals. | A generated two-element lens of 4 surfaces (radii, thicknesses, glass indexes 1.52 and 1.62, clear diameter 20 mm) plus two rays: one along the axis and one tilted by 5 degrees starting 3 mm off the axis. | See S1 | None new |
| 2 | **Paraxial properties** (add) | For any lens I enter, work out the first-order numbers: focal length, back focal distance, the principal plane positions, and where the image of an object at a given distance falls. Check them against a thin-lens case I can verify by hand. | For the thin case the printed focal length is 100 mm within 0.01 mm and the image of an object 200 mm away falls 200 mm behind the lens; back focal distance and both principal plane positions are printed for both samples. | A generated thin-lens case (two surfaces with radii +100 and -100 mm, index 1.5, thickness 0.001 mm) and a thick two-element sample of 4 surfaces, with object distances of 200 mm and 1,000 mm. | See S2 | None new |
| 3 | **Spot analysis** (add) | I want to know how sharp the image is. Trace a bundle of rays from a field point through the full aperture and report the spot at the image plane: the centre, the root-mean-square radius and the largest radius. | The output gives the spot centre, RMS radius and largest radius in mm, with RMS no larger than the largest radius; a perfect parabolic mirror test case gives an RMS radius below 1e-9 mm on the axis. | A generated single lens of focal length 100 mm at f/4 and one field point 5 degrees off the axis, traced with a bundle of 1,000 rays filling the aperture. | See S3 | None new |
| 4 | **Aberration measures** (add) | Tell me which kind of image fault dominates a design. For each surface and for the whole lens, compute the five classic third-order faults: spherical, coma, astigmatism, field curvature and distortion. | A table prints five coefficients for each of the 6 surfaces and a total row, and each total equals the sum of its column within rounding; reversing the plano-convex lens changes the spherical figure by the expected factor of roughly four. | A generated three-element lens of 6 surfaces with a stop, a 20 degree half field and 10 mm aperture, plus a single plano-convex lens of focal length 100 mm as a simple case. | See S4 | None new |
| 5 | **Glass catalogue with dispersion** (add) | So far each glass has one index. I need a glass catalogue where the index depends on wavelength, so I can trace red, green and blue light separately. Make an invented catalogue of about forty glasses with dispersion coefficients and let surfaces refer to glasses by name. | The catalogue loads with a count of 40, and tracing the same ray at 656, 588 and 486 nm prints three different refracted directions, with blue bent more than red at every surface. | An invented catalogue file of 40 glasses with made-up names, three dispersion coefficients each and a valid wavelength range, plus the two-element sample rewritten to refer to glasses by name. | See S5 | None new |
| 6 | **Stops and vignetting** (add) | Real lenses cut off some light. Let me mark one surface as the aperture stop, and for every field point find the rays that actually get through, taking every clear diameter into account. | For each field the output gives rays launched and rays passed; the on-axis field passes every ray inside the stop and the 25 degree field passes fewer, and no passed ray exceeds any clear radius in the per-surface height table. | A generated three-element lens of 6 surfaces with surface 4 marked as the stop, clear diameters chosen so the corner field is clipped, and 5 field points from 0 to 25 degrees with 2,000 rays each. | See S6 | None new |
| 7 | **Optimisation of curvatures** (add) | Now improve a design for me. Let me mark some radii as free, and adjust them to make the spots smallest over all fields and colours while holding the focal length at a target. | The run prints the score before and after, the final score is lower, and the final focal length is 50 mm within 0.01 mm; only the 4 free radii differ from the starting file. | A generated three-element starting design of 6 surfaces with 4 radii marked free, 3 fields, 3 wavelengths and a target focal length of 50 mm, deliberately started with poor curvatures. | See S7 | None new |
| 8 | **Tolerance analysis** (add) | A design is only good if it survives being made. Let me give making errors for radius, thickness, index, tilt and sideways shift of each element, and tell me how much the image gets worse. | The output gives the nominal spot RMS and a worse-case figure with all errors applied, the second is larger, and setting every error to zero returns the nominal value exactly. | The three-element sample with a generated tolerance file of 30 entries (radius, thickness, index, tilt and sideways shift for each of the 3 elements and their gaps) and a nominal spot RMS for reference. | See S8 | None new |
| 9 | **Design files and variants** (add) | I need to keep my work. Save a full design to a readable text file (surfaces, glasses, stop, fields, wavelengths, free values and limits) and reopen it with every number intact. | Saving, reopening and saving again gives two byte-identical files, and the focal length and spot RMS computed after reopening equal the originals to the last printed digit. | A generated full design of 8 surfaces using 3 named glasses, a stop, 3 fields, 3 wavelengths, 4 free values and 5 limits, to be saved as a text file. | See S9 | None new |
| 10 | **Performance reports** (add) | Give me one command that writes a full report for a design: first-order numbers, spots per field and colour, the aberration table, brightness fall-off, and the tolerance summary, as a text file. | One command writes a text file that contains the five named sections in order, and the focal length and per-field spot RMS in the file match the values printed by the separate commands. | The three-element sample design with its glass catalogue, 3 fields, 3 wavelengths and a 30-entry tolerance file, as input to the report command. | See S10 | None new |

## Session plans

### S1 — Surfaces and ray tracing (add)

**Turn-1 intent:** I want to type in a lens as a list of surfaces (radius, thickness, glass index, clear diameter) and trace a ray through it, printing where the ray hits each surface and its direction afterwards. Make a sample two-element lens and show the trace for an on-axis ray and a tilted one.

**Fixtures:** A generated two-element lens of 4 surfaces (radii, thicknesses, glass indexes 1.52 and 1.62, clear diameter 20 mm) plus two rays: one along the axis and one tilted by 5 degrees starting 3 mm off the axis.

**Hidden checks:** The trace prints one line per surface for each ray with hit point and outgoing direction; the on-axis ray keeps height zero at all 4 surfaces and each direction vector has length 1 to six decimals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add flat surfaces and surfaces with a conic constant, and show a parabolic mirror bringing parallel rays to one point within a tiny error. | A parabolic mirror sample with 21 parallel rays prints axis crossing points that all agree within 1e-9 of the focal length, and a flat surface leaves ray heights unchanged across it. |
| If the conic case works | Handle rays that miss a surface or fall outside its clear diameter, and report which surface stopped the ray and why instead of printing bad numbers. | A ray aimed past the edge of surface 2 and a ray that misses a steeply curved surface each print a failure line naming the surface number and the reason (outside clear diameter, no intersection) with no NaN in the output. |
| Once missed rays are reported | Detect total internal reflection at a steep glass-to-air surface and report it as its own failure kind with the angle involved. | A ray hitting a glass-to-air surface at 60 degrees in index 1.52 glass prints a total-internal-reflection failure with the incidence angle and the critical angle of about 41.1 degrees. |
| If failures are explained clearly | Add mirrors, so that a ray can reverse direction, and trace a two-mirror telescope sample from end to end. | The two-mirror telescope sample traces 5 parallel rays that all reach the image plane, with the direction's axis component changing sign at each mirror and the focus spread below 1e-6 mm. |
| Once mirrors trace correctly | Let me trace a whole fan or grid of several thousand rays from one field point and print a summary table of how many passed and where they landed. | A grid run of at least 5,000 rays prints a table whose passed and stopped counts add up to the number launched, with the stopped rays split by surface and the landing points given as min, max and mean. |
| If the large ray grid is slow | Speed up the bulk trace and report the rays per second before and after on a ten-surface lens with 100,000 rays. | The timing run on a generated ten-surface lens with 100,000 rays prints rays per second before and after, the second figure is higher, and a checksum of landing points is equal in both runs. |

### S2 — Paraxial properties (add)

**Turn-1 intent:** For any lens I enter, work out the first-order numbers: focal length, back focal distance, the principal plane positions, and where the image of an object at a given distance falls. Check them against a thin-lens case I can verify by hand.

**Fixtures:** A generated thin-lens case (two surfaces with radii +100 and -100 mm, index 1.5, thickness 0.001 mm) and a thick two-element sample of 4 surfaces, with object distances of 200 mm and 1,000 mm.

**Hidden checks:** For the thin case the printed focal length is 100 mm within 0.01 mm and the image of an object 200 mm away falls 200 mm behind the lens; back focal distance and both principal plane positions are printed for both samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add magnification and image height for a finite object distance, and handle an object at infinity as a separate case without dividing by zero. | For the object at 200 mm the output shows magnification -1.0 and an image height equal to minus the object height, and the infinity case prints an image at the focal point with no inf or NaN text. |
| If the hand-check case matches | Compute the entrance and exit pupil positions and sizes from the stop surface, and the working f-number. | With a 10 mm stop placed at the thin lens the output gives entrance and exit pupil diameters of 10 mm at the lens and a working f-number of 10 for an object at infinity. |
| Once pupils are reported | Compare the paraxial focus with the focus found by real rays close to the axis, and report the difference so I can trust both calculations. | A table lists paraxial focus and the focus of real rays at heights 0.01, 0.1 and 1 mm, and the difference shrinks towards zero as the height shrinks, staying below 1e-4 mm at 0.01 mm. |
| If the two calculations agree | Handle a lens with no focus (an afocal pair such as a beam expander) and report its angular magnification instead of an infinite focal length. | A generated beam expander made of 50 mm and 150 mm lenses 200 mm apart is reported as afocal with angular magnification 1/3 (or -1/3 by the stated sign rule) and no focal length figure is printed as a huge number. |
| Once the afocal case is reported | Let me ask for the thickness of the last gap that puts the image exactly on the sensor, and apply it to the design. | After the solve the last gap is changed in the design and a re-run shows the paraxial image distance from the sensor as 0 within 1e-9 mm. |
| If the focus solve works | Print a first-order summary table for a zoom-like sample with three spacing settings, showing how the focal length changes. | The three-setting sample prints a table of 3 rows with spacing, focal length and back focal distance, and the focal lengths are strictly ordered from one setting to the next. |

### S3 — Spot analysis (add)

**Turn-1 intent:** I want to know how sharp the image is. Trace a bundle of rays from a field point through the full aperture and report the spot at the image plane: the centre, the root-mean-square radius and the largest radius.

**Fixtures:** A generated single lens of focal length 100 mm at f/4 and one field point 5 degrees off the axis, traced with a bundle of 1,000 rays filling the aperture.

**Hidden checks:** The output gives the spot centre, RMS radius and largest radius in mm, with RMS no larger than the largest radius; a perfect parabolic mirror test case gives an RMS radius below 1e-9 mm on the axis.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Offer several ways to spread the rays over the aperture (square grid, rings, random with a seed) and show that the spot size settles down as the ray count grows. | A table of ray counts 100, 1,000, 10,000 and 100,000 for each of the three patterns shows the RMS radius changing by under 1 percent between the last two rows, and the random pattern repeats exactly for the same seed. |
| If the spot numbers are stable | Report spots for several field angles in one run, as a table from the centre of the picture to the corner. | One run prints a table with 5 field angles from 0 to 20 degrees, each with centre, RMS and largest radius, in one row per field. |
| Once the field table prints | Find the image plane position that gives the smallest spot, for one field and as a best compromise over all fields. | The reported best plane position gives a smaller RMS than planes 0.05 mm either side of it, both for the single field and for the all-fields average. |
| If best focus is found | Write the spot as a small picture file and as a table of ray landing points, and print numbers measured from the picture file such as its size and the share of filled cells. | The picture file exists with the stated width and height read back from its header, the share of non-empty cells is printed and lies between 0 and 1, and the landing-point table has one row per traced ray that passed. |
| Once the spot files are written | Add the encircled energy curve: the radius that contains 50, 80 and 95 percent of the rays for each field. | For each field three radii are printed for 50, 80 and 95 percent, they rise in that order, and counting rays inside the 80 percent radius in the landing table gives 80 percent within one ray. |
| If many fields with many rays are slow | Make a nine-field analysis with 50,000 rays each finish quickly and report the time taken. | The nine-field run with 50,000 rays each prints its elapsed time, finishes under the stated target, and its RMS values match a slow reference run to six digits. |

### S4 — Aberration measures (add)

**Turn-1 intent:** Tell me which kind of image fault dominates a design. For each surface and for the whole lens, compute the five classic third-order faults: spherical, coma, astigmatism, field curvature and distortion.

**Fixtures:** A generated three-element lens of 6 surfaces with a stop, a 20 degree half field and 10 mm aperture, plus a single plano-convex lens of focal length 100 mm as a simple case.

**Hidden checks:** A table prints five coefficients for each of the 6 surfaces and a total row, and each total equals the sum of its column within rounding; reversing the plano-convex lens changes the spherical figure by the expected factor of roughly four.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the spherical figure against the real-ray focus shift between the edge and the centre of the aperture for a single lens, and show both numbers side by side. | For the single lens the output shows the third-order longitudinal spherical value beside the real-ray focus shift between a 0.1 mm and a 10 mm ray height, with the same sign and within 20 percent of each other. |
| If the two agree in sign and rough size | Print ray fan tables: the landing error against aperture height for the up-down and the side-to-side fans at each field. | Fan tables print for each field with 11 aperture heights for the up-down fan and 11 for the side-to-side fan, and the on-axis fans are equal to each other and odd-symmetric about zero height. |
| Once ray fans print | Report field curvature and astigmatism as the two focus positions across the field, and distortion as a percentage at each field height. | A table lists the two focus positions at 5 field heights, both equal to the paraxial focus at zero field, and distortion in percent that is 0 at zero field. |
| If the field tables look right | Show the classic bending experiment: step one lens through a range of shapes at fixed power and print how spherical and coma change, marking the best shape. | The bending table has at least 15 shape steps with the focal length held within 0.01 mm in every row, and the marked best row has the smallest absolute spherical value in the column. |
| Once the bending table prints | Compute the optical path difference over the pupil and report its root-mean-square and peak-to-valley values in waves. | RMS and peak-to-valley path difference print in waves at 550 nm with peak-to-valley at least as large as RMS, and the parabolic mirror on axis gives both below 0.001 waves. |
| If the wave numbers are reported | Give a plain-words verdict per design that names the largest fault and the surface contributing most to it. | For each of three generated designs the verdict line names a fault and a surface that match the largest absolute total and the largest contributor in that design's coefficient table. |

### S5 — Glass catalogue with dispersion (add)

**Turn-1 intent:** So far each glass has one index. I need a glass catalogue where the index depends on wavelength, so I can trace red, green and blue light separately. Make an invented catalogue of about forty glasses with dispersion coefficients and let surfaces refer to glasses by name.

**Fixtures:** An invented catalogue file of 40 glasses with made-up names, three dispersion coefficients each and a valid wavelength range, plus the two-element sample rewritten to refer to glasses by name.

**Hidden checks:** The catalogue loads with a count of 40, and tracing the same ray at 656, 588 and 486 nm prints three different refracted directions, with blue bent more than red at every surface.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report the colour focus shift along the axis and the colour size difference at the edge of the field for a single lens. | For a single 100 mm lens the output gives an axial focus shift between red and blue of roughly focal length divided by the glass's dispersion number, and a nonzero image height difference at the field edge. |
| If colours focus at different places as expected | Compute each glass's mid-spectrum index and its dispersion number from the formula, and print the catalogue sorted so I can pick pairs. | The sorted table lists all 40 glasses with mid-spectrum index and dispersion number, the sort column is in order, and one row recomputed by hand from the coefficients matches to five decimals. |
| Once the catalogue table prints | Given a target focal length, design a two-glass cemented pair that brings red and blue to the same focus, and show the remaining colour error. | The designed pair has the target focal length within 0.1 mm, its red and blue foci agree within 0.01 mm, and the leftover green focus offset is printed. |
| If the colour-corrected pair works | Reject an unknown glass name or a wavelength outside a glass's valid range with a message that names the surface and the glass. | A design naming a glass that does not exist and one traced at 2,500 nm each stop with a message containing the surface number and the glass name, and exit with a failure code. |
| Once bad glass input is explained | Let me load my own catalogue file, merge it with the built-in one, and report duplicate names and broken lines with line numbers. | Loading a generated user file of 12 lines with 2 duplicate names and 2 broken lines reports the 2 duplicates and the 2 line numbers, and the merged count equals 40 plus the 8 new good entries. |
| If catalogue loading works | Make the spot analysis colour-aware, with weights per wavelength, and report the combined spot and each colour's own spot. | The colour-aware spot run prints one row per wavelength plus a combined row, and the combined RMS recomputed from the per-colour landing points with the given weights matches. |

### S6 — Stops and vignetting (add)

**Turn-1 intent:** Real lenses cut off some light. Let me mark one surface as the aperture stop, and for every field point find the rays that actually get through, taking every clear diameter into account.

**Fixtures:** A generated three-element lens of 6 surfaces with surface 4 marked as the stop, clear diameters chosen so the corner field is clipped, and 5 field points from 0 to 25 degrees with 2,000 rays each.

**Hidden checks:** For each field the output gives rays launched and rays passed; the on-axis field passes every ray inside the stop and the 25 degree field passes fewer, and no passed ray exceeds any clear radius in the per-surface height table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Aim rays properly: for each field find the chief ray that passes through the centre of the stop, even when the stop is buried in the middle of the lens. | For each field the chief ray's height at the stop surface is printed and is below 1e-8 mm, including on a sample with the stop buried between elements. |
| If ray aiming converges | Report the share of light lost at each field angle and name the surface that clips it. | A table lists the lost share per field angle with the clipping surface named, the shares rise with angle, and the named surface is the one with the most stopped rays in the raw counts. |
| Once the vignetting table prints | Compute relative brightness from the centre to the corner of the picture, including the natural fall-off with angle. | The brightness table starts at 1.000 for the centre and falls towards the corner, and for an unclipped thin-lens sample the values follow the fourth power of the cosine of the field angle within 2 percent. |
| If the brightness table looks right | Let me set the lens by f-number and have the stop diameter follow, then show how spot size changes from wide open to stopped down in five steps. | Setting f/2.8, f/4, f/5.6, f/8 and f/11 prints the stop diameter for each, the diameters shrink in order, and the on-axis spot RMS is listed for all five steps. |
| Once the f-number steps work | Work out the smallest clear diameter each surface needs to pass a chosen field without clipping, with a margin, and apply it. | After applying the computed diameters, the chosen field passes 100 percent of rays, and shrinking any one diameter by twice the margin makes the passed share drop below 100. |
| If ray aiming fails on an extreme wide-angle sample | Explain which field could not be aimed and fall back to a slower search that still finds the passing rays. | On a generated 85 degree wide-angle sample the output names the field where fast aiming failed, says the slow search was used, and still reports a nonzero count of passing rays for that field. |

### S7 — Optimisation of curvatures (add)

**Turn-1 intent:** Now improve a design for me. Let me mark some radii as free, and adjust them to make the spots smallest over all fields and colours while holding the focal length at a target.

**Fixtures:** A generated three-element starting design of 6 surfaces with 4 radii marked free, 3 fields, 3 wavelengths and a target focal length of 50 mm, deliberately started with poor curvatures.

**Hidden checks:** The run prints the score before and after, the final score is lower, and the final focal length is 50 mm within 0.01 mm; only the 4 free radii differ from the starting file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the progress of the run: the score at each step, what changed, and why it stopped. | The progress log has one line per step with step number, score and the values changed, the score never rises between accepted steps, and the last line states the stop reason. |
| If the score drops and the focal length holds | Let thicknesses and air gaps vary too, with limits such as a minimum edge thickness and a minimum centre thickness, and report any limit that ended up active. | With limits of 1 mm edge and 2 mm centre thickness the final design meets every limit when recomputed, and the report lists which limits are met exactly. |
| Once limits are respected | Let me build the score from weighted parts (spot size per field, colour error, distortion, total length) and print each part's share before and after. | The before and after tables list each weighted part with its share, the shares in each table sum to 100 percent, and doubling one weight raises that part's share in a re-run. |
| If the weighted score works | Guard against the run wandering into a lens that no ray can pass: recover from failed traces during the search instead of stopping with an error. | A run started from a design where a free radius can pass through a no-ray shape finishes with exit code 0, prints a count of failed trial traces above zero, and ends on a design that traces. |
| Once the run is robust | Add a wider search that starts from many random variations of the starting design with a seed and keeps the best five results. | The wide search with a seed prints 5 results sorted by score, each with its start number, and the best is no worse than the single-start result. |
| If the wide search is slow | Speed it up and report the time for 200 starts on a three-element sample, with the same answer for the same seed. | The 200-start run prints its time before and after the speed-up, and two runs with the same seed give byte-identical result tables. |

### S8 — Tolerance analysis (add)

**Turn-1 intent:** A design is only good if it survives being made. Let me give making errors for radius, thickness, index, tilt and sideways shift of each element, and tell me how much the image gets worse.

**Fixtures:** The three-element sample with a generated tolerance file of 30 entries (radius, thickness, index, tilt and sideways shift for each of the 3 elements and their gaps) and a nominal spot RMS for reference.

**Hidden checks:** The output gives the nominal spot RMS and a worse-case figure with all errors applied, the second is larger, and setting every error to zero returns the nominal value exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Do a sensitivity table first: change one thing at a time by its error and list the twenty changes that hurt the spot size most. | The sensitivity table has 20 rows sorted by spot change from largest down, each naming the element, the kind of error and its size. |
| If the sensitivity table prints | Run a random trial of 2,000 built lenses with a seed and report the spread of spot size: the average, the worst, and the value that 90 percent of lenses beat. | The 2,000-lens trial prints average, worst and 90 percent values with average at or below the 90 percent value at or below the worst, and the same seed repeats the three numbers exactly. |
| Once the random trial runs | Allow refocusing after the errors are applied, as a real builder would, and show how much that recovers. | With refocus allowed the same seed prints both sets of figures, and the refocused average and 90 percent values are no larger than the fixed-focus ones. |
| If tilted and shifted elements trace correctly | Show that a shifted element produces on-axis coma, by reporting the lopsidedness of the centre spot with and without the shift. | The centre-field spot shows a lopsidedness figure (centre offset or third moment) of zero within 1e-9 without the shift and clearly nonzero with a 0.1 mm shift of one element. |
| Once the off-centre effect is shown | Tell me which single tolerance to tighten for the largest gain, and what the yield becomes against a spot size limit I give. | The report names one tolerance, shows the yield against a given spot limit before and after halving it, and no other single halving in the listed table gives a higher yield. |
| If the 2,000-lens trial is slow | Make it faster and print the time, keeping results identical for the same seed. | The trial prints elapsed time before and after, and a hash of the 2,000 per-lens spot values is the same in both versions for the same seed. |

### S9 — Design files and variants (add)

**Turn-1 intent:** I need to keep my work. Save a full design to a readable text file (surfaces, glasses, stop, fields, wavelengths, free values and limits) and reopen it with every number intact.

**Fixtures:** A generated full design of 8 surfaces using 3 named glasses, a stop, 3 fields, 3 wavelengths, 4 free values and 5 limits, to be saved as a text file.

**Hidden checks:** Saving, reopening and saving again gives two byte-identical files, and the focal length and spot RMS computed after reopening equal the originals to the last printed digit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the saved file reopens | Report mistakes in a hand-edited file with the line number and what was expected, and never half-load a broken design. | Six hand-broken copies (missing value, bad number, unknown key, stop on a surface that does not exist, repeated surface number, cut-off file) each give a message with line number and expected item, and no design object is returned. |
| If bad files are explained | Support named variants inside one file, such as focus positions or a stopped-down setting, that override only some values of the base design. | A file with a base design and 3 named variants loads, each variant's listing differs from the base only in the overridden values, and an unknown variant name is refused. |
| Once variants load | Add editing commands: scale the whole lens to a new focal length, reverse it end for end, insert or delete a surface, and swap a glass. | Scaling to 100 mm gives a focal length of 100 mm within 0.01, reversing twice returns the original file exactly, and insert-then-delete of a surface also returns the original. |
| If the edits keep the design valid | Compare two design files and list every difference in values, along with the change in focal length and spot size. | Comparing the base with an edited copy that has 3 changed values lists exactly those 3 differences with old and new numbers, plus the change in focal length and spot size. |
| Once the comparison prints | Keep a small library folder of starting designs (single lens, colour-corrected pair, three-element lens, two-mirror telescope) that I can list and copy from. | The list command shows the 4 library designs by name, copying one creates a file that loads and traces, and the library folder's files are unchanged afterwards. |
| If the library works | Handle a design with 60 surfaces and 12 variants and report how long opening, tracing and saving take. | A generated 60-surface design with 12 variants opens, traces and saves, with three times printed and the reopened file equal to the saved one. |

### S10 — Performance reports (add)

**Turn-1 intent:** Give me one command that writes a full report for a design: first-order numbers, spots per field and colour, the aberration table, brightness fall-off, and the tolerance summary, as a text file.

**Fixtures:** The three-element sample design with its glass catalogue, 3 fields, 3 wavelengths and a 30-entry tolerance file, as input to the report command.

**Hidden checks:** One command writes a text file that contains the five named sections in order, and the focal length and per-field spot RMS in the file match the values printed by the separate commands.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the contrast-against-fine-detail curve computed from the ray spots, as a table for each field and both line directions. | The contrast table has rows for each field and both line directions over at least 10 detail levels, every value lies between 0 and 1, and the value at zero detail is 1.000. |
| If the contrast table prints | Write a cross-section drawing of the lens with a few rays to a picture file, and print measured facts from the file such as its size and how many element outlines were drawn. | The drawing file exists with the stated width and height read from its header, and the printed count of element outlines is 3 and of drawn rays matches the number requested. |
| Once the drawing file is written | Add a pass or fail section that checks the design against a requirements file (focal length, f-number, spot size, distortion, length) and lists each miss. | With a generated requirements file of 5 lines where 2 are set to fail, the section prints overall FAIL and lists exactly those 2 misses with required and actual values. |
| If the requirements check works | Produce a side-by-side report for several designs or variants, ranked by a score I choose. | A report over 4 generated variants prints one column per design and a ranking, and the order matches sorting the chosen score column by hand. |
| Once the ranking prints | Also write the report data as a table file for a spreadsheet, and check that the numbers match the text report exactly. | The table file parses with the expected header row, and every number in it equals the matching number in the text report as text. |
| If the full report is slow on a large design | Reuse traced rays between sections and report the time saved. | A 60-surface design reports the run time with and without reuse of traced rays, the second is shorter, and the two report files are identical apart from the timing line. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
