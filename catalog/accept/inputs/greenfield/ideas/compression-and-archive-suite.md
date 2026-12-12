# compression-and-archive-suite — Compression and archive suite

## Persona

Packaging engineer who tries each feature on realistic generated file trees and reports the sizes, timings and errors that came back.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a packaging engineer and I need our own compressor and archive format for shipping large bundles of files, built from first principles so we control every byte. The hard part is that output must decode bit for bit on any input, including empty, tiny, already-compressed and multi-gigabyte files, while staying fast and using bounded memory, and that a damaged archive must be detected and salvaged instead of quietly producing garbage. The product needs dictionary and entropy coding stages, a checksummed block format, streaming, an archive holding many files with listing and partial extraction, solid and per-file modes, recovery records, parallel compression, and benchmark reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Run-length and dictionary coding** (add) | Start with two simple methods: run-length coding, then a dictionary method that replaces repeated strings with references back to earlier data. Compress and decompress generated test files and prove the round trip is exact. | For both methods each file decompresses to bytes with the same checksum and length as the original, and the repeated-pattern file comes out under 5 percent of its original size. | Three generated test files of 1 MB each: text-like words drawn from a 2,000-word list, a repeated 64-byte pattern, and seeded random bytes. | See S1 | None new |
| 2 | **Entropy coding** (add) | Add a second stage that gives short bit codes to common symbols and long codes to rare ones, built from the symbol counts. | The coded output is smaller than the input, decodes to identical bytes, and a printed code table shows the most common symbol with the shortest code and no code being the start of another. | A generated 2 MB file whose byte values follow a steeply uneven frequency curve (a few values very common, most rare), plus its exact symbol counts. | See S2 | None new |
| 3 | **Block format and checksums** (add) | Define the real file format: a header with an identifying signature and version, then independent blocks, each with its method, sizes and a checksum. | The output starts with the signature bytes and version, a block walk reads a method, two sizes and a checksum for each block to the exact end of file, and decompression gives the original checksum. | A generated 8 MB file made of four 2 MB parts of different kinds (text-like, repetitive, random, zeros) so that it spans many blocks. | See S3 | None new |
| 4 | **Streaming large files** (add) | Compress and decompress as a stream, reading and writing piece by piece, so a 5 GB input needs only a small fixed amount of memory. It must work through pipes too. | Piping generator to compressor to decompressor to a checksum tool prints the same checksum as the generator alone, and peak memory of both tools stays under 64 MB. | A generated 5 GB stream produced on the fly from a seed (mixed text-like and random sections) and piped straight into the compressor, never stored whole. | See S4 | None new |
| 5 | **Archive with many files** (add) | Now an archive: pack a whole folder tree into one file with names, sizes, times and permissions, and unpack it again identically. | After pack and unpack into a new folder, a compare script reports zero differences in names, sizes, checksums, times and permissions across all 500 files and 40 folders. | A generated folder tree of 500 files in 40 folders with sizes from 0 bytes to 2 MB, assorted permission bits and modification times spread over two years. | See S5 | None new |
| 6 | **Partial extraction and listing** (add) | I need to list an archive and pull out one file without reading the rest. Add an index that makes this quick. | The list command prints 3,000 entries matching the separate list, and pulling out one named file writes only that file with the right checksum. | A generated archive of 3,000 files in 100 folders, with a separate list of each entry's path, size and checksum. | See S6 | None new |
| 7 | **Solid versus per-file modes** (add) | Add a solid mode where files are compressed together as one stream so similar files help each other, alongside the per-file mode. | Both archives unpack to trees identical to the source, and the solid archive is less than half the size of the per-file archive. | A generated tree of 4,000 small text-like files of 1 to 4 kB that share most of their wording, packed once in solid mode and once in per-file mode. | See S7 | None new |
| 8 | **Damage detection and recovery records** (add) | Archives get damaged in transit. Add optional recovery data so a limited amount of damage can be repaired, not just detected. | The repair command on the damaged copy prints the region it fixed, and the repaired archive has the same checksum as the undamaged one. | A generated 20 MB archive of 300 files packed with recovery data, plus a damaged copy in which a 4 kB region is overwritten with zeros. | See S8 | None new |
| 9 | **Parallel compression** (add) | Use all processor cores: compress blocks in parallel but write output in the right order, with identical output whatever the worker count. | A run with four workers produces an output file with the same checksum as the one-worker reference, and it decompresses to the original. | A generated 400 MB mixed file (text-like, repetitive and random sections) compressed once with one worker to give a reference output. | See S9 | None new |
| 10 | **Benchmarks and ratio reports** (add) | Build a benchmark command that runs every method and level over a standard set of generated inputs and writes a report. | The benchmark command exits 0 and writes a report with one row for every combination of method, level and input, and every row is marked as a verified round trip. | A standard set of eight generated inputs of 10 MB each (text-like, source-code-like, table-like, repetitive, random, zeros, mixed, many small records), made from fixed seeds. | See S10 | None new |

