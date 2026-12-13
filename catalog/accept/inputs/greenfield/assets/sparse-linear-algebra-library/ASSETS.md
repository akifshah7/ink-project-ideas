# sparse-linear-algebra-library fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Generated grid matrices from a 100-point line up to a 300 by 300 plane grid with 90,000 unknowns and a 40 by 40 by 40 block with 64,000, plus 50 small random sparse matrices of size 20 to 60 whose products are checked against a plain full-matrix multiply inside the tests. |
| 2 | The plane grid of 90,000 unknowns and the block of 64,000 with right-hand sides manufactured from a known smooth solution, and a generated non-symmetric flow-like matrix of 90,000 unknowns with a sideways drift term. |
| 3 | The line, plane and block grid matrices at sizes from 1,000 to 90,000 unknowns with manufactured solutions, and 100 small random symmetric positive matrices checked against a plain full-matrix factorisation inside the tests. |
| 4 | Generated matrices of 1,000,000 unknowns for the plane and block cases with manufactured right-hand sides, and stored solutions and iteration counts at 250,000 unknowns taken before any change; timings come from an optimised build. |
| 5 | The plane and block grids at 40,000 to 1,000,000 unknowns, the random mesh-like matrices of 200,000 unknowns, and a 15 by 15 grid whose best-known fill figures under each ordering are worked out and stored in the tests. |
| 6 | The plane grid of 1,000,000 unknowns, the jump-coefficient grids of 250,000 unknowns with contrasts of 1e3 and 1e6, and the drift matrix of 90,000 unknowns, all with manufactured solutions. |
| 7 | Sixty saved solves from earlier sessions covering every method, ordering and preconditioner on matrices up to 250,000 unknowns, with their stored solutions, residual histories, iteration counts and fill reports taken before the reshaping. |
| 8 | The drift matrices at 90,000 and 250,000 unknowns, a generated circuit-like matrix of 100,000 unknowns with zero diagonal entries, 100 small random general matrices checked against a plain full-matrix LU in the tests, and a family of matrices with known condition numbers from 1e2 to 1e14. |
| 9 | A seeded generator of 3,000 small sparse systems of size 5 to 200 in six classes (symmetric positive, symmetric indefinite, general, singular, nearly singular, badly scaled by factors up to 1e200), each with a manufactured solution and a full-matrix reference; and a set of 40 hand-written awkward inputs with the expected outcome of each. |
| 10 | Plane grids of 62,500, 250,000, 1,000,000 and 4,000,000 unknowns, block grids up to 1,000,000, the jump-coefficient grids with contrast 1e6 and the stretched grids, all with manufactured solutions. |
