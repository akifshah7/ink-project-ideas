# file-system-in-a-file — File system in a file

## Persona

Systems student who exercises each feature on realistic images with thousands of files and reports what the commands printed.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I am a systems student and I want to understand how a file system really works by building a complete small one that lives inside a single image file and is driven from the command line. The hard part is that every operation touches several structures at once, a crash halfway must never leave the image inconsistent, and the space accounting has to stay exact after hundreds of thousands of creates and deletes. The product needs an on-disk layout with block allocation, files and directories, reads, writes and truncation, links and renames, permissions and timestamps, a journal with crash replay, a checker that can repair damage, a defragmenter, snapshots, and stress tests with space reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Image layout and block allocator** (add) | Create a file-system image inside one ordinary file: a header block that describes the layout, a map of free blocks, and commands to format an image, allocate and free blocks, and print the layout. | The layout command prints the header fields, the free-map position and a free-block count; after the 500 commands the free count equals the starting count minus the blocks still held, and the image file size is exactly 64 MB. | A freshly formatted 64 MB image file with 4 kB blocks and a generated list of 500 allocate and free commands. | See S1 | None new |
| 2 | **Files and directories** (add) | Add directories and files by name: make a directory, create an empty file, list a directory and remove things, using full paths like /a/b/c. | Listing each directory prints exactly the names expected from the script, 150 files remain in total, and the removed names no longer appear anywhere. | A generated command script that makes 30 directories up to five levels deep, creates 200 empty files in them and removes 50 of those files. | See S2 | None new |
| 3 | **Read, write and truncate** (add) | Now file contents: write bytes at any position, read them back, and truncate. Start with small files, then large ones using lists of block pointers. | After all writes, reading each file back gives the same checksum as a plain in-memory copy that received the same writes, and truncating a file to 100 bytes makes its reported size 100. | Fifty generated files of seeded random bytes from 1 byte to 40 kB, plus a list of 300 writes at random positions inside them. | See S3 | None new |
| 4 | **Hard links and renames** (add) | Add hard links (two names for one file), symbolic links, and rename, including moving between directories. | Both names of each hard link show the same record number and the same content checksum, each symbolic link prints its target, and after the renames each old path is gone and each new path reads the same bytes. | A generated tree of 10 directories and 40 files with content, plus a script making 15 hard links, 10 symbolic links and 20 renames, five of them between directories. | See S4 | None new |
| 5 | **Permissions and timestamps** (add) | Add owner, group and permission bits to every file and directory, plus created, modified and changed times, with commands run as a chosen user. | A long listing shows owner, group, permission bits and three times for every entry, and each of the 100 scripted commands succeeds or is denied exactly as an expected-results file says. | A generated image with three users in two groups and 60 files and directories with assorted owners and permission bits, plus a script of 100 commands run as different users. | See S5 | None new |
| 6 | **Journal and crash replay** (add) | Protect against crashes: record each change in a journal first, then apply it. Add a test switch that "pulls the plug" after a chosen number of block writes so recovery can be tested. | The run stops after exactly 37 block writes with a 'power lost' message, and a dump of the journal area shows records written before the matching home blocks were changed. | A formatted 32 MB image and a generated script of 200 create, write and rename operations, run with the plug-pull switch set to stop after 37 block writes. | See S6 | None new |
| 7 | **Consistency checker and repair** (add) | Build a checker that walks the whole image and verifies that everything agrees: free maps, link counts, directory structure and block ownership. | The checker prints the counts of files, directories and used blocks it walked, reports zero problems and exits 0, and its used-block count equals the figure in the free map. | A generated healthy image with 2,000 files, 150 directories, 80 hard links and 30 MB of data. | See S7 | None new |
| 8 | **Fragmentation and defragmenter** (add) | After lots of creates, appends and deletes, files end up scattered. Measure fragmentation per file and for the whole image, then build a defragmenter. | The report prints the number of separate runs per file and a whole-image score, a file written in one go on a fresh image scores as one run, and after the defragmenter the image score is lower with all file checksums unchanged. | A generated image put through 5,000 mixed creates, appends and deletes on 300 files so that file blocks are scattered. | See S8 | None new |
| 9 | **Snapshots** (add) | I want to freeze the state of the file system at a moment and read it later while the live one keeps changing, without copying everything. | Reading all 1,000 files through the snapshot gives the checksums recorded before the changes, while the live system gives the new checksums and no longer lists the deleted files. | A generated image with 1,000 files totalling 100 MB, of which 200 files are changed or deleted after a snapshot is taken. | See S9 | None new |
| 10 | **Stress test and space reports** (add) | Build a stress tester that runs hundreds of thousands of random operations against the image and against a simple in-memory model, and stops at the first disagreement. | The run prints 300,000 operations compared with zero disagreements, and with a planted bug switched on it stops at the first mismatch and prints the operation number and both answers. | A seeded generated stream of 300,000 random operations (create, write, read, truncate, rename, link, remove) on a 256 MB image, run in step with a simple in-memory model. | See S10 | None new |

