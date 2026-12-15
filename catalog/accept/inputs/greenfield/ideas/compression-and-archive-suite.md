# compression-and-archive-suite — Compression and archive suite

## Persona

Packaging engineer who asks for each feature to be tried on the real corpus files in samples/ and on realistic generated file trees, and goes by the sizes, timings and errors the replies report.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder holds a Cargo binary with src/main.rs. The command is called packbox, and its first smoke check run-length codes the eight bytes 'aaaabbbb' in memory, decodes them again and prints both sizes and 'round trip OK'. Use only the Rust standard library, no outside crates and no network. samples/ already holds real benchmark files, samples/canterbury/ (the Canterbury corpus) and samples/silesia/ (the Silesia corpus), which must never be changed; generated test files and trees go under scratch/, which is not kept in the repository.

## Product thinking

I am a packaging engineer and I need our own compressor and archive format for shipping large bundles of files, built from first principles so we control every byte. The hard part is that output must decode bit for bit on any input, including empty, tiny, already-compressed and multi-gigabyte files, while staying fast and using bounded memory, and that a damaged archive must be detected and salvaged instead of quietly producing garbage. The product needs dictionary and entropy coding stages, a checksummed block format, streaming, an archive holding many files with listing and partial extraction, solid and per-file modes, recovery records, parallel compression, and benchmark reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Dictionary and entropy coding** (add) | Let's make packbox, a compression and archive suite in Rust with its own compressor and archive format for shipping large bundles of files, built from first principles. Start with two simple methods: run-length coding, then a dictionary method that replaces repeated strings with references back to earlier data. Compress and decompress the real files in samples/canterbury/ and some generated test files, and prove the round trip is exact. | For both methods each generated file and each of the 11 Canterbury files decompresses to bytes with the same length and checksum as the original, with each original's checksum also confirmed by the machine's own checksum command, and the repeated-pattern file comes out under 5 percent of its original size. | samples/canterbury/: the 11 real files of the Canterbury corpus (English text, source code, a spreadsheet, a picture, a program and more). Plus three generated test files of 1 MB each for the exact size checks: text-like words drawn from a 2,000-word list, a repeated 64-byte pattern, and seeded random bytes. | See S1 | None new |
| 2 | **Block format and checksums** (add) | Define the real file format: a header with an identifying signature and version, then independent blocks, each with its method, sizes and a checksum. | The output starts with the signature bytes and version, a block walk reads a method, two sizes and a checksum for each block to the exact end of file, and decompression gives the original checksum. | A generated 8 MB file made of four 2 MB parts of different kinds (text-like, repetitive, random, zeros) so that it spans many blocks. | See S2 | None new |
| 3 | **Hardening on real files and hostile input** (reliability) | Before we build on this, go looking for faults yourself. Run every method and level over the real files in samples/ and over every awkward generated shape you can think of (empty, one byte, exactly one block, one byte over a block, ten million equal bytes, data that is already compressed), and attack the decoder with hand-built bad streams. Every round trip must give back the same bytes and every bad stream must give a clear error. Fix what you find, add a test that would have caught each fault, and tell me what turned up. | Every corpus file and every awkward input round-trips at every method and level, with the checksum of the output equal to the one the machine's own checksum command gives for the original; each of the 200 bad streams gives a named error and no crash; the reply lists every fault found together with its new test. | samples/canterbury/ and samples/silesia/: the 11 Canterbury files and the 12 Silesia files, real and untouched. Plus a generated set of 40 awkward inputs with sizes around every block boundary, and 200 hand-built bad streams. | See S3 | None new |
| 4 | **Streaming large files** (add) | Compress and decompress as a stream, reading and writing piece by piece, so a 5 GB input needs only a small fixed amount of memory. It must work through pipes too. | Piping generator to compressor to decompressor to a checksum tool prints the same checksum as the generator alone, and peak memory of both tools stays under 64 MB. | A generated 5 GB stream produced on the fly from a seed (mixed text-like and random sections) and piped straight into the compressor, never stored whole. | See S4 | None new |
| 5 | **Separating the coding stages from blocks, streams and commands** (refactor) | The compressor has grown in one piece: match finding, bit codes, block framing, file reading and the command line all know about each other. Before I ask for an archive that holds many files, pull these apart: coding stages that turn bytes into bytes and know nothing about files, a block reader and writer, a streaming layer that works on any source and destination, and a thin command line on top. The compressed bytes must not change by a single bit. Bring the notes on how the program is organised up to date. | The whole test suite passes, every saved compressed output is byte-identical before and after, the 30 command lines print the same text with the same exit statuses, the coding stages build and pass their tests without touching a file, and the notes describe the layers. | samples/canterbury/: the 11 real files, compressed at every level before the tidy-up with the checksum of each output saved. Plus 10 generated inputs treated the same way, and the printed output of 30 saved command lines. | See S5 | None new |
| 6 | **Archive with many files, listing and partial extraction** (add) | Now an archive: pack a whole folder tree into one file with names, sizes, times and permissions, and unpack it again identically. | After pack and unpack into a new folder, a compare script reports zero differences in names, sizes, checksums, times and permissions across all 500 generated files and 40 folders, and the 23 corpus files unpack with checksums equal to those the machine's own checksum command gives for the originals. | samples/: the two staged corpus folders, packed as a small tree of 23 real files. Plus a generated folder tree of 500 files in 40 folders with sizes from 0 bytes to 2 MB, assorted permission bits and modification times spread over two years. | See S6 | None new |
| 7 | **Solid versus per-file modes** (add) | Add a solid mode where files are compressed together as one stream so similar files help each other, alongside the per-file mode. | Both archives unpack to trees identical to the source, and the solid archive is less than half the size of the per-file archive. | A generated tree of 4,000 small text-like files of 1 to 4 kB that share most of their wording, packed once in solid mode and once in per-file mode. | See S7 | None new |
| 8 | **Benchmark reports and a speed pass** (optimise) | Build a benchmark command that runs every method and level over the real Silesia files in samples/silesia/ and over a standard set of generated inputs, checks every round trip, and writes a report of ratio, compress speed, decompress speed and peak memory. Then use it: tell me which stage takes the time, make the slowest one faster, and show before and after numbers with no compressed size worse than before. | The benchmark command exits 0 and writes a report with one row for every combination of method, level and input, every row marked as a verified round trip; the reply names the slowest stage from a timing breakdown and shows it at least 20 percent faster on the same inputs, with no ratio worse than before. | samples/silesia/: the 12 real files of the Silesia corpus, used whole. Plus a standard set of eight generated inputs of 10 MB each (text-like, source-code-like, table-like, repetitive, random, zeros, mixed, many small records) made from fixed seeds. | See S8 | None new |
| 9 | **Damage detection and recovery records** (add) | Archives get damaged in transit. Add optional recovery data so a limited amount of damage can be repaired, not just detected. | The repair command on the damaged copy prints the region it fixed, and the repaired archive has the same checksum as the undamaged one. | A generated 20 MB archive of 300 files packed with recovery data, plus a damaged copy in which a 4 kB region is overwritten with zeros. | See S9 | None new |
| 10 | **Parallel compression** (add) | Use all processor cores: compress blocks in parallel but write output in the right order, with identical output whatever the worker count. | A run with four workers produces an output file with the same checksum as the one-worker reference, and it decompresses to the original. | A generated 400 MB mixed file (text-like, repetitive and random sections) compressed once with one worker to give a reference output. | See S10 | None new |

