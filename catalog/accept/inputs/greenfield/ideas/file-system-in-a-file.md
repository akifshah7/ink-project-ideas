# file-system-in-a-file — File system in a file

## Persona

Systems student who asks for each feature to be exercised on realistic images with thousands of files and goes by what the replies say the commands printed.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project that builds one C executable, plus a CTest smoke test. The command is called imgfs, and its first smoke check formats a 1 MB image in a temporary folder and prints its block size and free-block count. Use only the C standard library, with no network access; the image is an ordinary file read and written through the standard file functions. Generated images, host files and command scripts go under scratch/, which is not kept in the repository.

## Product thinking

I am a systems student and I want to understand how a file system really works by building a complete small one that lives inside a single image file and is driven from the command line. The hard part is that every operation touches several structures at once, a crash halfway must never leave the image inconsistent, and the space accounting has to stay exact after hundreds of thousands of creates and deletes. The product needs an on-disk layout with block allocation, files and directories, reads, writes and truncation, links and renames, permissions and timestamps, a journal with crash replay, a checker that can repair damage, a defragmenter, snapshots, and stress tests with space reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Image layout and block allocator** (add) | I'm writing a small but complete file system in C called imgfs. It lives inside a single image file and is driven from the command line. To begin, create a file-system image inside one ordinary file: a header block that describes the layout, a map of free blocks, and commands to format an image, allocate and free blocks, and print the layout. | The layout command prints the header fields, the free-map position and a free-block count; after the 500 commands the free count equals the starting count minus the blocks still held, and the image file size is exactly 64 MB. | A freshly formatted 64 MB image file with 4 kB blocks and a generated list of 500 allocate and free commands. | See S1 | None new |
| 2 | **Files, directories, reads, writes and truncation** (add) | Add directories and files by name: make a directory, create an empty file, list a directory and remove things, using full paths like /a/b/c. | Listing each directory prints exactly the names expected from the script, 150 files remain in total, and the removed names no longer appear anywhere. | A generated command script that makes 30 directories up to five levels deep, creates 200 empty files in them and removes 50 of those files. | See S2 | None new |
| 3 | **Links, renames, permissions and timestamps** (add) | Add hard links (two names for one file), symbolic links, and rename, including moving between directories. | Both names of each hard link show the same record number and the same content checksum, each symbolic link prints its target, and after the renames each old path is gone and each new path reads the same bytes. | A generated tree of 10 directories and 40 files with content, plus a script making 15 hard links, 10 symbolic links and 20 renames, five of them between directories. | See S3 | None new |
| 4 | **One block layer, one path walker, one way to fail** (refactor) | The code has grown command by command: blocks are read and written straight from many places, paths are walked in several slightly different ways, and each command reports errors in its own style. Before I ask for crash protection, tidy this up: every block read and write goes through one small block layer, every path is looked up by one path walker, and permissions are checked in one place. Nothing a command prints or leaves in the image may change. Bring the notes on how the program is organised up to date. | The whole test suite passes, the 40 scripts give byte-identical output and identical image checksums before and after, a search shows the image file is read and written only inside the block layer, and the notes describe the layers. | Forty command scripts kept from the earlier sessions, each with its printed output and the checksum of the image it leaves behind, recorded before the tidy-up. | See S4 | None new |
| 5 | **Journal and crash replay** (add) | Protect against crashes: record each change in a journal first, then apply it. Add a test switch that "pulls the plug" after a chosen number of block writes so recovery can be tested. | The run stops after exactly 37 block writes with a 'power lost' message, and a dump of the journal area shows records written before the matching home blocks were changed. | A formatted 32 MB image and a generated script of 200 create, write and rename operations, run with the plug-pull switch set to stop after 37 block writes. | See S5 | None new |
| 6 | **Consistency checker and repair** (add) | Build a checker that walks the whole image and verifies that everything agrees: free maps, link counts, directory structure and block ownership. | The checker prints the counts of files, directories and used blocks it walked, reports zero problems and exits 0, and its used-block count equals the figure in the free map. | A generated healthy image with 2,000 files, 150 directories, 80 hard links and 30 MB of data. | See S6 | None new |
| 7 | **Stress hunt against an independent model** (reliability) | Now go looking for faults yourself. Build a stress tester that runs hundreds of thousands of random operations against the image and, in step, against a simple in-memory model of the same file system, and stops at the first disagreement. Fix whatever it turns up, each with a test that would have caught it, and tell me what you found. | The run ends with 300,000 operations compared and zero disagreements, the reply lists each fault the stress turned up on the way with its fix and its new test, and with a deliberately planted bug behind a test switch the run stops at the first mismatch and prints the operation number and both answers. | A seeded generated stream of 300,000 random operations (create, write, read, truncate, rename, link, remove) on a 256 MB image, run in step with a simple in-memory model. | See S7 | None new |
| 8 | **Fragmentation and defragmenter** (add) | After lots of creates, appends and deletes, files end up scattered. Measure fragmentation per file and for the whole image, then build a defragmenter. | The report prints the number of separate runs per file and a whole-image score, a file written in one go on a fresh image scores as one run, and after the defragmenter the image score is lower with all file checksums unchanged. | A generated image put through 5,000 mixed creates, appends and deletes on 300 files so that file blocks are scattered. | See S8 | None new |
| 9 | **Snapshots** (add) | I want to freeze the state of the file system at a moment and read it later while the live one keeps changing, without copying everything. | Reading all 1,000 files through the snapshot gives the checksums recorded before the changes, while the live system gives the new checksums and no longer lists the deleted files. | A generated image with 1,000 files totalling 100 MB, of which 200 files are changed or deleted after a snapshot is taken. | See S9 | None new |
| 10 | **Speed pass on large images** (optimise) | Last, a speed pass. On a 4 GB image, measure four things: creating 200,000 files across 2,000 directories, 10,000 name lookups in a directory of 10,000 entries, 100,000 small writes with repeated reads, and reading a 500 MB file. Tell me where the time goes (I expect host reads and writes per operation to matter most), make it faster, and show before and after numbers. Every file checksum and the checker's verdict must stay the same. | The reply gives time and host block reads and writes for each workload before and after, at least two of the four workloads are at least three times faster, all file checksums equal the saved ones and the checker is clean. | A generated 4 GB image and four seeded workloads (200,000 creates, 10,000 lookups in a 10,000-entry directory, 100,000 small writes with repeated reads, one 500 MB read), with all file checksums saved before the speed work. | See S10 | None new |

