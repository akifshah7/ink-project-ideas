# colour-management-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated chart of 24 named patches with screen values chosen in a test, and a table of their values in every other form worked out separately by plain slow arithmetic written in the test from the published formulas, plus 10,000 seeded random screen colours. |
| 2 | A table of 34 colour pairs with their refined difference worked out step by step in a test from the written formula, the 24-patch chart as a 600 by 400 image, and the chart's values under two different whites computed by slow arithmetic in a test. |
| 3 | A generated 12,000 by 9,000 16-bit image of smooth gradients, seeded noise and the 24 patches repeated, a second copy with small seeded shifts, and checksums of every converted result saved in scratch/ before any change. |
| 4 | Generated description files for a standard screen, a wide-range screen and two made-up presses, coated and uncoated paper, each press built from a simple ink-mixing model in the generator sampled on a 9-step grid of 6,561 ink combinations, plus 2,000 seeded ink combinations with their modelled colours. |
| 5 | A generated set of 200,000 edge and random colours from a fixed seed covering every space's corners, edges and just-outside values at 8 and 16 bits, with expected values from slow reference arithmetic written separately in the tests. |
| 6 | A generated test image of smooth sweeps through every hue at rising strength, half of it beyond the coated press's range, a set of 5,000 seeded colours with a known in or out answer from the generator's press model, and the 24-patch chart. |
| 7 | A generated swatch book of 1,500 named colours with ink recipes from a fixed seed, a generated poster image made from exactly 8 flat colours with a little noise in known proportions, and a list of 200 colours to match. |
| 8 | A table of 30 colour pairs with contrast ratios worked out by hand-style arithmetic in a test, a generated palette of 10 colours containing 2 planted pairs that differ mainly in red against green, and a generated test image of coloured dots forming a figure against a background that differ only along the red-green axis. |
| 9 | A fixed set of 90 runs saved in scratch/ before the tidy-up starts: conversions of the chart between every pair of spaces and devices, differences, mapped images, extracted and repaired palettes, contrast grids and simulations, with every table and image kept. |
| 10 | A generated folder of 60 job images of mixed sizes from a fixed seed, of which 8 have planted problems of known kinds: vivid areas out of range, total ink over the limit after conversion, missing side files and a wrong colour space, plus the chart and sweep images. |