## Session plans

### S1 — Run-length and dictionary coding (add)

**Turn-1 intent:** Start with two simple methods: run-length coding, then a dictionary method that replaces repeated strings with references back to earlier data. Compress and decompress generated test files and prove the round trip is exact.

**Fixtures:** Three generated test files of 1 MB each: text-like words drawn from a 2,000-word list, a repeated 64-byte pattern, and seeded random bytes.

**Hidden checks:** For both methods each file decompresses to bytes with the same checksum and length as the original, and the repeated-pattern file comes out under 5 percent of its original size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a set of test inputs (text-like, repetitive, random, all zeros, empty, one byte) and report the ratio for each. | A report prints one ratio row for each of six generated inputs (text-like, repetitive, random, all zeros, empty, one byte), and the empty and one-byte inputs round-trip exactly. |
| If round trips hold | Make match finding fast with a hash of recent positions, and report speed on a 50 MB input. | A 50 MB generated input is compressed with the megabytes-per-second figure printed for the old and the hashed match finder, the new figure is higher and the round trip still matches. |
| Once matching is fast | Add compression levels that trade search effort for ratio, and show the trade in a table. | A table prints compressed size and time for each level on the same 10 MB input, sizes do not grow as the level rises, and time does. |
| If levels differ measurably | Handle overlapping matches (a reference that runs into the bytes it is producing) and very long runs correctly. | Hand-built streams with a reference that overlaps its own output and a generated run of 10,000,000 equal bytes both decode to the expected bytes in a test. |
| Once overlaps decode | Add lazy matching: check whether waiting one byte gives a longer match, and report the gain. | The report prints compressed sizes with and without lazy matching on the text-like file, the lazy size is smaller, and the percent gain is shown. |
| If lazy matching helps | Make sure random data never grows by more than a tiny fixed overhead, by falling back to stored form. | A 10 MB random file compresses to no more than its own size plus a stated fixed number of bytes per block, and decodes back exactly. |

### S2 — Entropy coding (add)

**Turn-1 intent:** Add a second stage that gives short bit codes to common symbols and long codes to rare ones, built from the symbol counts.

**Fixtures:** A generated 2 MB file whose byte values follow a steeply uneven frequency curve (a few values very common, most rare), plus its exact symbol counts.