## Session plans

### S1 — Image layout and block allocator (add)

**Turn-1 intent:** I'm writing a small but complete file system in C called imgfs. It lives inside a single image file and is driven from the command line. To begin, create a file-system image inside one ordinary file: a header block that describes the layout, a map of free blocks, and commands to format an image, allocate and free blocks, and print the layout.

**Fixtures:** A freshly formatted 64 MB image file with 4 kB blocks and a generated list of 500 allocate and free commands.

**Hidden checks:** The layout command prints the header fields, the free-map position and a free-block count; after the 500 commands the free count equals the starting count minus the blocks still held, and the image file size is exactly 64 MB.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the free count comes out right over the 500 commands | Let me choose image size and block size at format time, and refuse sizes that cannot work, with the reason. | Formatting succeeds for four generated size pairs and the layout shows the chosen sizes, while a block size that is not a power of two and an image too small for its own bookkeeping are each refused with the reason. |
| With impossible sizes refused and the reason given | Keep a second copy of the header and use it when the first is damaged; show it by overwriting the first. | After a script overwrites the first header block with zeros, the layout command still prints the same values as before and reports that the backup copy was used. |
| Once the backup header takes over from a wiped first copy | Allocate runs of neighbouring blocks when several are requested, and report how often a request had to be split. | A request for 64 blocks on a fresh image returns one run of neighbouring block numbers, and after a generated churn of 2,000 requests the tool prints how many had to be split. |
| Provided multi-block requests come back as neighbouring runs | Refuse freeing a block twice and freeing a block that belongs to the layout itself, naming the block. | Freeing block 900 twice fails the second time with a message naming block 900, freeing header block 0 fails naming block 0, and the free count is unchanged by both. |
| Now that bad frees are refused by block number | Add a table of file records with its own free map, and show records being allocated and freed. | The layout shows a record table with its own free map, and allocating 100 records then freeing 40 leaves the record free count lower by exactly 60. |
| As soon as file records allocate and free | Format a 4 GB image, allocate and free a million blocks in random order, report the time, and confirm the free count ends where it started. | On a 4 GB image a run of 1,000,000 random allocations and frees prints its time and an end free count equal to the start free count. |

