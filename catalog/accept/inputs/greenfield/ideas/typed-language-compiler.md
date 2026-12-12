# typed-language-compiler — Typed language compiler

## Persona

Language designer who tries each feature on realistic sample programs, including deliberately wrong ones, and reports the messages and results produced.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a language designer and I want a small statically typed language of my own, compiled to a simple stack machine that I can also run, so I can try design ideas end to end. The hard part is that type errors must be precise and readable, generics and pattern checks have to be sound, and every optimisation must leave program behaviour exactly the same. The product needs a parser with good syntax errors, a type checker, functions and recursion, records and variants, pattern matching with coverage checks, generics, code generation with a machine to run the result, optimisation passes, modules with separate compilation, and a standard library with a test runner.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Parser and syntax errors** (add) | Design a small typed language (named values, whole numbers, true/false, text, arithmetic, if, blocks, type annotations) and build the parser. Write sample programs of a few hundred lines and print the parsed tree. | The parse command exits 0 on all four programs and prints a tree for each, and the tree printed for the 15-line program equals the hand-written expected file. | Four generated sample programs of 200 to 400 lines using named values, whole numbers, true/false, text, arithmetic, if, blocks and type annotations, plus a 15-line program with its expected tree written by hand. | See S1 | None new |
| 2 | **Type checker** (add) | Check types: every expression gets a type, annotations are verified, and where an annotation is missing the type is worked out. | The checker reports the 15 planted errors at the listed positions and no others, a dump shows the worked-out type of each unannotated value matching the answer file, and a correct program exits 0. | A generated 300-line program with 80 named values, half annotated and half not, plus 15 planted type errors listed in an answer file with line and column. | See S2 | None new |
| 3 | **Functions and recursion** (add) | Add functions with typed inputs and results, recursion, and functions as values passed to other functions. | The checker accepts the program and a dump lists each function's input and result types matching the expected file, including the function-typed inputs. | A generated program of 30 functions including five recursive ones (factorial, power, greatest common divisor and two more) and six that take or return functions. | See S3 | None new |
| 4 | **Records and variants** (add) | Add record types with named fields, and variant types where a value is one of several named cases, each carrying its own data. | The program checks cleanly and, run with the tree-walking runner, prints the 50 expected field and case values. | A generated program defining eight record types with two to six named fields and five variant types with two to four cases, building and reading 50 values of them. | See S4 | None new |
| 5 | **Pattern matching checks** (add) | Add a match expression that takes values apart by pattern, with the checker proving every case is covered. | The checker accepts the 18 complete matches and rejects exactly the 7 incomplete ones at their lines, and the complete ones run and print the expected values. | A generated program with 25 match expressions over the variant and record types, 18 of them covering every case and 7 planted with a missing case. | See S5 | None new |
| 6 | **Generics** (add) | Add functions and types that work for any type: a generic list, a pair, and map and filter functions, with the actual type worked out at each use. | The checker accepts the program, a dump shows the actual type worked out at each of the 40 call sites matching the expected file, and running it prints the expected mapped and filtered lists. | A generated program defining a generic list, a generic pair and map and filter functions, used at 40 call sites with whole numbers, text, true/false and records. | See S6 | None new |
| 7 | **Code generation** (add) | Define a stack machine instruction set, compile the language to it, and build the machine that runs the result. Results must match the tree-walking runner. | Each program compiled to stack-machine instructions and run on the machine prints output byte-equal to the tree-walking runner's file. | Twenty generated sample programs from the earlier sessions' features, each with the output file the tree-walking runner produced. | See S7 | None new |
| 8 | **Optimisation passes** (add) | Add optimisation passes, each one switchable, with evidence that behaviour does not change. | Each pass can be switched on and off by name, and with all passes on every one of the 30 programs prints output identical to its saved unoptimised output. | Thirty generated benchmark programs with constant arithmetic, branches that can never run, small helper functions and repeated calculations, each with its unoptimised output saved. | See S8 | None new |
| 9 | **Modules and separate compilation** (add) | Split programs across files: modules with public and private names, imports, and each file compiled separately. | Each file compiles on its own to a separate compiled file, and the built program prints the same output as an equivalent single-file version of the project. | A generated project of 12 module files with 90 functions, of which 30 are private, and 25 imports between the modules. | See S9 | None new |
| 10 | **Standard library and test runner** (add) | Write a standard library in the language itself (lists, text, maps, maybe and result helpers, maths, printing) and a test runner for tests written in the language. | The test runner compiles and runs the 40 tests, prints 40 passed, and a test changed to expect a wrong value is reported as failed with expected and actual shown. | A generated set of 40 small test programs written in the language that call each standard library area (lists, text, maps, maybe and result helpers, maths, printing) and state expected values. | See S10 | None new |