**Hidden checks:** The coded output is smaller than the input, decodes to identical bytes, and a printed code table shows the most common symbol with the shortest code and no code being the start of another.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Store the code table compactly in the output and rebuild it when decoding. | The output file alone, with no side data, decodes exactly, and the printed size of the stored table is under 200 bytes for the 256-symbol case. |
| If the table round-trips | Limit code length to a maximum and handle the edge cases: one distinct symbol, two symbols, all 256 byte values equally common. | With the maximum set to 15 bits no code in the printed table is longer than 15, and inputs with one distinct symbol, two symbols and all 256 values equally common each round-trip in a test. |
| Once edge cases pass | Decode with a lookup table instead of bit by bit and report the speed-up. | Decoding a 50 MB coded file prints times for the bit-by-bit and lookup-table decoders, the second is faster, and both outputs have the same checksum. |
| If decoding is fast | Use separate code tables for plain bytes, match lengths and match distances from the dictionary stage. | The dump of a compressed block shows three separate tables for plain bytes, lengths and distances, and the text-like file is smaller than with a single shared table. |
| Once separate tables are in | Add a range-narrowing arithmetic coder as an alternative and compare ratio and speed against the bit codes. | A comparison table lists output size, compress time and decompress time for the bit codes and the arithmetic coder on each test input, and both round-trip exactly. |
| If both coders work | Compare the measured output size with the theoretical minimum from symbol frequencies on each test input and explain gaps over 2 percent. | For each test input the report prints the minimum size computed from symbol frequencies beside the measured size and the percent gap, with a written reason on every row over 2 percent. |

### S3 — Block format and checksums (add)

**Turn-1 intent:** Define the real file format: a header with an identifying signature and version, then independent blocks, each with its method, sizes and a checksum.

**Fixtures:** A generated 8 MB file made of four 2 MB parts of different kinds (text-like, repetitive, random, zeros) so that it spans many blocks.

**Hidden checks:** The output starts with the signature bytes and version, a block walk reads a method, two sizes and a checksum for each block to the exact end of file, and decompression gives the original checksum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Choose per block between stored, dictionary-only and dictionary-plus-entropy, whichever is smallest. | The block listing shows the random part held as stored blocks and other parts using the two compressed methods, and no block is larger than its stored form would be. |
| If the per-block choice works | Flip one bit at 1,000 random places in a compressed file and show every flip is detected. | A seeded test flips one bit at 1,000 random positions, one at a time, and prints 1,000 of 1,000 detected with no wrong output accepted. |
| Once all flips are caught | Give precise errors for a wrong signature, an unsupported version, a cut-short file and an absurd size field, without crashing or grabbing huge memory. | Four bad files (wrong signature, version 99, cut at 60 percent, a size field of 4 billion) each give a different named error and a non-zero exit, with peak memory staying under 100 MB. |
| If bad files are refused safely | Add a whole-file checksum and a test command that verifies without writing output. | The test command prints 'OK' for a good file and 'FAILED' for one with a changed byte, exits 0 and non-zero in turn, and creates no output file in either case. |
| Once verification works | Write a plain-language description of the format to a text file, and add a dump command that prints every header and block field of a file. | A format description text file exists, and the dump command prints every header and block field under the same field names used in that description. |
| If the dump matches the description | Feed the decoder 10,000 randomly mangled files and confirm it never crashes or hangs. | A run feeding 10,000 seeded mangled files to the decoder prints 10,000 handled, zero crashes and zero runs over the per-file time limit. |

### S4 — Streaming large files (add)

**Turn-1 intent:** Compress and decompress as a stream, reading and writing piece by piece, so a 5 GB input needs only a small fixed amount of memory. It must work through pipes too.

**Fixtures:** A generated 5 GB stream produced on the fly from a seed (mixed text-like and random sections) and piped straight into the compressor, never stored whole.

