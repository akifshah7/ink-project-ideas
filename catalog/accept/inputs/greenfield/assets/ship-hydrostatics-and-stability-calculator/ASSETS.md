# ship-hydrostatics-and-stability-calculator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three generated offset tables with known answers (a box barge 100 by 20 by 10 m; a triangular-section wedge; a hull whose half-breadth is a product of parabolas along the length and depth, whose volume is four ninths of length times beam times draft) and a generated ship-like form of 120 m with 41 stations and 25 waterlines. |
| 2 | The box barge, the parabolic hull and the 120 m ship form; drafts from 1 to 9 m in steps of 0.25 m (33 rows) and trims of -2, 0 and +2 m. |
| 3 | 300 generated hulls from families with closed-form volumes and centres (boxes, wedges, parabolic forms, half-cylinders, cones) at coarse and fine station counts; 40 awkward ship-like forms (extreme flare, tumblehome, a tunnel stern, twin skegs, a draft exactly on a knuckle); and 80 malformed files. |
| 4 | The box barge and a circular-section cylinder as known cases, and the 120 m ship form with its deck and a superstructure block; heel angles from 0 to 80 degrees in 5 degree steps; 12 displacements. |
| 5 | The 120 m ship form with a generated arrangement of 34 spaces (double-bottom tanks, wing tanks, fore and aft peaks, deep tanks, four holds), a lightship weight curve of 60 segments, and five loading conditions: lightship, ballast, full load departure, full load arrival with consumables at 10 percent, and one with six slack tanks. |
| 6 | 50 saved cases covering hydrostatic tables, cross curves, righting-arm curves, sounding tables and the five loading conditions for all hulls, with their output files saved before the work begins, each under 300 KB. |
| 7 | The five loading conditions; a criteria file with the standard values (0.055 metre-radians to 30 degrees, 0.090 to 40 degrees or the flooding angle, 0.030 between them, an arm of at least 0.20 m at 30 degrees or more, maximum arm at 25 degrees or more, metacentric height at least 0.15 m); a wind profile with lateral area and its centre; six openings with positions. |
| 8 | A generated batch of 500 loading conditions on the 120 m ship form with 34 tanks, 17 heel angles each, plus limiting curves at 40 displacements and 3 trims, timed in memory with only a 400 KB summary saved; the 50 saved cases as the reference. |
| 9 | The box barge with a 20 m midship compartment as the known case; the 120 m ship form with its 34 spaces, permeabilities of 0.95, 0.85 and 0.60 by kind, a margin line 76 mm below the bulkhead deck, and 30 generated damage cases of one, two and three adjacent compartments, some on one side only. |
| 10 | The box, the parabolic hull and the ship form each written in both descriptions by the generator; a chined hull and a hull with a tunnel that only the section-points form can describe fully; 60 saved outputs from offsets input; saved hydrostatic tables and condition files in the layouts from the earlier sessions. |
