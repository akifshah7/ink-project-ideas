# binary-file-inspector-with-structure-templates fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated binary file of 10,000 bytes where each byte equals its offset modulo 251, plus a script file of 12 navigation commands. |
| 2 | A generated binary file of 4,096 bytes with a saved checksum, plus a script of 10 overwrites using hex values and text at known offsets. |
| 3 | A generated file of 1 megabyte of random bytes with a 6-byte sequence planted at 40 known offsets and a text word planted at 25 known offsets. |
| 4 | A generated binary file of 64 bytes holding six fields of known values, namely two unsigned 16-bit numbers, a 32-bit number, a 12-character text and 16 raw bytes, with a matching template file. |
| 5 | A generated binary file with a header, a count field of 50, an array of 50 records each holding an inner structure and a zero-ended name, with every value recorded in a side file. |
| 6 | A generated set of 20 binary files with a header, a payload, a size field and a checksum field, 15 correct and 5 with a wrong checksum or size. |
| 7 | A generated pair of binary files sharing one template, each with 200 records, where the second has 8 fields changed at known places. |
| 8 | A generated file of 4 gigabytes made of fixed-size records with a counter in each, a marker sequence planted at 20 known offsets and a matching template. |
| 9 | Five generators that each write 10 sample files of a made-up format, an image container, an archive, a sound container, a database page file and a telemetry stream, with each file's values in a side file. |
| 10 | A generated sample of one library format about 2,000 bytes long with 60 fields, and a short file giving the meaning of each field. |