**Hidden checks:** Piping generator to compressor to decompressor to a checksum tool prints the same checksum as the generator alone, and peak memory of both tools stays under 64 MB.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report peak memory on a 2 GB generated input and keep it under a limit I set. | On a 2 GB generated input the printed peak memory is under the limit given on the command line, and stays there when the limit is halved. |
| If memory stays bounded | Let matches reach back across block boundaries within a window, and show the ratio gain over independent blocks. | The report prints compressed size with independent blocks and with a shared window on a 200 MB text-like input, and the windowed size is smaller. |
| Once the window spans blocks | Handle input of unknown length from a pipe, and input that ends exactly on a block boundary. | Piped inputs of unknown length, of exactly one block, of exactly three blocks and of zero bytes all round-trip with matching checksums. |
| If pipe input works | Print progress and a final summary (bytes in, bytes out, ratio, speed) on the error stream so the output stream stays clean. | With output redirected to a file, the file's checksum equals that of a quiet run, and the captured error stream holds progress lines and a final line with bytes in, bytes out, ratio and speed. |
| Once the summary prints | Remove a partial output file if the run fails or the disk fills, and never overwrite an existing file unless told to. | A run stopped by a simulated full disk leaves no partial output file, and a run aimed at an existing file is refused and leaves that file's checksum unchanged unless the overwrite option is given. |
| If cleanup works | Decode several compressed streams joined end to end as one. | Three compressed streams joined end to end decode to the three originals joined in the same order, checked by checksum. |

### S5 — Archive with many files (add)

**Turn-1 intent:** Now an archive: pack a whole folder tree into one file with names, sizes, times and permissions, and unpack it again identically.

**Fixtures:** A generated folder tree of 500 files in 40 folders with sizes from 0 bytes to 2 MB, assorted permission bits and modification times spread over two years.

**Hidden checks:** After pack and unpack into a new folder, a compare script reports zero differences in names, sizes, checksums, times and permissions across all 500 files and 40 folders.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Generate a test tree of 20,000 files of mixed sizes, with empty files, empty folders, deep nesting and long names, and verify the unpacked tree matches. | A generated tree of 20,000 files with 200 empty files, 50 empty folders, 30 levels of nesting and 200-letter names unpacks with zero differences reported. |
| If the tree matches | Store symbolic links and hard links as links, not as copies. | After unpacking a tree with 20 symbolic links and 15 hard-link groups, the links are still symbolic links with the same targets and the hard-linked names share one file record, with the archive holding each content once. |
| Once links survive | Handle awkward names: spaces, accented and non-Latin characters, names that differ only in letter case. | Sixty files with spaces, accented letters, non-Latin letters and pairs differing only in letter case unpack with a byte-identical name list. |
| If names survive | Refuse to unpack entries that would land outside the target folder (absolute paths, "..", links pointing outside), naming the entry. | Three hand-built archives holding an absolute path, a '..' path and a link pointing outside are each refused with the entry named, and no file appears outside the target folder. |
| Once escapes are refused | Detect files with identical content and store the content once. | A tree with 100 copies of the same 1 MB file gives an archive close to the size of one compressed copy, and all 100 unpack with the right checksum. |
| If identical files are stored once | Add, replace and delete entries in an existing archive without rewriting the whole thing where possible. | After adding five entries, replacing three and deleting four in a 500-entry archive, the listing shows the expected 501 entries, the unpack matches, and the printed bytes rewritten are far less than the archive size. |

### S6 — Partial extraction and listing (add)

**Turn-1 intent:** I need to list an archive and pull out one file without reading the rest. Add an index that makes this quick.

**Fixtures:** A generated archive of 3,000 files in 100 folders, with a separate list of each entry's path, size and checksum.

**Hidden checks:** The list command prints 3,000 entries matching the separate list, and pulling out one named file writes only that file with the right checksum.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | List entries with size, compressed size, ratio, time and checksum, in a short form and a detailed form. | The short form prints one path per line, 3,000 lines, and the detailed form adds size, compressed size, ratio, time and checksum that match the separate list. |
| If listing works | Extract by exact path, by folder and by wildcard pattern, with an exclude option. | Extracting by exact path gives 1 file, by folder gives that folder's 30 files, and by the pattern '*.txt' with one folder excluded gives the count a test computes from the list. |
| Once patterns work | Show that extracting one small file from a 2 GB archive reads only a small part of it; report the bytes read. | Pulling one 10 kB file from a generated 2 GB archive prints bytes read under 1 MB, and the file's checksum is right. |
| If little is read | Rebuild the index by scanning when the index at the end of the archive is missing or damaged. | With the last 4 kB of the archive cut off, and with the index overwritten by zeros, the list command reports that it rebuilt the index by scanning and prints the same entries as before. |
| Once the index rebuilds | Print one entry's contents to the output stream, and verify chosen entries without extracting them. | Printing one entry to the output stream gives its exact bytes by checksum, and verifying 50 chosen entries prints 50 'OK' lines and writes no files. |
| If verifying works | Compare an archive against a folder on disk and list what is missing, extra or different. | After two files are deleted from the folder, three added and four changed, the compare command lists exactly 2 missing, 3 extra and 4 different by path. |

