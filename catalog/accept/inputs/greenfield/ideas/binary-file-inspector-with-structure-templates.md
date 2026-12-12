# binary-file-inspector-with-structure-templates — Binary file inspector with structure templates

## Persona

File-format engineer who tries each feature on generated sample files with known contents and reports the offsets, values and messages the tool printed.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I work on file formats and I need a terminal tool that shows me the raw bytes of a file and decodes them according to a layout I describe in a small template language. Binary formats are awkward: byte order changes between fields, lengths and offsets point elsewhere in the file, arrays are sized by earlier fields, checksums cover odd ranges, and files can be far bigger than memory. The product needs a paged hex view driven by typed commands, editing with undo, searching, the template language with nested structures and computed fields, structural comparison of two files, large-file handling, a library of templates with validation, and annotated reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Paged hex view and navigation** (add) | I want to open any file and print a page of it as offset, hex bytes and readable characters, and move around with typed commands: next page, previous page, go to an offset. Commands should also be readable from a script file so a session can be repeated. | Running the script prints pages whose offset column, hex bytes and character column match the known byte pattern at each visited offset, and a second run gives byte-identical output. | A generated binary file of 10,000 bytes where each byte equals its offset modulo 251, plus a script file of 12 navigation commands. | See S1 | None new |
| 2 | **Editing with undo** (add) | I need to change bytes: overwrite at an offset with hex values or text, with nothing written to disk until I give a save command. | After the overwrites the printed pages show the new bytes while the file's checksum on disk is unchanged, and after the save command the file on disk differs from the original only at the 10 edited places. | A generated binary file of 4,096 bytes with a saved checksum, plus a script of 10 overwrites using hex values and text at known offsets. | See S2 | None new |
| 3 | **Search for bytes and text** (add) | Add search: find a sequence of hex bytes or a text string from the current place, forwards or backwards, and list all occurrences with offsets. | The list-all search prints exactly the 40 planted offsets for the byte sequence and the 25 for the word, and forward and backward find from a chosen place land on the nearest planted offsets. | A generated file of 1 megabyte of random bytes with a 6-byte sequence planted at 40 known offsets and a text word planted at 25 known offsets. | See S3 | None new |
| 4 | **Template language for fields** (add) | Now the main feature. Design a small template language where I describe a file's layout as a list of named fields with kinds, such as unsigned 16-bit, fixed-length text and raw bytes, and a command that applies a template to a file and prints each field's offset, size and value. | Applying the template prints one line per field with its name, offset, size and value, and all six equal what the generator wrote. | A generated binary file of 64 bytes holding six fields of known values, namely two unsigned 16-bit numbers, a 32-bit number, a 12-character text and 16 raw bytes, with a matching template file. | See S4 | None new |
| 5 | **Nested structures and arrays** (add) | Real formats nest. Let a template define structures that contain other structures, arrays whose length comes from an earlier field, and text that ends at a zero byte. | The template with nested structures decodes 50 records, every name stops at its zero byte, and all values equal the side file. | A generated binary file with a header, a count field of 50, an array of 50 records each holding an inner structure and a zero-ended name, with every value recorded in a side file. | See S5 | None new |
| 6 | **Checksums and computed fields** (add) | Formats carry checksums and sizes that must agree with the data. Let a template declare that a field should equal a checksum over a range, or an expression of other fields, and report whether the file agrees. | The check output reports agree for the 15 correct files and disagree for the 5 others, naming the checksum or size field at fault in each. | A generated set of 20 binary files with a header, a payload, a size field and a checksum field, 15 correct and 5 with a wrong checksum or size. | See S6 | None new |
| 7 | **Compare two files by structure** (add) | Comparing two versions of a file byte by byte is noisy. Compare them through the template: tell me which fields differ, with both values, not just which offsets. | The compare command lists exactly 8 differing fields by path with the value from each file, and comparing a file with itself reports no differences. | A generated pair of binary files sharing one template, each with 200 records, where the second has 8 fields changed at known places. | See S7 | None new |
| 8 | **Large-file handling** (add) | Everything must work on files much bigger than memory. Generate a 4 gigabyte sample and make opening, paging, going to an offset, searching and applying a template work without loading the whole file. | Opening, printing a page, going to an offset near the end, finding all 20 markers and decoding a record by template all give correct results, with printed peak memory a tiny part of the file size. | A generated file of 4 gigabytes made of fixed-size records with a counter in each, a marker sequence planted at 20 known offsets and a matching template. | See S8 | None new |
| 9 | **Template library and validation** (add) | I want a library of templates for made-up but realistic formats, namely an image container, an archive, a sound container, a database page file and a telemetry stream, each with a generator for sample files, and automatic template choice from a file's opening bytes. | For all 50 sample files the tool picks the right template from the opening bytes, prints its name, and decodes values equal to the side files. | Five generators that each write 10 sample files of a made-up format, an image container, an archive, a sound container, a database page file and a telemetry stream, with each file's values in a side file. | See S9 | None new |
| 10 | **Annotated export reports** (add) | Finally I need to hand results to colleagues. Export an annotated report of a file: the hex dump with each field's name, value and meaning alongside the bytes it covers, as a plain text file. | The exported text file contains the hex of all 2,000 bytes, and beside each field's bytes the field name, value and meaning, with 60 annotations in offset order. | A generated sample of one library format about 2,000 bytes long with 60 fields, and a short file giving the meaning of each field. | See S10 | None new |