## Session plans

### S1 — Image layout and block allocator (add)

**Turn-1 intent:** Create a file-system image inside one ordinary file: a header block that describes the layout, a map of free blocks, and commands to format an image, allocate and free blocks, and print the layout.

**Fixtures:** A freshly formatted 64 MB image file with 4 kB blocks and a generated list of 500 allocate and free commands.

**Hidden checks:** The layout command prints the header fields, the free-map position and a free-block count; after the 500 commands the free count equals the starting count minus the blocks still held, and the image file size is exactly 64 MB.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me choose image size and block size at format time, and refuse sizes that cannot work, with the reason. | Formatting succeeds for four generated size pairs and the layout shows the chosen sizes, while a block size that is not a power of two and an image too small for its own bookkeeping are each refused with the reason. |
| If sizes are checked | Keep a second copy of the header and use it when the first is damaged; show it by overwriting the first. | After a script overwrites the first header block with zeros, the layout command still prints the same values as before and reports that the backup copy was used. |
| Once the backup header works | Allocate runs of neighbouring blocks when several are requested, and report how often a request had to be split. | A request for 64 blocks on a fresh image returns one run of neighbouring block numbers, and after a generated churn of 2,000 requests the tool prints how many had to be split. |
| If runs are allocated | Refuse freeing a block twice and freeing a block that belongs to the layout itself, naming the block. | Freeing block 900 twice fails the second time with a message naming block 900, freeing header block 0 fails naming block 0, and the free count is unchanged by both. |
| Once bad frees are refused | Add a table of file records with its own free map, and show records being allocated and freed. | The layout shows a record table with its own free map, and allocating 100 records then freeing 40 leaves the record free count lower by exactly 60. |
| If records allocate | Format a 4 GB image, allocate and free a million blocks in random order, report the time, and confirm the free count ends where it started. | On a 4 GB image a run of 1,000,000 random allocations and frees prints its time and an end free count equal to the start free count. |

### S2 — Files and directories (add)

**Turn-1 intent:** Add directories and files by name: make a directory, create an empty file, list a directory and remove things, using full paths like /a/b/c.

**Fixtures:** A generated command script that makes 30 directories up to five levels deep, creates 200 empty files in them and removes 50 of those files.

