# cellular-automata-laboratory fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated 64 by 64 grid with a seeded random 30 percent of cells on, plus three hand-made small patterns: a still block, a three-cell blinker and a five-cell traveller. |
| 2 | A generated rule file of about 20 lines in the new language describing a three-state rule with conditions on the north and east neighbours, and a 16 by 16 seeded grid to step it on. |
| 3 | A generated starting pattern of about 40 cells that sends out a new traveller every 30 steps, so the live count grows without end. |
| 4 | The generated ever-growing pattern from the sparse-grid session and a generated 256 by 256 seeded random field. |
| 5 | A generated 4,096 by 4,096 seeded random field at 30 percent density and the ever-growing pattern from the sparse-grid session, with the checksum after 1,000 steps and the exact population at step one trillion saved to scratch/ before any change. |
| 6 | A generated set of 20 patterns from 3 by 3 up to 200 by 200 cells at seeded random densities, each with a rule and two comment lines. Plus a generated set of 12 small patterns with known fates: three that die, three that freeze, three that repeat with periods 2, 3 and 15, and three that travel. |
| 7 | A set of 40 seeded sample commands covering every feature so far (each engine, each kind of rule, edge choices, big jumps, far coordinates, the three file forms, library searches, fate detection, a census), with their outputs and checksums saved to scratch/ before the tidy-up. |
| 8 | A generated list of 20 seeded random birth and survival rules and, for each, 10 seeded random 128 by 128 starts. Plus the rule with birth on 3 and survival on 2 or 3 with 50 seeded random starts of 256 by 256 at 50 percent density. |
| 9 | Generated copies of every kind of file (rule files, patterns in all three forms, the library index), each damaged on purpose in many ways and kept in scratch/. Plus 1,000 seeded random pattern-and-rule cases placed across region borders, power-of-two boundaries and far coordinates, a 100,000,000-cell random field, and awkward cases: an empty pattern, a single cell, a rule that switches empty space on. |
| 10 | A generated notebook file with six steps: load a rule, load two patterns, run each 1,000 steps, and measure population and bounding box. |