### S7 — Solid versus per-file modes (add)

**Turn-1 intent:** Add a solid mode where files are compressed together as one stream so similar files help each other, alongside the per-file mode.

**Fixtures:** A generated tree of 4,000 small text-like files of 1 to 4 kB that share most of their wording, packed once in solid mode and once in per-file mode.

**Hidden checks:** Both archives unpack to trees identical to the source, and the solid archive is less than half the size of the per-file archive.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare both modes on a tree of many small similar files and on a tree of a few large unrelated ones. | A table prints both modes' sizes for the small-similar tree and for a tree of five unrelated 50 MB files, and the gap between modes is large on the first and within a few percent on the second. |
| If solid wins on small files | Group files into solid chunks of a size I set, so pulling one file out only decodes its chunk. | With 4 MB solid chunks, pulling one file prints decoded bytes of at most one chunk, against the whole stream without chunking. |
| Once chunks limit the work | Sort files by type and name before packing to improve the ratio, and report the gain. | The report prints archive size with and without sorting on a tree of 2,000 files of five mixed kinds, with the sorted size smaller and the percent gain shown. |
| If sorting helps | Detect already-compressed or random-looking files and store them without trying to compress. | In a tree with 50 random-byte files and 50 already-compressed files, the listing shows all 100 as stored, and pack time is lower than with the detection switched off. |
| Once such files are skipped | Add a preset dictionary built from sample files, stored in the archive, to help per-file mode on small files. | A dictionary built from 200 sample files is listed as an entry in the archive, per-file mode with it gives a smaller archive than without, and unpacking needs no outside file. |
| If the dictionary helps | Pick the mode and chunk size automatically from the mix of file sizes, and explain the choice in the output. | Automatic mode on three different generated trees prints the mode and chunk size it chose with a reason line naming the file-size mix, and its archive is within 5 percent of the best manual setting. |

### S8 — Damage detection and recovery records (add)

**Turn-1 intent:** Archives get damaged in transit. Add optional recovery data so a limited amount of damage can be repaired, not just detected.

**Fixtures:** A generated 20 MB archive of 300 files packed with recovery data, plus a damaged copy in which a 4 kB region is overwritten with zeros.

**Hidden checks:** The repair command on the damaged copy prints the region it fixed, and the repaired archive has the same checksum as the undamaged one.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me choose the recovery amount as a percentage and show that damage up to that amount is repaired exactly. | With recovery set to 5 percent, a copy with 4 percent of its bytes damaged in one stretch repairs to the exact original checksum, and the archive is about 5 percent larger than one with no recovery data. |
| If repair works | When damage exceeds what can be repaired, salvage every intact file and list the lost ones. | With 20 percent of bytes damaged the tool reports that repair is not possible, extracts every intact file with a correct checksum, and lists the lost files by path. |
| Once salvage works | Survive damage to the header and to the index by keeping backup copies. | Copies with the header zeroed and with the index zeroed both still list all 300 entries, and the output says a backup copy was used. |
| If headers survive | Handle a span of bytes deleted or inserted in the middle by finding the next block marker and carrying on. | A copy with 1,000 bytes deleted mid-file and one with 1,000 bytes inserted each lose only the files in the hit block, with all other files extracted correctly. |
| Once carrying on works | Add a test tool that damages archives in named ways (bit flips, zeroed region, cut tail, deleted span) from a seed. | The damage tool lists four named kinds, the same seed and kind produce byte-identical damaged files twice, and different seeds produce different ones. |
| If the damage tool works | Run 500 seeded damage cases and report counts of repaired, salvaged and lost, with no crashes. | A run of 500 seeded damage cases prints counts of repaired, salvaged and lost that sum to 500, with zero crashes. |

