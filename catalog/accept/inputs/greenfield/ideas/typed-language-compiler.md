# typed-language-compiler — Typed language compiler

## Persona

Language designer who asks for each feature to be tried on realistic sample programs, including deliberately wrong ones, and goes by the messages and results the replies report.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder holds a Cargo binary with src/main.rs. The command is called minnowc, and its first smoke check reads the one-line program '1 + 2 * 3' from text held in the test and prints the five tokens it found. Use only the Rust standard library, no outside crates and no network. Hand-written sample programs will live in programs/ beside their expected messages and outputs; generated programs and build outputs go under scratch/, which is not kept in the repository.

## Product thinking

I am a language designer and I want a small statically typed language of my own, compiled to a simple stack machine that I can also run, so I can try design ideas end to end. The hard part is that type errors must be precise and readable, generics and pattern checks have to be sound, and every optimisation must leave program behaviour exactly the same. The product needs a parser with good syntax errors, a type checker, functions and recursion, records and variants, pattern matching with coverage checks, generics, code generation with a machine to run the result, optimisation passes, modules with separate compilation, and a standard library with a test runner.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Parser and syntax errors** (add) | My idea is minnowc, a compiler in Rust for a small statically typed language, compiled to a simple stack machine that can also run the result. To begin, design the small typed language (named values, whole numbers, true/false, text, arithmetic, if, blocks, type annotations) and build the parser. Write sample programs of a few hundred lines and print the parsed tree. | The parse command exits 0 on all four programs and prints a tree for each, and the tree printed for the 15-line program equals the hand-written expected file. | Four generated sample programs of 200 to 400 lines using named values, whole numbers, true/false, text, arithmetic, if, blocks and type annotations, plus a 15-line program with its expected tree written by hand. | See S1 | None new |
| 2 | **Type checker, functions and recursion** (add) | Check types: every expression gets a type, annotations are verified, and where an annotation is missing the type is worked out. | The checker reports the 15 planted errors at the listed positions and no others, a dump shows the worked-out type of each unannotated value matching the answer file, and a correct program exits 0. | A generated 300-line program with 80 named values, half annotated and half not, plus 15 planted type errors listed in an answer file with line and column. | See S2 | None new |
| 3 | **Hardening the parser, checker and runner** (reliability) | Before the language grows further, go looking for faults in the parser, the checker and the runner yourself. Generate thousands of programs, valid ones and deliberately wrong ones, plus mangled source text, and check three things: nothing ever crashes or hangs, every program the checker accepts runs without a type mistake showing up at run time, and every rejected program gets a message at the right position. Fix what you find, with a test for each fault, and tell me what turned up. | The run reports zero crashes and zero hangs over all 27,000 inputs, all 5,000 accepted programs finish in the runner with no run-time type failure, each of the 2,000 planted mistakes is reported at its known line, and the reply lists every fault found together with its new test. | A seeded generator producing 5,000 valid programs of 20 to 200 lines, 2,000 programs with one planted type or syntax mistake at a known position, and 20,000 mangled copies of the sample programs (characters deleted, swapped and inserted). | See S3 | None new |
| 4 | **Records, variants and pattern matching** (add) | Add record types with named fields, and variant types where a value is one of several named cases, each carrying its own data. | The program checks cleanly and, run with the tree-walking runner, prints the 50 expected field and case values. | A generated program defining eight record types with two to six named fields and five variant types with two to four cases, building and reading 50 values of them. | See S4 | None new |
| 5 | **Generics** (add) | Add functions and types that work for any type: a generic list, a pair, and map and filter functions, with the actual type worked out at each use. | The checker accepts the program, a dump shows the actual type worked out at each of the 40 call sites matching the expected file, and running it prints the expected mapped and filtered lists. | A generated program defining a generic list, a generic pair and map and filter functions, used at 40 call sites with whole numbers, text, true/false and records. | See S5 | None new |
| 6 | **One resolved, typed form of the program between checking and running** (refactor) | The tree-walking runner works straight from the parsed tree and repeats a lot of what the checker has already worked out: which function a name means, which variant case, what type a generic call was used at. Before I ask for code generation, tidy this up: the checker should hand over one fully resolved, typed form of the program, and the runner should work from that, so that a code generator can too. Messages and program results must not change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the messages and outputs for all 120 programs are byte-identical before and after, the runner no longer looks up names or types but reads them from the resolved form, and the notes describe the stages. | All sample programs so far, about 120 including the deliberately wrong ones, with the checker's messages and the runner's output for each saved before the tidy-up. | See S6 | None new |
| 7 | **Code generation** (add) | Define a stack machine instruction set, compile the language to it, and build the machine that runs the result. Results must match the tree-walking runner. | Each program compiled to stack-machine instructions and run on the machine prints output byte-equal to the tree-walking runner's file. | Twenty generated sample programs from the earlier sessions' features, each with the output file the tree-walking runner produced. | See S7 | None new |
| 8 | **Optimisation passes** (add) | Add optimisation passes, each one switchable, with evidence that behaviour does not change. | Each pass can be switched on and off by name, and with all passes on every one of the 30 programs prints output identical to its saved unoptimised output. | Thirty generated benchmark programs with constant arithmetic, branches that can never run, small helper functions and repeated calculations, each with its unoptimised output saved. | See S8 | None new |
| 9 | **Modules, separate compilation and the standard library** (add) | Split programs across files: modules with public and private names, imports, and each file compiled separately. | Each file compiles on its own to a separate compiled file, and the built program prints the same output as an equivalent single-file version of the project. | A generated project of 12 module files with 90 functions, of which 30 are private, and 25 imports between the modules. | See S9 | None new |
| 10 | **Speed pass on the compiler and the machine** (optimise) | Last, speed. Measure the compiler on a generated 200-module project and on a single 50,000-line file, stage by stage (parsing, checking, coverage, code generation, passes, joining), and measure the machine on ten benchmark programs. Tell me where the time goes on both sides, make the slowest parts faster, and show before and after numbers. Everything must behave as before: every sample and library test prints what it printed. | The reply gives a per-stage time table for the compiler and run times for the ten benchmarks before and after, the clean build of the 200-module project and the total benchmark run time are each at least 30 percent lower, and every sample and library test prints its saved output. | A generated 200-module project, a generated 50,000-line single file, ten benchmark programs for the machine (loops, recursion, list building, map lookups, text handling), and the saved outputs of all sample programs and library tests. | See S10 | None new |