**Hidden checks:** Listing each directory prints exactly the names expected from the script, 150 files remain in total, and the removed names no longer appear anywhere.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Reject bad paths clearly: missing parent, a file used as a directory, a name that is too long, removing a directory that is not empty. | Four bad commands (missing parent, a file used as a directory, a 300-letter name, removing a directory that still has entries) each fail with a different message naming the path, and the image is unchanged. |
| If errors are clear | Let a directory grow past one block and hold 10,000 entries. | After 10,000 generated files are created in one directory, its listing prints 10,000 names and the directory's size is shown as more than one block. |
| Once big directories work | Make name lookup in a big directory fast with a hashed or sorted layout, and show timing before and after. | The time for 10,000 name lookups in that directory is printed before and after the layout change, and the second figure is at least five times smaller. |
| If lookup is fast | Reuse the space of removed entries so a directory with heavy churn does not grow forever. | After 20 rounds of creating and removing 5,000 entries in one directory, its block count is no larger than after the first round. |
| Once space is reused | Add a recursive listing and a recursive remove, and "." and ".." entries that stay right after a directory is moved. | A recursive listing of a 300-entry tree prints all 300 paths, a recursive remove returns the used-block count to its earlier value, and after a directory is moved its '..' entry resolves to the new parent. |
| If recursion works | Add a tree command that prints the whole hierarchy with sizes and a total that matches the used-block count. | The tree command prints every path with its size, and the printed total equals the used-block count from the layout command. |

### S3 — Read, write and truncate (add)

**Turn-1 intent:** Now file contents: write bytes at any position, read them back, and truncate. Start with small files, then large ones using lists of block pointers.

**Fixtures:** Fifty generated files of seeded random bytes from 1 byte to 40 kB, plus a list of 300 writes at random positions inside them.

**Hidden checks:** After all writes, reading each file back gives the same checksum as a plain in-memory copy that received the same writes, and truncating a file to 100 bytes makes its reported size 100.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support files far larger than the direct pointers allow, through one and two levels of pointer blocks; write and verify a 500 MB file of generated data. | A 500 MB file of seeded generated data is written and read back with a matching checksum, and the file's record shows both one-level and two-level pointer blocks in use. |
| If the large file verifies | Support holes: writing at a far position should use no blocks for the gap, and reading the gap gives zeros. | Writing one byte at position 1 GB in an empty file raises used blocks only by the data block and its pointer blocks, and reading 4,096 bytes from the gap returns all zeros. |
| Once holes work | Truncate to smaller and larger sizes, releasing exactly the right blocks; show used counts before and after. | A table prints used-block counts before and after truncating a 10 MB file to 1 MB, to 0 and up to 5 MB, and each change equals the number worked out from the block size. |
| If truncation accounts exactly | Handle a full image: a write that does not fit must fail cleanly with no blocks leaked. | On an 8 MB image a 20 MB write fails with a 'no space' message, and afterwards the used-block count equals the count before the write. |
| Once full-image writes fail cleanly | Add commands to copy a file in from the host and out again, and check the copies match byte for byte. | Ten generated host files copied in and then out again have the same checksums as the originals. |
| If copies match | Add a block cache so repeated reads and many small writes are fast; report the hit rate and the speed difference. | A run of 100,000 small writes and repeated reads prints the cache hit rate and the times with and without the cache, the cached run is faster, and file checksums are the same in both. |

### S4 — Hard links and renames (add)

**Turn-1 intent:** Add hard links (two names for one file), symbolic links, and rename, including moving between directories.

**Fixtures:** A generated tree of 10 directories and 40 files with content, plus a script making 15 hard links, 10 symbolic links and 20 renames, five of them between directories.

**Hidden checks:** Both names of each hard link show the same record number and the same content checksum, each symbolic link prints its target, and after the renames each old path is gone and each new path reads the same bytes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Track link counts so content is freed only when the last name goes; show the counts through a sequence of operations. | A printed table of link counts after each of 12 scripted steps matches the expected numbers, and the used-block count drops only at the step that removes the last name. |
| If counts hold | Make rename replace an existing target in one step, and refuse to replace a directory that is not empty. | Renaming onto an existing file leaves one name with the new content and frees the old content's blocks, while renaming onto a directory that still has entries is refused with a message. |
| Once replacing works | Refuse to move a directory into its own subtree. | Moving /a into /a/b/c fails with a message naming both paths, and a full listing before and after is identical. |
| If the subtree move is refused | Follow symbolic links during path lookup, with a limit that catches loops, and add a way to act on the link itself. | Reading through a chain of three symbolic links returns the final file's bytes, a two-link loop fails with a 'too many links' message, and the act-on-link option removes the link while its target stays. |
| Once loops are caught | Keep a file's data alive while it is still open even after its last name is removed, and free it at close. | With a file held open, removing its last name leaves the used-block count unchanged and reads still return its bytes; after the close the count drops by the file's blocks. |
| If open-but-removed files work | Add a command that lists every path leading to a given file record. | For a file with four hard links in three directories, the command prints exactly those four paths. |

