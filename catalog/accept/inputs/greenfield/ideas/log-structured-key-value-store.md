# log-structured-key-value-store — Log-structured key-value store

## Persona

Application developer who loads realistic volumes of keys, interrupts the store on purpose, and reports what the commands printed and what was still there afterwards.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I write applications and I need a fast store for keys and values that lives inside my program, with a command-line tool to drive and inspect it. The hard part is that it must never lose a write it has confirmed, even if the power goes mid-write, while staying quick with millions of keys and not letting old data pile up on disk. It needs a write-ahead log, sorted files on disk, reads by key and by range, background merging of files into levels, filters and a cache for speed, snapshots, grouped writes, crash-recovery testing, statistics for tuning, and a backup and verify tool.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **In-memory table and write-ahead log** (add) | I want put, get and delete commands on a store folder. Keep recent writes in a sorted in-memory table and append every write to a log file first, so that reopening the store replays the log and nothing confirmed is lost. | After running the script, closing and reopening the store, every get returns the expected value, the 500 deleted keys read as not found, and the log file holds one record per write. | A generated command script of 5,000 puts, 500 deletes and 1,000 gets over 2,000 keys, with a file of the expected final value of every key. | See S1 | None new |
| 2 | **Flush to sorted files** (add) | The in-memory table cannot grow forever. When it reaches a size limit, write it out as a sorted file on disk, start a fresh table and log, and make get look in the files as well. | The store folder holds about ten sorted files whose keys are in rising order, the log is small again after each flush, and get returns the right value for all 50,000 keys, including ones only in files. | A generated load of 50,000 keys with 100-byte values and a table size limit set small enough to force about ten flushes. | See S2 | None new |
| 3 | **Point and range reads** (add) | I need reads to be right and reasonably quick across the in-memory table and many files: get the newest version of a key, and scan a range of keys in order, forwards and backwards. | Get returns the newest value for each of the 10,000 overwritten keys, and forward and backward scans of a 5,000-key range return the same live keys in exactly reversed order with no deleted key. | A generated store of 100,000 keys spread over the in-memory table and eight sorted files, with 10,000 keys overwritten two to five times and 2,000 deleted. | See S3 | None new |
| 4 | **Compaction levels** (add) | Files are piling up and old versions waste space. Add background merging: combine overlapping files into larger sorted files arranged in levels, dropping overwritten values and old delete markers. | After merging, the file count and total disk size are both lower than before, every live key reads back with its newest value, and the deleted keys stay not found. | A generated workload of 300,000 writes over 50,000 keys with 5,000 deletes, sized to produce dozens of small files before merging. | See S4 | None new |
| 5 | **Bloom filters and block cache** (add) | Looking up a key that does not exist reads far too many files. Add a filter to each sorted file that can say a key is definitely not there, and a cache of recently read blocks. | Gets for the absent keys report not found, the printed blocks read per absent-key get drops to near zero with filters on, and repeated gets of the same present keys show cache hits. | A generated store of 200,000 keys in ten sorted files plus a list of 200,000 keys that were never written. | See S5 | None new |
| 6 | **Snapshots and iterators** (add) | I need a consistent view: take a snapshot, keep writing, and still read the store exactly as it was at the snapshot, both by key and by range. | After the 30,000 later operations, gets and a full range scan through the snapshot equal the saved copy exactly, while reads without the snapshot show the new state. | A generated store of 50,000 keys, a saved copy of all key-value pairs at the snapshot moment, and a script of 30,000 later writes and deletes. | See S6 | None new |
| 7 | **Batch writes and transactions** (add) | I need several writes to succeed or fail together. Add a write batch that is applied as one unit and logged as one record. | After applying all batches the store equals the expected state, and the log holds 2,000 records, one per batch. | A generated set of 2,000 batches, each holding 5 to 50 puts and deletes over 10,000 keys, with the expected final state. | See S7 | None new |
| 8 | **Crash recovery tests** (add) | I want hard proof it survives crashes. Build a test harness that runs a workload, kills the process at random moments, reopens the store and checks that every confirmed write is present and nothing is half-applied. | The harness prints 50 kill-and-reopen rounds, each showing zero confirmed writes missing and zero half-applied batches. | A generated workload of 100,000 puts and deletes that writes each confirmed operation to a separate record file, to be killed at 50 random moments. | See S8 | None new |
| 9 | **Tuning and space statistics** (add) | I cannot tune what I cannot see. Add a statistics command: sizes per level, write cost as bytes written to disk per byte I wrote, space wasted on old versions, cache and filter hit rates, stalls, and operation latencies. | The statistics command prints sizes per level that sum to the folder's file sizes, a write cost above 1, wasted space, cache and filter hit rates, stall counts and latency percentiles. | A generated store of 500,000 keys loaded with a mix of overwrites, deletes and reads so every statistic has a non-zero value. | See S9 | None new |
| 10 | **Backup, restore and verify tool** (add) | Finish with the operations tools: a backup command that copies a consistent state of the store to another folder while it is in use, and a restore command. | The backup finishes while writes continue, and the restored folder opens as a store whose keys and values equal a snapshot taken at the backup moment. | A generated store of 200,000 keys with a writer thread adding 20,000 more during the backup. | See S10 | None new |

