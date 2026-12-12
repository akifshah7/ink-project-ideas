# version-control-system — Version control system

## Persona

Developer who tries each command on a realistic sample folder with many files and reports what the tool printed and what ended up on disk.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am a developer and I want a small history tool for my local folders that I can fully understand, with its own way of storing things on disk. The hard parts are real: saving thousands of file versions without wasting space, merging two lines of work that touched the same file, noticing renames, and never losing data when a command is interrupted halfway. The product needs a content store, a staging step, commits with a history log, line-by-line differences, branches, three-way merging with conflicts, a shelf for unfinished work, packed storage with clean-up, a single-file way to move history between folders, and a checker that finds and repairs damage.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Object store and snapshots** (add) | I want a command that sets up a hidden store inside a folder and another that saves a snapshot of every file in the folder, storing each distinct file content only once. | The setup command creates the hidden store, and the snapshot command reports 300 files saved as 260 distinct stored contents; a second snapshot with nothing changed adds no new content. | A generated folder of 300 small text files in 12 subfolders, with 40 of them exact copies of other files. | See S1 | None new |
| 2 | **Staging and commits** (add) | I want to choose which changes go into the next commit: an add command to stage files, a status command, and a commit command that records the staged state with a message, author and time. | After adding 8 of the 15 changed files, status lists those 8 as staged, and commit records a commit holding exactly them with the given message, author and time shown when the commit is printed. | A generated folder of 50 text files with a script of edits that changes 10, adds 5 and leaves the rest alone. | See S2 | None new |
| 3 | **History log and diff** (add) | I want to read the history: a log of commits from newest to oldest, and a line-by-line difference between any two commits, or between a commit and my working folder. | The log prints 30 commits newest first with message, author and time, and the difference between any two chosen commits lists added and removed lines equal to the script's record; a difference against the working folder shows an uncommitted edit. | A generated history of 30 commits over 20 text files, built by a script that records which lines each commit changed. | See S3 | None new |
| 4 | **Branches and checkout** (add) | I want named branches: create, list, delete and rename them, and switch my working folder to any branch or older commit. | Create, list, rename and delete each change the printed branch list as expected, and switching to another branch or an older commit leaves the working folder identical to that commit's snapshot. | A generated store with 12 commits on a main line and a working folder of 80 files. | See S4 | None new |
| 5 | **Three-way merge and conflicts** (add) | I want to merge one branch into another. Find the common starting commit, combine changes from both sides, and when both changed the same lines, mark the conflict in the file for me to resolve. | The merge prints the common starting commit, the result holds both sides' changes in the 32 cleanly merged files, and the 3 clashing files hold conflict marks around both versions with the files named in the output. | A generated store with two branches from a common commit: 15 files changed on one side, 15 on the other, 5 changed on both in different lines and 3 changed on both in the same lines. | See S5 | None new |
| 6 | **Ignore rules and renames** (add) | I want an ignore file with wildcard rules so build output and temporary files stay out of status and add, and I want the tool to notice when a file was renamed rather than showing a delete and an add. | Status and add leave out all 60 ignored files, and after the rename script the status and difference output show 10 renames with old and new names, not 10 removals and 10 additions. | A generated folder of 200 source files plus 60 build output and temporary files, an ignore file with five wildcard rules, and a script that renames 10 files without editing them. | See S6 | None new |
| 7 | **Stash and partial commits** (add) | I often need to put unfinished work aside. Add a shelf: save my uncommitted changes, clean the folder, and bring them back later. | The shelve command leaves status clean and the folder equal to the last commit, and the bring-back command restores all 6 edits so the folder equals a copy taken before shelving. | A generated store with 5 commits and a working folder holding 6 uncommitted edits, 2 of them staged. | See S7 | None new |
| 8 | **Pack files and garbage collection** (add) | After thousands of commits the store is a huge pile of small files. Combine them into pack files with an index, and store similar versions as differences from each other. | The pack command writes a pack file and an index, every item reads back with the same fingerprint as before, and a printed line shows how many items are stored as differences from another item. | A generated store of 300 commits over 100 files, each commit editing a few lines in a few files, kept as loose items. | See S8 | None new |
| 9 | **Bundle export and import between folders** (add) | I work on two machines with no connection between them. I want to export history into one bundle file and import it into another folder's store. | Export writes one bundle file, and after import the second store lists the same 3 branches and 2 tags with the same commit fingerprints, and a checkout there equals the first folder. | A generated store with 40 commits on 3 branches and 2 tags, and an empty second folder with a fresh store. | See S9 | None new |
| 10 | **Integrity check and repair** (add) | I need to trust the store. Add a check command that reads everything, confirms each item matches its fingerprint, and confirms every commit, folder and file it points to is present. | The check command prints the number of items read, reports zero fingerprint mismatches and zero missing commits, folders or files, and exits with status zero. | A generated store of 100 commits over 60 files, part packed and part loose, with 2 branches and a tag. | See S10 | None new |

