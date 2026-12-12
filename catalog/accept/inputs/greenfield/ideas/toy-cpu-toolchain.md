# toy-cpu-toolchain — Toy CPU toolchain

## Persona

Computer-architecture teacher who runs each feature on realistic student-style programs and reports the registers, memory and cycle counts the tool printed.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I teach computer architecture and I want a complete teaching toolchain for a 16-bit processor I am inventing for my course: an assembler, a linker, a loader and a simulator that counts cycles. It is hard because every piece has to agree exactly with the others and with the written instruction set, and the timing model has to give believable numbers for pipeline stalls and cache misses so students learn the right lessons. The product needs the instruction set and simulator, an assembler with macros, object files with linking and libraries, interrupts and devices, a cycle-level timing model, a debugger, and exercise packs that grade student programs automatically.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Instruction set and simulator core** (add) | Design a small 16-bit instruction set with eight registers, arithmetic, logic, shifts, load and store, branches, and call and return, write it down as a reference table, and build a simulator that runs a program given as numbers and prints the registers at the end. | The reference table lists every instruction with its encoding, and running each of the 8 programs prints final registers equal to the expected values. | A generated set of 8 programs written as lists of 16-bit numbers, each 10 to 40 words long, with the expected final value of all eight registers. | See S1 | None new |
| 2 | **Assembler with labels** (add) | Writing programs as numbers is painful. Build an assembler that reads instruction names, register names, numbers and labels from a text file and produces a runnable program image. | Assembling each of the 10 files gives an image equal word-for-word to the expected one, and running the images gives the expected final registers. | A generated set of 10 assembly source files of 15 to 60 lines with labels, plus the expected program image for each as a list of words. | See S2 | None new |
| 3 | **Macros and data sections** (add) | Add directives for data: reserve space, place words, bytes and text, align, and separate sections for code, initialised data and zeroed data. Then add macros with parameters. | The image's data bytes equal the expected values at the expected addresses, alignment gaps fall where expected, the zeroed section reads as zeros, and each macro use expands to the expected instructions in the listing. | A generated assembly file with a code section, an initialised data section of 40 words, 20 bytes and three text strings, a zeroed section of 100 words and four macros each used five times. | See S3 | None new |
| 4 | **Object files and linker** (add) | Students should split programs over several files. Have the assembler write object files with symbols and unfinished references, and build a linker that combines several into one program image. | Each file assembles to its own object file, the linker combines the 4 into one image, and running it gives the same final registers and memory as a single-file version of the same program. | A generated program split over 4 assembly files of about 50 lines each, where each file calls routines and reads data defined in another. | See S4 | None new |
| 5 | **Relocation and libraries** (add) | I want programs that can be loaded at any address, and library archives so common routines are pulled in only when needed. | The program built for load address 0 and rebuilt for another address gives identical final registers and output, and the linked image holds only the 4 archive members it uses. | A generated program of 3 object files plus an archive of 12 small routine object files, of which the program uses 4. | See S5 | None new |
| 6 | **Interrupts and timers** (add) | Add interrupts to the processor: a table of handler addresses, an enable flag, saving and restoring state on entry and return, and a timer that raises an interrupt every N cycles. | After 50,000 cycles the handler's memory word holds 100, the main loop's registers equal those of a run with interrupts off at the same instruction count, and with the enable flag clear the word stays 0. | A generated assembly program with a main loop that counts and a timer handler that adds one to a memory word, with the timer set to fire every 500 cycles. | See S6 | None new |
| 7 | **Memory-mapped devices** (add) | Give the machine devices that appear at memory addresses: a text output port, a text input port fed from a file, and a small block storage device backed by a file on disk. | The captured output text equals the 200 input characters, the memory area the program read block 5 into equals that block's known values, and a block written by the program appears in the storage file. | A generated input file of 200 characters, a block storage file of 64 blocks filled with known values, and an assembly program that copies input to output and reads block 5. | See S7 | None new |
| 8 | **Pipeline and cache timing model** (add) | So far every instruction costs one cycle. Add a timing model of a five-stage pipeline that counts the extra cycles from waiting on loads and from branches, and reports totals at the end. | The end-of-run report prints instructions, total cycles, load-wait cycles and branch-penalty cycles, and for the 6 short programs these equal the hand counts. | A generated set of 6 short assembly programs with hand-counted load waits and taken branches, plus the sorting program on a 64-entry array. | See S8 | None new |
| 9 | **Trace and breakpoint debugger** (add) | I want a debugger driven by typed commands: breakpoints by address or label, single step, step over a call, run to return, and showing registers, memory and disassembly around the current place. | With the commands piped in, the output shows stops at an address breakpoint and a label breakpoint, one instruction per single step, step-over landing after the call, run-to-return landing in the caller, and correct registers, memory and disassembly. | A generated assembly program of about 120 lines with four labelled routines and a call chain three deep, plus a list of debugger commands to pipe in. | See S9 | None new |
| 10 | **Course exercise packs with auto-grading** (add) | I want to hand out exercises and grade them automatically: a pack holds a task description, a starter file and hidden test cases with inputs and expected registers, memory or output text. | The grade command prints 8 of 8, 6 of 8 and 0 of 8 for the three submissions, naming the failed case numbers. | A generated exercise pack with a task description, a starter file and 8 hidden test cases, plus three submissions: one correct, one failing two cases and one failing all. | See S10 | None new |