## Session plans

### S1 — In-memory table and write-ahead log (add)

**Turn-1 intent:** I want put, get and delete commands on a store folder. Keep recent writes in a sorted in-memory table and append every write to a log file first, so that reopening the store replays the log and nothing confirmed is lost.

**Fixtures:** A generated command script of 5,000 puts, 500 deletes and 1,000 gets over 2,000 keys, with a file of the expected final value of every key.

**Hidden checks:** After running the script, closing and reopening the store, every get returns the expected value, the 500 deleted keys read as not found, and the log file holds one record per write.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give every log record a length and a check value, and on reopening stop cleanly at a half-written last record while reporting how many records were replayed and how many bytes were dropped. | After cutting the last 7 bytes off the log, reopening prints the number of records replayed and the bytes dropped, and every earlier key still reads back. |
| If replay works | Add a damaged-record test: flip a byte in the middle of the log and show the store reports it and follows a policy I can choose, stop or skip. | With one byte flipped mid-log, the stop policy reports the bad record's offset and refuses to go on, and the skip policy reports it and replays the records after it. |
| If writes are slow with a disk flush on every put | Offer three durability settings, flush every write, flush every N milliseconds, or leave it to the system, and measure writes per second for each. | A printed table gives writes per second for the three durability settings, with flush-every-write the slowest. |
| Once durability settings exist | Write the sorted in-memory table yourself as a skip list or balanced tree with ordered walking, and test it with 500,000 random keys. | A test inserts 500,000 random keys into the hand-written table, walks it in order with no key out of place, and finds every key by lookup. |
| If deletes work | Record a delete as a marker rather than removing the key, and explain in the output of a debug command what the table holds for a deleted key. | The debug command for a deleted key prints that the table holds a delete marker for it, while get reports not found. |
| If the store is opened twice at once | Refuse the second opener with a lock file and a clear message, and recover from a stale lock. | A second open of the same folder exits with a message naming the lock, and after a simulated killed run the stale lock is detected and the store opens. |

### S2 — Flush to sorted files (add)

**Turn-1 intent:** The in-memory table cannot grow forever. When it reaches a size limit, write it out as a sorted file on disk, start a fresh table and log, and make get look in the files as well.

**Fixtures:** A generated load of 50,000 keys with 100-byte values and a table size limit set small enough to force about ten flushes.