## Session plans

### S1 — Object store and snapshots (add)

**Turn-1 intent:** I want a command that sets up a hidden store inside a folder and another that saves a snapshot of every file in the folder, storing each distinct file content only once.

**Fixtures:** A generated folder of 300 small text files in 12 subfolders, with 40 of them exact copies of other files.

**Hidden checks:** The setup command creates the hidden store, and the snapshot command reports 300 files saved as 260 distinct stored contents; a second snapshot with nothing changed adds no new content.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Name every stored item by a fingerprint of its content, computed with code in the standard library, and add a command that prints an item given its fingerprint or a short unique start of it. | A test shows each item's name equals the fingerprint computed again from its content, and the print command returns the same bytes for a full fingerprint and for a short unique start. |
| If snapshots are saved | Store folders as their own items listing names, kinds and fingerprints, so two snapshots share unchanged subfolders; show the saving on a generated tree of two thousand files. | On a generated tree of 2,000 files, a second snapshot after changing one file adds only the changed file and the folder items on its path, and the printed counts show the rest were shared. |
| If stored items are plain copies | Compress items on disk and spread them across subfolders by the start of their fingerprint, and report space used before and after. | The store lays items out in subfolders named by fingerprint start, a printed report shows space used after compression is lower than before, and every item still reads back unchanged. |
| Once a snapshot can be listed | Add a command that restores a snapshot into an empty folder, keeping the executable flag and symbolic links, and verify the restored tree is identical. | Restoring a snapshot into an empty folder gives a tree whose file contents, executable flags and symbolic link targets all equal the original in a recursive comparison. |
| If a save is interrupted halfway | Write each item to a temporary name and rename it into place, so a killed run never leaves a half-written item; add a test that simulates the interruption. | A test that stops a save halfway finds no partly written item under a final name, and a full check of the store passes afterwards. |
| If a short fingerprint matches more than one item | Refuse and list the candidates, and give a clear message when nothing matches or the store is missing. | A short fingerprint shared by two items prints a refusal listing both candidates, and an unknown fingerprint or a missing store each print a clear message with an error status. |

### S2 — Staging and commits (add)

**Turn-1 intent:** I want to choose which changes go into the next commit: an add command to stage files, a status command, and a commit command that records the staged state with a message, author and time.

**Fixtures:** A generated folder of 50 text files with a script of edits that changes 10, adds 5 and leaves the rest alone.

