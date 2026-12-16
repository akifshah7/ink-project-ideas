# optimising-compiler-back-end — Optimising compiler back end

## Persona

Compiler writer who runs each change on generated programs through both interpreters and reports whether the outputs agreed and how many instructions were executed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs. The command, ssaopt, prints its name and runs a first smoke check: it parses a built-in four-line function in the intermediate form that adds 40 and 2 and returns the sum, interprets it and prints result=42 with the word interpreted. Use only the Rust standard library, no outside crates and no network. Generated programs, emitted assembly, binary images and measurement tables go under scratch/, which is not kept in the repository and is kept under 30 MB.

## Product thinking

I need the back half of a compiler: something that takes programs written in a textual intermediate form, makes them faster, and emits code for a small target machine with few registers. The hard part is that every transformation has to keep the program's meaning exactly, including wraparound, traps and the order of visible effects, and the only way to trust that is to run the program before and after and compare. It should end up with a parser, checker and interpreter for the intermediate form, conversion to and from single-assignment form, a suite of scalar and loop optimisations with inlining, a target machine with its own assembler, binary encoding and interpreter, register allocation by graph colouring with a verifier, a driver that can name the transformation that broke a program, and a random-program tester with a reducer.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Intermediate form with parser, checker and interpreter** (add) | Let's build the back end of an optimising compiler in Rust, under the name ssaopt: it reads programs in a textual intermediate form, improves them, and emits code for a small target machine. The first step is the intermediate form itself: a text syntax for functions made of basic blocks of simple typed instructions, with stack slots for local variables, loads, stores, arithmetic, comparisons, branches, calls and returns. I want a parser, a printer, a checker that rejects ill-formed programs, and an interpreter that runs a program and stands as the definition of what it means. | The 40 programs print their known answers; parsing, printing and parsing again gives identical text for all 2,040 programs; and the interpreter prints each result with a count of instructions executed that repeats exactly. | 40 hand-written programs in the intermediate form with known answers, such as the greatest common divisor of 1071 and 462 being 21, the sum of 1 to 100 being 5050, 168 primes below 1,000 and 111 steps for the halve-or-triple-plus-one walk from 27; and 2,000 seeded random programs of about 300 instructions each, built to terminate, under 8 MB together. | See S1 | None new |
| 2 | **Dominators and single-assignment form** (add) | Build the control flow graph of each function, work out which blocks dominate which, and convert to single-assignment form by promoting stack slots whose address never escapes into plain values, placing merge instructions where different definitions meet. Every optimisation will rest on this, so add a checker for the form and make the interpreter run it directly. | The 30 graphs give exactly the expected trees and merge points; after conversion every program prints the same output as before on 5 inputs; no promotable slot remains; and the checker confirms each value has one definition that dominates all its uses. | The 2,040 programs; and 30 hand-drawn graphs, among them a diamond, nested loops, a loop with two entrances and a long chain, each with its expected dominator tree and expected merge placement written out. | See S2 | None new |
| 3 | **Instructions that know their users** (refactor) | Before the optimisations go in, the representation needs to stop fighting us. As I understand it, instructions refer to their operands by name text, finding the users of a value means scanning the whole function, and each conversion step edits blocks in its own way and recomputes dominators for itself. I want direct links between a value and its users, one small set of editing operations that keeps those links and the graph consistent, and analyses computed on request and discarded when an edit makes them stale. Printed output must be identical. | The whole test suite passes; every stored text and output is reproduced byte for byte; and the notes on how the program is organised describe values, the editing operations and how analyses are requested and invalidated. | The stored printed single-assignment text of all 2,040 programs and the 30 hand-drawn graphs, and their stored interpreter outputs. | See S3 | None new |
| 4 | **Scalar optimisations on single-assignment form** (add) | Now the classic set. Constant propagation that also discovers branches which can never be taken and ignores whatever flows from them; removal of dead instructions and unreachable blocks; removal of repeated computations by giving equal expressions the same number across a function; and simplification of single instructions. Measure by instructions executed in the interpreter, and the results must stay identical. | The 60 hand cases print exactly the expected text; all programs give unchanged outputs on 5 inputs; every planted constant branch is gone; and the mean executed-instruction count falls by at least 25 percent, printed per program group. | The 2,040 programs, of which 500 have constant conditions and repeated expressions planted by the generator with a record of each; and 60 small hand cases with the expected optimised text. | See S4 | None new |
| 5 | **Target machine and a first code generator** (add) | Define the target: a 32-bit machine with 8 general registers plus stack and frame pointers, arithmetic in which the destination is also the left operand, immediates limited to 12 signed bits, loads and stores at a base plus offset, a compare that sets flags, conditional jumps, call and return, and a calling convention. Write its assembly syntax and an interpreter for it that counts instructions and memory accesses. Then a first code generator kept deliberately simple: every value lives in its own stack slot, loaded before each use and stored after each definition. | Compiled code run on the target interpreter prints the same output as the intermediate-form interpreter for every program and input; the 10 small functions give exactly the expected assembly; and executed instructions and memory accesses are printed per program. | The 2,040 programs with 5 inputs each, and 10 small functions with the expected assembly text written out by hand. | See S5 | None new |
| 6 | **Differential hunt across both interpreters** (reliability) | Go looking for programs on which optimised or compiled code computes something different from the intermediate-form interpreter, and for inputs that make the compiler fall over, and fix what you find, each with a test that would have caught it. Use random programs across every type and feature, each transformation alone and in combination, and malformed input. Tell me what you found. | The reply lists each fault found with its cause; every fix has a named test that fails on the old code; the final 30,000 programs print zero differences among the three ways of running; and each of the 400 malformed texts gets a message with a line number and no abnormal exit. | 30,000 seeded random programs generated in memory, each run on 4 inputs unoptimised, optimised and compiled; and 400 malformed program texts made from sound ones by deleting, repeating and swapping pieces. | See S6 | None new |
| 7 | **Register allocation by graph colouring** (add) | Stop keeping everything in memory. Work out where each value is live, build the graph of values that are live at the same time, and colour it with the 8 registers: remove easy nodes first, merge copy-related values when that is safe, choose what to spill by cost weighted by loop depth, rewrite and repeat. Respect the registers the calling convention fixes. Add this as a second way of generating code beside the simple one and compare the two. | Outputs equal the intermediate-form interpreter's for every program and input; against the simple generator, memory accesses fall by at least 60 percent and executed instructions by at least 35 percent, printed; and the 25 graphs are coloured within their known numbers. | The 2,040 programs; and 25 generated interference graphs built to be colourable with a known number of colours. | See S7 | None new |
| 8 | **Retiring the everything-in-memory generator** (remove) | The colouring allocator has matched outputs on everything. Take the simple generator out for good: its mode option, its code, and what still leans on it, which I gather includes the wide-value lowering and call sequences written inside it, a listing that assumes one slot per value, tests that compare against it, and the notes. Whatever is still needed should live in shared lowering ahead of allocation. Code from the allocator path must not change. | A search finds no trace of the simple generator or its option; asking for the old mode gives a clear message that it is gone and what to use; allocator-path assembly and images are byte-identical to the stored ones; and the test suite passes with no fewer tests than before. | The stored assembly, binary images and outputs of all 2,040 programs from the allocator path, and the list of tests that name the simple mode. | See S8 | None new |
| 9 | **Compile time on very large functions** (optimise) | Measure how the compiler itself behaves on big input before changing anything: a module of 2,000 functions with 400,000 instructions, and one giant function of 150,000 instructions in 20,000 blocks. Give me time per step and peak memory, tell me where it goes, and then speed up the worst steps. Emitted code must stay byte-identical. | A table gives time per step and peak memory for both inputs before and after; the reply says where the time went in the three slowest steps; those three are measurably faster; and every image checksum equals the stored one. | The large module and the giant function, both generated in memory from seeds, and checksums of their emitted images and of the 2,040 programs' images stored before any change. | See S9 | None new |
| 10 | **Loop optimisations and inlining** (add) | The biggest remaining gains are in loops and calls. Add moving computations that do not change inside a loop to the block in front of it, replacing multiplications by a loop counter with running additions, dropping loop counters that become redundant, and inlining small functions into their callers under a cost rule. Measure on the target interpreter, and outputs must stay identical. | The 50 hand cases print exactly the expected text; every program gives unchanged output on 5 inputs; the allocation verifier passes; and executed target instructions on the loop-heavy set fall by at least 30 percent against the start of the session, printed. | 300 generated loop-heavy programs, with nested array loops, index arithmetic and small helper functions called inside loops; and 50 hand cases with the expected optimised text. | See S10 | None new |

