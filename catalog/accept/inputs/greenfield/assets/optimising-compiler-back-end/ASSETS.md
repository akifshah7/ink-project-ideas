# optimising-compiler-back-end fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | 40 hand-written programs in the intermediate form with known answers, such as the greatest common divisor of 1071 and 462 being 21, the sum of 1 to 100 being 5050, 168 primes below 1,000 and 111 steps for the halve-or-triple-plus-one walk from 27; and 2,000 seeded random programs of about 300 instructions each, built to terminate, under 8 MB together. |
| 2 | The 2,040 programs; and 30 hand-drawn graphs, among them a diamond, nested loops, a loop with two entrances and a long chain, each with its expected dominator tree and expected merge placement written out. |
| 3 | The stored printed single-assignment text of all 2,040 programs and the 30 hand-drawn graphs, and their stored interpreter outputs. |
| 4 | The 2,040 programs, of which 500 have constant conditions and repeated expressions planted by the generator with a record of each; and 60 small hand cases with the expected optimised text. |
| 5 | The 2,040 programs with 5 inputs each, and 10 small functions with the expected assembly text written out by hand. |
| 6 | 30,000 seeded random programs generated in memory, each run on 4 inputs unoptimised, optimised and compiled; and 400 malformed program texts made from sound ones by deleting, repeating and swapping pieces. |
| 7 | The 2,040 programs; and 25 generated interference graphs built to be colourable with a known number of colours. |
| 8 | The stored assembly, binary images and outputs of all 2,040 programs from the allocator path, and the list of tests that name the simple mode. |
| 9 | The large module and the giant function, both generated in memory from seeds, and checksums of their emitted images and of the 2,040 programs' images stored before any change. |
| 10 | 300 generated loop-heavy programs, with nested array loops, index arithmetic and small helper functions called inside loops; and 50 hand cases with the expected optimised text. |
