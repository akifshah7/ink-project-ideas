# compression-and-archive-suite fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | samples/canterbury/: the 11 real files of the Canterbury corpus (English text, source code, a spreadsheet, a picture, a program and more). Plus three generated test files of 1 MB each for the exact size checks: text-like words drawn from a 2,000-word list, a repeated 64-byte pattern, and seeded random bytes. |
| 2 | A generated 8 MB file made of four 2 MB parts of different kinds (text-like, repetitive, random, zeros) so that it spans many blocks. |
| 3 | samples/canterbury/ and samples/silesia/: the 11 Canterbury files and the 12 Silesia files, real and untouched. Plus a generated set of 40 awkward inputs with sizes around every block boundary, and 200 hand-built bad streams. |
| 4 | A generated 5 GB stream produced on the fly from a seed (mixed text-like and random sections) and piped straight into the compressor, never stored whole. |
| 5 | samples/canterbury/: the 11 real files, compressed at every level before the tidy-up with the checksum of each output saved. Plus 10 generated inputs treated the same way, and the printed output of 30 saved command lines. |
| 6 | samples/: the two staged corpus folders, packed as a small tree of 23 real files. Plus a generated folder tree of 500 files in 40 folders with sizes from 0 bytes to 2 MB, assorted permission bits and modification times spread over two years. |
| 7 | A generated tree of 4,000 small text-like files of 1 to 4 kB that share most of their wording, packed once in solid mode and once in per-file mode. |
| 8 | samples/silesia/: the 12 real files of the Silesia corpus, used whole. Plus a standard set of eight generated inputs of 10 MB each (text-like, source-code-like, table-like, repetitive, random, zeros, mixed, many small records) made from fixed seeds. |
| 9 | A generated 20 MB archive of 300 files packed with recovery data, plus a damaged copy in which a 4 kB region is overwritten with zeros. |
| 10 | A generated 400 MB mixed file (text-like, repetitive and random sections) compressed once with one worker to give a reference output. |