## Session plans

### S1 — Dictionary and entropy coding (add)

**Turn-1 intent:** Let's make packbox, a compression and archive suite in Rust with its own compressor and archive format for shipping large bundles of files, built from first principles. Start with two simple methods: run-length coding, then a dictionary method that replaces repeated strings with references back to earlier data. Compress and decompress the real files in samples/canterbury/ and some generated test files, and prove the round trip is exact.

**Fixtures:** samples/canterbury/: the 11 real files of the Canterbury corpus (English text, source code, a spreadsheet, a picture, a program and more). Plus three generated test files of 1 MB each for the exact size checks: text-like words drawn from a 2,000-word list, a repeated 64-byte pattern, and seeded random bytes.

**Hidden checks:** For both methods each generated file and each of the 11 Canterbury files decompresses to bytes with the same length and checksum as the original, with each original's checksum also confirmed by the machine's own checksum command, and the repeated-pattern file comes out under 5 percent of its original size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every round trip gives back the same bytes | Build a set of test inputs (text-like, repetitive, random, all zeros, empty, one byte) and report the ratio for each, and for each Canterbury file. | A report prints one ratio row for each of six generated inputs (text-like, repetitive, random, all zeros, empty, one byte) and one for each of the 11 Canterbury files, and the empty and one-byte inputs round-trip exactly. |
| With a ratio row for every input | Make match finding fast with a hash of recent positions, and report speed on a 50 MB input. | A 50 MB generated input is compressed with the megabytes-per-second figure printed for the old and the hashed match finder, the new figure is higher and the round trip still matches. |
| Once matching is fast on the 50 MB input | Add compression levels that trade search effort for ratio, and show the trade in a table. | A table prints compressed size and time for each level on the same 10 MB input, sizes do not grow as the level rises, and time does. |
| Now that levels trade time for size as they should | Add a second stage that gives short bit codes to common symbols and long codes to rare ones, built from the symbol counts. | On a generated 2 MB file whose byte values follow a steeply uneven frequency curve (a few values very common, most rare), the coded output is smaller than the input, decodes to identical bytes, and a printed code table shows the most common symbol with the shortest code and no code being the start of another. |
| Following an exact decode from the bit codes | Store the code table compactly in the output and rebuild it when decoding, limit code length to a maximum, and handle the edge cases: one distinct symbol, two symbols, all 256 byte values equally common. | The output file alone, with no side data, decodes exactly, and the printed size of the stored table is under 200 bytes for the 256-symbol case; with the maximum set to 15 bits no code in the printed table is longer than 15, and inputs with one distinct symbol, two symbols and all 256 values equally common each round-trip in a test. |
| Given exact round trips at the edge cases | Use separate code tables for plain bytes, match lengths and match distances from the dictionary stage. | The dump of a compressed block shows three separate tables for plain bytes, lengths and distances, and the text-like file is smaller than with a single shared table. |

