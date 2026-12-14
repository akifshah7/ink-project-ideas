# structural-frame-analyser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A hand-worked three-bar roof truss written by the project: supports 4 m apart, apex 1.5 m up at mid-span so each rafter is 2.5 m long, 12 kN downward at the apex, pinned at the left and on a roller at the right. Plus a generated parallel-chord bridge truss of 10 panels with 22 joints and 41 bars, loaded at every bottom joint. |
| 2 | A hand-worked cantilever 3 m long with a bending stiffness of 16,000 kN square metres and 10 kN downward at the tip, and a generated single-bay portal frame 6 m wide and 4 m high with fixed feet and a sideways load at the top. |
| 3 | A hand-worked tripod of three equal bars from a joint 3 m above the ground to feet on a circle of radius 4 m, each bar 5 m long, carrying 30 kN downward; a 3 m cantilever with bending stiffness 16,000 kN square metres about one axis and 4,000 about the other, loaded sideways each way and twisted by 2 kNm at the tip with a twisting stiffness of 770 kN square metres; and a generated four-legged lattice tower of 20 levels. |
| 4 | A generated building frame of 40 storeys on a 29 by 29 grid of columns, 33,640 free joints and 201,840 unknowns, under self-weight and a sideways load, saved in scratch/; plus the hand-worked cases from the earlier sessions to confirm nothing else moved. |
| 5 | A generated symmetric two-bay, three-storey plane frame with five load cases, dead, imposed, snow, wind from the left and wind from the right, and a combinations file of 8 combinations such as 1.35 times dead plus 1.5 times imposed plus 0.75 times snow. |
| 6 | A generated folder in scratch/ of at least 150 broken model and combination files from a fixed seed, each damaged in one named way with the message expected for it, plus the clean hand-worked and generated models from the earlier sessions. |
| 7 | A generated section table of 60 sections, I-shapes, rectangular hollow sections and round tubes with their dimensions; the three-storey frame with its combinations; and hand-worked single members: a tie of 2,000 square millimetres with a strength of 275 N per square millimetre, and a 4 m column pinned at both ends with a bending stiffness of 1,600 kN square metres. |
| 8 | A fixed set of 50 runs saved in scratch/ before the tidy-up starts: the hand-worked trusses and beams, the tower, the three-storey frame with combinations, envelopes, member checks and sizing, and the large frame's first 100 joint movements, with every result file and printed report kept. |
| 9 | The 4 m column pinned at both ends with a bending stiffness of 1,600 kN square metres, split into 8 pieces, carrying 400 kN along its length and 1 kN sideways at mid-height; the three-storey frame; and a generated unbraced plane frame of 10 storeys and 3 bays. |
| 10 | A generated folder of 20 model files in scratch/: 14 that pass every check, 4 with overstressed members, 1 that is unstable and 1 with a mistake in the file. |
