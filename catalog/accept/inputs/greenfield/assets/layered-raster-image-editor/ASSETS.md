# layered-raster-image-editor fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Generated test pictures from fixed seeds: a 256 by 256 grey ramp, a 640 by 480 colour chart of 24 flat patches, a checkerboard of 8-pixel squares, and a 100 by 60 picture where every pixel's value encodes its own position. |
| 2 | Generated layers: two 256 by 256 pictures forming every pair of grey values from 0 to 255, a half-transparent red square, and a table of expected results for each blend mode on 20 chosen value pairs worked out from the written formulas. |
| 3 | A generated 400 by 400 picture of 5 flat coloured regions with known pixel counts including a ring and two touching blobs, the colour chart, and a soft-edged white disc of radius 80. |
| 4 | The grey ramp, the chart, a generated picture of a single white pixel on black, a sharp black and white step edge, and a flat grey picture with 2 percent of pixels turned into seeded black or white speckles. |
| 5 | A fixed set of 60 edit scripts saved in scratch/ with their output pictures and printed measurements before the tidy-up starts, covering file layouts, resizing, every blend mode, selections, masks, every filter and every tone adjustment. |
| 6 | A generated document of 8 layers at 1,000 by 800 built by a script of 40 edits, with the checksum of the mixed picture recorded after every edit by a separate plain run of the first n steps. |
| 7 | A generated folder in scratch/ of at least 200 broken files from a fixed seed: 120 picture files across the layouts and bit depths and 80 document files, each damaged in one named way with the message expected. |
| 8 | A generated portrait-like test picture of smooth shaded regions with seeded fine texture and 30 planted dark blemishes of radius 4 at recorded positions, plus a flat grey picture for measuring single strokes. |
| 9 | A generated 12,000 by 8,000 document of 20 layers with masks and mixed blend modes, a script of 25 timed edits, and the checksums of every result saved in scratch/ before any change. |
| 10 | A generated folder of 300 test pictures of mixed sizes and bit depths from a fixed seed, of which 6 are deliberately damaged files and 10 have a planted colour cast of known strength. |