### S5 — Permissions and timestamps (add)

**Turn-1 intent:** Add owner, group and permission bits to every file and directory, plus created, modified and changed times, with commands run as a chosen user.

**Fixtures:** A generated image with three users in two groups and 60 files and directories with assorted owners and permission bits, plus a script of 100 commands run as different users.

**Hidden checks:** A long listing shows owner, group, permission bits and three times for every entry, and each of the 100 scripted commands succeeds or is denied exactly as an expected-results file says.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Enforce read, write and search permission along every directory in a path, and explain which part of the path denied access. | Twenty path lookups through directories lacking search, read or write permission are each denied with a message naming the exact directory in the path that refused. |
| If denials are explained | Add change-owner and change-mode commands with the usual rules about who may run them. | Change-owner run as a non-owner fails and run as the administrator succeeds, change-mode run by the owner succeeds, and the listing reflects each change that went through. |
| Once those rules hold | Update the three timestamps on exactly the right operations and print a table of which operation touches which time. | The printed table of ten operations against three timestamps matches an expected table, and a test confirms each time moves only on the operations marked for it using a settable test clock. |
| If the timestamp table is right | Add the shared-directory rule (only the owner may remove their own files) and a default mask for new files. | In a shared directory user B's attempt to remove user A's file is denied while A's own removal works, and with the mask set to 027 a new file shows permission bits 640. |
| Once the mask works | Add per-user limits on blocks and file count, refusing writes over the limit with a clear message. | A user limited to 100 blocks and 10 files gets a 'limit reached' message on the write that would pass 100 blocks and on the eleventh file, and the usage shown stays within the limits. |
| If limits hold | Add small named attributes on files (set, get, list, remove) stored inside the image. | Setting five named attributes on a file, then listing, getting and removing two, prints the expected names and values, and they are still there after the image is closed and reopened. |

### S6 — Journal and crash replay (add)

**Turn-1 intent:** Protect against crashes: record each change in a journal first, then apply it. Add a test switch that "pulls the plug" after a chosen number of block writes so recovery can be tested.

**Fixtures:** A formatted 32 MB image and a generated script of 200 create, write and rename operations, run with the plug-pull switch set to stop after 37 block writes.

**Hidden checks:** The run stops after exactly 37 block writes with a 'power lost' message, and a dump of the journal area shows records written before the matching home blocks were changed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | On opening an image with an unfinished journal, replay the complete transactions, discard the incomplete ones, and say what was done. | Reopening the crashed image prints how many complete transactions were replayed and how many incomplete ones were discarded, and the listing afterwards matches the state after the last complete operation. |
| If replay works | Run every multi-step operation (create, rename, truncate, remove) with a crash after every possible write count and confirm the image is consistent after each replay. | The sweep prints one line per operation kind with the number of crash points tried, and every one of those replays ends with the consistency test passing. |
| Once the crash sweep is clean | Detect a torn or corrupted journal record by checksum and stop replay there. | After one byte in the fourth journal record is flipped, replay applies three transactions, stops with a checksum message naming record 4, and the image passes the consistency test. |
| If torn records are caught | Group several operations into one transaction for speed and report the writes saved. | Running 1,000 small operations alone and in groups of 50 prints the block writes for each, the grouped figure is lower, and the final listings are identical. |
| Once grouping works | Handle a full journal by writing changes home and clearing it, including a crash during that step. | With a journal of only 64 blocks, a run of 5,000 operations completes with clear-outs logged, and the crash sweep across one clear-out step leaves every image consistent. |
| If clearing is crash-safe | Offer two modes, journal everything or only the bookkeeping, and compare their speed and what each guarantees after a crash. | A comparison table prints operations per second for both modes, and a crash test shows file contents intact in the journal-everything mode and only structure guaranteed in the other, as the printed notes state. |