## Session plans

### S1 — Intermediate form with parser, checker and interpreter (add)

**Turn-1 intent:** Let's build the back end of an optimising compiler in Rust, under the name ssaopt: it reads programs in a textual intermediate form, improves them, and emits code for a small target machine. The first step is the intermediate form itself: a text syntax for functions made of basic blocks of simple typed instructions, with stack slots for local variables, loads, stores, arithmetic, comparisons, branches, calls and returns. I want a parser, a printer, a checker that rejects ill-formed programs, and an interpreter that runs a program and stands as the definition of what it means.

**Fixtures:** 40 hand-written programs in the intermediate form with known answers, such as the greatest common divisor of 1071 and 462 being 21, the sum of 1 to 100 being 5050, 168 primes below 1,000 and 111 steps for the halve-or-triple-plus-one walk from 27; and 2,000 seeded random programs of about 300 instructions each, built to terminate, under 8 MB together.

**Hidden checks:** The 40 programs print their known answers; parsing, printing and parsing again gives identical text for all 2,040 programs; and the interpreter prints each result with a count of instructions executed that repeats exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 known answers come out | Make the checker thorough: a name used but never defined, mismatched types, a block with no ending instruction, a jump to a block that does not exist, a name defined twice, the wrong number of arguments in a call, a return of the wrong type. Each needs its own message with the line. | A table-driven test of at least 25 kinds of ill-formed program prints a distinct message with a line number for each, and a program with 3 faults reports all 3. |
| With ill-formed programs refused | Pin down the arithmetic for integers of 8, 16, 32 and 64 bits: wrapping, signed and unsigned division and remainder, widening and narrowing, shifts by the width or more, and division by zero, which traps. Write the rule for every edge into the notes. | Directed tests cover each operation at each width at its limits with a printed count of cases, and division by zero and the most negative value divided by minus one behave as the notes say. |
| Once integer rules are fixed | Give the interpreter a proper memory model: stack slots, global variables with initial values, arrays and pointer arithmetic, with every load and store checked so that one outside its object traps and names the instruction. | 20 test programs with planted out-of-range loads and stores each trap naming the right instruction, and array programs such as a 1,000-element sort print their known checksums. |
| Now that memory is checked | Support calls properly: recursion with a depth limit, and a small set of outside functions for printing and reading integers so programs can take input and show progress. | A recursive program computes 3628800 for the product of 1 to 10, unbounded recursion stops at the limit with a clear message, and printed output appears in program order. |
| Where a program might never stop | Add a step limit to the interpreter, and make the random generator guarantee termination by construction, with loops that count down and calls that only go to earlier functions. | All 2,000 random programs finish within 1,000,000 steps on 5 seeded inputs each, and a hand-made endless loop stops at the limit with the step count printed. |
| Given an interpreter that counts | Record an execution profile: how often each block ran and how often each edge between blocks was taken, written to a small file for later use. | For every program the block counts times block sizes sum to the executed-instruction count, and edge counts into each block sum to that block's count. |