## Session plans

### S1 — Parser and syntax errors (add)

**Turn-1 intent:** Design a small typed language (named values, whole numbers, true/false, text, arithmetic, if, blocks, type annotations) and build the parser. Write sample programs of a few hundred lines and print the parsed tree.

**Fixtures:** Four generated sample programs of 200 to 400 lines using named values, whole numbers, true/false, text, arithmetic, if, blocks and type annotations, plus a 15-line program with its expected tree written by hand.

**Hidden checks:** The parse command exits 0 on all four programs and prints a tree for each, and the tree printed for the 15-line program equals the hand-written expected file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report syntax errors with line, column, the source line, a marker under the exact spot, and what was expected there. | Twelve generated broken programs each give an error with the line and column from an answer file, the source line, a marker line whose caret is at that column, and an 'expected' list holding the right token. |
| If errors point exactly | Recover after an error and report up to twenty separate mistakes in one run, without follow-on noise. | A program with 25 separate planted mistakes reports exactly 20 errors and a 'stopped at twenty' note, and one with six mistakes reports six with no two on the same spot. |
| Once recovery works | Suggest fixes for common slips: a missing closing bracket (point to the opener), a single equals sign where a comparison was meant, a missing statement end. | Three programs with a missing closing bracket, a single equals in a condition and a missing statement end each print a hint, and the bracket hint gives the line and column of the opener. |
| If hints appear | Add a formatter that prints any program in a standard layout and gives the same result when run twice. | Formatting each sample twice gives byte-identical output the second time, and the formatted text parses to the same tree as the original. |
| Once the formatter is stable | Keep comments in place through formatting. | A program with 60 comments in end-of-line, own-line and inside-block positions is formatted with all 60 still present, each next to the same statement, checked by a test. |
| If comments survive | Parse a generated 50,000-line program and report the time, and make very deeply nested expressions fail with a message, not a crash. | A generated 50,000-line program is parsed with the time printed, and an expression nested 100,000 brackets deep gives a 'nested too deeply' message and non-zero exit, not a crash. |

### S2 — Type checker (add)

**Turn-1 intent:** Check types: every expression gets a type, annotations are verified, and where an annotation is missing the type is worked out.

**Fixtures:** A generated 300-line program with 80 named values, half annotated and half not, plus 15 planted type errors listed in an answer file with line and column.

**Hidden checks:** The checker reports the 15 planted errors at the listed positions and no others, a dump shows the worked-out type of each unannotated value matching the answer file, and a correct program exits 0.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make messages state the expected type, the found type, and where the expectation came from. | Each of the 15 messages holds an expected type, a found type and a 'because of' position that is the planted annotation or use. |
| If messages explain | Check that both arms of an if agree, that conditions are true/false, and that a block's type is that of its last expression. | Nine small programs with disagreeing if arms, a non-true/false condition and a block whose last expression has the wrong type are rejected with the matching message, and nine correct twins are accepted. |
| Once blocks are typed | Add changeable versus fixed named values and reject assignment to a fixed one. | Assigning to a changeable value is accepted, and five assignments to fixed values are rejected with a message naming the value and the line where it was defined. |
| If that is enforced | Separate whole-number and decimal types with no silent mixing, plus explicit conversion functions. | Adding a whole number to a decimal is rejected at six planted places, and the same six lines using the conversion functions are accepted and print the expected numbers. |
| Once numbers are strict | After one type error, do not report further errors that only follow from the first. | A program where one wrong value is then used in ten later expressions reports one error, not eleven. |
| If follow-on errors are gone | Add a command that prints the type of the expression at a given line and column. | For 30 line-and-column pairs from an answer file, the type-at-position command prints the expected type for each. |

### S3 — Functions and recursion (add)

**Turn-1 intent:** Add functions with typed inputs and results, recursion, and functions as values passed to other functions.

**Fixtures:** A generated program of 30 functions including five recursive ones (factorial, power, greatest common divisor and two more) and six that take or return functions.