### S2 — Block format and checksums (add)

**Turn-1 intent:** Define the real file format: a header with an identifying signature and version, then independent blocks, each with its method, sizes and a checksum.

**Fixtures:** A generated 8 MB file made of four 2 MB parts of different kinds (text-like, repetitive, random, zeros) so that it spans many blocks.

**Hidden checks:** The output starts with the signature bytes and version, a block walk reads a method, two sizes and a checksum for each block to the exact end of file, and decompression gives the original checksum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the block walk reaches the exact end of the file | Choose per block between stored, dictionary-only and dictionary-plus-entropy, whichever is smallest. | The block listing shows the random part held as stored blocks and other parts using the two compressed methods, and no block is larger than its stored form would be. |
| With the smallest method chosen for each block | Flip one bit at 1,000 random places in a compressed file and show every flip is detected. | A seeded test flips one bit at 1,000 random positions, one at a time, and prints 1,000 of 1,000 detected with no wrong output accepted. |
| Once all 1,000 single-bit flips are caught | Give precise errors for a wrong signature, an unsupported version, a cut-short file and an absurd size field, without crashing or grabbing huge memory. | Four bad files (wrong signature, version 99, cut at 60 percent, a size field of 4 billion) each give a different named error and a non-zero exit, with peak memory staying under 100 MB. |
| When bad files are refused without a crash or a huge grab of memory | Add a whole-file checksum and a test command that verifies without writing output. | The test command prints 'OK' for a good file and 'FAILED' for one with a changed byte, exits 0 and non-zero in turn, and creates no output file in either case. |
| Provided the test command tells a good file from a changed one | Write a plain-language description of the format to a text file, and add a dump command that prints every header and block field of a file. | A format description text file exists, and the dump command prints every header and block field under the same field names used in that description. |
| Given a dump that uses the field names of the written description | Feed the decoder 10,000 randomly mangled files and confirm it never crashes or hangs. | A run feeding 10,000 seeded mangled files to the decoder prints 10,000 handled, zero crashes and zero runs over the per-file time limit. |

