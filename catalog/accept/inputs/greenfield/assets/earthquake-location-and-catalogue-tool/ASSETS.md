# earthquake-location-and-catalogue-tool fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three model files written by a generate command: a uniform half-space, a two-layer crust over mantle with a boundary at 30 km, and a five-layer model; with hand-worked travel times for the two-layer model at ten distances from the textbook formulas, including the crossover distance where the bent path overtakes the direct one. |
| 2 | A generated network of 40 stations over a 200 km square, 500 events inside it at depths of 2 to 25 km with compressional and shear readings at 8 to 30 stations each, once with no noise and once with noise of 0.05 s on compressional and 0.15 s on shear readings, and the true event list kept beside them. |
| 3 | The 1,000 saved solutions for the noise-free and noisy event sets with their per-event reports, and the stored travel-time tables for the three models, all taken before the reshaping. |
| 4 | The 500-event noisy set, a further 5,000 noisy events for coverage counting, and a set of 500 events in which 8 per cent of readings are shifted by 1 to 5 seconds, with the shifted readings recorded. |
| 5 | Amplitudes added to 5,000 generated events of true magnitude 0.5 to 5.5 following a stated attenuation law, with a fixed hidden offset per station between minus 0.4 and plus 0.4 and scatter of 0.2 magnitude units per reading. |
| 6 | A seeded stress generator producing 20,000 events over a region three times the network's size and depths from 0 to 200 km, with 4 to 40 readings each; 80 hand-written awkward arrival files (all stations in a line, one station, identical times, a reading a day late, a shear time earlier than the compressional) with the expected outcome of each; and 30 damaged station and model files. |
| 7 | A generated day of activity: 2,000 events of mixed size so that small ones are read at only 5 or 6 stations, including 150 pairs within 10 seconds of each other at different places and an aftershock burst of 400 events in an hour, plus 20 per cent extra false readings at random times; with the true assignment of every reading recorded. |
| 8 | A generated year of 100,000 events added in 365 daily batches, of which 3,000 events appear again in a later batch with slightly revised values, and a set of 40 queries with expected counts worked out from the generator's event list by separate plain code. |
| 9 | A generated cluster of 2,000 events on a flat fault patch 5 km long, 3 km deep and 50 m thick, located in a model that differs by 4 per cent from the one used to generate them, with a hidden delay of up to 0.3 s per station; and a second set of 10 small clusters across the region. |
| 10 | A generated year of 5,000,000 readings from 200,000 events on a 120-station network, and stored results for one generated week (grouping tallies, locations, ellipses, magnitudes, bulletin query counts) taken before any change; timings come from an optimised build. |
