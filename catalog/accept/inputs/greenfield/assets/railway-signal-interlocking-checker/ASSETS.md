# railway-signal-interlocking-checker fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator that writes station layouts of chosen size (from 2 points to 60 points, up to 400 track sections and 150 signals, each file under 200 KB) and, with them, a side file listing every section's neighbours in each direction; plus 25 hand-written layouts with one planted mistake each. |
| 2 | The 30 generated layouts with the generator's own route lists (the 60-point station has about 900 routes); eight hand-worked small layouts with full route tables written out by hand; and 20 hand-written route tables carrying planted errors of six kinds. |
| 3 | The 30 generated layouts; the eight hand-worked layouts with hand-written conflict matrices and control tables; and the generator's conflict matrix for each generated station (about 400,000 route pairs for the 60-point one, held as a file under 2 MB). |
| 4 | For each of 10 generated layouts, 200 seeded event scripts of 50 to 500 events with the expected signal aspects and locked items after every event, produced by the generator's own slow reference written as plain table lookups; plus 30 hand-written short scripts for the awkward cases. |
| 5 | Checksums of the control tables, conflict matrices and difference reports for all 30 generated and 8 hand-worked layouts, and the full event records of the 2,000 scripts, all saved before the tidy-up. |
| 6 | Six small layouts (2 to 8 points) with correct generated logic; 40 variants of them in which the generator removes or weakens one locking condition and records whether that makes the station unsafe and the length of the shortest unsafe sequence, worked out by the generator's own plain breadth-first search over a simpler model. |
| 7 | The six small layouts and 40 weakened variants with their known verdicts and lengths; three larger generated stations of 12, 16 and 24 points; all state sets held in memory only, with nothing over 5 MB written to scratch/. |
| 8 | Generated timetables of 40 to 600 trains over a day for 8 station layouts, with running times from section lengths and speeds; three hand-worked timetables of 4 trains whose event times are computed by hand; event records kept under 3 MB per run. |
| 9 | A fault-script generator producing 3,000 seeded runs with injected faults over 10 layouts; a mangler producing 20,000 damaged layout, route-table, script and saved-state files in memory; the slow table-lookup reference from the engine session; and the 46 known proof verdicts. |
| 10 | Five station folders (layout, route table, rules, timetable) from 6 to 24 points, each in two versions differing by a generated alteration whose effects the generator records; expected sign-off reports for two hand-worked stations. |
