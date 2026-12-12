# version-control-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated folder of 300 small text files in 12 subfolders, with 40 of them exact copies of other files. |
| 2 | A generated folder of 50 text files with a script of edits that changes 10, adds 5 and leaves the rest alone; for the ignore rules, a generated folder of 200 source files plus 60 build output and temporary files and an ignore file with five wildcard rules. |
| 3 | A generated history of 30 commits over 20 text files, built by a script that records which lines each commit changed. |
| 4 | A generated folder of 20,000 text files in 300 subfolders with a scripted history of 200 commits, plus two generated 50,000-line files with 500 scattered edits; the output of each timed command and the fingerprints of all commits are stored before any change. |
| 5 | A generated store with 12 commits on a main line and a working folder of 80 files; and a second generated store with 5 commits and a working folder holding 6 uncommitted edits, 2 of them staged. |
| 6 | A test harness that can stop a command after any chosen write, rename or delete; a generated folder with awkward names (spaces, leading dashes, non-English letters, very long paths), empty files, a 300 megabyte file, dangling links and unreadable files; and a store with 30 commits on 3 branches and 2 shelf entries to interrupt. |
| 7 | A generated store with two branches from a common commit: 15 files changed on one side, 15 on the other, 5 changed on both in different lines and 3 changed on both in the same lines. |
| 8 | Three saved stores from earlier sessions (the 30-commit history, the two-branch merge store and the store with shelf entries), plus 50 saved command runs over them covering log, differences, status, switch, merge and shelf, with full output stored before the tidy-up starts. |
| 9 | A generated store of 300 commits over 100 files, each commit editing a few lines in a few files, kept as loose items. |
| 10 | A generated store with 40 commits on 3 branches and 2 tags, and an empty second folder with a fresh store; and a generated store of 100 commits over 60 files, part packed and part loose, with 2 branches and a tag. |