## Session plans

### S1 — Paged hex view and navigation (add)

**Turn-1 intent:** I want to open any file and print a page of it as offset, hex bytes and readable characters, and move around with typed commands: next page, previous page, go to an offset. Commands should also be readable from a script file so a session can be repeated.

**Fixtures:** A generated binary file of 10,000 bytes where each byte equals its offset modulo 251, plus a script file of 12 navigation commands.

**Hidden checks:** Running the script prints pages whose offset column, hex bytes and character column match the known byte pattern at each visited offset, and a second run gives byte-identical output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me set bytes per row and grouping, show offsets in hex or decimal, and go to offsets given in hex, decimal, relative to the current place, or counted back from the end. | Tests show rows of 8 and 32 bytes with grouping print as set, offsets print in hex or decimal, and the four ways of giving an offset all land on the expected place. |
| If navigation works | Add an inspect command that shows the bytes at the current place read as every basic kind: signed and unsigned whole numbers of 1, 2, 4 and 8 bytes in both byte orders, decimals, and text. | The inspect output at a place holding known bytes lists every whole-number size in both byte orders, the decimal kinds and text, each equal to values worked out in the test. |
| If I go past the end of the file or open an empty or missing file | Say so plainly and stay in a sensible place. | Going past the end, opening an empty file and opening a missing file each print a plain message, and the current offset stays inside the file. |
| Once the inspect command works | Add named bookmarks and a history of visited places with back and forward commands, saved in a side file that is loaded when the same file is opened again. | After setting three bookmarks and visiting five places, back and forward return the expected offsets, and reopening the file loads the same bookmarks from the side file. |
| If the side file reopens | Add a selection given as a start and a length or end, and commands that report its size and write it out to a new file. | A selection given as start and length and as start and end reports the same size, and the written file equals those bytes of the original. |
| If selections can be saved | Add a statistics command for the file or a selection: counts of each byte value, share of printable text, and a randomness measure per block to spot compressed or encrypted regions. | On a generated file that is half text and half random bytes, the byte counts sum to the size, the printable share is about half, and the per-block randomness measure is clearly higher for the random half. |

### S2 — Editing with undo (add)

**Turn-1 intent:** I need to change bytes: overwrite at an offset with hex values or text, with nothing written to disk until I give a save command.

**Fixtures:** A generated binary file of 4,096 bytes with a saved checksum, plus a script of 10 overwrites using hex values and text at known offsets.