### S2 — Files, directories, reads, writes and truncation (add)

**Turn-1 intent:** Add directories and files by name: make a directory, create an empty file, list a directory and remove things, using full paths like /a/b/c.

**Fixtures:** A generated command script that makes 30 directories up to five levels deep, creates 200 empty files in them and removes 50 of those files.

**Hidden checks:** Listing each directory prints exactly the names expected from the script, 150 files remain in total, and the removed names no longer appear anywhere.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the listings show exactly the 150 files that remain | Reject bad paths clearly: missing parent, a file used as a directory, a name that is too long, removing a directory that is not empty. | Four bad commands (missing parent, a file used as a directory, a 300-letter name, removing a directory that still has entries) each fail with a different message naming the path, and the image is unchanged. |
| With bad paths refused by name | Let a directory grow past one block and hold 10,000 entries. | After 10,000 generated files are created in one directory, its listing prints 10,000 names and the directory's size is shown as more than one block. |
| Now that one directory can hold 10,000 entries | Now file contents: write bytes at any position, read them back, and truncate. Start with small files, then large ones using lists of block pointers. | For fifty generated files of seeded random bytes from 1 byte to 40 kB and a list of 300 writes at random positions inside them: after all writes, reading each file back gives the same checksum as a plain in-memory copy that received the same writes, and truncating a file to 100 bytes makes its reported size 100. |
| Once small files read back with matching checksums | Support files far larger than the direct pointers allow, through one and two levels of pointer blocks; write and verify a 500 MB file of generated data. | A 500 MB file of seeded generated data is written and read back with a matching checksum, and the file's record shows both one-level and two-level pointer blocks in use. |
| For gaps inside files and for changes of size | Support holes (writing at a far position uses no blocks for the gap, and reading the gap gives zeros), and truncate to smaller and larger sizes, releasing exactly the right blocks; show used counts before and after. | Writing one byte at position 1 GB in an empty file raises used blocks only by the data block and its pointer blocks, and reading 4,096 bytes from the gap returns all zeros; a table prints used-block counts before and after truncating a 10 MB file to 1 MB, to 0 and up to 5 MB, and each change equals the number worked out from the block size. |
| Should a write be too big for the image | Handle a full image: a write that does not fit must fail cleanly with no blocks leaked. | On an 8 MB image a 20 MB write fails with a 'no space' message, and afterwards the used-block count equals the count before the write. |

### S3 — Links, renames, permissions and timestamps (add)

**Turn-1 intent:** Add hard links (two names for one file), symbolic links, and rename, including moving between directories.

**Fixtures:** A generated tree of 10 directories and 40 files with content, plus a script making 15 hard links, 10 symbolic links and 20 renames, five of them between directories.

**Hidden checks:** Both names of each hard link show the same record number and the same content checksum, each symbolic link prints its target, and after the renames each old path is gone and each new path reads the same bytes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given one record number behind both names of each hard link | Track link counts so content is freed only when the last name goes; show the counts through a sequence of operations. | A printed table of link counts after each of 12 scripted steps matches the expected numbers, and the used-block count drops only at the step that removes the last name. |
| With content freed only when the last name goes | Make rename replace an existing target in one step, refuse to replace a directory that is not empty, and refuse to move a directory into its own subtree. | Renaming onto an existing file leaves one name with the new content and frees the old content's blocks, renaming onto a directory that still has entries is refused with a message, and moving /a into /a/b/c fails with a message naming both paths while a full listing before and after is identical. |
| When a path runs through symbolic links | Follow symbolic links during path lookup, with a limit that catches loops, and add a way to act on the link itself. | Reading through a chain of three symbolic links returns the final file's bytes, a two-link loop fails with a 'too many links' message, and the act-on-link option removes the link while its target stays. |
| Now that names, links and renames hold together | Add owner, group and permission bits to every file and directory, plus created, modified and changed times, with commands run as a chosen user. | On a generated image with three users in two groups and 60 files and directories with assorted owners and permission bits, a long listing shows owner, group, permission bits and three times for every entry, and each of 100 scripted commands run as different users succeeds or is denied exactly as an expected-results file says. |
| Following a long listing that shows owners, bits and all three times | Enforce read, write and search permission along every directory in a path, and explain which part of the path denied access. | Twenty path lookups through directories lacking search, read or write permission are each denied with a message naming the exact directory in the path that refused. |
| As soon as each denial names the directory that refused | Update the three timestamps on exactly the right operations and print a table of which operation touches which time. | The printed table of ten operations against three timestamps matches an expected table, and a test confirms each time moves only on the operations marked for it using a settable test clock. |