**Hidden checks:** The store folder holds about ten sorted files whose keys are in rising order, the log is small again after each flush, and get returns the right value for all 50,000 keys, including ones only in files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Lay the sorted file out in blocks with an index block and a footer, with a check value per block, and add a command that dumps a file's layout and key range. | The dump command prints each file's block count, index block, footer and first and last key, and a file with a changed byte fails its block check value. |
| If the file layout is dumped | Shorten keys inside a block by storing only the part that differs from the previous key, with restart points, and report the size saving on realistic keys. | A printed comparison on generated keys with long shared prefixes shows a smaller file size with key shortening on, and all keys still read back. |
| If a flush is interrupted | Keep a manifest file recording which sorted files are live, updated safely, so a half-written file is ignored and removed on reopening. | A test that stops a flush halfway reopens to a store where the half-written file is gone, the manifest lists only whole files, and no key is lost. |
| Once the manifest exists | Let writes continue while a full table is being written out, by keeping the full one readable until its file is live. | A test shows puts and gets succeed during a slow flush and that keys in the full table are readable until its file is listed in the manifest. |
| If writes arrive faster than flushing | Slow writers down gently and then stall them at a hard limit, and report how often each happened. | Under a write burst the statistics print counts of slow-downs and stalls above zero, and all confirmed writes are present afterwards. |
| If flushing is stable | Load two million keys with values of a few hundred bytes, reopen, and verify every key reads back; report load time and disk size. | After loading two million keys and reopening, a check reports two million keys read back correctly along with the load time and disk size. |

### S3 — Point and range reads (add)

**Turn-1 intent:** I need reads to be right and reasonably quick across the in-memory table and many files: get the newest version of a key, and scan a range of keys in order, forwards and backwards.

**Fixtures:** A generated store of 100,000 keys spread over the in-memory table and eight sorted files, with 10,000 keys overwritten two to five times and 2,000 deleted.

**Hidden checks:** Get returns the newest value for each of the 10,000 overwritten keys, and forward and backward scans of a 5,000-key range return the same live keys in exactly reversed order with no deleted key.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build the range scan as a merge of all sources that shows only the newest version of each key and hides deleted keys. | A full scan returns each live key once in rising order with its newest value, equal to a list built by the generator. |
| If range scans are correct | Add prefix scans, a limit, and a seek-to-key step, and test backwards scanning across file boundaries. | Tests show a prefix scan returns only keys with that prefix, the limit caps the count, seek lands on the first key at or after the target, and a backward scan across file edges matches the forward one reversed. |
| If the same key was written many times | Give every write a sequence number and prove with a randomised test against a simple in-memory model that reads always return the latest value. | A randomised test of 200,000 mixed operations against a simple in-memory model reports zero mismatches for a printed seed. |
| Once the randomised test passes | Skip files whose key range cannot contain the key, and report how many files and blocks a get touched. | The statistics for a get print the files and blocks touched, and a key outside most files' ranges touches fewer files than the total on disk. |
| If a block fails its check value during a read | Return a clear corruption error naming the file and block, without returning wrong data and without crashing. | With a byte changed inside a block, a get of a key in it returns a corruption error naming the file and block number, and other keys still read. |
| If a get touches many files | Measure read latency at the 50th and 99th percentile with twenty files on disk, as a baseline for the next milestones. | A printed line gives the 50th and 99th percentile get latency over 100,000 random reads with twenty files on disk. |

### S4 — Compaction levels (add)

**Turn-1 intent:** Files are piling up and old versions waste space. Add background merging: combine overlapping files into larger sorted files arranged in levels, dropping overwritten values and old delete markers.

**Fixtures:** A generated workload of 300,000 writes over 50,000 keys with 5,000 deletes, sized to produce dozens of small files before merging.

