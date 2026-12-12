# toy-cpu-toolchain fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated set of 8 programs written as lists of 16-bit numbers, each 10 to 40 words long, with the expected final value of all eight registers. |
| 2 | A generated set of 10 assembly source files of 15 to 60 lines with labels, plus the expected program image for each as a list of words. |
| 3 | A generated assembly file with a code section, an initialised data section of 40 words, 20 bytes and three text strings, a zeroed section of 100 words and four macros each used five times. |
| 4 | A generated program split over 4 assembly files of about 50 lines each, where each file calls routines and reads data defined in another. |
| 5 | A generated program of 3 object files plus an archive of 12 small routine object files, of which the program uses 4. |
| 6 | A generated assembly program with a main loop that counts and a timer handler that adds one to a memory word, with the timer set to fire every 500 cycles. |
| 7 | A generated input file of 200 characters, a block storage file of 64 blocks filled with known values, and an assembly program that copies input to output and reads block 5. |
| 8 | A generated set of 6 short assembly programs with hand-counted load waits and taken branches, plus the sorting program on a 64-entry array. |
| 9 | A generated assembly program of about 120 lines with four labelled routines and a call chain three deep, plus a list of debugger commands to pipe in. |
| 10 | A generated exercise pack with a task description, a starter file and 8 hidden test cases, plus three submissions: one correct, one failing two cases and one failing all. |