## Session plans

### S1 — Parser and syntax errors (add)

**Turn-1 intent:** My idea is minnowc, a compiler in Rust for a small statically typed language, compiled to a simple stack machine that can also run the result. To begin, design the small typed language (named values, whole numbers, true/false, text, arithmetic, if, blocks, type annotations) and build the parser. Write sample programs of a few hundred lines and print the parsed tree.

**Fixtures:** Four generated sample programs of 200 to 400 lines using named values, whole numbers, true/false, text, arithmetic, if, blocks and type annotations, plus a 15-line program with its expected tree written by hand.

**Hidden checks:** The parse command exits 0 on all four programs and prints a tree for each, and the tree printed for the 15-line program equals the hand-written expected file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the tree for the 15-line program equals the hand-written one | Report syntax errors with line, column, the source line, a marker under the exact spot, and what was expected there. | Twelve generated broken programs each give an error with the line and column from an answer file, the source line, a marker line whose caret is at that column, and an 'expected' list holding the right token. |
| With errors pointing at the exact spot | Recover after an error and report up to twenty separate mistakes in one run, without follow-on noise. | A program with 25 separate planted mistakes reports exactly 20 errors and a 'stopped at twenty' note, and one with six mistakes reports six with no two on the same spot. |
| Once twenty separate mistakes come out of one run | Suggest fixes for common slips: a missing closing bracket (point to the opener), a single equals sign where a comparison was meant, a missing statement end. | Three programs with a missing closing bracket, a single equals in a condition and a missing statement end each print a hint, and the bracket hint gives the line and column of the opener. |
| Given hints for the common slips | Add a formatter that prints any program in a standard layout and gives the same result when run twice. | Formatting each sample twice gives byte-identical output the second time, and the formatted text parses to the same tree as the original. |
| Now that formatting twice gives the same bytes | Keep comments in place through formatting. | A program with 60 comments in end-of-line, own-line and inside-block positions is formatted with all 60 still present, each next to the same statement, checked by a test. |
| As soon as comments stay in place through formatting | Parse a generated 50,000-line program and report the time, and make very deeply nested expressions fail with a message, not a crash. | A generated 50,000-line program is parsed with the time printed, and an expression nested 100,000 brackets deep gives a 'nested too deeply' message and non-zero exit, not a crash. |