## Session plans

### S1 — Instruction set and simulator core (add)

**Turn-1 intent:** Design a small 16-bit instruction set with eight registers, arithmetic, logic, shifts, load and store, branches, and call and return, write it down as a reference table, and build a simulator that runs a program given as numbers and prints the registers at the end.

**Fixtures:** A generated set of 8 programs written as lists of 16-bit numbers, each 10 to 40 words long, with the expected final value of all eight registers.

**Hidden checks:** The reference table lists every instruction with its encoding, and running each of the 8 programs prints final registers equal to the expected values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the condition flags, namely zero, negative, carry and overflow, and state for every instruction which flags it changes; test signed and unsigned compare-and-branch on boundary values. | Tests show the four flags after add, subtract and compare on boundary values such as 0x7FFF, 0x8000 and 0xFFFF, and signed and unsigned branches go the expected way. |
| If the flags are right | Add a stack with push and pop, call and return that use it, and a halt instruction; run a recursive routine to depth 100. | A recursive routine run to depth 100 halts with the expected result and the stack pointer back at its starting value. |
| If the simulator meets a number that is not an instruction | Stop with the address, the value and the register contents, and do the same for a jump outside memory. | A program holding an invalid word stops with the address, the value and all registers printed, and a jump outside memory does the same. |
| Once programs halt cleanly | Add a decode command that turns numbers back into readable instructions, and check that every valid encoding decodes and re-encodes to the same number. | A test loops over every valid encoding and confirms decode followed by encode returns the same number, and decoding a sample program prints the expected text. |
| If decoding round-trips | Add a run limit that stops a runaway program after N instructions, and a per-instruction trace to a file. | A runaway loop stops after exactly N instructions with a message, and the trace file has one line per instruction run. |
| If the trace file is written | Write twenty small test programs as numbers with expected final registers and memory, and make them the core regression suite. | The suite of twenty number programs runs in one command and reports twenty passes against expected registers and memory. |

### S2 — Assembler with labels (add)

**Turn-1 intent:** Writing programs as numbers is painful. Build an assembler that reads instruction names, register names, numbers and labels from a text file and produces a runnable program image.

**Fixtures:** A generated set of 10 assembly source files of 15 to 60 lines with labels, plus the expected program image for each as a list of words.