### S3 — Hardening on real files and hostile input (reliability)

**Turn-1 intent:** Before we build on this, go looking for faults yourself. Run every method and level over the real files in samples/ and over every awkward generated shape you can think of (empty, one byte, exactly one block, one byte over a block, ten million equal bytes, data that is already compressed), and attack the decoder with hand-built bad streams. Every round trip must give back the same bytes and every bad stream must give a clear error. Fix what you find, add a test that would have caught each fault, and tell me what turned up.

**Fixtures:** samples/canterbury/ and samples/silesia/: the 11 Canterbury files and the 12 Silesia files, real and untouched. Plus a generated set of 40 awkward inputs with sizes around every block boundary, and 200 hand-built bad streams.

**Hidden checks:** Every corpus file and every awkward input round-trips at every method and level, with the checksum of the output equal to the one the machine's own checksum command gives for the original; each of the 200 bad streams gives a named error and no crash; the reply lists every fault found together with its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every corpus file comes back byte for byte | Check the decoder by an independent route: write a second, deliberately simple decoder straight from the format description, slow but plainly right, and compare it with the real one on every corpus file and on 2,000 seeded generated files. | Both decoders give identical output on all 23 corpus files and on 2,000 generated files at every level, and any disagreement found is listed with its fix and its test. |
| Where a reference overlaps the bytes it is producing | Handle overlapping matches (a reference that runs into the bytes it is producing) and very long runs correctly. | Hand-built streams with a reference that overlaps its own output and a generated run of 10,000,000 equal bytes both decode to the expected bytes in a test. |
| With hand-built streams decoding as expected | Attack the size fields: streams that claim enormous output from a few bytes, lengths that overflow when added together, distances that reach back before the start of the data, code tables that describe impossible codes. Each must be refused before any large amount of memory is taken. | A test of 300 generated hostile headers and blocks ends with each one refused by a named error, peak memory under 100 MB throughout, and no arithmetic overflow stop on a debug build. |
| Should an interrupted run be able to leave a half-written file | Go through every place a file is written: cut the write short at many points and make sure what is left is never taken for a good file by the test command or the decompressor. | A test cuts the output at 200 points across a compress run; the test command reports every cut file as failed and none as OK, and decompressing any of them ends with an error and a non-zero exit. |
| Given correct handling of cut-off files | Feed the decoder changed copies of real compressed corpus files, far more than before: 200,000 seeded changes (bit flips, swapped blocks, repeated blocks, deleted spans), with a time limit per file. | A run of 200,000 changed files prints zero crashes, zero runs over the time limit and zero cases where changed data was accepted as good; any fault found is fixed and its seed kept as a test. |
| Before moving on, provided the whole suite passes | Check that the same input always gives the same compressed bytes: across repeated runs, with the input read in different piece sizes, and in debug and release builds. | For every corpus file the compressed output has the same checksum across three runs, across read sizes of 1 byte, 4 kB and 1 MB, and across the debug and release builds. |

### S4 — Streaming large files (add)

**Turn-1 intent:** Compress and decompress as a stream, reading and writing piece by piece, so a 5 GB input needs only a small fixed amount of memory. It must work through pipes too.

