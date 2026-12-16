# risc-v-system-emulator-and-debugger fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Instruction words encoded by a small helper inside the tests: every base instruction with 20 operand sets each, including the edge values 0, -1 and the smallest and largest 64-bit numbers, with expected results worked out by a separate plain-arithmetic table in the test; and three small programs as raw images under scratch/ (the sum of 1 to 100, a bubble sort of 64 words, a copy of 4,096 bytes). |
| 2 | A seeded generator that writes 300 assembly sources of 50 to 2,000 lines covering every instruction form, label use forwards and backwards and every directive, plus one generated source of 20,000 lines (about 500 KB); the three programs of the first session rewritten as source. |
| 3 | Encoded cases for the 13 multiply and divide instructions with 40 operand pairs each, the 22 atomic instructions with 10 cases each, and every compressed form with 10 cases; the 300 generated sources of the second session assembled again with compression switched on. |
| 4 | A seeded generator, run in memory in batches, of 2,000,000 random valid instruction words with random register contents; 50,000 random 32-bit words most of which are not instructions; and 500 random programs of 200 to 2,000 instructions assembled from generated source, none larger than 20 KB. |
| 5 | Three assembled programs with symbols (a recursive factorial of 10, the 64-word sort, a string reversal) and 25 debugger command scripts with their expected transcripts, where each expected value follows from how the program was written, such as the argument register counting down from 10 at successive breakpoint hits. |
| 6 | 60 assembled test programs, each of which installs its handlers, provokes one situation and stores a pass or fail code to the stop address; the expected cause number, saved pc and trap value are written into each program by its generator. |
| 7 | Three workloads assembled from generated source: a prime sieve over 2,000,000 numbers, a 64-bit checksum over a 1 MB buffer repeated 40 times, and a recursive sort of 200,000 words filled by a seeded generator inside the program; each image is under 100 KB and carries its expected final checksum. Nothing large is written under scratch/. |
| 8 | Generated programs with designed outcomes: a tick counter that takes 1,000 timer interrupts and then stops, a console echo fed a 64 KB generated input file, and a priority test in which eight interrupt sources are raised at once and the handler records the order it saw them. |
| 9 | The whole CTest suite, and 120 saved runs recorded under scratch/ before the change, each with the program, its console output, final registers and the first 20,000 trace lines, about 12 MB together. |
| 10 | 80 assembled page-table tests, each building its own tables and provoking one case whose expected outcome is written into the program; and a generated supervisor demonstration of about 1,500 source lines that runs two user programs, each printing 200 numbered lines to the console. |