**Hidden checks:** After adding 8 of the 15 changed files, status lists those 8 as staged, and commit records a commit holding exactly them with the given message, author and time shown when the commit is printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make status show three groups: staged, changed but not staged, and unknown files, and make it fast on five thousand files by remembering sizes and times instead of rereading everything. | Status prints three labelled groups with the expected file names in each, and a timed run on 5,000 generated files reports that unchanged files were not reread. |
| If status is correct | Add commands to unstage a file, to stage a removal, and to stage a whole folder by name or by a wildcard. | Tests show unstage removes a file from the staged group, a staged removal leaves the file out of the next commit, and staging by folder name or wildcard stages the expected set. |
| If commits are recorded | Link each commit to its parent, read author details from a settings file inside the store with a per-command override, and refuse an empty commit unless asked. | The second commit prints its parent's fingerprint, the author comes from the settings file unless the override option is given, and a commit with nothing staged is refused unless the allow option is used. |
| If a file changes between add and commit | Commit what was staged, not what is on disk now, and show in status that the file differs from both. | After editing a file between add and commit, the committed content equals the staged version and status shows the file as both staged and changed. |
| Once commits link to parents | Add a command to fix the last commit's message or contents, creating a new commit and leaving the old one in the store. | The amend command creates a commit with a new fingerprint and the fixed message, the branch points at it, and the old commit can still be printed by its fingerprint. |
| If two commands run at the same moment | Guard the staging file with a lock file, explain who holds it, and recover from a stale lock left by a killed run. | A test starting two commands together shows one waits or fails with a message naming the lock holder, and a lock left by a killed run is detected and cleared. |

### S3 — History log and diff (add)

**Turn-1 intent:** I want to read the history: a log of commits from newest to oldest, and a line-by-line difference between any two commits, or between a commit and my working folder.

**Fixtures:** A generated history of 30 commits over 20 text files, built by a script that records which lines each commit changed.

**Hidden checks:** The log prints 30 commits newest first with message, author and time, and the difference between any two chosen commits lists added and removed lines equal to the script's record; a difference against the working folder shows an uncommitted edit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Produce differences as hunks with a few lines of context and line numbers, using a method that finds a shortest edit list, and test it on files of several thousand lines. | Differences print as hunks with context lines and line numbers, applying them to the old file gives the new file, and the edit list has the smallest possible size on test files of 4,000 lines. |
| If differences print correctly | Add a summary mode with added and removed line counts per file and a total, and a names-only mode. | Summary mode prints added and removed counts per file with a total that equals the sum, and names-only mode prints just the changed paths. |
| If a file is not text | Detect it and say the files differ without dumping bytes; handle missing final newlines and different line endings without false differences when I ask to ignore them. | A generated binary file prints a single differs line with no byte dump, and with the ignore options two files differing only in line endings or final newline report no difference. |
| Once the log works | Let me limit the log by count, date range, author, a word in the message, or to commits that touched a given path. | Each log filter by count, date range, author, message word and path returns the commits the generating script says it should. |
| If path-limited log works | Add a command that shows, for each line of a file, which commit last changed it. | The per-line command prints one commit fingerprint per line of a file, equal to the script's record of which commit last changed each line. |
| If differences on big files are slow | Time a comparison of two 50,000-line files with scattered edits and bring it down, keeping the output the same. | A timing report for two generated 50,000-line files with 500 scattered edits shows a lower time after the change and an output identical to the one before. |

### S4 — Branches and checkout (add)

**Turn-1 intent:** I want named branches: create, list, delete and rename them, and switch my working folder to any branch or older commit.

**Fixtures:** A generated store with 12 commits on a main line and a working folder of 80 files.

**Hidden checks:** Create, list, rename and delete each change the printed branch list as expected, and switching to another branch or an older commit leaves the working folder identical to that commit's snapshot.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When switching, change only the files that differ between the two commits, and report how many were written, removed and left alone. | A switch between two commits that differ in 7 files prints counts of written, removed and untouched files that add up to the total, and untouched files keep their modification times. |
| If I have uncommitted changes that the switch would overwrite | Refuse and list the files in the way, but carry my changes across when they do not clash. | A switch that would overwrite an uncommitted edit is refused with the file listed, while an edit to a file that is the same in both commits is still present after the switch. |
| If switching works | Support looking at an old commit without being on any branch, warn me clearly about that state, and let me start a branch from there. | Switching to an old commit prints a warning that no branch is current, status says the same, and a branch created there points at that commit. |
| Once branches can be listed | Add tags, both plain and with a message, and let every command accept a branch, a tag, a short fingerprint, or forms like two commits before a name. | Plain and message tags are listed, and every command resolves a branch, a tag, a short fingerprint and a two-commits-before form to the expected commit. |
| If a branch is deleted with commits found nowhere else | Refuse unless forced, and keep a journal of where each branch pointed so I can get it back; add the command that reads that journal. | Deleting a branch with unique commits is refused without the force option, and the journal command prints the fingerprint the branch pointed to so it can be made again. |
| If the journal works | Add a command that restores single files or folders from any commit into my working folder without switching branch. | Restoring one file and one folder from an older commit changes only those paths in the working folder and leaves the current branch name unchanged. |

