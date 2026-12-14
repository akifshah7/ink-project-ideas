# trace-span-analyser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator that builds 50,000 traces of 3 to 400 spans across 40 services (about 2,000,000 spans) and writes them shuffled, together with a record of each trace's span count, depth and root duration. |
| 2 | The 50,000-trace recording, in which the generator records each span's true self time and each trace's true critical path, including traces with parallel fan-out, overlapping children and children that outlive their parent, plus eight hand-worked traces in the tests. |
| 3 | A seeded recording of 250,000 traces and 10,000,000 spans in line form and binary form, and the stored summary, per-service table and critical-time table produced from it before any change, with their checksums. |
| 4 | A seeded recording of 100,000 traces over a generated six-hour stretch with 25 root endpoints, tags for region and release, a planted slow period of 20 minutes in one service, and the generator's exact percentiles per endpoint worked out by full sorting. |
| 5 | The ten-million-span recording imported into a store under scratch/, a list of 10,000 trace numbers to fetch, and the generator's lists of traces per service and per ten-minute window. |
| 6 | Thirty saved runs from earlier sessions covering every command on the 50,000-trace, the damaged and the six-hour recordings, from both raw files and the store, each with its stored output checksum taken before the tidy-up. |
| 7 | A seeded recording of 60,000 traces across 40 services on 120 machines, where the generator shifts each machine's clock by a known offset of up to 250 milliseconds and adds small network delays, and keeps the true unshifted times. |
| 8 | Two seeded stores of 150,000 traces each, release A and release B, where the generator plants in B six slowdowns of 5 to 40 percent in named operations, two speed-ups, one new downstream call and one removed call, and leaves the other 200 operations unchanged apart from random variation. |
| 9 | A seeded mutator producing 200,000 damaged recordings and store files (cut-off files, flipped bytes, absurd timestamps, negative and overflowing durations, text in number fields, names of a megabyte), a recording of 40,000,000 spans, 40 seeded pairs of small release stores with one known planted change or none, and a slow reference that computes self time, critical paths and percentiles by brute force on traces of up to 200 spans. |
| 10 | The six-hour store and the two release stores, 30 generated queries with the generator's exact matching trace lists, the generator's table of the 95 service-to-service edges with call counts, and stored expected pixel checksums for the charts of a small fixed store. |