**Hidden checks:** After the overwrites the printed pages show the new bytes while the file's checksum on disk is unchanged, and after the save command the file on disk differs from the original only at the 10 edited places.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add insert and delete so the file can grow or shrink, without rewriting the whole file in memory for every edit. | After inserting 100 bytes and deleting 40, the saved file is 60 bytes longer with bytes after the edits shifted as expected, and a test of 10,000 small inserts on a large file finishes in a short printed time. |
| If insert and delete work | Add unlimited undo and redo, and a command that lists pending changes with offsets and old and new bytes. | After 20 mixed edits, 20 undos give a buffer equal to the original and 20 redos restore the edited state, and the pending list shows offset, old and new bytes for each. |
| If changes are listed | Mark changed bytes in the printed page, and add fill a range with a repeating value, and typed writes such as a 4-byte number in a chosen byte order. | The printed page carries a mark on each changed byte, a fill writes the repeating value across the range, and a typed 4-byte write stores the bytes in the chosen order. |
| Once editing is solid | Save safely: write to a temporary file and swap it in, keep a backup on request, and refuse if the file changed on disk since it was opened. | No temporary file remains after a save, the backup option leaves a copy equal to the old content, and a save is refused when the file was changed on disk after opening. |
| If saving is safe | Export pending changes as a patch file and apply a patch file to another copy, checking the old bytes match first. | A patch exported from pending changes applies to a fresh copy to give the same result, and is refused on a copy whose old bytes do not match. |
| If the file is read-only or the disk is full during save | Report the reason and leave the original file and my pending changes intact. | Saving to a read-only file or a simulated full disk prints the reason, the original keeps its checksum, and the pending list is unchanged. |

### S3 — Search for bytes and text (add)

**Turn-1 intent:** Add search: find a sequence of hex bytes or a text string from the current place, forwards or backwards, and list all occurrences with offsets.

**Fixtures:** A generated file of 1 megabyte of random bytes with a 6-byte sequence planted at 40 known offsets and a text word planted at 25 known offsets.

**Hidden checks:** The list-all search prints exactly the 40 planted offsets for the byte sequence and the 25 for the word, and forward and backward find from a chosen place land on the nearest planted offsets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Allow wildcard positions and half-byte masks in hex searches, and text searches in single-byte, two-byte and variable-width encodings, with or without case sensitivity. | Tests show wildcard and half-byte mask searches find planted variants, and text searches find the word stored in single-byte, two-byte and variable-width form, with case-insensitive search finding mixed-case copies. |
| If searches work | Search for a number by value: give 1000 as a 4-byte little-end-first whole number, or 3.5 as a decimal, and find where it is stored; optionally try all sizes and both byte orders. | A search for 1000 as a 4-byte little-end-first number and for 3.5 as a decimal finds the planted offsets, and the try-all option reports each hit's size and byte order. |
| If a 500 megabyte file is slow to search | Use a skip-ahead search method, read in chunks with matches across chunk edges handled, and report megabytes per second. | On a generated 500 megabyte file with matches planted across chunk edges, all planted offsets are found and a megabytes-per-second figure is printed. |
| Once search is fast | Add a command that lists runs of readable text of at least N characters with offsets, in the supported encodings. | The text-runs command lists the 30 planted runs of at least N characters with their offsets and encodings, and no shorter run. |
| If text runs are listed | Add replace for same-length and different-length replacements, going through the undo system, with a preview count first. | The replace preview prints the count, same-length and different-length replaces give the expected file, and one undo restores the previous bytes. |
| If replace works | Recognise a few dozen well-known file kinds by their opening bytes, described generically in a table you write, and scan for such signatures embedded anywhere in a file. | For generated files starting with each signature in the table the kind is named, and the embedded scan finds 12 signatures planted inside a larger file at their offsets. |

### S4 — Template language for fields (add)

**Turn-1 intent:** Now the main feature. Design a small template language where I describe a file's layout as a list of named fields with kinds, such as unsigned 16-bit, fixed-length text and raw bytes, and a command that applies a template to a file and prints each field's offset, size and value.

**Fixtures:** A generated binary file of 64 bytes holding six fields of known values, namely two unsigned 16-bit numbers, a 32-bit number, a 12-character text and 16 raw bytes, with a matching template file.

