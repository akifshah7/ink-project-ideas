# lens-system-designer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated two-element lens of 4 surfaces (radii, thicknesses, glass indexes 1.52 and 1.62, clear diameter 20 mm) plus two rays: one along the axis and one tilted by 5 degrees starting 3 mm off the axis. |
| 2 | A generated thin-lens case (two surfaces with radii +100 and -100 mm, index 1.5, thickness 0.001 mm) and a thick two-element sample of 4 surfaces, with object distances of 200 mm and 1,000 mm. |
| 3 | A generated single lens of focal length 100 mm at f/4 and one field point 5 degrees off the axis, traced with a bundle of 1,000 rays filling the aperture. |
| 4 | A generated folder scratch/awkward/ of at least 40 awkward prescriptions, each with a one-line note of the expected outcome (a clean result, or a refusal naming the surface and the reason), plus the earlier samples as a control group. |
| 5 | An invented catalogue file of 40 glasses with made-up names, three dispersion coefficients each and a valid wavelength range, plus the two-element sample rewritten to refer to glasses by name. |
| 6 | 40 saved outputs in scratch/before/: 8 generated designs times 5 commands (trace, first-order numbers, aberration table, spot table, vignetting table), captured before the tidy-up starts. |
| 7 | A generated three-element starting design of 6 surfaces with 4 radii marked free, 3 fields, 3 wavelengths and a target focal length of 50 mm, deliberately started with poor curvatures. |
| 8 | The three-element sample with a generated tolerance file of 30 entries (radius, thickness, index, tilt and sideways shift for each of the 3 elements and their gaps) and a nominal spot RMS for reference. |
| 9 | A generated ten-surface lens with 3 fields, 3 wavelengths, 6 free values and a 50-entry tolerance file in scratch/speed/, the three timed jobs, and their result tables saved before the pass. |
| 10 | A generated full design of 8 surfaces using 3 named glasses, a stop, 3 fields, 3 wavelengths, 4 free values and 5 limits, to be saved as a text file. |