### S2 — Type checker, functions and recursion (add)

**Turn-1 intent:** Check types: every expression gets a type, annotations are verified, and where an annotation is missing the type is worked out.

**Fixtures:** A generated 300-line program with 80 named values, half annotated and half not, plus 15 planted type errors listed in an answer file with line and column.

**Hidden checks:** The checker reports the 15 planted errors at the listed positions and no others, a dump shows the worked-out type of each unannotated value matching the answer file, and a correct program exits 0.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After exactly the 15 planted errors are reported | Make messages state the expected type, the found type, and where the expectation came from. | Each of the 15 messages holds an expected type, a found type and a 'because of' position that is the planted annotation or use. |
| With each message giving expected type, found type and the reason | Check that both arms of an if agree, that conditions are true/false, and that a block's type is that of its last expression. | Nine small programs with disagreeing if arms, a non-true/false condition and a block whose last expression has the wrong type are rejected with the matching message, and nine correct twins are accepted. |
| Where one wrong value is used again and again further down | After one type error, do not report further errors that only follow from the first. | A program where one wrong value is then used in ten later expressions reports one error, not eleven. |
| Now that one mistake gives one error | Add functions with typed inputs and results, recursion, and functions as values passed to other functions. | For a generated program of 30 functions including five recursive ones (factorial, power, greatest common divisor and two more) and six that take or return functions, the checker accepts the program and a dump lists each function's input and result types matching the expected file, including the function-typed inputs. |
| Following a dump of function types that matches the expected file | Check argument count and types at every call and that every path returns the declared type, and add unnamed functions that capture surrounding values, with their types worked out. | Eight calls with a wrong argument count, six with a wrong type and five functions where one path lacks a result of the declared type are reported at the planted lines; ten unnamed functions that capture one to three surrounding values are accepted, and the dump shows their worked-out types matching the expected file. |
| Once calls, returns and captured values all check | Add a direct tree-walking runner so programs can run now, before code generation exists, and check the results of twenty sample programs. | The tree-walking runner executes 20 sample programs and each one's printed output equals its expected output file. |

### S3 — Hardening the parser, checker and runner (reliability)

**Turn-1 intent:** Before the language grows further, go looking for faults in the parser, the checker and the runner yourself. Generate thousands of programs, valid ones and deliberately wrong ones, plus mangled source text, and check three things: nothing ever crashes or hangs, every program the checker accepts runs without a type mistake showing up at run time, and every rejected program gets a message at the right position. Fix what you find, with a test for each fault, and tell me what turned up.

**Fixtures:** A seeded generator producing 5,000 valid programs of 20 to 200 lines, 2,000 programs with one planted type or syntax mistake at a known position, and 20,000 mangled copies of the sample programs (characters deleted, swapped and inserted).