### S7 — Consistency checker and repair (add)

**Turn-1 intent:** Build a checker that walks the whole image and verifies that everything agrees: free maps, link counts, directory structure and block ownership.

**Fixtures:** A generated healthy image with 2,000 files, 150 directories, 80 hard links and 30 MB of data.

**Hidden checks:** The checker prints the counts of files, directories and used blocks it walked, reports zero problems and exits 0, and its used-block count equals the figure in the free map.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a tool that deliberately damages an image in a dozen named ways, and show the checker finding each one. | The damage tool lists 12 named damage kinds, and for each one applied to a fresh copy the checker reports a problem of the matching kind and exits non-zero. |
| If each damage kind is found | Repair what can be repaired: rebuild free maps, fix link counts, and put orphaned files into a lost-and-found directory. | After repair of images with a wiped free map, three wrong link counts and five orphaned files, a second check is clean and the lost-and-found directory lists five entries. |
| Once repairs work | Resolve a block claimed by two files by giving each its own copy, and report which files were affected. | For an image where two files claim the same block, repair gives each its own copy, prints both file paths, and a second check reports no shared blocks. |
| If shared blocks are resolved | Detect directory loops and directories with a wrong parent entry. | An image with a planted directory loop and one with a wrong '..' entry are each reported with the record numbers involved. |
| Once loops are caught | Add a report-only mode and a confirm-each-repair mode, a summary of problems by kind, and exit statuses that tell clean from fixed from unfixable. | Report-only mode leaves the image checksum unchanged, confirm mode applies only the repairs answered 'yes' from a scripted answer file, and exit statuses 0, 1 and 2 are seen for clean, fixed and unfixable images. |
| If the modes work | Check an image with 200,000 files and report time and memory; make it faster if it takes more than a minute. | Checking a generated image with 200,000 files prints time and peak memory, with the time under 60 seconds. |

### S8 — Fragmentation and defragmenter (add)

**Turn-1 intent:** After lots of creates, appends and deletes, files end up scattered. Measure fragmentation per file and for the whole image, then build a defragmenter.

**Fixtures:** A generated image put through 5,000 mixed creates, appends and deletes on 300 files so that file blocks are scattered.

**Hidden checks:** The report prints the number of separate runs per file and a whole-image score, a file written in one go on a fresh image scores as one run, and after the defragmenter the image score is lower with all file checksums unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a workload that ages an image realistically and show the fragmentation score rising. | The ageing workload prints the fragmentation score after each of ten rounds and the last value is higher than the first. |
| If the score rises | Defragment one file by moving its blocks into one run, safely under the journal. | After defragmenting one chosen file, its block list is a single run, its checksum is unchanged and the journal log shows the move was done as transactions. |
| Once one file moves safely | Defragment the whole image, also gathering free space together, and show before and after scores and a block-map summary. | The whole-image run prints before and after scores and a block-map summary in which the largest free run after is longer than before, and every file checksum is unchanged. |
| If the whole image improves | Survive a crash at any point during defragmentation; run the crash sweep over it. | The crash sweep over defragmentation prints the number of crash points tried, and after each replay the checker is clean and all file checksums match. |
| Once the sweep is clean | Change the allocator to keep a file's blocks near each other and near its directory, and show the aged score is lower than before. | The same ageing workload run with the old and the new allocator prints two scores, and the new allocator's score is lower. |
| If the allocator helps | Count the block jumps needed to read every file in order, before and after defragmenting, on an image with 50,000 files. | On a generated image with 50,000 files the tool prints the count of block jumps needed to read every file in order before and after defragmenting, and the second number is smaller. |