**Hidden checks:** Assembling each of the 10 files gives an image equal word-for-word to the expected one, and running the images gives the expected final registers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle labels used before they are defined, numbers in decimal, hexadecimal, binary and as characters, and simple arithmetic on constants and labels. | Tests show forward labels resolve, the same constant written in decimal, hexadecimal, binary and as a character gives one encoding, and label-plus-constant arithmetic gives the right address. |
| If a source file has mistakes | Report every one with file, line, the source line itself and a plain reason, such as unknown instruction, value too big for the field, or a label defined twice; do not stop at the first. | A source file with six planted mistakes prints six reports, each with file, line, the source text and a reason, and no image is written. |
| If a branch target is too far for its field | Say how far it is and what the limit is, and add an option that swaps in a longer jump sequence automatically. | A too-far branch prints its distance and the field limit, and with the option on the image holds a longer jump sequence and runs to the same result. |
| Once assembly works | Write a listing file showing address, encoded numbers and source side by side, and a symbol table sorted by address. | The listing file shows address, encoded words and source on each line, and the symbol table rows are in rising address order with values equal to the image offsets. |
| If the listing is produced | Add convenience instructions that expand into real ones, such as load a full 16-bit constant, and show the expansion in the listing. | A load-full-constant line appears in the listing as its real instructions, and running it leaves the full 16-bit value in the register. |
| If convenience instructions work | Write a sorting routine and a multiply routine of a couple of hundred lines in assembly, and add them with expected results to the regression suite. | The sorting routine leaves a generated 64-entry array in rising order in memory, the multiply routine returns the right products for 20 pairs, and both are in the suite. |

### S3 — Macros and data sections (add)

**Turn-1 intent:** Add directives for data: reserve space, place words, bytes and text, align, and separate sections for code, initialised data and zeroed data. Then add macros with parameters.

**Fixtures:** A generated assembly file with a code section, an initialised data section of 40 words, 20 bytes and three text strings, a zeroed section of 100 words and four macros each used five times.

**Hidden checks:** The image's data bytes equal the expected values at the expected addresses, alignment gaps fall where expected, the zeroed section reads as zeros, and each macro use expands to the expected instructions in the listing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add named constants, include files with a search path, and conditional assembly on a constant. | Tests show a named constant is replaced by its value, an included file is found on the search path, and conditional blocks are kept or dropped by the constant's value. |
| If macros expand | Give macros local labels that do not clash between two uses, default argument values, and a repeat block with a counter. | Two uses of a macro with a local label assemble with no duplicate-label error, default arguments fill in, and a repeat block of 8 emits 8 entries with counter values 0 to 7. |
| If a macro calls itself without end | Stop at a depth limit and show the chain of expansions with file and line for each level. | A self-calling macro stops at the depth limit and prints the chain of expansions with file and line per level. |
| If an error occurs inside a macro | Report both the line inside the macro and the line where it was used. | An error inside a macro body prints both the line inside the macro and the line of the use. |
| Once sections work | Let me set the start address of each section and stop with a clear message if two sections overlap or run past the end of memory. | Sections land at the chosen start addresses in the listing, and overlapping sections or one past the end of memory each stop with a message naming the sections and addresses. |
| If sections are placed correctly | Add an option that prints the fully expanded source, and use it in a test that builds a 1000-entry lookup table with a repeat block. | The expanded-source option prints 1,000 data lines for the repeat-built table, and a test confirms all 1,000 image entries hold the expected values. |

### S4 — Object files and linker (add)

**Turn-1 intent:** Students should split programs over several files. Have the assembler write object files with symbols and unfinished references, and build a linker that combines several into one program image.

**Fixtures:** A generated program split over 4 assembly files of about 50 lines each, where each file calls routines and reads data defined in another.

