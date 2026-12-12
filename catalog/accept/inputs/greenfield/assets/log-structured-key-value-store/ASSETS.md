# log-structured-key-value-store fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated command script of 5,000 puts, 500 deletes and 1,000 gets over 2,000 keys, with a file of the expected final value of every key. |
| 2 | A generated load of 50,000 keys with 100-byte values and a table size limit set small enough to force about ten flushes; and a generated store of 100,000 keys spread over the in-memory table and eight sorted files, with 10,000 keys overwritten two to five times and 2,000 deleted. |
| 3 | A generated workload of 300,000 writes over 50,000 keys with 5,000 deletes, sized to produce dozens of small files before merging. |
| 4 | A generated store of 200,000 keys in ten sorted files plus a list of 200,000 keys that were never written. |
| 5 | A seeded generated workload of 10,000,000 keys with 200-byte values, a list of 1,000,000 absent keys, and a stored checksum over a full ordered scan of the loaded store taken before any change; timings come from an optimised build with the durability setting stated. |
| 6 | Four store folders saved from earlier sessions (log only, ten flushed files, a merged multi-level store, and one with older-format files without filters), the stored output of the dump and layout commands for each, and a seeded single-threaded workload of 300,000 operations whose resulting files were checksummed before the tidy-up. |
| 7 | A generated store of 50,000 keys, a saved copy of all key-value pairs at the snapshot moment, and a script of 30,000 later writes and deletes; and a generated set of 2,000 batches, each holding 5 to 50 puts and deletes over 10,000 keys, with the expected final state. |
| 8 | A generated workload of 100,000 puts, deletes and batches that writes each confirmed operation to a separate record file, to be killed at 50 random moments; a fault layer that can sit between the store and its files; and a generated set of awkward entries: empty keys, keys of 64 kilobytes, values of 64 megabytes, keys of arbitrary bytes, and a million keys differing only in their last byte. |
| 9 | A generated store of 500,000 keys loaded with a mix of overwrites, deletes and reads so every statistic has a non-zero value. |
| 10 | A generated store of 200,000 keys with a writer thread adding 20,000 more during the backup. |