**Hidden checks:** Applying the template prints one line per field with its name, offset, size and value, and all six equal what the generator wrote.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make a sample binary file with a header of a dozen fields and a matching template, and check every decoded value against what the generator wrote. | For the generated sample with a dozen header fields, a test compares every decoded value with the generator's record and finds no difference. |
| If fields decode | Add byte order settings for the whole template and per field, bit fields within a byte or word, and named value lists so a number prints as its name. | Tests show a whole-template byte order and a per-field override decode the same bytes differently as expected, bit fields return the right bits, and a value list prints the name for a number. |
| If a template has a mistake | Report the line and column with a plain reason, such as unknown kind, duplicate field name or missing size. | Three broken templates, with an unknown kind, a duplicate field name and a missing size, each print the line, column and a plain reason. |
| Once byte order and bit fields work | Add display choices per field: hex, decimal, binary, a time counted from a chosen starting date, and flags printed as the set bit names. | One field shown as hex, decimal and binary prints three matching forms, a time field prints the right date from the chosen start date, and a flags field prints the names of its set bits. |
| If the file is shorter than the template needs | Decode what is there, mark the cut-off field and say how many bytes were missing. | On a file cut 10 bytes short, the earlier fields decode, the cut-off field is marked, and the message says 10 bytes were missing. |
| If display choices work | Tie the template to the hex view: show which field any offset belongs to, jump to a field by name, and edit a field by value with the right size and byte order. | The which-field command names the field for an offset, go-to-field moves to its offset, and an edit by value writes bytes of the right size and order that decode back to the new value. |

### S5 — Nested structures and arrays (add)

**Turn-1 intent:** Real formats nest. Let a template define structures that contain other structures, arrays whose length comes from an earlier field, and text that ends at a zero byte.

**Fixtures:** A generated binary file with a header, a count field of 50, an array of 50 records each holding an inner structure and a zero-ended name, with every value recorded in a side file.

**Hidden checks:** The template with nested structures decodes 50 records, every name stops at its zero byte, and all values equal the side file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add conditions: a field or block that is only present when an earlier field has a certain value, and a choice between several structures by a type code. | On a generated file with records of three type codes and an optional block, the decoded structure kind follows each type code and the optional block appears only when its flag field is set. |
| If conditional fields work | Add fields found by following an offset stored elsewhere, relative to the file start or to the enclosing structure, and returning afterwards. | Fields reached through stored offsets, counted from the file start and from the enclosing structure, decode to the known values and the fields after them still decode in place. |
| If offsets are followed | Add arrays that run until an end marker or the end of the enclosing block, and length-prefixed blocks that limit how far their contents may read. | An array running to an end marker and one running to the end of its block return the generated item counts, and a read past a length-prefixed block's limit is reported. |
| If a count or offset in the file is nonsense | Stop with a clear message naming the field, its value and the limit instead of reading wildly or running out of memory; add a setting for the largest array allowed. | A file with a count of four billion or an offset past the end stops with a message naming the field, its value and the limit, and the largest-array setting changes that limit. |
| Once bounds are enforced | Print the decoded result as an indented tree with a depth limit, collapse long arrays to the first and last few items, and let me address any item by a path such as records[17].name. | The tree prints with indentation up to the depth limit, a long array shows its first and last few items with a count between, and the path records[17].name returns that one value. |
| If paths work | Build a realistic container sample: a chunked file with a directory of a thousand entries pointing at variable-size records, and a template that decodes all of it. | The template decodes the chunked container with a directory of 1,000 entries, and all 1,000 variable-size records match the generator's side file. |

### S6 — Checksums and computed fields (add)

**Turn-1 intent:** Formats carry checksums and sizes that must agree with the data. Let a template declare that a field should equal a checksum over a range, or an expression of other fields, and report whether the file agrees.

**Fixtures:** A generated set of 20 binary files with a header, a payload, a size field and a checksum field, 15 correct and 5 with a wrong checksum or size.