**Hidden checks:** Each file assembles to its own object file, the linker combines the 4 into one image, and running it gives the same final registers and memory as a single-file version of the same program.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add export and import directives; report undefined symbols with every place they are used, and symbols defined in two files with both locations. | A missing symbol is reported with every file and line that uses it, and a symbol defined in two files is reported with both locations. |
| If linking works | Add a dump command that prints an object file's sections, symbols and unfinished references in readable form. | The dump command prints each object file's sections with sizes, symbols with values, and unfinished references with offsets, matching the expected counts. |
| If the dump is readable | Write a map file showing where each file's sections landed, every symbol's final address and total sizes. | The map file lists each input file's section addresses, every symbol's final address and total sizes that add up to the image size. |
| If an object file is damaged or from an older format version | Detect it from a header and check value and say what is wrong, not crash. | An object file with a changed byte or an older version number is rejected with a message saying which check failed, with no crash. |
| Once the map file is written | Let a small layout script choose section order, start addresses and an entry point, with errors that give the script line. | A layout script moves sections to its chosen addresses and sets the entry point as the map file then shows, and a bad script line is reported by line number. |
| If the layout script works | Build a ten-file sample program of a thousand lines or more in total, link it, run it and add it to the regression suite. | The ten-file sample of over 1,000 lines links, runs to its expected output, and is listed as passing in the regression suite. |

### S5 — Relocation and libraries (add)

**Turn-1 intent:** I want programs that can be loaded at any address, and library archives so common routines are pulled in only when needed.

**Fixtures:** A generated program of 3 object files plus an archive of 12 small routine object files, of which the program uses 4.

**Hidden checks:** The program built for load address 0 and rebuilt for another address gives identical final registers and output, and the linked image holds only the 4 archive members it uses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define the kinds of address fix-up your instructions need, absolute word, relative branch, and high and low halves of a constant, and check each for values that do not fit. | Tests apply each fix-up kind, absolute word, relative branch and high and low halves, and a value that does not fit prints an error naming the symbol and the field size. |
| If fix-ups are applied | Keep fix-up records in the output on request and build a loader that places the program at a chosen address; run the same program at three addresses with identical results. | The loader places one fix-up-carrying image at three addresses and the three runs print identical results. |
| If the loader works | Add an archive tool that bundles object files with a symbol index, lists and extracts members, and replaces one. | The archive tool lists 12 members with a symbol index, extracts a member byte-for-byte equal to the original, and after a replace the list shows the new size. |
| Once archives exist | Make the linker pull in only the archive members that satisfy undefined symbols, repeating until nothing more is needed, and list which members were pulled and why. | The linker prints each pulled member with the symbol that needed it, and a member needed only by another pulled member is included. |
| If selective linking works | Write a small runtime library in assembly, with multiply, divide, text copy and compare, and number to text, with tests for each routine. | Tests for multiply, divide, text copy, text compare and number to text pass on 20 generated inputs each. |
| If the library passes its tests | Drop sections nothing refers to, and report bytes saved on the ten-file sample. | The link report prints bytes saved on the ten-file sample after dropping unused sections, and the sample still runs to the same output. |

### S6 — Interrupts and timers (add)

**Turn-1 intent:** Add interrupts to the processor: a table of handler addresses, an enable flag, saving and restoring state on entry and return, and a timer that raises an interrupt every N cycles.

**Fixtures:** A generated assembly program with a main loop that counts and a timer handler that adds one to a memory word, with the timer set to fire every 500 cycles.

**Hidden checks:** After 50,000 cycles the handler's memory word holds 100, the main loop's registers equal those of a run with interrupts off at the same instruction count, and with the enable flag clear the word stays 0.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add several interrupt sources with priorities and per-source masks, and define what happens when one arrives during another's handler. | With three sources raised at once the event order follows priority, a masked source's handler never runs, and an arrival during a handler follows the documented rule in a test. |
| If priorities work | Add a software trap instruction, and faults for divide by zero and illegal instruction that enter handlers too, with the faulting address saved. | The trap instruction enters its handler, and divide by zero and an illegal instruction enter theirs with the faulting address saved where the test reads it. |
| If a handler does not restore a register | Add a simulator check, on request, that flags a handler returning with changed registers and names the register. | With the check on, a handler that returns with a changed register prints a warning naming that register, and a correct handler prints none. |
| Once traps exist | Add a user and a supervisor mode with privileged instructions, and a fault when user code tries one. | A privileged instruction run in user mode raises a fault whose handler runs in supervisor mode, and the same instruction in supervisor mode runs normally. |
| If modes work | Write a sample that switches between two tasks on the timer, each counting in its own memory area, and verify both counters advance after 100,000 cycles. | After 100,000 cycles of the two-task sample both counters in their own memory areas are above zero and close to each other. |
| If the task switch sample runs | Make interrupt timing exactly repeatable and record an event log with cycle numbers, so two runs can be compared line for line. | Two runs write event logs with cycle numbers that are identical line for line. |