**Fixtures:** A generated 5 GB stream produced on the fly from a seed (mixed text-like and random sections) and piped straight into the compressor, never stored whole.

**Hidden checks:** Piping generator to compressor to decompressor to a checksum tool prints the same checksum as the generator alone, and peak memory of both tools stays under 64 MB.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the piped 5 GB stream gives the same checksum at both ends | Report peak memory on a 2 GB generated input and keep it under a limit I set. | On a 2 GB generated input the printed peak memory is under the limit given on the command line, and stays there when the limit is halved. |
| With peak memory under the limit I set | Let matches reach back across block boundaries within a window, and show the ratio gain over independent blocks. | The report prints compressed size with independent blocks and with a shared window on a 200 MB text-like input, and the windowed size is smaller. |
| Now that matches reach back across block boundaries | Handle input of unknown length from a pipe, and input that ends exactly on a block boundary. | Piped inputs of unknown length, of exactly one block, of exactly three blocks and of zero bytes all round-trip with matching checksums. |
| As soon as piped input of any length round-trips | Print progress and a final summary (bytes in, bytes out, ratio, speed) on the error stream so the output stream stays clean. | With output redirected to a file, the file's checksum equals that of a quiet run, and the captured error stream holds progress lines and a final line with bytes in, bytes out, ratio and speed. |
| Having kept the output stream clean of progress lines | Remove a partial output file if the run fails or the disk fills, and never overwrite an existing file unless told to. | A run stopped by a simulated full disk leaves no partial output file, and a run aimed at an existing file is refused and leaves that file's checksum unchanged unless the overwrite option is given. |
| Next, with failed runs leaving no partial file behind | Decode several compressed streams joined end to end as one. | Three compressed streams joined end to end decode to the three originals joined in the same order, checked by checksum. |

### S5 — Separating the coding stages from blocks, streams and commands (refactor)

**Turn-1 intent:** The compressor has grown in one piece: match finding, bit codes, block framing, file reading and the command line all know about each other. Before I ask for an archive that holds many files, pull these apart: coding stages that turn bytes into bytes and know nothing about files, a block reader and writer, a streaming layer that works on any source and destination, and a thin command line on top. The compressed bytes must not change by a single bit. Bring the notes on how the program is organised up to date.

**Fixtures:** samples/canterbury/: the 11 real files, compressed at every level before the tidy-up with the checksum of each output saved. Plus 10 generated inputs treated the same way, and the printed output of 30 saved command lines.

**Hidden checks:** The whole test suite passes, every saved compressed output is byte-identical before and after, the 30 command lines print the same text with the same exit statuses, the coding stages build and pass their tests without touching a file, and the notes describe the layers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every compressed output matches bit for bit | Bits are read and written by hand in several places, each with slightly different shifting. I want one bit reader and one bit writer, used by every coder. | A single bit reader and writer pair with its own unit tests is the only code that shifts bits into the output, the reply names the copies that were removed, and the saved outputs are identical. |
| With one bit reader and writer everywhere | Decoding problems are reported as a mix of text messages, numbers and sudden stops. Make one error type that lists every named failure and is passed up to the command line, with no stop-on-failure calls left anywhere in the decoding path. | A search of the decoding path finds no call that stops the program on failure, every named error from the earlier tests still appears with the same wording, and the run of 10,000 mangled files still passes. |
| Now that every failure has one named kind | Methods and levels are picked by conditions scattered around the code. Describe each method and level in one table, so that adding one is a single entry. | The methods and levels printed by the help text come from the one table, and the outputs for every level are byte-identical to the saved ones. |
| Assuming methods and levels sit in one table | The buffer handling for streaming is repeated in the compressor and the decompressor. Share one windowed buffer with a stated memory bound. | One window type with unit tests is used in both directions, peak memory on the 2 GB generated input is no higher than before, and the round-trip checksums match. |
| Where tests build their inputs by hand | The tests repeat input generation and the compress, decompress, compare steps over and over. Give them one shared helper for seeded inputs and round-trip checking. | The number of tests is the same or higher and all pass, every round-trip test uses the helper, and the reply gives the test line count before and after. |
| Before moving on, provided outputs are still identical | Clear out leftovers: early experiments, functions nothing calls, duplicated checksum code. The build should print no warnings. | The reply lists what was removed with line counts, the build prints no warnings, and the suite and the saved outputs are unchanged. |

