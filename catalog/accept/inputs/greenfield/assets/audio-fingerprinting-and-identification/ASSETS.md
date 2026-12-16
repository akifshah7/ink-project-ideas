# audio-fingerprinting-and-identification fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Twelve generated recordings of 20 seconds at 8,000 samples a second, one channel, about 320 KB each in scratch/. |
| 2 | The 12 recordings, a 1,000-cycle tone, a two-tone signal and a rising sweep, analysed in frames of 512 samples stepped by 128. |
| 3 | A library of 200 generated recordings fingerprinted in memory, 400 clean 5-second excerpts with truth, and 100 excerpts from recordings outside the library. |
| 4 | A library of 2,000 generated recordings giving about 3 million entries, held in index files of under 6 MB each and about 14 MB in all in scratch/. |
| 5 | A 50-recording library with 500 excerpts for the slow comparison, 40 degenerate sounds generated in memory, 300 damaged sound files and 200 damaged index copies totalling under 6 MB. |
| 6 | The saved answers for the 400 clean excerpts, the noise and length table, and the twin results, all produced through the in-memory table before the removal. |
| 7 | The 2,000-recording index and 1,000 excerpts of 8 seconds made in memory on a ladder: noise at 10, 5 and 0 decibels, speed from 5 percent slow to 5 percent fast in 1 percent steps, a 300 to 3,000 cycle band, clipping, levelling, and a generated voice-like buzz on top; plus 500 outside excerpts. |
| 8 | A 5,000-recording library fingerprinted from seeds into a temporary folder removed after the run, 1,000 degraded excerpts made in memory, and the saved answers for those excerpts. |
| 9 | Four generated 30-minute streams at 8,000 samples a second, built in memory and never written, each with 60 plays of 5 to 40 seconds from the library with mild damage, separated by voice-like buzz and outside music, with a truth log. |
| 10 | Reference outputs saved in scratch/ before the work: the hit-rate table for the 1,000 degraded excerpts, the logs for the four streams, and the index checksum for 200 recordings, about 2 MB. |