### S7 — Memory-mapped devices (add)

**Turn-1 intent:** Give the machine devices that appear at memory addresses: a text output port, a text input port fed from a file, and a small block storage device backed by a file on disk.

**Fixtures:** A generated input file of 200 characters, a block storage file of 64 blocks filled with known values, and an assembly program that copies input to output and reads block 5.

**Hidden checks:** The captured output text equals the 200 input characters, the memory area the program read block 5 into equals that block's known values, and a block written by the program appears in the storage file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Describe the machine's devices in a configuration file with addresses and interrupt lines, and report overlaps or unknown device kinds with the line number. | A configuration file sets device addresses and interrupt lines used by the run, and an overlap or unknown device kind is reported with its line number. |
| If the devices respond | Make input raise an interrupt when a character is ready, with a script that says at which cycle each character arrives. | With an arrival script, the event log shows an input interrupt at each listed cycle and the program's output holds the characters in order. |
| If the storage device works | Give it realistic behaviour: a busy flag, a delay in cycles per block, an interrupt on completion and an error flag for a bad block number. | The busy flag reads set for the configured number of cycles per block, a completion interrupt is logged at the end, and a bad block number sets the error flag. |
| If a program touches an address with no device or memory behind it | Raise a bus fault with the address and the instruction that did it. | A read from an unmapped address stops with a bus fault printing the address and the instruction's own address. |
| Once devices are configurable | Add a character-grid display device whose contents can be dumped to a text file at chosen cycles, and a test that checks the dump. | The grid dump file written at a chosen cycle has the configured rows and columns and holds the text the program wrote, as a test compares. |
| If the grid dump works | Write a small monitor program in assembly that reads commands from the input port to show memory, change memory and load a program from storage, driven by a scripted input file. | With a scripted input file, the monitor's output shows the requested memory values, a changed byte on re-display, and the output of a program it loaded from storage. |

### S8 — Pipeline and cache timing model (add)

**Turn-1 intent:** So far every instruction costs one cycle. Add a timing model of a five-stage pipeline that counts the extra cycles from waiting on loads and from branches, and reports totals at the end.

**Fixtures:** A generated set of 6 short assembly programs with hand-counted load waits and taken branches, plus the sorting program on a 64-entry array.

**Hidden checks:** The end-of-run report prints instructions, total cycles, load-wait cycles and branch-penalty cycles, and for the 6 short programs these equal the hand counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Model passing results forward between stages as an option, and show cycle counts with and without it on the sorting program. | On the sorting program the printed cycle count with forwarding on is lower than with it off, and the final memory is the same. |
| If stalls are counted | Add branch predictors to choose from, always not taken, a one-bit and a two-bit table, and report the miss rate of each on three programs. | A table lists the miss rate of the three predictors on three programs, and on a long loop the two-bit rate is no higher than the one-bit rate. |
| If predictors are compared | Print a stage-by-cycle chart as text for a chosen range of cycles, showing which instruction is in which stage and where bubbles are. | The text chart for a chosen cycle range has one row per cycle and five stage columns, with bubbles in the cycles after a load wait that a test checks. |
| Once the pipeline numbers look right | Add a cache model with settable size, block size and number of ways, separate for instructions and data, reporting hits, misses and evictions. | The cache report prints hits, misses and evictions for instructions and data, and hits plus misses equal the number of accesses for each. |
| If the cache model works | Write a matrix sample that walks memory by rows and then by columns and show the miss counts differ the way theory says. | The matrix sample prints more data misses for the column walk than the row walk, by about the factor the block size predicts. |
| If the timing model slows the simulator badly | Measure simulated instructions per second with timing on and off over ten million instructions and reduce the overhead. | A printed table gives simulated instructions per second with timing on and off over ten million instructions, before and after the change, with the timing-on figure improved. |