### S6 — Archive with many files, listing and partial extraction (add)

**Turn-1 intent:** Now an archive: pack a whole folder tree into one file with names, sizes, times and permissions, and unpack it again identically.

**Fixtures:** samples/: the two staged corpus folders, packed as a small tree of 23 real files. Plus a generated folder tree of 500 files in 40 folders with sizes from 0 bytes to 2 MB, assorted permission bits and modification times spread over two years.

**Hidden checks:** After pack and unpack into a new folder, a compare script reports zero differences in names, sizes, checksums, times and permissions across all 500 generated files and 40 folders, and the 23 corpus files unpack with checksums equal to those the machine's own checksum command gives for the originals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the compare script reports zero differences | Generate a test tree of 20,000 files of mixed sizes, with empty files, empty folders, deep nesting and long names, and verify the unpacked tree matches. | A generated tree of 20,000 files with 200 empty files, 50 empty folders, 30 levels of nesting and 200-letter names unpacks with zero differences reported. |
| With the 20,000-file tree unpacking exactly | Store symbolic links and hard links as links, not as copies, and handle awkward names: spaces, accented and non-Latin characters, names that differ only in letter case. | After unpacking a tree with 20 symbolic links and 15 hard-link groups, the links are still symbolic links with the same targets and the hard-linked names share one file record, with the archive holding each content once; sixty files with spaces, accented letters, non-Latin letters and pairs differing only in letter case unpack with a byte-identical name list. |
| For entries that would land outside the target folder | Refuse to unpack entries that would land outside the target folder (absolute paths, "..", links pointing outside), naming the entry. | Three hand-built archives holding an absolute path, a '..' path and a link pointing outside are each refused with the entry named, and no file appears outside the target folder. |
| Now that unpacking is both exact and safe | I need to list an archive and pull out one file without reading the rest. Add an index that makes this quick. | For a generated archive of 3,000 files in 100 folders with a separate list of each entry's path, size and checksum: the list command prints 3,000 entries matching the separate list, and pulling out one named file writes only that file with the right checksum. |
| Once a single named file can be pulled out alone | Extract by exact path, by folder and by wildcard pattern, with an exclude option, and show that extracting one small file from a 2 GB archive reads only a small part of it; report the bytes read. | Extracting by exact path gives 1 file, by folder gives that folder's 30 files, and by the pattern '*.txt' with one folder excluded gives the count a test computes from the list; pulling one 10 kB file from a generated 2 GB archive prints bytes read under 1 MB, and the file's checksum is right. |
| Should the index at the end be missing or damaged | Rebuild the index by scanning when the index at the end of the archive is missing or damaged. | With the last 4 kB of the archive cut off, and with the index overwritten by zeros, the list command reports that it rebuilt the index by scanning and prints the same entries as before. |

### S7 — Solid versus per-file modes (add)

**Turn-1 intent:** Add a solid mode where files are compressed together as one stream so similar files help each other, alongside the per-file mode.

**Fixtures:** A generated tree of 4,000 small text-like files of 1 to 4 kB that share most of their wording, packed once in solid mode and once in per-file mode.