### S4 — One block layer, one path walker, one way to fail (refactor)

**Turn-1 intent:** The code has grown command by command: blocks are read and written straight from many places, paths are walked in several slightly different ways, and each command reports errors in its own style. Before I ask for crash protection, tidy this up: every block read and write goes through one small block layer, every path is looked up by one path walker, and permissions are checked in one place. Nothing a command prints or leaves in the image may change. Bring the notes on how the program is organised up to date.

**Fixtures:** Forty command scripts kept from the earlier sessions, each with its printed output and the checksum of the image it leaves behind, recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 40 scripts give byte-identical output and identical image checksums before and after, a search shows the image file is read and written only inside the block layer, and the notes describe the layers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After all 40 image checksums match | The structures in the image are packed and unpacked by hand wherever they are used. Give each one (header, file record, directory entry, pointer block) a single pack routine and a single unpack routine, with the layout written down once. | Each structure has one pack and unpack pair with a round-trip unit test, the notes hold a table of every field and its position, and the 40 images are byte-identical to before. |
| With every structure packed in one place | Error handling is uneven: some routines print and exit, some return codes, some ignore a failed write. I want one set of error codes passed up to the command layer, which alone prints the message and picks the exit status. | Only the command layer prints errors or exits, 60 failing commands in a test give the same messages and statuses as before, and a test that makes the host file write fail at each call shows every failure reported. |
| Now that errors travel one way | The free map for blocks and the free map for file records are near copies of each other. Make one bitmap module that serves both. | One bitmap module with its own unit tests serves both maps, the reply states how many duplicate lines went, and the results of the 40 scripts are unchanged. |
| Assuming one bitmap module serves both maps | Create, remove, rename and truncate each change several structures and write them in whatever order the code happened to grow. Restructure each to work out all its block changes first and then write them from one place, still leaving the same image. | Each of the four operations gathers its block changes in a list and writes them from one routine, a debug option prints that list per operation, and the image checksums equal the saved ones. |
| Where commands repeat the same argument handling | Replace the hand-written argument reading in each command with one table of commands, their arguments and their help text. | Help for every command comes from the table, and 40 saved command lines with good and bad arguments give identical output and exit status before and after. |
| Before moving on, provided the suite is still green | Split the source files that have grown too big and clear out leftovers: nothing over about 800 lines, no function that nothing calls, no compiler warnings at a strict level, and no memory left unreleased at exit. | Printed line counts show no file over 800 lines, the strict build prints zero warnings, a run of the 40 scripts on a build with the compiler's extra run-time checks reports no leaks or bad accesses, and the outputs are unchanged. |

### S5 — Journal and crash replay (add)

**Turn-1 intent:** Protect against crashes: record each change in a journal first, then apply it. Add a test switch that "pulls the plug" after a chosen number of block writes so recovery can be tested.

**Fixtures:** A formatted 32 MB image and a generated script of 200 create, write and rename operations, run with the plug-pull switch set to stop after 37 block writes.