### S9 — Snapshots (add)

**Turn-1 intent:** I want to freeze the state of the file system at a moment and read it later while the live one keeps changing, without copying everything.

**Fixtures:** A generated image with 1,000 files totalling 100 MB, of which 200 files are changed or deleted after a snapshot is taken.

**Hidden checks:** Reading all 1,000 files through the snapshot gives the checksums recorded before the changes, while the live system gives the new checksums and no longer lists the deleted files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Share unchanged blocks between the snapshot and the live system and copy only on change; show used space after a snapshot and after modifying 1 percent of the data. | Used space printed right after the snapshot rises by only a few bookkeeping blocks, and after 1 percent of the data is modified it rises by about 1 MB rather than 100 MB. |
| If sharing holds | Keep several snapshots at once, list them with the space each one alone holds, and delete one, freeing only blocks nothing else uses. | With four snapshots, the list prints the space each alone holds, and deleting one lowers used blocks by exactly that figure while the other three still read back with the right checksums. |
| Once deletion frees correctly | Browse a snapshot read-only by name, and compare two snapshots, listing added, removed and changed files. | A write into a snapshot opened by name is refused, and comparing two snapshots lists the planted 20 added, 15 removed and 30 changed files and nothing else. |
| If comparison works | Roll the live system back to a chosen snapshot. | After rollback to the second snapshot, every live file's checksum equals the one recorded when that snapshot was taken. |
| Once rollback works | Teach the checker and the journal about shared blocks so neither reports false problems, and rerun the damage tests. | The checker reports zero problems on an image with three snapshots, and the 12 damage tests are each still found on that image. |
| If the checker is clean | Export the difference between two snapshots to a file and apply it to another image that holds the older one. | The exported difference file applied to a second image holding the older snapshot produces a tree whose file list and checksums equal the newer snapshot. |

### S10 — Stress test and space reports (add)

**Turn-1 intent:** Build a stress tester that runs hundreds of thousands of random operations against the image and against a simple in-memory model, and stops at the first disagreement.

**Fixtures:** A seeded generated stream of 300,000 random operations (create, write, read, truncate, rename, link, remove) on a 256 MB image, run in step with a simple in-memory model.

**Hidden checks:** The run prints 300,000 operations compared with zero disagreements, and with a planted bug switched on it stops at the first mismatch and prints the operation number and both answers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When a mismatch is found, shrink the operation list to the smallest sequence that still fails and save it as a replayable script. | With the planted bug on, the shrinker saves a script of fewer than 20 operations, and replaying that script reproduces the same mismatch. |
| If shrinking works | Mix random crashes with replay, and checker runs, into the stress. | A run of 50,000 operations with 200 random crashes and a checker run after each replay prints 200 clean checks and zero disagreements with the model. |
| Once crashes are mixed in | Add a space report: usage by directory, largest files, bookkeeping overhead, space held by snapshots, and lengths of free runs. | The space report prints usage per directory, the ten largest files, bookkeeping blocks, snapshot-held blocks and a table of free-run lengths, and the largest file listed matches the one a test finds. |
| If the report prints | Make the numbers reconcile exactly: used plus free equals total, with every block category explained. | The report ends with a line where the block counts of every category add up to the image's total block count exactly, and a test asserts that on three different images. |
| Once the numbers reconcile | Run a fill-to-full, delete-half, fill-again cycle ten times and prove no blocks or records leak. | After ten fill, delete-half, fill-again cycles the printed free block and free record counts at the end of each cycle are identical. |
| If nothing leaks | Report operations per second for a set of standard workloads and save the results so later runs can be compared against them. | The benchmark prints operations per second for five named workloads, writes them to a results file, and a second run prints the percent change against the saved figures. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
