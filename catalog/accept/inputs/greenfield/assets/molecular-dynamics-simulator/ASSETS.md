# molecular-dynamics-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated cubic box of side 10 units holding 500 atoms at seeded random positions with seeded random speeds. |
| 2 | A generated box of 864 atoms on a regular lattice, nudged by small seeded random shifts, with a cut-off of 2.5 atom sizes. |
| 3 | A generated lattice of 500 atoms at a density of 0.8 and a starting temperature of 1.0 in reduced units, with a time step of 0.005. |
| 4 | A generated solid lattice of 864 atoms at density 0.85 starting at temperature 0.3, with target temperatures 0.5, 1.0 and 1.5. |
| 5 | A generated liquid-like sample of 4,000 atoms at density 0.8 after a short mixing run, with the all-pairs energy and forces saved as the reference. |
| 6 | A generated molecule file describing a four-atom chain with three bonds, two angles and one twist, and a box holding 50 copies. |
| 7 | A generated liquid sample of 2,048 atoms at density 0.8 and temperature 1.0, already settled by a 5,000-step run. |
| 8 | A generated run of 1,000 atoms over 2,000 steps with positions to be saved every 20 steps, giving 100 frames. |
| 9 | A generated liquid sample of 100,000 atoms at density 0.8 with seeded speeds, plus a small 4,000-atom copy for quick checks. |
| 10 | A generated table of six state points for the simple liquid, each with density, temperature and the expected energy and pressure taken from the program's own long reference runs. |