### S2 — Dominators and single-assignment form (add)

**Turn-1 intent:** Build the control flow graph of each function, work out which blocks dominate which, and convert to single-assignment form by promoting stack slots whose address never escapes into plain values, placing merge instructions where different definitions meet. Every optimisation will rest on this, so add a checker for the form and make the interpreter run it directly.

**Fixtures:** The 2,040 programs; and 30 hand-drawn graphs, among them a diamond, nested loops, a loop with two entrances and a long chain, each with its expected dominator tree and expected merge placement written out.

**Hidden checks:** The 30 graphs give exactly the expected trees and merge points; after conversion every program prints the same output as before on 5 inputs; no promotable slot remains; and the checker confirms each value has one definition that dominates all its uses.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the hand-drawn graphs match | Implement dominators twice, the simple repeat-until-stable way and a near-linear method, and compare them on everything, including very large graphs. | Both give identical trees for all functions and for generated graphs of 100,000 blocks, and the printed time for the near-linear method is lower on the large ones. |
| With two dominator methods agreeing | Place merges only where the merged value is actually used later, using liveness, and report how many merges that saves. | The pruned form has no merge whose result is unused, the printed merge count is lower than the unpruned count, and outputs are unchanged. |
| Once merges are minimal | Handle what cannot simply be promoted: slots whose address is passed to a call or stored stay in memory, and a small structure accessed only at fixed offsets is split into separate values first. | 200 generated functions with escaping slots keep them in memory with correct output, and 200 with fixed-offset structures have every field promoted. |
| Now that functions are in the new form | Tidy the graph without breaking it: split edges that leave a block with several exits and enter one with several entrances, remove unreachable blocks, and join a block to its only successor when that successor has no other entrance. | After tidying no such edge remains, block counts fall by a printed amount, merges still have one input per incoming edge, and outputs are unchanged. |
| Where control ends matter | Compute the mirror image, which blocks are always passed through on the way out, including functions with several returns and loops with no exit, and from it which branch each block's execution depends on. | 8 hand-drawn graphs give the expected trees and dependences, and for every function the tree equals the dominator tree of the reversed graph computed by the first method. |
| Should the form need to be left again | Turn merges back into copies correctly: the copies at the end of a block happen at once, so order them, breaking cycles with a temporary, and avoid losing a value that is still needed. | Hand-made swap and lost-copy cases and all 2,040 programs print the same output after leaving the form as before, on 5 inputs. |
| Given dominators | Find the loops of each function as a nest: head, body, depth and exits, and give each loop a single block in front of its head. | Loop counts and depths equal the generator's record for every random program, each loop head has exactly one entrance from outside the loop, and outputs are unchanged. |