**Hidden checks:** Both archives unpack to trees identical to the source, and the solid archive is less than half the size of the per-file archive.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both archives unpack to trees identical to the source | Compare both modes on a tree of many small similar files and on a tree of a few large unrelated ones. | A table prints both modes' sizes for the small-similar tree and for a tree of five unrelated 50 MB files, and the gap between modes is large on the first and within a few percent on the second. |
| With solid mode clearly ahead on small similar files | Group files into solid chunks of a size I set, so pulling one file out only decodes its chunk. | With 4 MB solid chunks, pulling one file prints decoded bytes of at most one chunk, against the whole stream without chunking. |
| Once pulling one file decodes only its own chunk | Sort files by type and name before packing to improve the ratio, and report the gain. | The report prints archive size with and without sorting on a tree of 2,000 files of five mixed kinds, with the sorted size smaller and the percent gain shown. |
| Given a smaller archive from sorting | Detect already-compressed or random-looking files and store them without trying to compress. | In a tree with 50 random-byte files and 50 already-compressed files, the listing shows all 100 as stored, and pack time is lower than with the detection switched off. |
| Now that random-looking files are stored as they are | Add a preset dictionary built from sample files, stored in the archive, to help per-file mode on small files. | A dictionary built from 200 sample files is listed as an entry in the archive, per-file mode with it gives a smaller archive than without, and unpacking needs no outside file. |
| Assuming the preset dictionary helps per-file mode | Pick the mode and chunk size automatically from the mix of file sizes, and explain the choice in the output. | Automatic mode on three different generated trees prints the mode and chunk size it chose with a reason line naming the file-size mix, and its archive is within 5 percent of the best manual setting. |

### S8 — Benchmark reports and a speed pass (optimise)

**Turn-1 intent:** Build a benchmark command that runs every method and level over the real Silesia files in samples/silesia/ and over a standard set of generated inputs, checks every round trip, and writes a report of ratio, compress speed, decompress speed and peak memory. Then use it: tell me which stage takes the time, make the slowest one faster, and show before and after numbers with no compressed size worse than before.

**Fixtures:** samples/silesia/: the 12 real files of the Silesia corpus, used whole. Plus a standard set of eight generated inputs of 10 MB each (text-like, source-code-like, table-like, repetitive, random, zeros, mixed, many small records) made from fixed seeds.

**Hidden checks:** The benchmark command exits 0 and writes a report with one row for every combination of method, level and input, every row marked as a verified round trip; the reply names the slowest stage from a timing breakdown and shows it at least 20 percent faster on the same inputs, with no ratio worse than before.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the report covers every method, level and input | Write the report as text and as comma-separated values, repeat the timings, discard warm-up runs, and report the spread. | A text report and a comma-separated file both exist with the same number of rows; the report states the number of repeats and discarded warm-up runs, and each timing has a spread column whose value is under 10 percent of its average. |
| With timings steady from one repeat to the next | Save results and compare against a saved earlier run, flagging any ratio or speed that got worse by more than 5 percent. | Comparing against a saved run changed by hand to be 10 percent better on two rows flags exactly those two rows as worse by more than 5 percent, and exits non-zero. |
| Now that any slowdown gets flagged | Take decompression next: measure it stage by stage on the Silesia files, say where the time goes, and speed it up, for instance by decoding the bit codes through a lookup table instead of bit by bit. | Decompress speed for each Silesia file is printed before and after, the total time is at least 30 percent lower, and every output checksum is unchanged. |
| Should the top level be many times slower than the default | Look at match finding at the highest levels: measure where the search time goes on the largest Silesia file and cut the wasted searches without giving up ratio. | Top-level compress time on the largest Silesia file is printed before and after and is at least 25 percent lower, the compressed size is within half a percent of before, and the round trip is exact. |
| Where memory climbs with the level or the number of entries | Measure peak memory for each level, and for listing and extracting from a 20,000-entry archive, and bring down the worst of them. | Peak memory per level and for list and extract on a generated 20,000-entry archive is printed before and after, the worst figure is at least a third lower, and all results are unchanged. |
| Provided the gains hold on a repeat measurement | Per-file mode on thousands of small files spends its time on set-up rather than on coding. Measure packing and unpacking the 20,000-file tree, find the fixed cost per file and cut it. | Pack and unpack times for the generated 20,000-file tree are printed before and after and both are at least 30 percent lower, with an identical unpacked tree and an archive no larger than before. |