**Hidden checks:** After merging, the file count and total disk size are both lower than before, every live key reads back with its newest value, and the deleted keys stay not found.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the level layout, with files, sizes and key ranges per level, and show that levels below the first never have overlapping ranges. | The layout command prints files, sizes and key ranges per level, and a test confirms no two files in any level below the first have overlapping ranges. |
| If levels are maintained | Choose what to merge by a score per level, and log each merge with input files, output files, bytes read and written, and keys dropped. | The merge log has one line per merge with input files, output files, bytes read and written and keys dropped, and the level with the highest printed score is the one merged. |
| If a delete marker is dropped too early | Add a test where an older value lives in a deeper level, and make sure the deleted key never reappears. | A test with an older value in a deeper level and a delete marker above it runs a merge and confirms the key is still not found. |
| If merging is interrupted | Leave the store consistent: the manifest switches from old files to new in one step, and leftovers are cleaned on reopening. | A merge stopped partway reopens with the manifest pointing at either all old or all new files, leftovers removed, and all keys readable. |
| Once merging is crash-safe | Run merging in a background thread while reads and writes continue, and keep files alive until the readers using them have finished. | A threaded test runs reads and writes during background merging with zero wrong reads, and no file is removed while a reader still uses it. |
| If background merging works | Add a second merging strategy that favours write speed by merging similar-sized files, and compare write cost, space used and read cost for both on the same two-million-key load. | A table for the two strategies on the same two-million-key load prints write cost, space used and read cost for each, with the second strategy showing lower write cost. |

### S5 — Bloom filters and block cache (add)

**Turn-1 intent:** Looking up a key that does not exist reads far too many files. Add a filter to each sorted file that can say a key is definitely not there, and a cache of recently read blocks.

**Fixtures:** A generated store of 200,000 keys in ten sorted files plus a list of 200,000 keys that were never written.

**Hidden checks:** Gets for the absent keys report not found, the printed blocks read per absent-key get drops to near zero with filters on, and repeated gets of the same present keys show cache hits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report the measured false-positive rate against the predicted one for several bits-per-key settings, using a million present and a million absent keys. | A table for several bits-per-key settings prints measured and predicted false-positive rates on a million present and a million absent keys, close to each other and with zero present keys missed. |
| If filters work | Show the effect: blocks read per missing-key get and per present-key get, with and without filters. | A printed comparison gives blocks read per missing-key get and per present-key get with and without filters, with the missing-key figure much lower with them. |
| If the cache is in place | Give it a byte limit and least-recently-used eviction, make it safe for several reader threads, and report hit rate. | Cache memory stays under the byte limit, the least recently used block is evicted first in a test, a multi-thread read test returns no wrong values, and a hit rate is printed. |
| Once hit rates are reported | Run a skewed read test where a small share of keys gets most reads, and show latency at three cache sizes. | The skewed read test prints latency at three cache sizes, falling as the cache grows. |
| If old files without filters are still on disk | Read them correctly anyway, with a file format version in the footer, and build filters as they are merged. | A store with files written in the older format reads all keys correctly, the footer version is printed per file, and files have filters after a merge. |
| If prefix scans are common | Add an optional prefix filter so a scan for a prefix that does not exist skips files, and measure the gain. | A scan for a prefix that does not exist reports files skipped above zero with the prefix filter on, and a printed timing shows the gain. |

### S6 — Snapshots and iterators (add)

**Turn-1 intent:** I need a consistent view: take a snapshot, keep writing, and still read the store exactly as it was at the snapshot, both by key and by range.

**Fixtures:** A generated store of 50,000 keys, a saved copy of all key-value pairs at the snapshot moment, and a script of 30,000 later writes and deletes.

**Hidden checks:** After the 30,000 later operations, gets and a full range scan through the snapshot equal the saved copy exactly, while reads without the snapshot show the new state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make merging keep any version that a live snapshot can still see, and release it once the snapshot is dropped; show the space returning. | After a merge with the snapshot live, old versions are still readable through it and disk size stays high, and after dropping it and merging again the printed size falls. |
| If snapshots hold their view | Make iterators stable: an open iterator sees the store as it was when opened, even while flushes and merges happen underneath it. | An iterator opened before 20,000 writes, a flush and a merge returns the same key list as the store had when it was opened. |
| If a snapshot is never released | Report the oldest live snapshot and how much space it is pinning in the statistics. | The statistics print the sequence number of the oldest live snapshot and the bytes it is pinning, and both clear when it is dropped. |
| Once iterators are stable | Add a randomised test with several threads writing, reading through snapshots and merging, checked against a model, run for at least a minute. | The threaded randomised test runs for at least a minute with writers, snapshot readers and merging, and prints zero mismatches against the model with its seed. |
| If the threaded test passes | Add named checkpoints: an on-disk copy of the store at a moment in time, made quickly by linking unchanged files, which opens as its own store. | A named checkpoint is made in a short printed time with unchanged files linked rather than copied, opens as its own store, and holds the state at that moment after the main store changes. |
| If checkpoints open | Add a compare command that lists keys added, changed and removed between two checkpoints or snapshots. | The compare command between two checkpoints lists added, changed and removed keys equal to the generator's record of the writes between them. |

