# toy-cpu-toolchain fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 8 programs written as lists of 16-bit numbers, each 10 to 40 words long, with the expected final value of all eight registers. |
| 2 | A generated set of 10 assembly source files of 15 to 60 lines with labels, plus the expected program image for each as a list of words; and a generated assembly file with a code section, an initialised data section of 40 words, 20 bytes and three text strings, a zeroed section of 100 words and four macros each used five times. |
| 3 | A seeded generator of 20,000 random valid programs of 20 to 200 instructions that always halt, a list of boundary operands (0, 1, 0x7FFF, 0x8000, 0xFFFF and shift counts 0, 15, 16), and a generated folder of awkward assembly sources: empty, a single line of 100,000 characters, 200,000 lines, no final newline, mixed line endings, stray non-text bytes. |
| 4 | A generated program split over 4 assembly files of about 50 lines each, where each file calls routines and reads data defined in another; and a generated program of 3 object files plus an archive of 12 small routine object files, of which the program uses 4. |
| 5 | The whole regression suite (the twenty number programs, the assembly samples, the ten-file linked sample and the library tests), with final registers, memory checksums, images, listings and map files stored before the tidy-up, plus the per-instruction trace files of five programs. |
| 6 | A generated assembly program with a main loop that counts and a timer handler that adds one to a memory word, with the timer set to fire every 500 cycles; and a generated input file of 200 characters, a block storage file of 64 blocks filled with known values, and an assembly program that copies input to output and reads block 5. |
| 7 | A generated set of 6 short assembly programs with hand-counted load waits and taken branches, plus the sorting program on a 64-entry array. |
| 8 | Four long-running assembly programs sized for 100,000,000 instructions each, with stored final registers, memory checksums, cycle totals, stall counts, predictor misses and cache hit and miss counts taken before any change; timings are the best of five on an optimised build. |
| 9 | A generated assembly program of about 120 lines with four labelled routines and a call chain three deep, plus a list of debugger commands to pipe in. |
| 10 | A generated exercise pack with a task description, a starter file and 8 hidden test cases, plus three submissions: one correct, one failing two cases and one failing all. |
