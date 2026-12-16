# erasure-coded-object-store fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Generated files of 0, 1, 4,095, 4,096, 65,537 and 1,000,000 bytes from fixed seeds, coded with 4 plus 2, 6 plus 3 and 10 plus 4 fragments. |
| 2 | A store of 12 simulated disks of 2 MB each with 6 plus 3 coding, and 300 generated objects from 100 bytes to 200,000 bytes (about 9 MB of data, 14 MB on disk). |
| 3 | A test layer over the file calls that can stop after the N-th write, rename or flush and can drop writes that were not flushed; a scripted workload of 400 puts, overwrites and deletes on a 12-disk store. |
| 4 | The 12-disk store with 300 objects, a script that fails 3 disks outright and flips single bytes in 50 fragment files on other disks, and the list of original object checksums. |
| 5 | A store of 24 disks in 8 groups of 3 with mixed capacities of 1 and 2 MB, 500 objects of up to 100,000 bytes with 6 plus 2 coding, and scripted changes: add a group, retire a disk, double one disk's weight. |
| 6 | Three stores created with the take-turns method (12 disks with 300 objects, one with 2 failed disks, one mid-repair), their object checksum lists, and the complete test suite. |
| 7 | Objects of 1 to 6 MB stored in stripes of 256 KB on the 24-disk store, and a code of 12 data fragments in 2 local groups of 6 with 2 local and 2 global extra fragments, with all 1,820 four-fragment loss patterns enumerated. |
| 8 | 64 MB of seeded random bytes generated in memory for the coding measurements, and the 24-disk store with 500 objects for the repair timing; only a small results file is written. |
| 9 | Six saved stores from earlier sessions in known states (healthy, 2 disks failed, mid-rebalance, versioned objects, packed tiny objects, mixed codes) with recorded outputs of status, inspect, scrub and repair for each. |
| 10 | A 24-disk store of 1 MB disks with 400 small objects, a simulated year in hourly steps from fixed seeds, failure settings from mild (2 disk failures a year) to brutal (one a day with 3-day replacement), all within the scratch/ size rule. |
