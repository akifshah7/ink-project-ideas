# photomosaic-composer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generator command that writes seeded pictures: 40 of sizes from 1 by 1 to 3,000 by 2,000 with gradients, blobs, stripes and noise, in 8-bit grey, 8-bit colour, colour with transparency and 16-bit colour, each with a side file holding the pixel checksum and per-channel sums computed by the generator. |
| 2 | A generator that writes a seeded tile library of 20,000 small pictures between 48 and 200 pixels on a side in several subfolders: flat colours, two-colour splits at 8 angles, gradients, spots and textures, with a manifest giving each tile's true mean colour and its kind; 300 of them are exact duplicates and 40 are damaged files. |
| 3 | A generated target of 2,400 by 1,600 pixels with smooth gradients, a few hard-edged shapes and a face-like arrangement of blobs; the 19,960-tile library; and a tiny hand-worked case of a 2 by 2 cell target with 5 flat tiles whose correct choice per cell is worked out on paper. |
| 4 | A generated target of 3,000 by 2,000 pixels made of text-like strokes, diagonal bands and concentric rings on smooth backgrounds; the 19,960-tile library whose manifest records each split tile's edge angle; and a 16-cell hand-worked case with the right tile for each cell known. |
| 5 | A generated library of 50,000 tiles with thumbnails and shape measures, and a generated 9,000 by 6,000 target cut into 240 by 160 cells, 38,400 in all, which is 1.92 billion tile comparisons done the plain way; the placement file from the plain build is kept as the reference. |
| 6 | The 38,400-cell job and 50,000-tile library; a sky-heavy generated target where a third of the cells are nearly the same blue; a small library of 500 tiles to force scarcity; and a hand-worked case of 6 cells and 4 tiles where the best assignment under a limit of 2 uses is known. |
| 7 | A seeded fault generator producing 500 awkward jobs: libraries of 0, 1 and 2 tiles, all-identical tiles, tiles of 1 by 1 pixel, a 1 by 1 target, a target 1 pixel tall and 20,000 wide, cells larger than the picture, 16-bit targets with 8-bit tiles, transparent tiles, and index files that no longer match their folder. |
| 8 | The 38,400-cell placement, the 50,000-tile library at original sizes, and a print request of 150 by 100 cm at 300 dots per inch, which is 17,717 by 11,811 pixels or about 209 million pixels; plus a small 12-cell job whose full output is also built the simple in-memory way for comparison. |
| 9 | A saved set of 40 jobs made before the tidy-up, covering the uniform and detail-led grids at several cell sizes and every rule setting, matching weight, adjustment and output kind at small sizes, with their placement files, picture checksums, score reports and messages; plus the 38,400-cell job's placement and timing table. |
| 10 | The 3,000 by 2,000 stroke target and the 9,000 by 6,000 target; the 50,000-tile library whose tiles have original shapes from 1:2 to 2:1 recorded in the index; and for each layout a small hand-countable case of at most 20 cells. |