### S5 — Three-way merge and conflicts (add)

**Turn-1 intent:** I want to merge one branch into another. Find the common starting commit, combine changes from both sides, and when both changed the same lines, mark the conflict in the file for me to resolve.

**Fixtures:** A generated store with two branches from a common commit: 15 files changed on one side, 15 on the other, 5 changed on both in different lines and 3 changed on both in the same lines.

**Hidden checks:** The merge prints the common starting commit, the result holds both sides' changes in the 32 cleanly merged files, and the 3 clashing files hold conflict marks around both versions with the files named in the output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When the target branch is simply behind, just move it forward, with an option to force a real merge commit that has two parents. | Merging into a branch that is simply behind moves it forward with no new commit, and with the force option the new commit prints two parents. |
| If conflict marks are written | Show conflicted files in status, keep all three versions available by command, and refuse to commit until each file is marked resolved. | Status lists the conflicted files, a command prints each of the three versions of a file, and commit is refused until every file is marked resolved. |
| If text conflicts work | Handle the tree cases: one side deleted a file the other edited, both added the same name with different content, a file became a folder; report each case by name. | A generated case for each tree clash prints its name and paths: deleted versus edited, both added with different content, and file turned folder. |
| Once a merge can be finished | Add a command to abandon a merge in progress and put the folder back exactly as it was. | After the abandon command the working folder and staging state are identical to a copy taken before the merge started. |
| If two branches have crossed merges before | Handle more than one common starting commit sensibly, and build a test history that needs it. | A test history with crossed merges and two common starting commits merges to the expected content with no false conflicts. |
| If merging works | Add copying a single commit onto the current branch, and replaying a branch's commits on top of another, stopping and resuming at conflicts. | Copying one commit adds a commit with the same changes on the current branch, and a replay of five commits stops at a planted conflict and finishes after the resume command. |

### S6 — Ignore rules and renames (add)

**Turn-1 intent:** I want an ignore file with wildcard rules so build output and temporary files stay out of status and add, and I want the tool to notice when a file was renamed rather than showing a delete and an add.

**Fixtures:** A generated folder of 200 source files plus 60 build output and temporary files, an ignore file with five wildcard rules, and a script that renames 10 files without editing them.

**Hidden checks:** Status and add leave out all 60 ignored files, and after the rename script the status and difference output show 10 renames with old and new names, not 10 removals and 10 additions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support rules in subfolders, rules that only apply to folders, rules anchored to the top, double-star wildcards, and exceptions that bring a file back. | Tests cover subfolder rule files, folder-only rules, top-anchored rules, double-star wildcards and exceptions, each ignoring and keeping the expected paths. |
| If a file I expected is being ignored | Add a command that tells me which rule in which file and line caused a given path to be ignored. | The explain command prints the rule file, line number and rule text that caused a given path to be ignored, and says no rule matched for a path that is kept. |
| If exact renames are detected | Detect renames where the file was also edited, using a similarity score with a threshold I can set, and show the score. | A renamed file with 10 percent of its lines edited is shown as a rename with its similarity score, and raising the threshold above that score turns it back into a removal and an addition. |
| Once renames show in differences | Make the log follow a file back through its renames, and make the per-line history do the same. | The log for a renamed file lists commits from before the rename, and the per-line history names commits made under the old name. |
| If rename detection is slow with many files | Keep it fast when a commit moves a thousand files at once, by pairing identical content first and limiting how many pairs are scored. | A commit that moves 1,000 generated files is detected as 1,000 renames within a printed time limit, and the report shows how many pairs were scored. |
| If one branch renamed a file and the other edited it | Make the merge apply the edit to the renamed file, and report a clear conflict when both sides renamed it differently. | Merging an edit into a branch that renamed the file leaves the edit in the renamed file, and two different renames of one file print a conflict naming both new names. |