**Hidden checks:** The run stops after exactly 37 block writes with a 'power lost' message, and a dump of the journal area shows records written before the matching home blocks were changed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the run stops at exactly 37 block writes | On opening an image with an unfinished journal, replay the complete transactions, discard the incomplete ones, and say what was done. | Reopening the crashed image prints how many complete transactions were replayed and how many incomplete ones were discarded, and the listing afterwards matches the state after the last complete operation. |
| With complete transactions replayed and incomplete ones discarded | Run every multi-step operation (create, rename, truncate, remove) with a crash after every possible write count and confirm the image is consistent after each replay. | The sweep prints one line per operation kind with the number of crash points tried, and every one of those replays ends with the consistency test passing. |
| Having seen the crash sweep leave every image consistent | Detect a torn or corrupted journal record by checksum and stop replay there. | After one byte in the fourth journal record is flipped, replay applies three transactions, stops with a checksum message naming record 4, and the image passes the consistency test. |
| When a torn journal record stops the replay where it should | Group several operations into one transaction for speed and report the writes saved. | Running 1,000 small operations alone and in groups of 50 prints the block writes for each, the grouped figure is lower, and the final listings are identical. |
| Given fewer block writes from grouping | Handle a full journal by writing changes home and clearing it, including a crash during that step. | With a journal of only 64 blocks, a run of 5,000 operations completes with clear-outs logged, and the crash sweep across one clear-out step leaves every image consistent. |
| Assuming a full journal clears itself safely | Offer two modes, journal everything or only the bookkeeping, and compare their speed and what each guarantees after a crash. | A comparison table prints operations per second for both modes, and a crash test shows file contents intact in the journal-everything mode and only structure guaranteed in the other, as the printed notes state. |

### S6 — Consistency checker and repair (add)

**Turn-1 intent:** Build a checker that walks the whole image and verifies that everything agrees: free maps, link counts, directory structure and block ownership.

**Fixtures:** A generated healthy image with 2,000 files, 150 directories, 80 hard links and 30 MB of data.

**Hidden checks:** The checker prints the counts of files, directories and used blocks it walked, reports zero problems and exits 0, and its used-block count equals the figure in the free map.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a clean check of the healthy image | Build a tool that deliberately damages an image in a dozen named ways, and show the checker finding each one. | The damage tool lists 12 named damage kinds, and for each one applied to a fresh copy the checker reports a problem of the matching kind and exits non-zero. |
| Now that each kind of damage is found | Repair what can be repaired: rebuild free maps, fix link counts, and put orphaned files into a lost-and-found directory. | After repair of images with a wiped free map, three wrong link counts and five orphaned files, a second check is clean and the lost-and-found directory lists five entries. |
| With free maps, link counts and orphans repaired | Resolve a block claimed by two files by giving each its own copy, and report which files were affected. | For an image where two files claim the same block, repair gives each its own copy, prints both file paths, and a second check reports no shared blocks. |
| Once doubly claimed blocks each get their own copy | Detect directory loops and directories with a wrong parent entry. | An image with a planted directory loop and one with a wrong '..' entry are each reported with the record numbers involved. |
| In case directory loops and wrong parents are reported | Add a report-only mode and a confirm-each-repair mode, a summary of problems by kind, and exit statuses that tell clean from fixed from unfixable. | Report-only mode leaves the image checksum unchanged, confirm mode applies only the repairs answered 'yes' from a scripted answer file, and exit statuses 0, 1 and 2 are seen for clean, fixed and unfixable images. |
| Provided the modes and the three exit statuses behave | Check an image with 200,000 files and report time and memory; make it faster if it takes more than a minute. | Checking a generated image with 200,000 files prints time and peak memory, with the time under 60 seconds. |

### S7 — Stress hunt against an independent model (reliability)

**Turn-1 intent:** Now go looking for faults yourself. Build a stress tester that runs hundreds of thousands of random operations against the image and, in step, against a simple in-memory model of the same file system, and stops at the first disagreement. Fix whatever it turns up, each with a test that would have caught it, and tell me what you found.

**Fixtures:** A seeded generated stream of 300,000 random operations (create, write, read, truncate, rename, link, remove) on a 256 MB image, run in step with a simple in-memory model.

