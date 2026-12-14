# coverage-guided-fuzzer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generator command that writes 30 practice listings of 200 to 2,000 instructions each from a seed, covering every instruction and every trap kind, with a file per program stating the expected outcome and step count for three given inputs, worked out by a second, deliberately simple interpreter written as a plain switch over decoded text. |
| 2 | Twelve generated practice programs, each a small parser with one planted abort behind 2 to 6 nested byte checks; the generator writes the triggering input for each alongside, built in when the program is made. An empty starting corpus and a one-byte starting corpus. |
| 3 | Twenty generated practice programs with planted faults at depths 3 to 10: length fields, counters that must equal a later byte, values near numeric limits, and two-part inputs that need pieces from different earlier inputs. The generator records the triggering input and which strategy family it is designed to need. |
| 4 | Five generated practice programs of 500, 2,000, 8,000, 20,000 and 50,000 instructions; a fixed seed; stored checksums of the corpus folder, crash folder and final coverage map from a 5,000,000-run campaign on each, taken before any change. Timings come from an optimised build with the compiler settings stated. |
| 5 | Eight generated practice programs each holding 3 to 6 planted faults of different trap kinds, reachable by many different inputs; the generator records the number of distinct faults and a smallest known triggering input for each. A crash folder of about 2,000 saved inputs produced by a long campaign over them. |
| 6 | Fifteen generated practice programs guarded by 4 and 8 byte magic values, a simple additive checksum over a block, a length field that must equal the real length, and comparisons done after a simple change such as adding a constant or swapping byte order. The generator records the triggering input and the guard kinds for each. |
| 7 | A harness that runs a campaign and stops the process at 60 random points chosen from a seed, then resumes; a generated set of 300 damaged files (program files, index files, statistics files, shape files, dictionaries) each broken in one of ten ways; inputs of zero bytes and of 16 megabytes; and the simple second interpreter from the first session extended to record coverage on its own. |
| 8 | Six generated practice programs with 10 to 60 functions each and a recorded set of blocks that cannot be reached by any input, built in by the generator; saved corpora from two campaigns of different lengths over each. |
| 9 | Forty saved samples from earlier sessions: campaign folders from five seeded 1,000,000-run campaigns, the minimise reports, findings reports, annotated listings and exported files made from them, and the stored standard output of each command that produced them. |
| 10 | A graded suite of 60 generated practice programs in five levels of difficulty with 150 planted faults in total, each with its recorded triggering input and guard kinds; shard settings for 1, 4 and 8 shards with a total budget of 8,000,000 runs per program. |