### S3 — Instructions that know their users (refactor)

**Turn-1 intent:** Before the optimisations go in, the representation needs to stop fighting us. As I understand it, instructions refer to their operands by name text, finding the users of a value means scanning the whole function, and each conversion step edits blocks in its own way and recomputes dominators for itself. I want direct links between a value and its users, one small set of editing operations that keeps those links and the graph consistent, and analyses computed on request and discarded when an edit makes them stale. Printed output must be identical.

**Fixtures:** The stored printed single-assignment text of all 2,040 programs and the 30 hand-drawn graphs, and their stored interpreter outputs.

**Hidden checks:** The whole test suite passes; every stored text and output is reproduced byte for byte; and the notes on how the program is organised describe values, the editing operations and how analyses are requested and invalidated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With stored text reproduced | Make printing independent of how things sit in memory: names and numbering assigned by a fixed walk, so two runs and two build modes print the same. | Printed text is byte-identical across 10 runs and between debug and optimised builds for all programs. |
| Next, for the analyses | Put dominators, loops and liveness behind one registry that computes on demand and caches, with each editing operation stating what it leaves valid. Count how often each analysis is computed. | The printed count of dominator computations over the conversion of all programs falls by a printed factor, and a test that edits the graph then asks for dominators gets a fresh, correct tree. |
| Where an edit could leave links inconsistent | Extend the checker to confirm user links in both directions and graph edges in both directions, and add an option to run it after every transformation. | With the option on, converting all programs raises no complaint, and a test transformation that forgets to update one link is caught with its name printed. |
| Should failures be reported in different shapes | Give the parser, the checker and interpreter traps one error type with a position and stable wording. | The stored messages for the 25 kinds of ill-formed program and the trap programs are reproduced exactly through the one type. |
| Before any optimisation is written | Add a driver: a list of transformation names given on the command line, an option to print after any of them, a line of statistics per transformation, and an option to stop after the first N individual changes so that a guilty change can be found by halving. | A pipeline of three named steps runs in the given order with a statistics line each, and on a deliberately wrong test transformation the halving option names the single change after which the output first differs. |

### S4 — Scalar optimisations on single-assignment form (add)

**Turn-1 intent:** Now the classic set. Constant propagation that also discovers branches which can never be taken and ignores whatever flows from them; removal of dead instructions and unreachable blocks; removal of repeated computations by giving equal expressions the same number across a function; and simplification of single instructions. Measure by instructions executed in the interpreter, and the results must stay identical.