### S9 — Damage detection and recovery records (add)

**Turn-1 intent:** Archives get damaged in transit. Add optional recovery data so a limited amount of damage can be repaired, not just detected.

**Fixtures:** A generated 20 MB archive of 300 files packed with recovery data, plus a damaged copy in which a 4 kB region is overwritten with zeros.

**Hidden checks:** The repair command on the damaged copy prints the region it fixed, and the repaired archive has the same checksum as the undamaged one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the repaired archive matches the undamaged checksum | Let me choose the recovery amount as a percentage and show that damage up to that amount is repaired exactly. | With recovery set to 5 percent, a copy with 4 percent of its bytes damaged in one stretch repairs to the exact original checksum, and the archive is about 5 percent larger than one with no recovery data. |
| With damage up to the chosen percentage repaired exactly | When damage exceeds what can be repaired, salvage every intact file and list the lost ones. | With 20 percent of bytes damaged the tool reports that repair is not possible, extracts every intact file with a correct checksum, and lists the lost files by path. |
| Once every intact file can be salvaged from a badly damaged copy | Survive damage to the header and to the index by keeping backup copies. | Copies with the header zeroed and with the index zeroed both still list all 300 entries, and the output says a backup copy was used. |
| Given backup copies of the header and the index | Handle a span of bytes deleted or inserted in the middle by finding the next block marker and carrying on. | A copy with 1,000 bytes deleted mid-file and one with 1,000 bytes inserted each lose only the files in the hit block, with all other files extracted correctly. |
| As soon as reading carries on past deleted or inserted bytes | Add a test tool that damages archives in named ways (bit flips, zeroed region, cut tail, deleted span) from a seed. | The damage tool lists four named kinds, the same seed and kind produce byte-identical damaged files twice, and different seeds produce different ones. |
| Having built the seeded damage tool | Run 500 seeded damage cases and report counts of repaired, salvaged and lost, with no crashes. | A run of 500 seeded damage cases prints counts of repaired, salvaged and lost that sum to 500, with zero crashes. |

### S10 — Parallel compression (add)

**Turn-1 intent:** Use all processor cores: compress blocks in parallel but write output in the right order, with identical output whatever the worker count.

**Fixtures:** A generated 400 MB mixed file (text-like, repetitive and random sections) compressed once with one worker to give a reference output.

**Hidden checks:** A run with four workers produces an output file with the same checksum as the one-worker reference, and it decompresses to the original.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After four workers give the same checksum as one | Show the output is byte-identical with 1, 2, 4 and 8 workers. | A script runs with 1, 2, 4 and 8 workers and prints four identical output checksums. |
| With identical output at every worker count | Report the speed-up per worker count on a 1 GB input, and find what limits it. | On a 1 GB generated input a table prints wall time and speed-up for each worker count, with a line naming the measured limit such as the read stage or the ordered writer. |
| Now that the limit on the speed-up has a name | Bound memory by limiting how many blocks wait in the queue; show peak memory per worker count. | With the queue limited to 16 blocks, a table of peak memory per worker count stays under a stated bound, and the outputs are still identical. |
| Provided memory stays bounded as workers are added | Decompress in parallel too, and extract many files from an archive in parallel. | Parallel decompression gives the original checksum, extracting 5,000 files with four workers gives a tree identical to the one-worker result, and both times are printed. |
| Following parallel decoding and extraction | If one worker hits an error, stop the others promptly and report only the first error. | With a block made to fail by a test switch at block 50 of 400, the run exits non-zero within a second, prints exactly one error naming block 50, and leaves no output file. |
| Finally, with an error stopping every worker cleanly | Pack a folder in parallel while still producing the same archive bytes as the single-worker run. | Packing a 5,000-file tree with 1 and with 8 workers gives two archives with the same checksum. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
