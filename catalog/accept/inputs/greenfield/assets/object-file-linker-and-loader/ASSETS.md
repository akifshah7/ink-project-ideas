# object-file-linker-and-loader fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generator that writes assembly programs from a seed and works out in plain Rust what each must print: 40 single-file programs of 50 to 2,000 instructions with loops, calls and data tables; plus a hand-written 9-instruction program whose object file bytes are written out in a test. |
| 2 | Generated multi-file programs with known printed results: 30 programs of 5 to 60 object files each with 20 to 400 cross-file references, including absolute data references and relative jumps and calls; and a hand-worked two-file case with four patches whose final bytes are written out in a test. |
| 3 | A generated library of 500 member objects with a dependency chain up to 12 deep, where the generator records for each of 25 test programs exactly which members are needed; and a second library that overlaps the first on 20 symbol names. |
| 4 | The objects, libraries, images, link logs and dump outputs for 60 saved programs from the first three sessions, stored with checksums before the tidy-up, plus the full set of stored error messages for the faulty inputs. |
| 5 | Ten generated programs of 30 to 200 files with code, read-only data, writable data and zero sections, three layout scripts (code low and data high, data first, and a tight layout with two small regions), and a hand-worked three-file layout with every address written out in a test. |
| 6 | Twelve generated programs in which the generator plants 30 to 70 percent unused functions and data and records exactly which are used; and a hand-drawn case of eight sections with a dead cycle of two that refer only to each other. |
| 7 | A mutation tool that takes the 60 saved objects and 3 libraries and produces 20,000 damaged variants from seeds (flipped bytes, cut-off tails, swapped fields, enormous counts); generated programs sitting at layout extremes; and a separate slow reference linker of a few hundred lines, written without sharing code, for images of up to 20 files. |
| 8 | Generated programs split into a main image and 2 to 8 modules with known printed results, 20 in all, each loaded at five different seeded base addresses; and a hand-worked case of one module with three load-time patches and their expected bytes at two bases. |
| 9 | A seeded generated program of 5,000 objects, 2,000,000 symbols and 5,000,000 patches with a 20,000-member library, and a mid-size one of 500 objects; the image, map file and link log of each stored with checksums before any change; timings from an optimised build. |
| 10 | Fifteen generated multi-file programs that each trap on purpose at a line the generator records, inside a call chain 3 to 10 deep whose functions and call lines are also recorded; and a hand-worked two-file case with its line table written out in a test. |