**Hidden checks:** The run reports zero crashes and zero hangs over all 27,000 inputs, all 5,000 accepted programs finish in the runner with no run-time type failure, each of the 2,000 planted mistakes is reported at its known line, and the reply lists every fault found together with its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After 27,000 inputs go through with no crash | Check the runner's arithmetic and control flow by an independent route: for generated programs made only of arithmetic, comparisons, if and recursion, have the generator work out the expected answer itself as it builds each program, and compare. | For 3,000 generated programs the runner's printed result equals the value the generator worked out, including results at the edges of the whole-number range. |
| Should runaway recursion or overflow be able to bring the runner down | Fail cleanly with a depth message on runaway recursion, and with the source line on number overflow and division by zero. | An endless recursion ends with a depth message and non-zero exit, and an overflowing addition and a division by zero each print the source line number where they occurred. |
| With run-time failures reporting their source line | Go through the awkward corners of source text: an empty file, a file of comments only, no line end after the last line, Windows line ends, tabs, non-Latin letters in text values and comments, a byte that is not valid text. Positions in messages must still be right. | Each of 40 such files is either accepted or refused with a message, and the reported line and column of a planted mistake equal the answer list under both line-end styles, with columns counted in characters. |
| Where one mistake could still set off a flood of messages | Run the 2,000 one-mistake programs again and count the messages each one gets. More than one is a fault unless the extra one is truly separate. Every type message must also name the expected and the found type. | At least 1,950 of the 2,000 one-mistake programs give exactly one error, the rest are listed with the reason, and every type message carries an expected type, a found type and a 'because of' position. |
| Given one clear message per mistake | Put the formatter through the same generator: format every valid program, read it again, compare the trees, then run both versions and compare what they print. | All 5,000 valid programs format to text that parses to an identical tree, format to themselves a second time, and print the same output in the runner as the unformatted version. |
| Before moving on, provided the whole suite passes | Keep this as a standing check: a short seeded round of all of the above inside the normal test command, printing the seed of any failure so it can be replayed, with every failing input found so far saved as a permanent test. | The short round runs inside the test command in under two minutes, a planted fault behind a test switch makes it fail and print a seed that reproduces the failure, and the saved failing inputs sit in the test folder. |

### S4 — Records, variants and pattern matching (add)

**Turn-1 intent:** Add record types with named fields, and variant types where a value is one of several named cases, each carrying its own data.

**Fixtures:** A generated program defining eight record types with two to six named fields and five variant types with two to four cases, building and reading 50 values of them.

**Hidden checks:** The program checks cleanly and, run with the tree-walking runner, prints the 50 expected field and case values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 50 field and case values print as expected | Check field names and types on building and on access, and suggest the nearest field name on a misspelling. | Programs with a missing field, an extra field, a wrong field type and five misspelled field names are rejected, and each misspelling message suggests the intended field. |
| With field mistakes caught and the nearest name suggested | Allow self-referring types such as a list or tree defined through variants, and reject a type that would be infinitely large. | A list and a binary tree defined through variants hold 1,000 items and report the right length and sum, while a record that directly contains itself is rejected with an 'infinitely large' message. |
| Once lists and trees can be defined through variants | Add built-in "maybe a value" and "result or error" variants, with a short form for passing an error upward. | Twelve small programs using 'maybe' and 'result or error' print the expected values, and the short pass-upward form returns the first error from a chain of four calls. |
| Now that 'maybe' and 'result or error' are built in | Add a match expression that takes values apart by pattern, with the checker proving every case is covered. | For a generated program with 25 match expressions over the variant and record types, 18 covering every case and 7 planted with a missing case: the checker accepts the 18 complete matches and rejects exactly the 7 incomplete ones at their lines, and the complete ones run and print the expected values. |
| When a match leaves a case out or repeats one | When a case is missing, show an example value that is not handled, and report patterns that can never be reached because earlier ones already cover them. | Each of the seven rejections prints an example value, and a test confirms that value matches none of the patterns written in that match; six matches with a pattern that earlier ones already cover each give an 'unreachable pattern' report at the planted line. |
| Given an example value for every missing case | Support nested patterns, literal values, wildcards, name binding, alternatives, and extra conditions that do not count toward coverage. | Fifteen matches using nested patterns, literals, wildcards, bindings and alternatives check and run to expected results, and a match whose only cover for a case has an extra condition is rejected as incomplete. |

### S5 — Generics (add)

**Turn-1 intent:** Add functions and types that work for any type: a generic list, a pair, and map and filter functions, with the actual type worked out at each use.

**Fixtures:** A generated program defining a generic list, a generic pair and map and filter functions, used at 40 call sites with whole numbers, text, true/false and records.