**Hidden checks:** The checker accepts the program and a dump lists each function's input and result types matching the expected file, including the function-typed inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check argument count and types at every call, and that every path returns the declared type. | Eight calls with a wrong argument count, six with a wrong type and five functions where one path lacks a result of the declared type are reported at the planted lines. |
| If calls are checked | Allow functions to be used before their definition, including two functions that call each other. | A program whose functions are in reverse order of use, including two that call each other, is accepted with the same types as the forward-ordered version. |
| Once order does not matter | Add unnamed functions that capture surrounding values, with their types worked out. | Ten unnamed functions that capture one to three surrounding values are accepted, and the dump shows their worked-out types matching the expected file. |
| If captures work | Warn about unused values, unused inputs and code that can never run after a return. | A program with seven unused values, four unused inputs and five statements after a return prints 16 warnings at the planted lines and still exits 0. |
| Once warnings appear | Add a direct tree-walking runner so programs can run now, before code generation exists, and check the results of twenty sample programs. | The tree-walking runner executes 20 sample programs and each one's printed output equals its expected output file. |
| If the samples run | Fail cleanly with a depth message on runaway recursion, and with the source line on number overflow and division by zero. | An endless recursion ends with a depth message and non-zero exit, and an overflowing addition and a division by zero each print the source line number where they occurred. |

### S4 — Records and variants (add)

**Turn-1 intent:** Add record types with named fields, and variant types where a value is one of several named cases, each carrying its own data.

**Fixtures:** A generated program defining eight record types with two to six named fields and five variant types with two to four cases, building and reading 50 values of them.

**Hidden checks:** The program checks cleanly and, run with the tree-walking runner, prints the 50 expected field and case values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check field names and types on building and on access, and suggest the nearest field name on a misspelling. | Programs with a missing field, an extra field, a wrong field type and five misspelled field names are rejected, and each misspelling message suggests the intended field. |
| If field errors help | Add copy-with-changes syntax for records, and records inside records. | Copy-with-changes on a record nested three deep prints the new value with only the named field changed, and the original value printed afterwards is unchanged. |
| Once updates work | Allow self-referring types such as a list or tree defined through variants, and reject a type that would be infinitely large. | A list and a binary tree defined through variants hold 1,000 items and report the right length and sum, while a record that directly contains itself is rejected with an 'infinitely large' message. |
| If self-referring types work | Add tuples and type nicknames, and print types in errors using the names the programmer wrote. | Tuples of two and three parts check and run, and an error involving a nickname prints the nickname the programmer wrote, not the expanded type. |
| Once nicknames print | Decide and enforce which types can be compared for equality and order, with an error for comparing functions. | Equality on records and variants and order on numbers and text give the expected true/false values in 20 cases, and comparing two functions is a compile error naming the type. |
| If the comparison rules hold | Add built-in "maybe a value" and "result or error" variants, with a short form for passing an error upward. | Twelve small programs using 'maybe' and 'result or error' print the expected values, and the short pass-upward form returns the first error from a chain of four calls. |

### S5 — Pattern matching checks (add)

**Turn-1 intent:** Add a match expression that takes values apart by pattern, with the checker proving every case is covered.

**Fixtures:** A generated program with 25 match expressions over the variant and record types, 18 of them covering every case and 7 planted with a missing case.

**Hidden checks:** The checker accepts the 18 complete matches and rejects exactly the 7 incomplete ones at their lines, and the complete ones run and print the expected values.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When a case is missing, show an example value that is not handled. | Each of the seven rejections prints an example value, and a test confirms that value matches none of the patterns written in that match. |
| If the example is shown | Report patterns that can never be reached because earlier ones already cover them. | Six matches with a pattern that earlier ones already cover each give an 'unreachable pattern' report at the planted line. |
| Once unreachable patterns are reported | Support nested patterns, literal values, wildcards, name binding, alternatives, and extra conditions that do not count toward coverage. | Fifteen matches using nested patterns, literals, wildcards, bindings and alternatives check and run to expected results, and a match whose only cover for a case has an extra condition is rejected as incomplete. |
| If nested patterns check | Allow patterns in value definitions and function inputs only when they cannot fail. | A record pattern and a tuple pattern in value definitions and function inputs are accepted, while a single-case pattern of a three-case variant in the same places is rejected. |
| Once that is enforced | Check coverage over number ranges and text values sensibly, requiring a catch-all case. | A match on a whole number with ranges but no catch-all is rejected with an uncovered example number, and adding the catch-all makes it pass; the same holds for a match on text. |
| If ranges work | Time the coverage check on a match with 500 cases over nested variants and make it fast. | The coverage check on a generated 500-case match over variants nested three deep finishes in under a second, with before and after times printed. |

