# crystal-structure-and-diffraction-calculator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Six generated structure files: a cubic cell with edge 4, a tetragonal, an orthorhombic and a hexagonal cell, a monoclinic cell with one angle of 100 degrees, and a triclinic cell (edges 5, 6, 7 and angles 80, 95, 105) whose volume is worked by hand in the test. |
| 2 | Generated structure files for rock salt, diamond, a cubic perovskite, a hexagonal close-packed metal and rutile, each given as generating operations and 1 to 3 starting atoms, plus one atom at a general position in the rock salt group. |
| 3 | The generated rock salt structure with edge 5.6402, diamond with edge 3.5668, the triclinic test cell holding 4 atoms at hand-chosen positions, and a generated orthorhombic structure of 40 atoms. |
| 4 | Rock salt with edge 5.6402 and silicon in the diamond structure with edge 5.4310, close-packed, body-centred and simple cubic metals built from touching spheres, and a built-in table of atomic weights. |
| 5 | A generated set of 250 damaged structure files (cut off mid-line, repeated keywords, a cell line after the atoms, positions of 1e30, not-a-number values, 2,000,000 atom lines, mixed line endings, bytes that are not text) and 1,000 randomly generated valid structures from a seed. |
| 6 | Silicon in the diamond structure with edge 5.4310, rock salt, a body-centred metal and the hexagonal metal, a wavelength of 1.5406 angstroms, and a test mode where every atom scatters with strength 1 at all angles so the answers are known exactly. |
| 7 | Silicon and rock salt at a wavelength of 1.5406, a pattern range of 10 to 90 degrees in steps of 0.01, which is 8,001 points, and a generated two-phase mixture of the two. |
| 8 | A generated supercell of 216,000 atoms (rock salt 30 by 30 by 30 with seeded nudges and 2 percent of sites emptied), a 2,000-atom low-symmetry cell with 192 operations to expand, a list of all reflections of the supercell below 60 degrees, the supercell's powder pattern from 10 to 60 degrees in steps of 0.01, which is 5,001 points, and result files saved before the work. |
| 9 | A generated noisy silicon pattern made with a cell edge of 5.4335, a zero shift of 0.03 and seeded counting noise; a generated mixture pattern with 70 percent of one phase by weight; and 20 repeat patterns with different noise seeds. |
| 10 | 50 saved runs covering every command (structure summaries, expansions, bond tables, supercells, reflection lists, patterns and fits) with their printed output and written files saved before the work starts, plus the 216,000-atom supercell for comparing timings. |
