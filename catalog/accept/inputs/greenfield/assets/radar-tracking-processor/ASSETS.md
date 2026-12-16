# radar-tracking-processor fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated scene from seed 1 with 12 vessels of radar size 10 to 10,000 square metres on straight and turning paths inside a 12 km radius, an antenna turning once every 2.5 s, 720 bearings by 800 range cells of 15 m, and 40 scans; each rendered scan is 576,000 one-byte cells and only three scans are kept on disk at a time. |
| 2 | Scans rendered in memory from the 12-vessel scene with no land and uniform noise, 40 scans; a noise-only set of 100 scans for the false alarm count; a set where the noise level rises by 10 dB across the range span. |
| 3 | The harbour scene with coastline and buoys rendered in memory for 120 scans in three sea states, with spiky sea clutter out to 5 km whose strength follows wind direction, two rain cells drifting at 8 m/s, and 12 vessels including three small boats; the truth table marks each plot candidate as vessel, buoy, land, sea or rain. |
| 4 | A dense scan grid of 2,048 bearings by 4,096 range cells (about 8.4 million cells) rendered in memory from seed 4 with clutter, rain and 200 vessels, 20 scans, nothing written to disk; the plot files of the earlier 120-scan harbour run saved as the reference. |
| 5 | Generated plot sequences for single vessels from seed 5, 300 scans each at 2.5 s: a straight run at 6 m/s, a 90-degree turn at 1 degree per second, a ferry that stops and reverses, and a fast boat weaving at 15 m/s, each with plot noise of 10 m in range and 0.3 degrees in bearing at ranges from 1 km to 11 km, and 10 percent of plots missing. |
| 6 | The harbour scene's plots for 240 scans with 12 vessels entering and leaving, about 20 false plots per scan after clutter handling, and detection rates from 60 to 98 percent by vessel; a dense generated scene of 150 vessels in an anchorage and fairway for 200 scans; all truth paths recorded. |
| 7 | The saved track tables, event lists and checkpoints of 30 sample runs from fixed seeds: the harbour scene in three sea states, the 150-vessel scene, the single-vessel filter scenarios and the interrupted-and-resumed runs. |
| 8 | Generated crossing scenes from seed 8, 300 each of: two vessels crossing at angles from 10 to 170 degrees, an overtaking at 1 m/s speed difference, a tug alongside a ship then parting, and two boats meeting head-on and both turning; each with the truth of which vessel is which, plot noise as before and merged echoes when closer than the resolution cell. |
| 9 | A generated set of 80 damaged inputs from a seeded mangler (cut-off recordings, wrong check values, plot files with missing fields or impossible ranges and bearings of 400 degrees, checkpoints from another scene); scan streams with 5 percent of scans dropped, duplicated or swapped; an empty scene, a scene of 2,000 vessels, and a 20,000-scan in-memory run of one track. |
| 10 | A generated batch of 40 scenes from seed 10 of 200 scans each, from 5 to 150 vessels in sea states 1 to 3 with and without rain, with truth paths; track tables produced by the processor for each under two named settings; and three hand-built tiny scenes with scores worked by hand. |
