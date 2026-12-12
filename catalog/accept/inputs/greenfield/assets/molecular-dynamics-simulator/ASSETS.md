# molecular-dynamics-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated cubic box of side 10 units holding 500 atoms at seeded random positions with seeded random speeds. |
| 2 | A generated box of 864 atoms on a regular lattice, nudged by small seeded random shifts, with a cut-off of 2.5 atom sizes. |
| 3 | A generated lattice of 500 atoms at a density of 0.8 and a starting temperature of 1.0 in reduced units, with a time step of 0.005. Plus a generated solid lattice of 864 atoms at density 0.85 starting at temperature 0.3, with target temperatures 0.5, 1.0 and 1.5. |
| 4 | A generated liquid-like sample of 4,000 atoms at density 0.8 after a short mixing run, and a 32,000-atom one made the same way, with the all-pairs energy and forces of each saved to scratch/ as the reference. |
| 5 | A generated molecule file describing a four-atom chain with three bonds, two angles and one twist, and a box holding 50 copies. |
| 6 | A set of 40 seeded sample runs covering every feature so far (fills, mixtures, table forces, fixed-energy runs, each temperature method, melting, neighbour lists, chains, rigid bonds, charges), with their energy logs and final arrangements saved to scratch/ before the tidy-up. |
| 7 | A generated liquid sample of 2,048 atoms at density 0.8 and temperature 1.0, already settled by a 5,000-step run. Plus a generated run of 1,000 atoms over 2,000 steps with positions to be saved every 20 steps, giving 100 frames. |
| 8 | Generated copies of every kind of input (arrangement file, molecule file, pair table, run input file, trajectory, restart point), each damaged on purpose in many ways and kept in scratch/. Plus seeded random arrangements for cross-checks, a 1,000,000-atom sample, and starts chosen to go wrong: overlapping atoms, a far too large time step, a single atom, an empty box. |
| 9 | A generated liquid sample of 100,000 atoms at density 0.8 with seeded speeds, plus a small 4,000-atom copy for quick checks, with the one-thread energy log of each saved to scratch/ before the change. |
| 10 | A generated table of six state points for the simple liquid, each with density, temperature and the expected energy and pressure taken from the program's own long reference runs. |