### S6 — Generics (add)

**Turn-1 intent:** Add functions and types that work for any type: a generic list, a pair, and map and filter functions, with the actual type worked out at each use.

**Fixtures:** A generated program defining a generic list, a generic pair and map and filter functions, used at 40 call sites with whole numbers, text, true/false and records.

**Hidden checks:** The checker accepts the program, a dump shows the actual type worked out at each of the 40 call sites matching the expected file, and running it prints the expected mapped and filtered lists.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give good errors when the type cannot be worked out or two uses disagree, naming both places. | Five programs where a type cannot be worked out and five where two uses disagree each give an error that prints two source positions matching the answer file. |
| If errors name both places | Add requirements: a generic function may demand that its type can be compared or printed, checked at each call. | A generic sort that demands 'can be compared' is accepted for numbers and text and rejected for a list of functions, with the message naming the call line and the missing requirement. |
| Once requirements are checked | Let programmers define their own shared behaviours (a named set of functions a type must provide) and supply them for their own types. | A programmer-defined 'describe' behaviour supplied for three record types runs and prints the three expected texts through one generic function. |
| If shared behaviours work | Reject overlapping or missing implementations with a clear message. | Two implementations of one behaviour for the same type are rejected naming both lines, and a use with a type that has no implementation is rejected naming the type. |
| Once those are rejected | Detect a type that would grow without end while being worked out, and stop with an explanation. | A function whose type would nest one level deeper on every step is stopped with a message that shows the growing type, and the compiler exits within a second. |
| If that stops safely | Print the worked-out generic signature of every function in a file. | The signatures command prints one line per function in a file of 25 functions, with type letters and requirements matching the expected file. |

### S7 — Code generation (add)

**Turn-1 intent:** Define a stack machine instruction set, compile the language to it, and build the machine that runs the result. Results must match the tree-walking runner.

**Fixtures:** Twenty generated sample programs from the earlier sessions' features, each with the output file the tree-walking runner produced.

**Hidden checks:** Each program compiled to stack-machine instructions and run on the machine prints output byte-equal to the tree-walking runner's file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a readable listing of compiled code with source line numbers beside the instructions. | The listing of a 30-line program shows one instruction per line with a source line number beside it, and every source line holding a statement appears at least once. |
| If the listing reads right | Run every sample program both ways and report any difference. | A compare command runs all sample programs both ways and prints the number compared and zero differences. |
| Once both agree | Compile captured functions, records, variants and match, with match compiled so each part of a value is tested only once. | Programs using captured functions, records, variants and match give the same output both ways, and the listing for a nested match shows each part of the value tested only once along any path. |
| If matches compile well | Save compiled code to a binary file and load it, with a verifier that rejects malformed code (bad jump, empty-stack use) before running. | A saved binary file loads and runs with the same output, and five hand-damaged files (a jump past the end, a pop on an empty stack and three more) are rejected by the verifier before any instruction runs. |
| Once the verifier works | Add automatic memory reclaiming to the machine, and a stress program that creates millions of short-lived values within bounded memory. | A stress program that creates 10,000,000 short-lived records finishes with the right total, and the machine's printed peak memory stays under 50 MB. |
| If memory stays bounded | Show a source-level call trail on run-time errors, and make calls in final position not grow the stack. | A run-time error four calls deep prints a call trail of four source lines, and a loop of 1,000,000 calls in final position finishes with the printed peak stack depth under 10. |

### S8 — Optimisation passes (add)

**Turn-1 intent:** Add optimisation passes, each one switchable, with evidence that behaviour does not change.

**Fixtures:** Thirty generated benchmark programs with constant arithmetic, branches that can never run, small helper functions and repeated calculations, each with its unoptimised output saved.

