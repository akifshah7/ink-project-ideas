# power-grid-load-flow-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated network file of 300 substations at three voltage levels, 410 lines, 60 transformers, 45 generators and 220 loads, all with ratings. |
| 2 | A generated 12-substation ring-and-branch network with 3 generators and 9 loads, small enough to solve by hand. |
| 3 | The generated 12-substation network with line resistances and reactive loads added, plus the 300-substation case. |
| 4 | The solved 300-substation case with 8 lines deliberately rated below their flow and 5 substations with planted low voltages. |
| 5 | A generated set of 45 generators with lowest and highest output and cost curves, serving a total load of 6,200 megawatts. |
| 6 | The solved 300-substation case with 515 single outages to try: every line, transformer and generator in turn. |
| 7 | The 300-substation case with 20 tap-changing transformers, 6 capacitor banks and 12 substations starting below the voltage band. |
| 8 | The 300-substation case with a generated list of 6 outages that cuts the network into four pieces, one of them with no generator. |
| 9 | The 300-substation base network with four generated option files: a new line, a new 400 megawatt generator, load scaled up 12 percent, and a low-load hour. |
| 10 | A generated study folder with the 300-substation network, its solved state, the breach list, an outage ranking and three option results. |