**Hidden checks:** The run ends with 300,000 operations compared and zero disagreements, the reply lists each fault the stress turned up on the way with its fix and its new test, and with a deliberately planted bug behind a test switch the run stops at the first mismatch and prints the operation number and both answers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After 300,000 operations compare clean against the model | When a mismatch is found, shrink the operation list to the smallest sequence that still fails and save it as a replayable script. | With the planted bug on, the shrinker saves a script of fewer than 20 operations, and replaying that script reproduces the same mismatch. |
| With failing runs shrunk to short scripts | Mix random crashes with replay, and checker runs, into the stress. | A run of 50,000 operations with 200 random crashes and a checker run after each replay ends with 200 clean checks and zero disagreements with the model, and any fault found on the way is listed with its fix and its test. |
| Next, for image files that are damaged or not images at all | Go through every way an image file can be wrong when it is opened: empty, cut off at every structure boundary, a wrong signature, header fields with impossible values, pointer blocks that point outside the image. Every command must give a clear message and never crash or read outside the file. | A test opens 500 generated bad images (100 cut off at different points, 300 with random header and pointer damage, 100 files of random bytes) with every command; none crashes on a build with the compiler's extra run-time checks, each prints a message naming what is wrong, and the checker finishes on every one. |
| Should any block be unaccounted for | Check the space accounting by an independent route: add a space report worked out by walking the image (usage by directory, largest files, bookkeeping overhead, lengths of free runs) and make it reconcile exactly with the free maps: used plus free equals total, with every block category explained. | The report prints usage per directory, the ten largest files, bookkeeping blocks and a table of free-run lengths, ends with a line where the block counts of every category add up to the image's total block count exactly, and a test asserts that on three different images after a stress run. |
| Given space figures that reconcile to the block | Run a fill-to-full, delete-half, fill-again cycle ten times and prove no blocks or records leak. | After ten fill, delete-half, fill-again cycles the printed free block and free record counts at the end of each cycle are identical. |
| Before moving on, provided nothing leaks | Check the limits: the longest allowed name, the deepest path, a directory at its largest, a file at the largest size the pointer blocks allow, an image filled to its last block and its last file record. Each must work at the limit and fail cleanly one step past it. | A test for each of six limits shows success at the limit and a clear refusal one past it, with the checker clean and the free counts unchanged after each refusal. |

### S8 — Fragmentation and defragmenter (add)

**Turn-1 intent:** After lots of creates, appends and deletes, files end up scattered. Measure fragmentation per file and for the whole image, then build a defragmenter.

**Fixtures:** A generated image put through 5,000 mixed creates, appends and deletes on 300 files so that file blocks are scattered.

**Hidden checks:** The report prints the number of separate runs per file and a whole-image score, a file written in one go on a fresh image scores as one run, and after the defragmenter the image score is lower with all file checksums unchanged.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the image score drops with every checksum unchanged | Build a workload that ages an image realistically and show the fragmentation score rising. | The ageing workload prints the fragmentation score after each of ten rounds and the last value is higher than the first. |
| Should the score rise as the image ages | Defragment one file by moving its blocks into one run, safely under the journal. | After defragmenting one chosen file, its block list is a single run, its checksum is unchanged and the journal log shows the move was done as transactions. |
| With one file moved safely into a single run | Defragment the whole image, also gathering free space together, and show before and after scores and a block-map summary. | The whole-image run prints before and after scores and a block-map summary in which the largest free run after is longer than before, and every file checksum is unchanged. |
| Once the whole image defragments | Survive a crash at any point during defragmentation; run the crash sweep over it. | The crash sweep over defragmentation prints the number of crash points tried, and after each replay the checker is clean and all file checksums match. |
| Given a clean crash sweep over defragmentation | Change the allocator to keep a file's blocks near each other and near its directory, and show the aged score is lower than before. | The same ageing workload run with the old and the new allocator prints two scores, and the new allocator's score is lower. |
| Next, with the allocator keeping a file's blocks together | Count the block jumps needed to read every file in order, before and after defragmenting, on an image with 50,000 files. | On a generated image with 50,000 files the tool prints the count of block jumps needed to read every file in order before and after defragmenting, and the second number is smaller. |

### S9 — Snapshots (add)

**Turn-1 intent:** I want to freeze the state of the file system at a moment and read it later while the live one keeps changing, without copying everything.

**Fixtures:** A generated image with 1,000 files totalling 100 MB, of which 200 files are changed or deleted after a snapshot is taken.