**Hidden checks:** Each pass can be switched on and off by name, and with all passes on every one of the 30 programs prints output identical to its saved unoptimised output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Start with working out constant expressions ahead of time and removing dead code; show instruction counts before and after. | A table prints instruction counts before and after constant working-out and dead-code removal for each program, the counts fall on at least 20 of them and rise on none. |
| If counts drop | Paste small functions into their callers, with a size limit and never for recursive ones. | The listing shows calls to five small functions replaced by their bodies, while a function over the size limit and a recursive one still appear as calls. |
| Once that works | Remove repeated identical calculations and needless copies. | A program with ten repeated identical calculations shows ten fewer of them in its listing with the pass on, and output is unchanged. |
| If those passes work | Build a checker that generates thousands of random valid programs and compares optimised against unoptimised results, shrinking and saving any failure. | The random checker runs 5,000 seeded programs and prints zero differences, and with a deliberately broken pass it saves a shrunken failing program under 20 lines. |
| Once the random checks are clean | Add small local clean-ups on the instruction stream and jump-to-jump shortcuts, and report the run-time speed-up on a set of benchmark programs. | The listing shows no jump whose target is another jump, and a table prints run time before and after for ten benchmark programs with an overall speed-up figure. |
| If speed-ups show | Make sure run-time errors still report the correct source line after optimisation. | Ten programs that fail at run time report the same source line number with all passes on as with all passes off. |

### S9 — Modules and separate compilation (add)

**Turn-1 intent:** Split programs across files: modules with public and private names, imports, and each file compiled separately.

**Fixtures:** A generated project of 12 module files with 90 functions, of which 30 are private, and 25 imports between the modules.

**Hidden checks:** Each file compiles on its own to a separate compiled file, and the built program prints the same output as an equivalent single-file version of the project.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give errors for a missing module, a private name used from outside, an import cycle (showing the cycle), and name clashes. | Four broken projects (a missing module, a private name used from outside, a three-module import cycle and a name clash) each give their own error, and the cycle error prints all three module names in order. |
| If errors are clear | Write an interface summary file per module and compile dependent modules from summaries alone. | One summary file per module is written listing only public names with types, and a dependent module compiles correctly with the other modules' source files moved away. |
| Once summaries work | Recompile only what a change affects: a body-only change rebuilds one file, a signature change rebuilds its dependents; report what was rebuilt. | After a body-only edit the build reports one file rebuilt, and after a signature edit it reports that file plus its three dependents, matching the import list. |
| If rebuilds are minimal | Add a joining step that combines compiled modules, drops unused functions and reports sizes. | The joining step prints the size of each module and of the final file, and a listing of the final file lacks the 15 planted unused functions. |
| Once joining works | Detect stale or mismatched compiled files by version and content fingerprint. | A compiled file from an older compiler version and one whose source was edited without a rebuild are each refused with a message naming the file and the cause. |
| If stale files are caught | Generate a 200-module project and report clean and after-one-change build times. | A generated 200-module project prints a clean build time and an after-one-change build time, with the second much smaller and the program output the same. |

### S10 — Standard library and test runner (add)

**Turn-1 intent:** Write a standard library in the language itself (lists, text, maps, maybe and result helpers, maths, printing) and a test runner for tests written in the language.

**Fixtures:** A generated set of 40 small test programs written in the language that call each standard library area (lists, text, maps, maybe and result helpers, maths, printing) and state expected values.

**Hidden checks:** The test runner compiles and runs the 40 tests, prints 40 passed, and a test changed to expect a wrong value is reported as failed with expected and actual shown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write at least 150 library tests and fix the compiler bugs they reveal. | The runner reports at least 150 library tests all passing, and a notes file lists each compiler bug they exposed with the test that now covers it. |
| If library tests pass | Add reading and writing files and command-line arguments as machine built-ins that return result-style errors. | A program writes a 1,000-line generated file, reads it back and prints the same checksum, echoes its command-line arguments, and gets an error value rather than a crash when opening a missing file. |
| Once files work | Give the test runner filtering by name, expected-failure tests, a per-test time limit, and a summary with counts and timings. | A name filter runs only the 12 matching tests, an expected-failure test counts as passed, a looping test is stopped at its time limit, and the summary prints counts and a time per test. |
| If the runner reports | Add a sorted map and a hashed map to the library, with speed measurements at 100,000 entries. | Tests insert and look up 100,000 entries in both maps with every lookup correct, the sorted map lists its keys in order, and a timing line is printed for each. |
| Once maps are fast | Pull documentation comments out into a text reference, and run the examples inside those comments as tests. | A text reference file holds an entry for every public library function, and the runner reports the examples in the documentation comments as tests, all passing. |
| If documented examples run | Write three larger sample programs (text statistics, a small calculator language, a route finder on a grid) as end-to-end tests and report compile and run times. | The three larger programs each print output equal to an expected file on generated input (a 5,000-word text, 200 calculator lines, a 50 by 50 grid), with compile and run times printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