**Fixtures:** The 2,040 programs, of which 500 have constant conditions and repeated expressions planted by the generator with a record of each; and 60 small hand cases with the expected optimised text.

**Hidden checks:** The 60 hand cases print exactly the expected text; all programs give unchanged outputs on 5 inputs; every planted constant branch is gone; and the mean executed-instruction count falls by at least 25 percent, printed per program group.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 60 hand cases match | Add algebraic simplifications, each backed by a test that runs both sides through the interpreter on random and boundary values at every width. | At least 50 rules each pass 10,000 random and all boundary operand sets at 4 widths with zero differences, and the count of times each fired is printed. |
| With single instructions simplified | Extend value numbering to loads: a second load of the same address is redundant only if no store or call in between could have changed it, judged by a simple analysis of what can point where. | Planted redundant loads are removed where the record says it is safe, kept in 200 generated cases with a possibly overlapping store in between, and outputs are unchanged. |
| Once loads are numbered | Remove stores that are overwritten before being read, and feed a stored value straight to a later load of the same place. | Executed stores and loads on the memory-heavy program group fall by printed amounts, and 100 hand-made cases where the store is still observable keep it. |
| Now that branches on constants are gone | Go further on branches: where a value arriving at a merge from one predecessor already decides a following branch, send that predecessor straight to the right target. | Executed branches on the branch-heavy group fall by a printed amount, the form checker passes, and outputs are unchanged. |
| Where an expression is computed on some paths only | Add removal of partial repeats: insert the computation on the paths that lack it so that it is done once on every path, and never make any path do more work than before. | Using the edge profile, no program executes more instructions after this step than before on any of the 5 inputs, and the 150 planted partial repeats are removed. |
| Should an instruction be able to trap | Treat a possible trap as a visible effect: a division that might trap is not removed, duplicated onto new paths or moved ahead of output, unless it is proved safe. | 300 generated programs that trap partway through print the same output up to the trap and trap at the same instruction after optimisation. |
| Given the full scalar set | Decide the order and repetition of the steps by experiment, and make the chosen pipeline stable: running it a second time must change nothing. | A table of 6 orderings prints executed instructions and compile time, the chosen one is named, and running the pipeline twice gives text identical to running it once for all programs. |

### S5 — Target machine and a first code generator (add)

**Turn-1 intent:** Define the target: a 32-bit machine with 8 general registers plus stack and frame pointers, arithmetic in which the destination is also the left operand, immediates limited to 12 signed bits, loads and stores at a base plus offset, a compare that sets flags, conditional jumps, call and return, and a calling convention. Write its assembly syntax and an interpreter for it that counts instructions and memory accesses. Then a first code generator kept deliberately simple: every value lives in its own stack slot, loaded before each use and stored after each definition.

**Fixtures:** The 2,040 programs with 5 inputs each, and 10 small functions with the expected assembly text written out by hand.

**Hidden checks:** Compiled code run on the target interpreter prints the same output as the intermediate-form interpreter for every program and input; the 10 small functions give exactly the expected assembly; and executed instructions and memory accesses are printed per program.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both interpreters agree on every program | Support 64-bit values on the 32-bit target: additions and subtractions as pairs with carry, comparisons across both halves, and multiply, divide and shifts through helper routines written in the target's assembly. | 5,000 random 64-bit operations per kind, plus boundary values, give the intermediate-form interpreter's results on the target. |
| With wide values working | Handle constants and frame offsets that do not fit in 12 bits by building them in two instructions, and test right at the limits. | Constants and offsets of 2047, 2048, minus 2048 and minus 2049 each produce the expected one or two instructions, and a function with a 100,000-byte frame runs correctly. |
| Once large constants are covered | Complete the calling convention: the first three arguments in registers and the rest on the stack, a return register, registers the callee must preserve, and a frame layout that keeps the stack aligned. | Calls with 0 to 12 arguments of mixed widths and recursion 1,000 deep give correct results, and a convention check in the target interpreter finds the preserved registers and stack pointer intact after every call. |
| Where the two-operand form forces a copy | Choose instructions with the destination-is-left-operand rule in mind: swap the operands of commutative operations and reuse a dying operand's place to avoid copies. | The printed count of emitted copy instructions falls by a printed share, and outputs are unchanged. |
| Should a comparison feed only a branch | Fuse compare and branch through the flags instead of building a true-or-false value, and order blocks so that a jump to the very next instruction is never emitted. | No emitted jump targets the next instruction in any program, and executed instructions on the branch-heavy group fall by a printed amount. |
| Given assembly that runs | Encode it: a compact binary image with short and long jump forms, chosen by repeatedly lengthening the jumps that do not reach until nothing changes, and with references between functions resolved. The target interpreter loads the image. | Images run to the same output as the assembly for all programs, a function with a 5,000-instruction body uses long forms only where the distance requires, and disassembling an image reproduces the assembly. |

