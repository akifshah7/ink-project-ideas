# phylogenetic-tree-builder fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A simulated alignment of 8 species and 10,000 sites with its true tree saved alongside, a second of 40 species and 2,000 sites, and a hand-written alignment of 5 sequences and 12 sites used for exact counts. |
| 2 | The simulated 8-species alignment, a simulated alignment of 20 species and 20,000 sites with its true tree, an exact table of path lengths taken straight from a generated 20-leaf tree, and a generated clock-like tree where every leaf is the same distance from the root. |
| 3 | A simulated alignment of 1,000 species and 2,000 sites, which means 499,500 pairs, with its true tree, plus the distance table and neighbour-joining tree for a 200-species subset saved before the work starts. |
| 4 | A generated set of 200 trees of 50 species, pairs of trees built to be exactly 1, 2 and 5 neighbour swaps apart, and a pair of 50-species trees with nothing in common. |
| 5 | Simulated alignments of 4, 5 and 6 species with 200 sites for exact checks, a simulated 20-species alignment of 20,000 sites with its true tree and branch lengths, and a set of 12 hand-chosen branch lengths from 0 to 10. |
| 6 | 40 saved runs covering summaries, both distance trees, rerooting, pruning, comparison, summary trees, drawings and likelihood fits under each model, with their printed output and written files saved before the work starts, plus the 1,000-species alignment for comparing timings. |
| 7 | A generated set of 300 awkward and damaged tree texts, a comb-shaped tree of 50,000 species, 500 random trees of 6 species with random branch lengths, and 200 random alignments with extreme properties from a seed. |
| 8 | A simulated alignment of 30 species and 5,000 sites with its true tree, a harder one of 30 species and 300 sites, and 10 random starting trees for the first alignment. |
| 9 | A simulated alignment of 20 species and 2,000 sites whose true tree has one planted branch of near-zero length among otherwise long inner branches, 200 resamples from a seed, and the neighbour-joining and likelihood trees of the original data. |
| 10 | Three simulated genes of 40 species, with 1,500, 900 and 2,400 sites and different rate ratios but one shared true tree, a run file naming them, and a folder of 50 smaller simulated gene alignments of 12 species. |
