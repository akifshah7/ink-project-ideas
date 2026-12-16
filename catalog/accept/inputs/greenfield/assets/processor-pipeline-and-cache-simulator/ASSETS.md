# processor-pipeline-and-cache-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | 25 hand-written assembly programs with known answers, such as counting the 1,229 primes below 10,000, the 20th term of the sequence in which each term is the sum of the two before it being 6765, and the checksum of 1,000 sorted numbers; and 500 seeded random valid programs of about 2,000 instructions each from a generator in the project. |
| 2 | 30 hand-worked short sequences with their cycle counts written out, for example five independent instructions taking 9 cycles, a load followed by a use taking one more, and a taken branch resolved in execute costing 2; plus the 25 programs, the ten kernels and the 500 random programs. |
| 3 | Pattern programs with known results: a 1,000-iteration loop run 100 times, where two-bit counters must mispredict about once per loop exit; a strictly alternating branch, where counters are wrong about half the time and a history predictor almost never after warming up; a branch with a repeating pattern of length 7; calls nested 20 deep; plus the ten kernels. |
| 4 | Access-pattern programs with known miss counts: a cold sequential walk over 1 MB with 64-byte lines missing exactly 16,384 times, and two addresses mapping to one set that miss on every access when direct-mapped and never after the first two with two ways; and a deliberately simple second cache model in the tests, driven by the recorded address trace. |
| 5 | The ten kernels with loop counts raised to 20,000,000 instructions each, run in memory with no trace written; and the stored full statistics output of each kernel under 4 machine settings taken before any change. |
| 6 | 20 hand-worked sequences with the cycle each instruction issues and commits written out, for example two independent chains of 10 additions finishing in about half the cycles on a 2-wide machine; plus all 535 programs. |
| 7 | 50 saved runs covering both cores, every predictor and several cache arrangements, each with its stored statistics output and, for 10 of them, stored pipeline diagrams. |
| 8 | 3 kernels with loop counts raised to 50,000,000 instructions each, and their true cycles per instruction from one full detailed run stored beforehand; checkpoint files are kept under 8 MB each and removed after use. |
| 9 | 10,000 seeded random programs, each run under a random machine setting, generated in memory; 200 malformed program images, settings files and checkpoint files; and the pattern programs with known counts. |
| 10 | The ten kernels at 2,000,000 instructions each and a sweep grid of 48 machine settings, 480 runs in all, with results written as small text files. |