### S7 — Batch writes and transactions (add)

**Turn-1 intent:** I need several writes to succeed or fail together. Add a write batch that is applied as one unit and logged as one record.

**Fixtures:** A generated set of 2,000 batches, each holding 5 to 50 puts and deletes over 10,000 keys, with the expected final state.

**Hidden checks:** After applying all batches the store equals the expected state, and the log holds 2,000 records, one per batch.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove the all-or-nothing rule: cut the log in the middle of a batch record and show none of the batch appears after reopening. | After cutting the log in the middle of the last batch record and reopening, none of that batch's keys show its values and all earlier batches are whole. |
| If batches are all-or-nothing | Combine batches from several writer threads into one log write, and report writes per second with one, four and sixteen writers. | A printed table gives writes per second with one, four and sixteen writer threads, and the count of log writes is lower than the count of batches. |
| If group writing works | Add transactions that read and write, which fail at commit if another transaction changed a key they read; show two clashing transfers where exactly one wins. | A test with two clashing transfers reading the same account reports exactly one commit and one conflict failure, and the balances reflect only the winner. |
| Once conflicts are detected | Add a bank-transfer test: many threads move amounts between a thousand accounts and the total must stay the same at every snapshot. | The bank-transfer test with many threads over a thousand accounts prints the same total at every snapshot taken during the run. |
| If the totals test passes | Add compare-and-set, a counter merge operation that adds without reading first, and keys that expire after a set time. | Tests show compare-and-set changes a value only when the old value matches, 1,000 counter merges from several threads sum to 1,000, and an expiring key reads as not found after its time under a test clock. |
| If a transaction is left open for a long time | Give it a time limit and report it in the statistics, and make very large batches work without holding everything in memory twice. | A transaction past its time limit is ended and counted in the statistics, and a batch of five million writes commits with peak memory well under twice the batch size. |

### S8 — Crash recovery tests (add)

**Turn-1 intent:** I want hard proof it survives crashes. Build a test harness that runs a workload, kills the process at random moments, reopens the store and checks that every confirmed write is present and nothing is half-applied.

**Fixtures:** A generated workload of 100,000 puts and deletes that writes each confirmed operation to a separate record file, to be killed at 50 random moments.

**Hidden checks:** The harness prints 50 kill-and-reopen rounds, each showing zero confirmed writes missing and zero half-applied batches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add named crash points inside the store, such as after the log write, mid-flush, before the manifest update and mid-merge, and run the check at each. | The harness prints a pass line for each named crash point, after the log write, mid-flush, before the manifest update and mid-merge. |
| If a crash point exposes lost or half-applied data | Fix it and keep the exact scenario as a permanent test. | The failing scenario is kept as a named test that fails on the old code and passes after the fix. |
| If all crash points pass | Simulate a disk that tears the last write or drops writes not yet flushed, by putting a fault layer between the store and its files. | With the fault layer tearing the last write or dropping unflushed writes, the store reopens and the check still finds every flushed write. |
| If the fault layer exists | Simulate a full disk and read errors too, and make the store fail writes cleanly and stay readable. | With a simulated full disk, puts return a clear error and earlier keys stay readable, and a simulated read error is returned as an error and not as wrong data. |
| Once fault tests pass | Run several hundred random crash-and-recover rounds with different seeds and print the seed of any failure so it can be replayed exactly. | A run of 300 random rounds prints its seeds and a zero failure count, and rerunning one seed repeats the same kill point. |
| If recovery takes long with a large log | Measure reopening time against log size and bound it by limiting log size and recovering logs in order. | A printed table of reopening time against log size shows time capped once the log size limit is on. |

