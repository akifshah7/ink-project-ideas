# machine-code-decompiler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | 400 generated assembly programs totalling 300,000 instructions, assembled by the project's own assembler into images of under 2 MB altogether, each with the assembler's listing of the true address of every instruction; and 20 hand-written programs with known answers, such as the sum of 1 to 100 printing 5050. |
| 2 | 300 programs generated in a tiny structured language (conditions, loops, switches, functions) and compiled by the project's own small compiler at two settings, about 8,000 functions and 600 switch tables in all, images under 4 MB together; the compiler records every function's true blocks and edges. |
| 3 | The 8,000 compiled functions; 200 small functions for which the compiler records the source expression and condition trees; and 5 seeded input sets per program. |
| 4 | The 8,000 functions with the compiler's count of each source construct per function; 60 hand-made graphs with the expected structured text; and the 150 functions with a second entrance into a loop. |
| 5 | The stored decompiled text of all 300 programs, the 60 hand-made graph outputs, and the stored disassembly listings and graph files of the 400 assembly images. |
| 6 | The 8,000 functions with the compiler's record of each function's parameter count, whether it returns a value, and its number of locals. |
| 7 | 20,000 seeded random small programs generated and compiled in memory, each run on 8 inputs; 500 images made from sound ones by flipped bytes, cut tails and corrupted tables; and 40 hand-written awkward assembly files, among them a block that jumps to itself, a function with no return, an empty function, a 3,000-case switch and conditions nested 200 deep. |
| 8 | 300 generated programs whose source uses structures, arrays, pointers and signed and unsigned values of 8, 16 and 32 bits, with the compiler's record of the true type of every parameter, local and global. |
| 9 | A seeded generated image of 20,000 functions and about 4 MB of code, a second image holding one function of 50,000 blocks, and the stored decompiled text of both and of the 300 programs taken before any change; large output is written, checksummed and deleted straight after each run. |
| 10 | The 4 MB image; a generated script of 2,000 annotation commands with the expected final set of names, comments and hints; and a second version of the image in which the generator changed 5 percent of the functions and shifted every address. |