### S6 — Differential hunt across both interpreters (reliability)

**Turn-1 intent:** Go looking for programs on which optimised or compiled code computes something different from the intermediate-form interpreter, and for inputs that make the compiler fall over, and fix what you find, each with a test that would have caught it. Use random programs across every type and feature, each transformation alone and in combination, and malformed input. Tell me what you found.

**Fixtures:** 30,000 seeded random programs generated in memory, each run on 4 inputs unoptimised, optimised and compiled; and 400 malformed program texts made from sound ones by deleting, repeating and swapping pieces.

**Hidden checks:** The reply lists each fault found with its cause; every fix has a named test that fails on the old code; the final 30,000 programs print zero differences among the three ways of running; and each of the 400 malformed texts gets a message with a line number and no abnormal exit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After 30,000 programs agree three ways | Add a reducer that removes instructions and blocks and simplifies constants while a program still shows a difference, and combine it with the halving option to name the guilty change. Prove both on a fault planted behind a test-only switch. | With the switch on, a failing program is reduced to under 12 instructions and the guilty transformation is named; with it off the reduced program agrees. |
| Where widths and limits meet | Bias the generator towards boundary constants, shifts by the width, narrow types that wrap, mixed signed and unsigned comparisons and traps partway through output. | 10,000 biased programs print zero differences, and trapping programs trap at the same instruction with the same output before it in all three ways of running. |
| Whenever transformations run in an unusual order | Run random orderings and repetitions of the transformations with the checker on after each one. | 5,000 random pipelines over 2,000 programs raise zero checker complaints and zero output differences, with seeds printed. |
| Should the input be enormous or strangely shaped | Try a chain of 100,000 blocks, a function with 50,000 values, a merge with 10,000 incoming edges and names thousands of characters long. Nothing may overflow the stack or take unreasonable time. | Each shape compiles within a stated time bound with correct output, and no step is recursive in the depth of the graph. |
| For the target side | Stress the generated code's conventions: frames beyond the immediate range, calls with 40 arguments, recursion 10,000 deep and every register in use across a call, with the target interpreter checking the convention on every return. | 2,000 generated call-heavy programs pass the convention check on every return and print the intermediate-form interpreter's output. |

### S7 — Register allocation by graph colouring (add)

**Turn-1 intent:** Stop keeping everything in memory. Work out where each value is live, build the graph of values that are live at the same time, and colour it with the 8 registers: remove easy nodes first, merge copy-related values when that is safe, choose what to spill by cost weighted by loop depth, rewrite and repeat. Respect the registers the calling convention fixes. Add this as a second way of generating code beside the simple one and compare the two.

**Fixtures:** The 2,040 programs; and 25 generated interference graphs built to be colourable with a known number of colours.