**Hidden checks:** The check output reports agree for the 15 correct files and disagree for the 5 others, naming the checksum or size field at fault in each.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Include the usual families, written by you: simple sum, exclusive-or, two cyclic check sizes with settable parameters, and a two-running-sums kind, each tested against known answers. | Each checksum family, sum, exclusive-or, two cyclic check sizes and the two-running-sums kind, passes tests against known answers stored for fixed inputs. |
| If checksums are verified | Let the covered range be given by field names, with the checksum field itself treated as zero or skipped as the format demands. | A template giving the range by field names verifies generated files under both rules, checksum field treated as zero and checksum field skipped. |
| If the range rules work | Add an expression language for computed values and checks: arithmetic, comparisons, bit operations, sizes and offsets of fields, and sums over arrays. | Tests show expressions with arithmetic, comparisons, bit operations, field sizes and offsets, and sums over arrays give the expected values on a generated file. |
| Once expressions work | Add a fix command that recomputes every checksum and dependent size after an edit and writes them through the undo system. | After editing a payload byte the check fails, the fix command makes every check pass again, and one undo step brings the old checksum bytes back. |
| If a check fails | Show expected and found values, the range covered, and the fields involved, and carry on decoding the rest. | A failed check prints expected and found values, the covered range and the fields involved, and the fields after it are still decoded. |
| If the fix command works | Add local variables and small reusable functions to templates, and use them for a format where the checksum method depends on a version field. | A template using a local variable and a reusable function verifies generated files of two versions, each with a different checksum method chosen by the version field. |

### S7 — Compare two files by structure (add)

**Turn-1 intent:** Comparing two versions of a file byte by byte is noisy. Compare them through the template: tell me which fields differ, with both values, not just which offsets.

**Fixtures:** A generated pair of binary files sharing one template, each with 200 records, where the second has 8 fields changed at known places.

**Hidden checks:** The compare command lists exactly 8 differing fields by path with the value from each file, and comparing a file with itself reports no differences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a plain byte comparison too, that copes with inserted and deleted bytes rather than reporting everything after as different. | The byte comparison on a copy with 10 bytes inserted near the start reports one insertion and no flood of later differences. |
| If field comparison works | Match array items by a key field instead of position, so one added record is reported as one addition. | With matching by key field, a copy with one record added in the middle reports one addition and no changed records. |
| If records are matched by key | Let the template mark fields to ignore in comparisons, such as timestamps and checksums, and show a summary count by structure kind. | With timestamp and checksum fields marked to ignore, those planted differences disappear from the output, and the summary prints a count per structure kind. |
| If the two files need different templates or versions | Compare the fields they share by name and list those only one has. | Comparing files of two template versions lists differences for shared field names and a separate list of fields only one has. |
| Once summaries work | Compare three files, an original and two variants, and report fields changed by both in different ways. | A three-file comparison reports the 3 planted fields that both variants changed in different ways, with all three values. |
| If comparing files with a hundred thousand records is slow | Measure and speed it up, and write the differences to a file that can be reloaded and filtered by path. | A printed timing for files of 100,000 records is lower after the change, and the saved difference file reloads and filters by path to the expected count. |

### S8 — Large-file handling (add)

**Turn-1 intent:** Everything must work on files much bigger than memory. Generate a 4 gigabyte sample and make opening, paging, going to an offset, searching and applying a template work without loading the whole file.

**Fixtures:** A generated file of 4 gigabytes made of fixed-size records with a counter in each, a marker sequence planted at 20 known offsets and a matching template.

**Hidden checks:** Opening, printing a page, going to an offset near the end, finding all 20 markers and decoding a record by template all give correct results, with printed peak memory a tiny part of the file size.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report peak memory for each operation and add a test that fails if a ceiling is passed. | A report prints peak memory per operation, and the memory test fails when the ceiling is set below real use and passes otherwise. |
| If memory stays bounded | Decode templates lazily: only the parts of the tree I ask for, so a path into the millionth record does not decode the rest when record sizes are fixed or indexed. | A path into the millionth record returns its known counter value in a short printed time, and a decode counter shows the other records were not decoded. |
| If lazy decoding works | Make edits on huge files cheap: inserts and deletes recorded as an overlay, and saving that rewrites only what must move, with progress reported. | An insert and a delete on the huge file are recorded in a short printed time, the save prints progress lines, and the saved file has the expected size and bytes around the edits. |
| If saving a huge file is interrupted | Leave the original intact and recoverable, and let pending edits be stored in a journal that survives closing and reopening. | After a killed save the original has its checksum unchanged, and reopening loads the pending edits from the journal. |
| Once the journal reopens | Handle offsets and sizes beyond 4 gigabytes correctly everywhere, including templates, bookmarks, patches and comparisons, with a sparse generated file beyond that size as the test. | On a sparse generated file larger than 4 gigabytes, a template field, a bookmark, a patch and a comparison placed past that point all report and use the correct offsets. |
| If a full-file search or checksum takes long | Use several cores where the work allows, and report speed before and after. | A printed before and after speed for full-file search and checksum shows a gain on several cores with the same results. |