**Hidden checks:** The checker accepts the program, a dump shows the actual type worked out at each of the 40 call sites matching the expected file, and running it prints the expected mapped and filtered lists.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 call sites show their worked-out types | Give good errors when the type cannot be worked out or two uses disagree, naming both places. | Five programs where a type cannot be worked out and five where two uses disagree each give an error that prints two source positions matching the answer file. |
| With both places named when two uses disagree | Add requirements: a generic function may demand that its type can be compared or printed, checked at each call. | A generic sort that demands 'can be compared' is accepted for numbers and text and rejected for a list of functions, with the message naming the call line and the missing requirement. |
| Now that requirements are checked at each call | Let programmers define their own shared behaviours (a named set of functions a type must provide) and supply them for their own types. | A programmer-defined 'describe' behaviour supplied for three record types runs and prints the three expected texts through one generic function. |
| Given shared behaviours supplied for the programmer's own types | Reject overlapping or missing implementations with a clear message. | Two implementations of one behaviour for the same type are rejected naming both lines, and a use with a type that has no implementation is rejected naming the type. |
| Once overlapping and missing implementations are rejected | Detect a type that would grow without end while being worked out, and stop with an explanation. | A function whose type would nest one level deeper on every step is stopped with a message that shows the growing type, and the compiler exits within a second. |
| Assuming endless type growth is stopped with an explanation | Print the worked-out generic signature of every function in a file. | The signatures command prints one line per function in a file of 25 functions, with type letters and requirements matching the expected file. |

### S6 — One resolved, typed form of the program between checking and running (refactor)

**Turn-1 intent:** The tree-walking runner works straight from the parsed tree and repeats a lot of what the checker has already worked out: which function a name means, which variant case, what type a generic call was used at. Before I ask for code generation, tidy this up: the checker should hand over one fully resolved, typed form of the program, and the runner should work from that, so that a code generator can too. Messages and program results must not change. Bring the notes on how the program is organised up to date.

**Fixtures:** All sample programs so far, about 120 including the deliberately wrong ones, with the checker's messages and the runner's output for each saved before the tidy-up.

**Hidden checks:** The whole test suite passes, the messages and outputs for all 120 programs are byte-identical before and after, the runner no longer looks up names or types but reads them from the resolved form, and the notes describe the stages.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After messages and outputs match for every sample | Types are held in two shapes, one inside the checker and one for printing in messages and dumps, with conversions between them. I want one shape and one printer. | One type representation and one printer remain, the type dumps and all messages are byte-identical, and the reply names the conversion code that went. |
| With one way of writing a type down | Source positions travel as loose line and column numbers in some places and are missing in others. Put one position range on every node of the tree and of the resolved form, ready for line numbers in compiled code. | A test walks the resolved form of every sample program and finds no node without a position range, and the positions in all saved messages are unchanged. |
| Now that every node knows where it came from | The checker is one huge routine with a branch per construct. Split it by area (expressions, patterns and coverage, generics and behaviours, definitions) with the shared state passed in openly. | The checker sits in at least four source files, none over 800 lines, no global changeable state remains, and the suite and the saved results are unchanged. |
| Assuming the checker is split by area | Errors and warnings are built as text on the spot. Make each one a record (kind, positions, expected, found, hint) that a single printer turns into text. | Every error and warning is a record rendered by one routine, a list command prints each kind with an id, and the rendered text is byte-identical on all the wrong sample programs. |
| Where tests compare long printed texts one by one | Put the sample programs in folders beside their expected messages and outputs, walked by a single test routine, with a switch to refresh the expected files when a change is intended. | The folder-walking test covers all 120 samples, the number of checked cases is the same or higher, and the reply gives the line count of the test code before and after. |
| Before moving on, provided the samples still match | Clear out leftovers: functions nothing calls, compiler warnings, and any place where the compiler stops dead on bad input instead of reporting an error. | The build prints no warnings, a search finds no stop-on-failure call that user input can reach, the reply lists the removed code, and the earlier run over 27,000 inputs still shows zero crashes. |

### S7 — Code generation (add)

**Turn-1 intent:** Define a stack machine instruction set, compile the language to it, and build the machine that runs the result. Results must match the tree-walking runner.

**Fixtures:** Twenty generated sample programs from the earlier sessions' features, each with the output file the tree-walking runner produced.

