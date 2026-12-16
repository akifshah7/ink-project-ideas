# chemical-process-flowsheet-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated compound file of 12 compounds (name, formula, molar mass) and three generated plant files: two feeds into a mixer followed by a 30/70 splitter; a 40-unit chain of mixers and splitters; and a randomly wired 300-unit plant without loops made from a seed. |
| 2 | Generated property constants for the 12 compounds (heat capacity polynomial, three-constant vapour pressure equation, heat of vaporisation, critical temperature and pressure, acentric factor, heat of formation) and 5,000 generated flash cases over mixtures of 2 to 12 compounds, including 500 single-phase cases and 300 with trace compounds below a fraction of 1e-10. |
| 3 | A generated 25-unit once-through plant making methanol from carbon monoxide and hydrogen (feed compression, heating, a reactor, cooling, a flash drum, a let-down valve) and 200 single-unit cases with random conditions for each unit type. |
| 4 | The methanol plant closed into a loop with a recycle compressor and a purge (30 units, one loop); a generated 60-unit plant with three nested loops; and 50 seeded random plants of 50 to 300 units with one to six loops each. |
| 5 | 20,000 generated flash cases concentrated on hard spots (within 0.01 K of bubble and dew points, near the critical point, one compound at a fraction of 1e-15, pressures from 0.01 to 300 bar); 500 random plants; 120 malformed files of every kind the program reads; and six hand-worked cases built into the tests. |
| 6 | The methanol loop plant with three specifications (purge fraction adjusted to hold 5 percent inerts in the recycle, cooler duty adjusted for a 40 C drum, feed ratio adjusted for a hydrogen to carbon monoxide ratio of 2.05 at the reactor inlet) and a two-input sweep of 15 by 15 points. |
| 7 | 60 saved plants covering every unit, property method, loop method and specification so far, with their stream tables, convergence histories and reports saved before the work begins, each file under 500 KB. |
| 8 | Three generated cases: a nearly ideal two-compound split on 20 stages; a five-compound feed on 40 stages with a side draw; and the alcohol and water pair with its built-in azeotrope on 30 stages. |
| 9 | A generated 400-unit plant (four loops, two 40-stage columns, 12 compounds) that makes about two million flash calls from a cold start, timed in memory with nothing but its 300 KB stream table saved; and the 60 saved plants as the reference for unchanged results. |
| 10 | The methanol loop plant with a product column (45 units); a generated sizing file (heat-transfer coefficients by service, hold-up times, a flooding factor, cost curves with size exponents, utility prices); and four case variants differing in pressure and purge. |
