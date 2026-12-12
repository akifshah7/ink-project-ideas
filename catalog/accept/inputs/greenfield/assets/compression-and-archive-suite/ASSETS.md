# compression-and-archive-suite fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Three generated test files of 1 MB each: text-like words drawn from a 2,000-word list, a repeated 64-byte pattern, and seeded random bytes. |
| 2 | A generated 2 MB file whose byte values follow a steeply uneven frequency curve (a few values very common, most rare), plus its exact symbol counts. |
| 3 | A generated 8 MB file made of four 2 MB parts of different kinds (text-like, repetitive, random, zeros) so that it spans many blocks. |
| 4 | A generated 5 GB stream produced on the fly from a seed (mixed text-like and random sections) and piped straight into the compressor, never stored whole. |
| 5 | A generated folder tree of 500 files in 40 folders with sizes from 0 bytes to 2 MB, assorted permission bits and modification times spread over two years. |
| 6 | A generated archive of 3,000 files in 100 folders, with a separate list of each entry's path, size and checksum. |
| 7 | A generated tree of 4,000 small text-like files of 1 to 4 kB that share most of their wording, packed once in solid mode and once in per-file mode. |
| 8 | A generated 20 MB archive of 300 files packed with recovery data, plus a damaged copy in which a 4 kB region is overwritten with zeros. |
| 9 | A generated 400 MB mixed file (text-like, repetitive and random sections) compressed once with one worker to give a reference output. |
| 10 | A standard set of eight generated inputs of 10 MB each (text-like, source-code-like, table-like, repetitive, random, zeros, mixed, many small records), made from fixed seeds. |
