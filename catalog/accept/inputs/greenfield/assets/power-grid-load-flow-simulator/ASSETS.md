# power-grid-load-flow-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | samples/ieee-cases/: the IEEE 14, 30, 57 and 118 bus test cases as published, each carrying its solved voltages and angles. Plus a generated network file of 300 substations at three voltage levels, 410 lines, 60 transformers, 45 generators and 220 loads, all with ratings. |
| 2 | A generated 12-substation ring-and-branch network with 3 generators and 9 loads, small enough to solve by hand. |
| 3 | samples/ieee-cases/: the IEEE 14, 30, 57 and 118 bus test cases with their published solved voltages and angles. Plus the generated 12-substation network with line resistances and reactive loads added, and the 300-substation case. |
| 4 | samples/ieee-cases/: the four published test cases with their solved voltages and angles, plus copies of them damaged on purpose in scratch/ (a row cut short, a section end marker missing, text where a number belongs). Plus generated networks chosen to be hard: load close to collapse, a line with almost no impedance, a substation hanging on one weak line, and a 50,000-substation network. |
| 5 | The solved 300-substation case with 8 lines deliberately rated below their flow and 5 substations with planted low voltages. Plus the same case with 20 tap-changing transformers, 6 capacitor banks and 12 substations starting below the voltage band. |
| 6 | A generated set of 45 generators with lowest and highest output and cost curves, serving a total load of 6,200 megawatts. |
| 7 | A set of 40 sample commands covering every feature so far (loading, summaries, quick solves, factors, full solves on generated and published cases, limit checks, controls, dispatch), with their outputs saved to scratch/ before the tidy-up. |
| 8 | The solved 300-substation case with 515 single outages to try: every line, transformer and generator in turn. Plus a generated list of 6 outages that cuts the same network into four pieces, one of them with no generator. |
| 9 | The generated 10,000-substation network with every line, transformer and generator taken out in turn, and the results file from the first run saved to scratch/ before any change. |
| 10 | The 300-substation base network with four generated option files: a new line, a new 400 megawatt generator, load scaled up 12 percent, and a low-load hour. Plus a study folder that gathers the network, its solved state, the breach list, an outage ranking and the option results. |