**Hidden checks:** Each program compiled to stack-machine instructions and run on the machine prints output byte-equal to the tree-walking runner's file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every sample prints the same on the machine as in the runner | Add a readable listing of compiled code with source line numbers beside the instructions. | The listing of a 30-line program shows one instruction per line with a source line number beside it, and every source line holding a statement appears at least once. |
| With source line numbers beside the instructions | Run every sample program both ways and report any difference. | A compare command runs all sample programs both ways and prints the number compared and zero differences. |
| Following a both-ways comparison that shows zero differences | Compile captured functions, records, variants and match, with match compiled so each part of a value is tested only once. | Programs using captured functions, records, variants and match give the same output both ways, and the listing for a nested match shows each part of the value tested only once along any path. |
| Once a nested match tests each part only once | Save compiled code to a binary file and load it, with a verifier that rejects malformed code (bad jump, empty-stack use) before running. | A saved binary file loads and runs with the same output, and five hand-damaged files (a jump past the end, a pop on an empty stack and three more) are rejected by the verifier before any instruction runs. |
| Provided malformed code is rejected before anything runs | Add automatic memory reclaiming to the machine, and a stress program that creates millions of short-lived values within bounded memory. | A stress program that creates 10,000,000 short-lived records finishes with the right total, and the machine's printed peak memory stays under 50 MB. |
| Now that memory stays bounded under the stress program | Show a source-level call trail on run-time errors, and make calls in final position not grow the stack. | A run-time error four calls deep prints a call trail of four source lines, and a loop of 1,000,000 calls in final position finishes with the printed peak stack depth under 10. |

### S8 — Optimisation passes (add)

**Turn-1 intent:** Add optimisation passes, each one switchable, with evidence that behaviour does not change.

**Fixtures:** Thirty generated benchmark programs with constant arithmetic, branches that can never run, small helper functions and repeated calculations, each with its unoptimised output saved.

**Hidden checks:** Each pass can be switched on and off by name, and with all passes on every one of the 30 programs prints output identical to its saved unoptimised output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical output with every pass switched on | Start with working out constant expressions ahead of time and removing dead code; show instruction counts before and after. | A table prints instruction counts before and after constant working-out and dead-code removal for each program, the counts fall on at least 20 of them and rise on none. |
| With instruction counts falling and never rising | Paste small functions into their callers, with a size limit and never for recursive ones. | The listing shows calls to five small functions replaced by their bodies, while a function over the size limit and a recursive one still appear as calls. |
| After small functions are pasted into their callers | Remove repeated identical calculations and needless copies. | A program with ten repeated identical calculations shows ten fewer of them in its listing with the pass on, and output is unchanged. |
| As soon as repeated calculations vanish from the listing | Build a checker that generates thousands of random valid programs and compares optimised against unoptimised results, shrinking and saving any failure. | The random checker runs 5,000 seeded programs and prints zero differences, and with a deliberately broken pass it saves a shrunken failing program under 20 lines. |
| Assuming 5,000 random programs show no difference | Add small local clean-ups on the instruction stream and jump-to-jump shortcuts, and report the run-time speed-up on a set of benchmark programs. | The listing shows no jump whose target is another jump, and a table prints run time before and after for ten benchmark programs with an overall speed-up figure. |
| Next, with the run-time speed-up measured | Make sure run-time errors still report the correct source line after optimisation. | Ten programs that fail at run time report the same source line number with all passes on as with all passes off. |

### S9 — Modules, separate compilation and the standard library (add)

**Turn-1 intent:** Split programs across files: modules with public and private names, imports, and each file compiled separately.

**Fixtures:** A generated project of 12 module files with 90 functions, of which 30 are private, and 25 imports between the modules.