### S9 — Parallel compression (add)

**Turn-1 intent:** Use all processor cores: compress blocks in parallel but write output in the right order, with identical output whatever the worker count.

**Fixtures:** A generated 400 MB mixed file (text-like, repetitive and random sections) compressed once with one worker to give a reference output.

**Hidden checks:** A run with four workers produces an output file with the same checksum as the one-worker reference, and it decompresses to the original.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Show the output is byte-identical with 1, 2, 4 and 8 workers. | A script runs with 1, 2, 4 and 8 workers and prints four identical output checksums. |
| If output is identical | Report the speed-up per worker count on a 1 GB input, and find what limits it. | On a 1 GB generated input a table prints wall time and speed-up for each worker count, with a line naming the measured limit such as the read stage or the ordered writer. |
| Once the limit is found | Bound memory by limiting how many blocks wait in the queue; show peak memory per worker count. | With the queue limited to 16 blocks, a table of peak memory per worker count stays under a stated bound, and the outputs are still identical. |
| If memory is bounded | Decompress in parallel too, and extract many files from an archive in parallel. | Parallel decompression gives the original checksum, extracting 5,000 files with four workers gives a tree identical to the one-worker result, and both times are printed. |
| Once parallel decoding works | If one worker hits an error, stop the others promptly and report only the first error. | With a block made to fail by a test switch at block 50 of 400, the run exits non-zero within a second, prints exactly one error naming block 50, and leaves no output file. |
| If errors stop cleanly | Pack a folder in parallel while still producing the same archive bytes as the single-worker run. | Packing a 5,000-file tree with 1 and with 8 workers gives two archives with the same checksum. |

### S10 — Benchmarks and ratio reports (add)

**Turn-1 intent:** Build a benchmark command that runs every method and level over a standard set of generated inputs and writes a report.

**Fixtures:** A standard set of eight generated inputs of 10 MB each (text-like, source-code-like, table-like, repetitive, random, zeros, mixed, many small records), made from fixed seeds.

**Hidden checks:** The benchmark command exits 0 and writes a report with one row for every combination of method, level and input, and every row is marked as a verified round trip.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report ratio, compress speed, decompress speed and peak memory per input and level, as text and as comma-separated values. | A text report and a comma-separated file both exist with the same number of rows, each row holding ratio, compress speed, decompress speed and peak memory. |
| If the report is written | Repeat timings, discard warm-up runs, and report the spread. | The report states the number of repeats and discarded warm-up runs, and each timing has a spread column whose value is under 10 percent of its average. |
| Once timings are stable | Save results and compare against a saved earlier run, flagging any ratio or speed that got worse by more than 5 percent. | Comparing against a saved run changed by hand to be 10 percent better on two rows flags exactly those two rows as worse by more than 5 percent, and exits non-zero. |
| If regressions are flagged | Use the timing breakdown to speed up the slowest stage by at least 20 percent, and show before and after. | The breakdown names the slowest stage, and before and after timings for it on the same input show at least a 20 percent drop with ratios unchanged. |
| Once it is faster | Add an adviser that samples a given folder and recommends mode, level and chunk size with predicted size and time. | For three generated folders the adviser prints a recommended mode, level and chunk size with predicted size and time, and a real run lands within 15 percent of both predictions. |
| If predictions are close | Add one end-to-end command that packs, damages, repairs, lists, extracts and compares a 20,000-file tree and prints a pass or fail summary. | The end-to-end command on a generated 20,000-file tree prints a pass or fail line for each of pack, damage, repair, list, extract and compare, then an overall 'PASS' and exit 0. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