### S9 — Template library and validation (add)

**Turn-1 intent:** I want a library of templates for made-up but realistic formats, namely an image container, an archive, a sound container, a database page file and a telemetry stream, each with a generator for sample files, and automatic template choice from a file's opening bytes.

**Fixtures:** Five generators that each write 10 sample files of a made-up format, an image container, an archive, a sound container, a database page file and a telemetry stream, with each file's values in a side file.

**Hidden checks:** For all 50 sample files the tool picks the right template from the opening bytes, prints its name, and decodes values equal to the side files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let templates include other templates and share common definitions, with a search path and clear errors for missing or circular includes. | Templates sharing a common definitions file through includes decode the samples as before, and a missing include and a circular include each print an error naming the files. |
| If includes work | Add a validation command that checks a file against its template's rules, such as allowed values, ranges, checksums and sizes that add up, and lists every violation with path and offset. | The validation command lists no violations for the 50 sound samples and one violation with path and offset for each of 12 planted faults. |
| If validation reports violations | Give each rule a severity and a message written in the template, and return an exit status suited to scripts; validate a folder of several hundred files with a summary table. | A folder run over 300 generated files prints a summary table by severity, shows each template-written message, and exits with a status that reflects the worst severity found. |
| Once folder validation works | Add a coverage report: which bytes of the file no field accounted for, and which were claimed by two fields. | The coverage report on a sample with 40 planted spare bytes and one overlapping field lists those byte ranges as unaccounted and claimed twice. |
| If coverage is reported | Build a damage tester that makes hundreds of slightly broken copies of each sample and confirms the tool never crashes or hangs and always reports a violation or a clean decode. | The damage tester prints the number of broken copies made per sample, several hundred, with zero crashes, zero time-outs and each copy ending in a violation or a clean decode. |
| If the damage tester finds a crash or hang | Fix it and keep the offending file as a permanent test. | The offending file is stored with the tests and now decodes or reports a violation within the time limit. |

### S10 — Annotated export reports (add)

**Turn-1 intent:** Finally I need to hand results to colleagues. Export an annotated report of a file: the hex dump with each field's name, value and meaning alongside the bytes it covers, as a plain text file.

**Fixtures:** A generated sample of one library format about 2,000 bytes long with 60 fields, and a short file giving the meaning of each field.

**Hidden checks:** The exported text file contains the hex of all 2,000 bytes, and beside each field's bytes the field name, value and meaning, with 60 annotations in offset order.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Export the decoded tree as structured data in two common text formats, written by your own code, and as a table with one row per field. | The two structured exports parse back with test readers to the same tree, and the table export has one row per field with a row count equal to the field count. |
| If the structured export works | Rebuild a binary file from an exported tree and the template, and confirm it is byte-for-byte identical to the original for all five library formats. | A file rebuilt from the exported tree and the template is byte-for-byte equal to the original for a sample of each of the five library formats. |
| If rebuilding round-trips | Let me edit values in the exported text and rebuild, with sizes, offsets and checksums recalculated. | After changing a name's length in the exported text, the rebuilt file passes validation and its size, offset and checksum fields hold the recalculated values. |
| Once edited rebuilds validate | Generate a written format description from a template: a table of fields, sizes, kinds, allowed values and rules for each structure. | The generated format description holds one table per structure listing each field's size, kind, allowed values and rules, with field counts matching the template. |
| If reports on big files are huge | Limit reports by path, depth or offset range, and summarise long arrays with counts and value ranges. | Reports limited by path, by depth and by offset range hold only the chosen parts, and a long array is summarised by its count and value range. |
| If the report options work | Add a batch mode that validates, summarises and reports on a whole folder into an output folder with an index file, and time it on a thousand generated files. | The batch run on 1,000 generated files writes one report per file and an index file with 1,000 entries, and prints the total time. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