**Hidden checks:** Outputs equal the intermediate-form interpreter's for every program and input; against the simple generator, memory accesses fall by at least 60 percent and executed instructions by at least 35 percent, printed; and the 25 graphs are coloured within their known numbers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After outputs match with values in registers | Write an independent verifier that reads the final assembly and the allocation and confirms, along every path, that each use reads the value the intermediate form meant. It must share no code with the allocator. | The verifier passes on all programs, and each of 20 deliberately corrupted allocations, such as two overlapping values in one register, is rejected with the instruction named. |
| With an independent verifier | Make copy merging careful: merge only when the result is certain to stay colourable, and report how many copies disappear. | The printed share of copies removed is over half, and none of the 25 known-colourable graphs needs more colours after merging than before. |
| Once copies are merged safely | Do better than spilling a value everywhere: split its range around loops and calls so it sits in a register where it is hot, and share stack slots among spilled values that are never live together. | Executed memory accesses on the loop-heavy group fall by a printed amount against whole-range spilling, and frame sizes shrink with slot sharing, both verified. |
| Now that ranges can be split | Treat calls well: prefer callee-preserved registers for values live across calls, save caller-owned registers only when their value is live, and save a preserved register in the prologue only if the function uses it. | The convention check passes on every return, and executed save and restore instructions fall by a printed amount on the call-heavy group. |
| Where an instruction insists on particular registers | The target's divide takes its dividend in one fixed register and leaves the remainder in another. Model such fixed operands in the graph without wasting registers around them. | 1,000 generated functions dense with divisions and remainders verify and run correctly, with the copies inserted around divides counted. |
| Should compile time matter more than quality | Add a second allocator that walks live intervals once in order, handling gaps in intervals, and compare quality and compile time. | A table prints executed instructions, memory accesses and allocation time for both allocators, both verify on all programs, and the one-pass allocator is faster. |
| For merges after allocation | Resolve merges into register and slot moves that happen at once on each edge, breaking cycles with an exchange or a scratch location. | Hand-made three-way rotation cases and all programs verify and run correctly, and the number of moves emitted per edge is never more than the cycle rule allows. |
| Given a spilled constant or address | Recompute cheap values where they are needed instead of storing and reloading them, then clean up after allocation: moves to self, a load straight after a store of the same slot, and jumps over nothing. | Reloads of constants drop to zero, the cleanup removes a printed number of instructions, and everything still verifies. |

### S8 — Retiring the everything-in-memory generator (remove)

**Turn-1 intent:** The colouring allocator has matched outputs on everything. Take the simple generator out for good: its mode option, its code, and what still leans on it, which I gather includes the wide-value lowering and call sequences written inside it, a listing that assumes one slot per value, tests that compare against it, and the notes. Whatever is still needed should live in shared lowering ahead of allocation. Code from the allocator path must not change.

**Fixtures:** The stored assembly, binary images and outputs of all 2,040 programs from the allocator path, and the list of tests that name the simple mode.

**Hidden checks:** A search finds no trace of the simple generator or its option; asking for the old mode gives a clear message that it is gone and what to use; allocator-path assembly and images are byte-identical to the stored ones; and the test suite passes with no fewer tests than before.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the old mode gone | A quick, low-effort build is still wanted. Define it as the one-pass allocator with no copy merging and no optimisation, and show how its compile time compares with what was removed. | The quick setting compiles all programs within a printed factor of the removed generator's stored time, and its code executes fewer instructions than the removed generator's stored counts. |
| Next, for tests that used the simple generator as their yardstick | Point those tests at the intermediate-form interpreter instead, keeping what each one proved. | Every such test has a counterpart listed in the reply, and each counterpart fails when its checked behaviour is broken on purpose in a trial. |
| Should the listing still assume a slot per value | Rebuild the listing from the allocator's result: for each value, the register or slot it occupies over each stretch of the function, beside the emitted instructions. | For 100 sampled functions every location in the listing agrees with the independent verifier's view at 20 sampled points each. |
| Where lowering lived inside the old generator | Make wide values, large constants and call sequences separate steps on a machine-level form ahead of allocation, each testable alone. | Each lowering step has its own tests on small inputs with expected text, the three run in a stated order, and the stored assembly and images are still reproduced. |

### S9 — Compile time on very large functions (optimise)

**Turn-1 intent:** Measure how the compiler itself behaves on big input before changing anything: a module of 2,000 functions with 400,000 instructions, and one giant function of 150,000 instructions in 20,000 blocks. Give me time per step and peak memory, tell me where it goes, and then speed up the worst steps. Emitted code must stay byte-identical.

**Fixtures:** The large module and the giant function, both generated in memory from seeds, and checksums of their emitted images and of the 2,040 programs' images stored before any change.