**Hidden checks:** Reading all 1,000 files through the snapshot gives the checksums recorded before the changes, while the live system gives the new checksums and no longer lists the deleted files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the snapshot reads back the old checksums | Share unchanged blocks between the snapshot and the live system and copy only on change; show used space after a snapshot and after modifying 1 percent of the data. | Used space printed right after the snapshot rises by only a few bookkeeping blocks, and after 1 percent of the data is modified it rises by about 1 MB rather than 100 MB. |
| With unchanged blocks shared rather than copied | Keep several snapshots at once, list them with the space each one alone holds, and delete one, freeing only blocks nothing else uses. | With four snapshots, the list prints the space each alone holds, and deleting one lowers used blocks by exactly that figure while the other three still read back with the right checksums. |
| As soon as deleting a snapshot frees exactly its own blocks | Browse a snapshot read-only by name, and compare two snapshots, listing added, removed and changed files. | A write into a snapshot opened by name is refused, and comparing two snapshots lists the planted 20 added, 15 removed and 30 changed files and nothing else. |
| When two snapshots can be compared file by file | Roll the live system back to a chosen snapshot. | After rollback to the second snapshot, every live file's checksum equals the one recorded when that snapshot was taken. |
| Having rolled the live system back to a snapshot | Teach the checker and the journal about shared blocks so neither reports false problems, and rerun the damage tests. | The checker reports zero problems on an image with three snapshots, and the 12 damage tests are each still found on that image. |
| Now that the checker and journal understand shared blocks | Export the difference between two snapshots to a file and apply it to another image that holds the older one. | The exported difference file applied to a second image holding the older snapshot produces a tree whose file list and checksums equal the newer snapshot. |

### S10 — Speed pass on large images (optimise)

**Turn-1 intent:** Last, a speed pass. On a 4 GB image, measure four things: creating 200,000 files across 2,000 directories, 10,000 name lookups in a directory of 10,000 entries, 100,000 small writes with repeated reads, and reading a 500 MB file. Tell me where the time goes (I expect host reads and writes per operation to matter most), make it faster, and show before and after numbers. Every file checksum and the checker's verdict must stay the same.

**Fixtures:** A generated 4 GB image and four seeded workloads (200,000 creates, 10,000 lookups in a 10,000-entry directory, 100,000 small writes with repeated reads, one 500 MB read), with all file checksums saved before the speed work.

**Hidden checks:** The reply gives time and host block reads and writes for each workload before and after, at least two of the four workloads are at least three times faster, all file checksums equal the saved ones and the checker is clean.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before-and-after figures show a real gain | Make name lookup in a big directory fast with a hashed or sorted layout, show timing before and after, and keep images made before the change opening. | The time for 10,000 name lookups in a 10,000-entry directory is printed before and after the layout change and the second figure is at least five times smaller, while an image made before the change still lists and looks up every name. |
| With big directories quick to search | Add a block cache so repeated reads and many small writes are fast; report the hit rate and the speed difference. | A run of 100,000 small writes and repeated reads prints the cache hit rate and the times with and without the cache, the cached run is faster, and file checksums are the same in both. |
| Should the checker need more than a minute on 200,000 files | Speed up the checker and the journal replay: measure a check of an image with 200,000 files and a replay of a full journal, then cut the time and the memory. | Check time and peak memory on 200,000 files and replay time for a full journal are printed before and after, all three are lower, the check finishes in under 60 seconds, and the checker's report is identical. |
| Next, for images that carry many snapshots | Measure writing on an image with 20 snapshots, and deleting a snapshot that holds 100 MB. If the cost grows with the number of snapshots, fix that. | Write throughput is printed with 0, 5 and 20 snapshots and stays within 25 percent across the three, snapshot delete time is printed before and after and is lower, and every remaining snapshot reads back with the right checksums. |
| Where the allocator scans the free map from the start | Speed up finding free runs when the image is nearly full: measure a million random allocations and frees on the 4 GB image at 95 percent full. | The time for 1,000,000 random allocations and frees at 95 percent full is printed before and after and is at least five times lower, and the free count ends where it started. |
| Provided the gains repeat on a second measurement | Report operations per second for a set of standard workloads and save the results so later runs can be compared against them. | The benchmark prints operations per second for five named workloads, writes them to a results file, and a second run prints the percent change against the saved figures. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
