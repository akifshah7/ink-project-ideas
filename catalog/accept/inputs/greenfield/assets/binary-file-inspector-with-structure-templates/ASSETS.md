# binary-file-inspector-with-structure-templates fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated binary file of 10,000 bytes where each byte equals its offset modulo 251, plus a script file of 12 navigation commands. |
| 2 | samples/programs/, samples/compressed/ and samples/png/: real program files, compressed files and PNG images copied from this machine, used read-only for search and for recognising file kinds. Plus a generated binary file of 4,096 bytes with a saved checksum and a script of 10 overwrites at known offsets, and a generated file of 1 megabyte of random bytes with a 6-byte sequence planted at 40 known offsets and a text word planted at 25 known offsets. |
| 3 | A generated binary file of 64 bytes holding six fields of known values, namely two unsigned 16-bit numbers, a 32-bit number, a 12-character text and 16 raw bytes, with a matching template file. |
| 4 | The generated files and templates from the earlier sessions, the 12-command navigation script, the editing and search scripts, and 40 saved command sessions (pages, inspect output, edits and undo, patches, searches, template output with every display choice, error messages for broken templates) with full output stored before the tidy-up. |
| 5 | samples/png/ and samples/programs/: real PNG images and real program files copied from this machine. Plus a generated binary file with a header, a count field of 50, an array of 50 records each holding an inner structure and a zero-ended name, with every value recorded in a side file, for the exact checks. |
| 6 | samples/png/: the real PNG images, every block of which ends in a stored check value. Plus a generated set of 20 binary files with a header, a payload, a size field and a checksum field, 15 correct and 5 with a wrong checksum or size. |
| 7 | samples/png/, samples/programs/ and samples/compressed/: the real files, copied into scratch/ and damaged there, never changed in place. Plus the generated samples and templates from earlier sessions, a seeded damage generator, and a second build with the compiler's address and undefined-behaviour checks on. |
| 8 | A generated pair of binary files sharing one template, each with 200 records, where the second has 8 fields changed at known places. |
| 9 | A generated file of 4 gigabytes made of fixed-size records with a counter in each, a marker sequence planted at 20 known offsets and a matching template; a second copy with 50 records changed at known places; and the known values of the sampled records, taken from the generator. |
| 10 | samples/png/ and samples/programs/: the real PNG images and program files, for template choice and for rebuilding files byte for byte. Plus five generators that each write 10 sample files of a made-up format with each file's values in a side file, and a generated sample of one library format about 2,000 bytes long with 60 fields and a short file giving the meaning of each field. |
