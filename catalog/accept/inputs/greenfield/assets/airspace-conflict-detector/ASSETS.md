# airspace-conflict-detector fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated airspace of 120 points, 30 routes and 12 sectors in two layers split at 34,500 feet, a generated day of 1,500 flight plans, and a hand-made airspace of 4 points on a square with sides of exactly 60 nautical miles and 2 sectors. |
| 2 | The hand-made square airspace with 3 plans whose timings are worked by hand, the generated day of 1,500 flights, and a built-in table of 6 aircraft classes with cruise speeds and climb and descent rates. |
| 3 | A generated set of 400 awkward plans on the square airspace and on a copy placed across the 180 degree line (boundary-hugging, corner-crossing, zero-length legs, repeated points, midnight crossings, levels on layer splits) and 200 damaged airspace and plan files. |
| 4 | Generated traffic of 1,500 flights built to be conflict-free, into which the generator plants 40 conflicts of known geometry (10 head-on, 10 crossing at right angles, 10 overtaking and 10 climbing through another's level) and 20 near misses that pass at 5.5 nautical miles or 1,100 feet, with an answers file. |
| 5 | The traffic with 40 planted conflicts, a dense generated hour of 300 flights with about 60 conflicts, and a hand-made case of 3 aircraft where the obvious level change for the first pair runs straight into the third. |
| 6 | A generated day of 20,000 flights over an airspace of 60 sectors with 600 planted conflicts and an answers file, plus the conflict list and resolved plan file for a 2,000-flight slice saved before the work starts. |
| 7 | The 20,000-flight day on 60 sectors with capacities in the airspace file, the generated 1,500-flight day, and a hand-made hour on the square airspace with 6 flights whose counts are worked by hand. |
| 8 | 40 saved runs covering summaries, profiles, sector times, conflict lists under each rule set, resolutions, workload tables and images, with printed output and files saved before the work starts, plus the 20,000-flight day for comparing timings and pair counts. |
| 9 | The 1,500-flight day with 40 planted conflicts, entry time errors with a spread of 30 seconds, 1,000 trial days from a seed, a pair planned to pass at exactly 5.0 nautical miles, and a what-if file that closes one route for two hours. |
| 10 | A scenario file for the 20,000-flight day on 60 sectors with 600 planted conflicts, a smaller scenario on the 1,500-flight day, and a deliberately broken scenario file with 6 mistakes. |