### S7 — Stash and partial commits (add)

**Turn-1 intent:** I often need to put unfinished work aside. Add a shelf: save my uncommitted changes, clean the folder, and bring them back later.

**Fixtures:** A generated store with 5 commits and a working folder holding 6 uncommitted edits, 2 of them staged.

**Hidden checks:** The shelve command leaves status clean and the folder equal to the last commit, and the bring-back command restores all 6 edits so the folder equals a copy taken before shelving.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep several shelved entries with messages, list them, show one as a difference, and drop one or all. | After three shelve runs the list prints three entries with their messages, the show command prints one as a difference, and drop removes one or all as the list then confirms. |
| If bringing work back clashes with newer changes | Merge it in with conflict marks instead of failing, and keep the shelf entry until the conflict is resolved. | Bringing back an entry over a newer clashing edit writes conflict marks in the file and the entry stays in the list until the conflict is marked resolved. |
| If shelving works | Remember separately what was staged and what was not, and include unknown files on request. | After bringing work back, the same 2 files are staged and 4 unstaged as before, and with the unknown-files option a new unknown file is shelved and returned too. |
| Once the shelf is reliable | Let me stage only some hunks of a file, chosen by hunk number from a printed list, so the choice can be made from the command line without a prompt. | A printed list numbers the hunks of a file, and staging hunks 1 and 3 by number leaves the staged difference with exactly those two hunks. |
| If hunk staging works | Let me split a hunk into smaller pieces and stage a range of lines, and show staged and unstaged differences separately. | Splitting a hunk gives more numbered pieces, staging a line range stages only those lines, and the staged and unstaged difference commands print disjoint changes that together equal the full change. |
| If partial staging works | Add the reverse: unstage chosen hunks, and throw away chosen hunks from the working file with a backup copy kept. | Unstaging a hunk by number moves it back to the unstaged difference, and throwing a hunk away removes it from the working file while a backup copy holds the earlier content. |

### S8 — Pack files and garbage collection (add)

**Turn-1 intent:** After thousands of commits the store is a huge pile of small files. Combine them into pack files with an index, and store similar versions as differences from each other.

**Fixtures:** A generated store of 300 commits over 100 files, each commit editing a few lines in a few files, kept as loose items.

**Hidden checks:** The pack command writes a pack file and an index, every item reads back with the same fingerprint as before, and a printed line shows how many items are stored as differences from another item.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build a history of two thousand commits over five hundred files and report file count and total size before and after packing. | A report for a generated history of 2,000 commits over 500 files prints file count and total size before and after packing, with both lower after. |
| If packing saves space | Choose which items to store as differences by grouping similar names and sizes, limit chain length, and report the saving this adds. | With grouping by name and size on, the report shows a further size saving, and no difference chain is longer than the set limit. |
| If reads from a pack are slow | Give the index a fast lookup table, cache recently rebuilt items, and time a full log and a checkout before and after. | A timing table for a full log and a checkout shows lower times with the lookup table and cache than without, with the same output. |
| Once packs are read correctly | Add a clean-up that finds items no branch, tag, shelf entry or journal line can reach and removes those older than a grace period, with a dry-run list first. | The dry run lists the unreachable items, the real run removes only those older than the grace period, and items reachable from a branch, tag, shelf entry or journal line all remain. |
| If clean-up works | Make packing safe to interrupt: build the new pack and index under temporary names, verify them, and only then delete the loose items. | A test that kills packing partway leaves all loose items in place and no pack under a final name, and a full check passes. |
| If several packs pile up | Add repacking that merges packs, and an automatic check after commits that packs when loose items pass a threshold. | Repacking three packs leaves one pack with every item readable, and committing past the loose-item threshold triggers a pack run that the output reports. |