**Hidden checks:** Each file compiles on its own to a separate compiled file, and the built program prints the same output as an equivalent single-file version of the project.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the split project prints the same as the single-file version | Give errors for a missing module, a private name used from outside, an import cycle (showing the cycle), and name clashes. | Four broken projects (a missing module, a private name used from outside, a three-module import cycle and a name clash) each give their own error, and the cycle error prints all three module names in order. |
| With each kind of broken project getting its own error | Write an interface summary file per module and compile dependent modules from summaries alone, then recompile only what a change affects: a body-only change rebuilds one file, a signature change rebuilds its dependents; report what was rebuilt. | One summary file per module lists only public names with types, and a dependent module compiles correctly with the other modules' source files moved away; after a body-only edit the build reports one file rebuilt, and after a signature edit it reports that file plus its three dependents, matching the import list. |
| Once rebuilds touch only what a change affects | Add a joining step that combines compiled modules, drops unused functions and reports sizes. | The joining step prints the size of each module and of the final file, and a listing of the final file lacks the 15 planted unused functions. |
| Now that modules join into one program | Write a standard library in the language itself (lists, text, maps, maybe and result helpers, maths, printing) and a test runner for tests written in the language. | For a generated set of 40 small test programs written in the language that call each standard library area and state expected values: the test runner compiles and runs the 40 tests, prints 40 passed, and a test changed to expect a wrong value is reported as failed with expected and actual shown. |
| Given 40 passing tests and one correctly reported failure | Write at least 150 library tests and fix the compiler bugs they reveal. | The runner reports at least 150 library tests all passing, and a notes file lists each compiler bug they exposed with the test that now covers it. |
| Finally, with 150 library tests passing | Add reading and writing files and command-line arguments as machine built-ins that return result-style errors, then write three larger sample programs (text statistics, a small calculator language, a route finder on a grid) as end-to-end tests and report compile and run times. | A program gets an error value rather than a crash when opening a missing file, and the three larger programs each print output equal to an expected file on generated input read from disk (a 5,000-word text, 200 calculator lines, a 50 by 50 grid), with compile and run times printed. |

### S10 — Speed pass on the compiler and the machine (optimise)

**Turn-1 intent:** Last, speed. Measure the compiler on a generated 200-module project and on a single 50,000-line file, stage by stage (parsing, checking, coverage, code generation, passes, joining), and measure the machine on ten benchmark programs. Tell me where the time goes on both sides, make the slowest parts faster, and show before and after numbers. Everything must behave as before: every sample and library test prints what it printed.

**Fixtures:** A generated 200-module project, a generated 50,000-line single file, ten benchmark programs for the machine (loops, recursion, list building, map lookups, text handling), and the saved outputs of all sample programs and library tests.

**Hidden checks:** The reply gives a per-stage time table for the compiler and run times for the ten benchmarks before and after, the clean build of the 200-module project and the total benchmark run time are each at least 30 percent lower, and every sample and library test prints its saved output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both totals drop by nearly a third or more | Take the compiler stage that is now the slowest and give it the same treatment: why is it slow, what changes, what are the numbers. | The new per-stage table shows that stage at least 30 percent faster than in the previous table, with all saved outputs unchanged. |
| Should the machine spend most of its time fetching and decoding instructions | Look at the machine's main loop: how instructions are laid out, how values sit on the stack, how calls are set up. Measure instructions per second and raise it. | Instructions per second over the ten benchmarks is printed before and after and is at least one and a half times higher overall, outputs are identical, and the both-ways comparison against the tree-walking runner still shows zero differences. |
| With the main loop quicker | Measure memory reclaiming in the stress program that creates 10,000,000 records: the longest pause and the total time spent reclaiming. Bring both down. | Longest pause and total reclaiming time are printed before and after and both are lower, peak memory is still under 50 MB, and the program's total is right. |
| Where the coverage check slows down on very large matches | Time the coverage check on a match with 500 cases over nested variants and make it fast. | The coverage check on a generated 500-case match over variants nested three deep finishes in under a second, with before and after times printed. |
| Next, for rebuilds after a single change | Measure the build after one change on the 200-module project and cut whatever is redone without need. | The 200-module project prints a clean build time and an after-one-change build time before and after the work, the after-one-change time ends under a tenth of the clean build, and the program output is the same. |
| Provided the gains repeat on a second measurement | Keep the gains from slipping: a benchmark command that stores these figures and flags any compiler stage or machine benchmark that is more than 20 percent slower than the stored one. | The benchmark command prints each figure beside the stored one and exits non-zero on a slowdown of more than 20 percent, shown by a test with one stage slowed on purpose. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