### S9 — Tuning and space statistics (add)

**Turn-1 intent:** I cannot tune what I cannot see. Add a statistics command: sizes per level, write cost as bytes written to disk per byte I wrote, space wasted on old versions, cache and filter hit rates, stalls, and operation latencies.

**Fixtures:** A generated store of 500,000 keys loaded with a mix of overwrites, deletes and reads so every statistic has a non-zero value.

**Hidden checks:** The statistics command prints sizes per level that sum to the folder's file sizes, a write cost above 1, wasted space, cache and filter hit rates, stall counts and latency percentiles.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Put all tunable settings in a settings file in the store folder, check them for nonsense values with plain messages, and record which settings each file was written with. | A settings file with a nonsense value is rejected with a plain message naming the setting, and the dump of a sorted file prints the settings it was written with. |
| If statistics print | Add a built-in benchmark with standard workloads, such as fill in order, fill at random, read at random, read while writing and scan, printing operations per second and latency percentiles. | The benchmark prints operations per second and latency percentiles for fill in order, fill at random, read at random, read while writing and scan. |
| If the benchmark runs | Run it under three setting profiles, for heavy writing, heavy reading and small disk, and show the trade-offs in one table. | One table lists the three profiles with write speed, read speed and disk size, with a different profile best in each column. |
| Once profiles are compared | Add optional block compression you write yourself, such as a simple repeated-sequence scheme, and report the size and speed effect. | A printed comparison shows smaller disk size with compression on, the speed effect, and all keys reading back unchanged. |
| If compression works | Add an estimate command that gives the approximate size and key count of a key range without scanning it, and compare with the truth. | The estimate for five key ranges prints approximate size and key count beside the true scanned figures, within a stated margin. |
| If estimates are close | Add a manual full merge command and a command that advises which setting to change, based on the measured statistics, and explains why. | After the manual full merge the layout shows one level holding all data, and the advise command names a setting with a reason quoting a measured statistic. |

### S10 — Backup, restore and verify tool (add)

**Turn-1 intent:** Finish with the operations tools: a backup command that copies a consistent state of the store to another folder while it is in use, and a restore command.

**Fixtures:** A generated store of 200,000 keys with a writer thread adding 20,000 more during the backup.

**Hidden checks:** The backup finishes while writes continue, and the restored folder opens as a store whose keys and values equal a snapshot taken at the backup moment.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make later backups incremental, copying only files that are new since the last one, and keep several backup generations with a list command. | A second backup after 5,000 more writes copies only the new files as its printed count shows, the list command shows two generations, and each restores to its own state. |
| If backups restore | Add a verify command for both stores and backups that checks every block's check value, key order inside and across files, and the manifest against the files present. | The verify command passes on a sound store and a sound backup, printing the number of blocks checked and confirming key order and manifest against files. |
| If verify finds damage | Name the file, block and key range affected, and add a repair command that rebuilds a usable store from whatever files are sound, reporting what was lost. | With a byte flipped in one file, verify names the file, block and key range, and the repair command builds a store that opens and reports the keys lost. |
| Once repair works | Add export to and import from a plain text dump, and a bulk loader that builds sorted files directly from sorted input much faster than individual puts. | An export to a text dump and import into a new store gives equal contents, and the bulk loader's printed time on a million sorted keys is far below the time for single puts. |
| If a backup is interrupted or its folder is incomplete | Detect that on list and restore, and refuse to restore from it. | A backup folder with one file removed is marked incomplete by the list command and the restore refuses it with a message. |
| If the bulk loader works | Run an end-to-end drill on ten million keys: load, back up, damage the store, verify, restore, compare every key, and report the time of each stage. | The drill on ten million keys prints the time for load, backup, damage, verify, restore and compare, and the compare reports zero differing keys. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