**Hidden checks:** A table gives time per step and peak memory for both inputs before and after; the reply says where the time went in the three slowest steps; those three are measurably faster; and every image checksum equals the stored one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first table of step times | Liveness is recomputed slowly: use bit sets per block and visit blocks in the order that suits a backward analysis. | Liveness time and rounds on the giant function are printed before and after, both lower, with identical checksums. |
| Where the interference graph eats memory | The graph on the giant function is close to quadratic in size. Store it as a packed half matrix for the test of adjacency plus neighbour lists for walking, and build it without materialising live sets per instruction. | Peak memory during allocation of the giant function is printed before and after, at least halved, with identical checksums. |
| Next, for value numbering and editing | Measure the cost of hashing expressions and of keeping user links up to date during mass replacement, and cut allocation by keeping instructions in one growing store per function. | Time in value numbering and the number of heap allocations per instruction are printed before and after, both lower, with identical text after the scalar pipeline. |
| Should analyses be recomputed without need | Audit what each transformation says it preserves against what it actually changes, and remove needless recomputation without ever serving a stale result. | Counts of each analysis computed over the large module are printed before and after, lower after, and a checking mode that recomputes and compares at every request reports zero stale results. |
| Before leaving speed, with checksums unchanged | Compile functions on several threads and join the results in source order, so the output does not depend on the thread count. | Wall time for the large module is printed at 1, 2, 4 and 8 threads, lower at 4 than at 1, with an identical image checksum at each. |

### S10 — Loop optimisations and inlining (add)

**Turn-1 intent:** The biggest remaining gains are in loops and calls. Add moving computations that do not change inside a loop to the block in front of it, replacing multiplications by a loop counter with running additions, dropping loop counters that become redundant, and inlining small functions into their callers under a cost rule. Measure on the target interpreter, and outputs must stay identical.

**Fixtures:** 300 generated loop-heavy programs, with nested array loops, index arithmetic and small helper functions called inside loops; and 50 hand cases with the expected optimised text.

**Hidden checks:** The 50 hand cases print exactly the expected text; every program gives unchanged output on 5 inputs; the allocation verifier passes; and executed target instructions on the loop-heavy set fall by at least 30 percent against the start of the session, printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the loop-heavy set runs 30 percent fewer instructions | Make hoisting safe: nothing that may trap or read memory the loop may write is moved unless the loop is certain to execute it, and a loop that runs zero times must not gain work or a trap. | 200 generated zero-trip loops with a division or load inside execute no hoisted division or load, and trapping programs trap at the same point as before. |
| With hoisting safe | Recognise counters and values that are a fixed multiple of a counter plus a constant, reduce their multiplications, and rewrite the loop's exit test on the reduced value so the original counter can go. | Executed multiplications inside loops on the set fall by over 80 percent, the count of loops that lost their original counter is printed, and outputs match including for counters that wrap. |
| Once counters are reduced | Build inlining with care: a cost from callee size and call-site benefit, callees handled before callers, recursion left alone beyond one level, a cap on growth per function, and optional use of the execution profile to favour hot calls. | A table prints code size and executed instructions with inlining off, on, and on with the profile; growth never exceeds the cap; and no recursive function is expanded without bound. |
| Now that calls inside loops are gone | Unroll loops with a small constant trip count completely, and others by a factor with a remainder loop, and let the scalar steps clean up after. | A loop of 4 known iterations over constants folds to a single returned constant, and unrolled loops with every trip count from 0 to 17 give unchanged outputs. |
| Where a comparison can be decided from ranges | Track the range each value can take, from constants, comparisons on the path and counter bounds, and remove comparisons and bounds checks that the range settles. | Planted always-true checks inside counted loops are removed in all 150 recorded cases, and 150 cases that can fail on some input are kept. |
| Should a call be the last thing a function does | Turn a call in final position into a jump that reuses the frame, and a function that calls itself that way into a loop. | A self-calling accumulation 1,000,000 deep runs on the target interpreter with a printed peak stack depth of one frame and the correct result. |
| For the order of blocks in memory | Use the profile to lay blocks out so that the common path falls through, and put loop tests at the bottom so each iteration takes one branch. | Executed taken branches on the loop-heavy set fall by a printed share, and the binary images still run to the same output. |
| Given every transformation in place | Define three optimisation levels as named pipelines and print a table per level across all program groups: compile time, code size and executed instructions. | The table has a row per level and group, executed instructions fall from the lowest level to the highest in every group, and all 2,340 programs give unchanged output at every level. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
