# file-system-in-a-file fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A freshly formatted 64 MB image file with 4 kB blocks and a generated list of 500 allocate and free commands. |
| 2 | A generated command script that makes 30 directories up to five levels deep, creates 200 empty files in them and removes 50 of those files. |
| 3 | Fifty generated files of seeded random bytes from 1 byte to 40 kB, plus a list of 300 writes at random positions inside them. |
| 4 | A generated tree of 10 directories and 40 files with content, plus a script making 15 hard links, 10 symbolic links and 20 renames, five of them between directories. |
| 5 | A generated image with three users in two groups and 60 files and directories with assorted owners and permission bits, plus a script of 100 commands run as different users. |
| 6 | A formatted 32 MB image and a generated script of 200 create, write and rename operations, run with the plug-pull switch set to stop after 37 block writes. |
| 7 | A generated healthy image with 2,000 files, 150 directories, 80 hard links and 30 MB of data. |
| 8 | A generated image put through 5,000 mixed creates, appends and deletes on 300 files so that file blocks are scattered. |
| 9 | A generated image with 1,000 files totalling 100 MB, of which 200 files are changed or deleted after a snapshot is taken. |
| 10 | A seeded generated stream of 300,000 random operations (create, write, read, truncate, rename, link, remove) on a 256 MB image, run in step with a simple in-memory model. |