### S9 — Bundle export and import between folders (add)

**Turn-1 intent:** I work on two machines with no connection between them. I want to export history into one bundle file and import it into another folder's store.

**Fixtures:** A generated store with 40 commits on 3 branches and 2 tags, and an empty second folder with a fresh store.

**Hidden checks:** Export writes one bundle file, and after import the second store lists the same 3 branches and 2 tags with the same commit fingerprints, and a checkout there equals the first folder.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support bundles that only contain what is new since a given commit, and refuse to import one when the commits it builds on are missing, naming them. | A bundle made since commit 30 is smaller than the full one and imports into a store that has commit 30, while a store without it prints a refusal naming the missing commits. |
| If import works | Bring imported branches in under a source name, so they sit beside my own branches, and show how far ahead and behind each pair is. | Imported branches are listed under the source name beside local ones, and the ahead and behind counts for each pair match the known history. |
| If a bundle file is cut short or altered | Detect it from built-in check values before changing anything in the store, and say where the damage is. | Importing a bundle cut short or with one byte changed prints where the damage is and leaves the store's item count and branches unchanged. |
| Once tracking works | Add a one-step command that imports a bundle and merges or moves forward the matching local branch. | The one-step command leaves the local branch moved forward or merged, with its tip containing the bundle's tip commit. |
| If I import the same bundle twice | Make it harmless and say nothing new was found; also add a command that lists a bundle's contents without importing. | A second import of the same bundle prints that nothing new was found and adds no items, and the list command prints the bundle's branches and commit count without changing the store. |
| If bundles round-trip | Add creating a new working folder straight from a bundle, and a shallow form that carries only the last N commits and marks the cut-off clearly. | A new folder made from a bundle equals the source checkout, and a shallow bundle of the last 5 commits gives a log of 5 commits with the cut-off marked. |

### S10 — Integrity check and repair (add)

**Turn-1 intent:** I need to trust the store. Add a check command that reads everything, confirms each item matches its fingerprint, and confirms every commit, folder and file it points to is present.

**Fixtures:** A generated store of 100 commits over 60 files, part packed and part loose, with 2 branches and a tag.

**Hidden checks:** The check command prints the number of items read, reports zero fingerprint mismatches and zero missing commits, folders or files, and exits with status zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Damage a copy of a store in several ways, such as a flipped byte, a deleted item, a cut-off pack and a branch pointing nowhere, and show each is found and described. | On copies of the store with a flipped byte, a deleted item, a cut-off pack and a branch pointing nowhere, the check reports each fault by kind and item and exits non-zero. |
| If damage is found | List exactly which commits and paths are affected by each bad or missing item. | For each bad or missing item the report lists the affected commits and paths, matching a list worked out by the test from the generated history. |
| If the damage report is clear | Repair what can be repaired: rebuild a pack index from its pack, refill missing items from a bundle or a second store, and reset a broken branch from the journal. | After repair, a rebuilt pack index, items refilled from a bundle or second store, and a branch reset from the journal let the full check pass again. |
| If an item cannot be recovered | Offer to save everything still readable into a fresh store, marking the lost files in a report. | With one item made unrecoverable, the salvage command writes a fresh store that passes the check and a report naming the lost files and commits. |
| Once repair works | Find commits that nothing points to any more and let me bring them back as a named branch. | After deleting a branch, the find command lists its tip commit as pointed to by nothing, and bringing it back creates a named branch at that commit. |
| If the check is slow on a large store | Add a quick mode that checks structure and reachability only, and report times for both modes on the two-thousand-commit store. | A printed timing for both modes on the 2,000-commit store shows quick mode faster, and quick mode still reports a missing item and a broken branch. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