### S9 — Trace and breakpoint debugger (add)

**Turn-1 intent:** I want a debugger driven by typed commands: breakpoints by address or label, single step, step over a call, run to return, and showing registers, memory and disassembly around the current place.

**Fixtures:** A generated assembly program of about 120 lines with four labelled routines and a call chain three deep, plus a list of debugger commands to pipe in.

**Hidden checks:** With the commands piped in, the output shows stops at an address breakpoint and a label breakpoint, one instruction per single step, step-over landing after the call, run-to-return landing in the caller, and correct registers, memory and disassembly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let the debugger take its commands from a script file and write a transcript, so sessions are repeatable in tests. | A script-driven session writes a transcript that is byte-identical on a second run and equal to a stored copy in the tests. |
| If breakpoints work | Add watchpoints on memory reads and writes, breakpoints with a condition on a register value, and stop on any interrupt entry. | The transcript shows a stop on a read and a write of a watched address, a conditional stop only when the register holds the given value, and a stop on interrupt entry. |
| If source lines are not shown | Have the assembler and linker carry file and line information through to the program image, and show source lines and label names in the debugger. | Each stop line in the transcript shows the source file, line number, source text and nearest label name. |
| Once watchpoints work | Keep a history of the last few thousand steps and let me step backwards through it, restoring registers and memory. | After 50 steps forward and 50 backward, the printed registers and a memory checksum equal those at the starting point. |
| If stepping backwards works | Show the call stack with routine names, and warn when a return address on the stack has been overwritten. | The call stack prints three routine names in order at the deepest point, and a program that overwrites a return address triggers a warning naming the stack slot. |
| If the call stack is shown | Add a profile command reporting instructions, cycles and cache misses per routine and per source line, sorted. | The profile lists instructions, cycles and cache misses per routine and per source line in sorted order, with the instruction column summing to the run total. |

### S10 — Course exercise packs with auto-grading (add)

**Turn-1 intent:** I want to hand out exercises and grade them automatically: a pack holds a task description, a starter file and hidden test cases with inputs and expected registers, memory or output text.

**Fixtures:** A generated exercise pack with a task description, a starter file and 8 hidden test cases, plus three submissions: one correct, one failing two cases and one failing all.

**Hidden checks:** The grade command prints 8 of 8, 6 of 8 and 0 of 8 for the three submissions, naming the failed case numbers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Create five realistic exercises with reference solutions, for example text reversal, a checksum, a sorted insert, an interrupt-driven counter and a cache-friendly loop. | Each of the five exercise packs grades its own reference solution at full marks. |
| If grading runs | Give partial credit per test case and a feedback file that tells the student which case failed and what was expected against what was found, without revealing hidden inputs marked secret. | The feedback file gives a score per case with expected and found values for failed cases, and the inputs of cases marked secret appear nowhere in it. |
| If a submission loops forever or fails to assemble | Stop it at a cycle limit or report the assembly errors, score it zero for that case, and carry on with the rest. | A looping submission is stopped at the cycle limit and one that fails to assemble has its errors listed, each scoring zero for those cases while the other cases are still graded. |
| Once feedback files are written | Add limits to the grading: maximum cycles, maximum code size, forbidden instructions, and a rule that the calling convention's saved registers are preserved. | Four submissions that each break one limit, cycles, code size, a forbidden instruction and a saved register, lose marks with the broken rule named. |
| If limits are enforced | Grade a folder of two hundred generated submissions in one run and write a summary table with scores, plus statistics per exercise. | One run over 200 generated submissions writes a summary table of 200 score rows and per-exercise statistics whose averages match the rows. |
| If batch grading works | Flag pairs of submissions that are suspiciously alike after ignoring label names, comments and register renaming, with a similarity score. | The planted pairs of copied submissions with renamed labels and registers are flagged with high similarity scores, and unrelated pairs fall below the threshold. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
