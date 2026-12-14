# stream-processing-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded recording of 2,000,000 events over 10,000 keys with five fields, in timestamp order, a set of 12 job files combining filters, transforms and per-key counts and sums, and the expected output of each computed by a simple whole-file method in the tests. |
| 2 | A seeded recording of 3,000,000 events over 5,000 keys spanning 24 generated hours, shuffled so events are up to 30 seconds out of order, with the generator's exact per-key results for one-minute tumbling, five-minute sliding by one minute, and sessions with a two-minute gap, computed from the sorted events. |
| 3 | A seeded generator of 20,000 small recordings of 50 to 5,000 events with adversarial orderings (events exactly on window edges, identical timestamps, long silences, bursts, timestamps going far backwards, one key with half the events), a mutator producing 100,000 damaged recording files, and a reference that sorts all events and computes every window kind directly. |
| 4 | A seeded recording of 3,000,000 events where 2 percent arrive between 30 seconds and one hour late, with the generator's record of which events are late under a 30-second watermark, the final true per-window totals, and the expected sequence of first results and corrections under an allowed lateness of ten minutes. |
| 5 | Seeded recordings of 2,000,000 orders and 3,000,000 payments over 200,000 keys with disorder up to 30 seconds, a reference-data recording of 50,000 keys with 150,000 timed updates, and the generator's exact results for a one-minute window join, a payment-within-15-minutes interval join, and enrichment as of each order's event time. |
| 6 | Seeded recordings of 50,000,000 events over 1,000,000 keys in the binary form, a tumbling-and-sliding aggregation job, an interval-join job, and their output files with stored checksums taken before any change. |
| 7 | The 3,000,000-event out-of-order recording and the join recordings, three jobs (windowed aggregation with lateness, interval join, two-level job), the output files of uninterrupted runs with stored checksums, and a harness that stops the engine at 40 seeded random moments per job, including mid-checkpoint and mid-write. |
| 8 | The 50,000,000-event recordings and the three checkpoint jobs, run with 1, 2, 4, 8 and 16 workers, with stored output checksums from the single-worker runs and the 40-stop harness extended to parallel runs. |
| 9 | Fifty saved runs from earlier sessions covering every step kind, lateness policy and join, single and parallel, with and without stop-and-resume, each with stored output checksums taken before the tidy-up, plus a set of checkpoints written by the old code. |
| 10 | Thirty jobs written in the new language with equivalents in the step-list form, the 50,000,000-event recordings, a saved checkpoint of the million-key job, and the generator's exact results for five time slices. |
