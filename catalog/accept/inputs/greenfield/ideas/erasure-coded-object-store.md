# erasure-coded-object-store — Erasure-coded object store

## Persona

Storage engineer who has each change tried against simulated disks that are pulled, corrupted and refilled on purpose, and reports the checksums, repair counts and timings the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder holds a Cargo binary project, shardstore, with src/main.rs. Its first smoke check splits the 12-byte text "hello shards" into 4 data fragments and 2 coded fragments, throws away any 2, rebuilds the text and prints it with the fragment sizes. Use only the Rust standard library, with no outside crates and no network access. Simulated disks, generated objects and reports go in scratch/, which is not kept in the repository and is kept under 30 MB in total.

## Product thinking

I need an object store that cuts every object into data fragments plus extra coded fragments, spreads them over a set of disks, and can lose several disks without losing a byte. The disks are simulated as folders so that failures, silent corruption and interrupted writes can be produced on demand. The hard part is everything around the arithmetic: writes that stop halfway, fragments that rot without any error, repairs that must not make things worse, moving data when disks are added or retired, and proving by checksums after every upheaval that each object is still whole. The finished product has the finite-field coding itself, put, get, delete and range reads, a crash-safe metadata journal, degraded reads, scrubbing, repair, placement that respects failure groups, rebalancing, large objects in stripes, locally repairable codes, and a long failure simulation with a durability report.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Finite-field coding and recovery** (add) | Let's build an erasure-coded object store in Rust, called shardstore, that splits objects into coded fragments across simulated disks and survives losing some of them. The first job is the coding alone, with no disks yet: arithmetic in the field of 256 elements, an encoder that turns k data fragments into m extra ones, and a decoder that rebuilds the data from any k of the k plus m. I want commands to encode a file into fragment files and to decode from whichever fragments are present. | For 6 plus 3 every one of the 84 ways of keeping 6 fragments decodes to a file with the original checksum, for all six sizes; decoding with only 5 fragments is refused with a count of what is missing; field multiplication agrees with a slow bit-by-bit reference for all 65,536 pairs. | Generated files of 0, 1, 4,095, 4,096, 65,537 and 1,000,000 bytes from fixed seeds, coded with 4 plus 2, 6 plus 3 and 10 plus 4 fragments. | See S1 | None new |
| 2 | **Objects on simulated disks** (add) | Now the store itself. A store is a set of simulated disks, each a folder with a capacity and an identity file, and a metadata area. I need to create a store with a number of disks and a coding setting, put an object under a name, get it back, list and delete, with each object's fragments placed on different disks, to begin with simply by taking the disks in turn. Every get must verify a whole-object checksum before handing anything back. | All 300 objects come back with matching checksums; no disk holds two fragments of the same object; the status command prints per-disk used and free bytes that sum to the fragment files actually present; deleting 100 objects frees their space. | A store of 12 simulated disks of 2 MB each with 6 plus 3 coding, and 300 generated objects from 100 bytes to 200,000 bytes (about 9 MB of data, 14 MB on disk). | See S2 | None new |
| 3 | **Metadata that survives interruption** (reliability) | Before failures of disks, I want the store safe against failures of the program. Go looking for every point where stopping halfway through a put, overwrite or delete could leave the store wrong: metadata pointing at fragments that are not there, fragments nobody points at, an index half-written. Put the metadata changes through a journal that is replayed on open, kill the operation at every step in tests, and fix whatever you find, telling me what it was. | For every stopping point in the workload, several thousand in all, reopening gives a store where each object is entirely the old or entirely the new version with a correct checksum, no metadata entry lacks its fragments, and orphan fragments are found and removed; the faults found are listed with their tests. | A test layer over the file calls that can stop after the N-th write, rename or flush and can drop writes that were not flushed; a scripted workload of 400 puts, overwrites and deletes on a 12-disk store. | See S3 | None new |
| 4 | **Disk loss, scrubbing and repair** (add) | Time to lose disks. I need commands to fail a simulated disk, wipe it, or flip bytes in some of its files without telling the store. Gets must still succeed from the surviving fragments, a scrub must walk every fragment verifying checksums and report what is missing or rotten, and a repair must rebuild lost fragments onto healthy disks until every object is back at full strength. | With 3 disks failed every get still returns the right checksum and reports itself as a degraded read; scrub lists exactly the 50 corrupted fragments plus those on failed disks; after repair onto the 9 healthy disks plus 3 fresh ones every object again has 9 good fragments on 9 distinct disks and a second scrub is clean. | The 12-disk store with 300 objects, a script that fails 3 disks outright and flips single bytes in 50 fragment files on other disks, and the list of original object checksums. | See S4 | None new |
| 5 | **Failure-group placement and rebalancing** (add) | Taking disks in turn was fine to start with, but real disks sit in machines and racks that fail together, come in different sizes, and get added and retired. I need placement computed from the object name and a map of the disks, weighted by capacity, never putting two fragments of an object in the same failure group when there are enough groups, and moving as little data as possible when the map changes. Then a rebalance that carries out the moves safely. | Every object has its 8 fragments in 8 different groups; fill levels of disks are within 10 percent of each other relative to capacity; after adding a ninth group the share of fragments that move is within a few points of the ideal one ninth; losing any whole group leaves every object readable. | A store of 24 disks in 8 groups of 3 with mixed capacities of 1 and 2 MB, 500 objects of up to 100,000 bytes with 6 plus 2 coding, and scripted changes: add a group, retire a disk, double one disk's weight. | See S5 | None new |
| 6 | **Retiring the take-turns placement** (remove) | The original take-the-disks-in-turn placement and its per-object location table are still in the code beside the computed placement, and stores made in the early sessions still use them. I want that first method gone for good. Convert existing stores to computed placement, move everything that leaned on the old table, the inspect command, repair ordering, range reads and the metadata rebuild, onto the map, and delete the old code and its options. | Each of the three stores converts in place, with interruptions at 100 points tested, and afterwards every object's checksum matches, scrub is clean and placement follows the map; the option and the code for the old method no longer exist, shown by a search of the source in a test; the index is smaller by a printed amount. | Three stores created with the take-turns method (12 disks with 300 objects, one with 2 failed disks, one mid-repair), their object checksum lists, and the complete test suite. | See S6 | None new |
| 7 | **Striped large objects and local repair** (add) | Two things for bigger data. First, large objects should be cut into stripes that are coded independently, so a range read or a repair touches only the stripes it needs, and appends and partial overwrites become possible. Second, repairing one lost fragment currently reads k others; add a code with local groups, where each small group of data fragments has its own extra fragment, so a single loss is repaired from just the few fragments in its group, with global extra fragments for the worse cases. | A single lost fragment under the local code is repaired by reading 6 fragments, not 12, with the count printed; every 3-fragment loss pattern decodes; of the 1,820 four-fragment patterns the decoder recovers exactly those that are recoverable in principle, the number being confirmed by a separate matrix rank check; range reads touch only the covering stripes. | Objects of 1 to 6 MB stored in stripes of 256 KB on the 24-disk store, and a code of 12 data fragments in 2 local groups of 6 with 2 local and 2 global extra fragments, with all 1,820 four-fragment loss patterns enumerated. | See S7 | None new |
| 8 | **Coding throughput and parallel repair** (optimise) | Encoding, decoding and repair are now the slow part. Measure them on 64 MB of generated data held in memory and never written out, for 6 plus 3, 10 plus 4 and the local code, and also time a full-disk repair on the 24-disk store. Tell me where the time goes, the field multiplication, the matrix work, copying, checksums or file handling, then speed it up and report megabytes per second before and after with identical fragments. | The results file gives encode, decode-with-losses and single-fragment repair speeds before and after for the three codes; all fragment checksums are identical to those recorded before the work; the full-disk repair time is lower by a printed factor. | 64 MB of seeded random bytes generated in memory for the coding measurements, and the 24-disk store with 500 objects for the repair timing; only a small results file is written. | See S8 | None new |
| 9 | **Untangling codes, layout and operations** (refactor) | Put, get, repair, scrub, rebalance and conversion each contain their own copy of the logic for which fragments to read, how to decode a stripe and how to write fragments safely, and the two code families are told apart by scattered conditions. Reorganise so that a code is one interface (encode, plan a repair for a loss pattern, decode), fragment reading and writing is one layer, and each operation is expressed on top of those. Adding a third code should then touch one place. Behaviour must not change at all. | The whole test suite passes; run on copies of the six stores, every command prints byte-identical output before and after apart from timings, and the fragment files written by a fixed workload are byte-identical; coding speeds are within 5 percent of the earlier results file. | Six saved stores from earlier sessions in known states (healthy, 2 disks failed, mid-rebalance, versioned objects, packed tiny objects, mixed codes) with recorded outputs of status, inspect, scrub and repair for each. | See S9 | None new |
| 10 | **Long failure simulation and durability report** (add) | Last, the proof. I want a simulation that runs the real store through months of pretend time: disks failing at random at a rate I set, silent corruption, replacements arriving after a delay, a workload of puts, overwrites and deletes going on throughout, and scrub and repair working at their limited rates. A separate, simple record of what every object should contain is the judge. At the end, a durability report: objects lost, the closest calls, repair times, and an estimate of yearly loss chance compared with a calculation. | Under the mild setting the run ends with zero objects lost and every object matching the judge's checksum; under the brutal one the lost objects reported equal exactly those the judge finds unreadable; the same seed gives the same event list and report twice; the closest-call table shows the lowest spare-fragment count reached. | A 24-disk store of 1 MB disks with 400 small objects, a simulated year in hourly steps from fixed seeds, failure settings from mild (2 disk failures a year) to brutal (one a day with 3-day replacement), all within the scratch/ size rule. | See S10 | None new |

## Session plans

### S1 — Finite-field coding and recovery (add)

**Turn-1 intent:** Let's build an erasure-coded object store in Rust, called shardstore, that splits objects into coded fragments across simulated disks and survives losing some of them. The first job is the coding alone, with no disks yet: arithmetic in the field of 256 elements, an encoder that turns k data fragments into m extra ones, and a decoder that rebuilds the data from any k of the k plus m. I want commands to encode a file into fragment files and to decode from whichever fragments are present.

**Fixtures:** Generated files of 0, 1, 4,095, 4,096, 65,537 and 1,000,000 bytes from fixed seeds, coded with 4 plus 2, 6 plus 3 and 10 plus 4 fragments.

**Hidden checks:** For 6 plus 3 every one of the 84 ways of keeping 6 fragments decodes to a file with the original checksum, for all six sizes; decoding with only 5 fragments is refused with a count of what is missing; field multiplication agrees with a slow bit-by-bit reference for all 65,536 pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every combination decodes | Make the coding matrix one where the data fragments are stored unchanged and any k rows are invertible, and prove that by test for the sizes I use, not by assumption. | For 4 plus 2, 6 plus 3 and 10 plus 4 a test inverts every k-row selection (15, 84 and 1,001 of them) without meeting a singular matrix, and the first k fragments equal the plain data. |
| With the matrix proven | Handle sizes that do not divide evenly: record the true length, pad the last fragment, and make sure a zero-byte object and a one-byte object round-trip. | The 0, 1 and 4,095 byte files decode to exactly their original lengths, and the fragment header shows the true length. |
| Next, for speed of the field arithmetic | Replace per-byte multiplication with tables built once, logarithm and antilogarithm tables or a full product table, and multiply whole slices by a constant in one call. | Encoding the 1,000,000 byte file is at least 5 times faster than the bit-by-bit version, with identical fragment checksums, and both timings are printed. |
| Should only one fragment be missing | Rebuild a single lost fragment directly from k others without decoding the whole object first, for use by repair later. | Each of the 9 fragments of a 6 plus 3 object is rebuilt in turn from 6 others and matches its original checksum. |
| Given fragments on their own | Give each fragment file a header with object id, fragment number, the k and m used, the length and a checksum of the payload, and refuse to decode from a set that mixes objects or settings. | Decoding with one fragment swapped in from another object is refused naming the odd fragment, and a fragment with a flipped payload byte is rejected by its checksum and treated as missing. |
| Once headers are checked | When more than k fragments are present and one is wrong without its checksum saying so, find the liar by decoding from different subsets and comparing. | With 8 of 9 fragments present and one altered together with its checksum, the decoder names the altered fragment number and returns the correct file. |

### S2 — Objects on simulated disks (add)

**Turn-1 intent:** Now the store itself. A store is a set of simulated disks, each a folder with a capacity and an identity file, and a metadata area. I need to create a store with a number of disks and a coding setting, put an object under a name, get it back, list and delete, with each object's fragments placed on different disks, to begin with simply by taking the disks in turn. Every get must verify a whole-object checksum before handing anything back.

**Fixtures:** A store of 12 simulated disks of 2 MB each with 6 plus 3 coding, and 300 generated objects from 100 bytes to 200,000 bytes (about 9 MB of data, 14 MB on disk).

**Hidden checks:** All 300 objects come back with matching checksums; no disk holds two fragments of the same object; the status command prints per-disk used and free bytes that sum to the fragment files actually present; deleting 100 objects frees their space.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 300 objects round-trip | Refuse a put cleanly when there is not room for all its fragments on enough distinct disks, leaving nothing half-written, and say how much is free where. | Filling the store until a put is refused leaves no orphan fragment files, shown by a count of fragment files equal to 9 times the object count. |
| With full stores handled | Keep object metadata, name, size, checksum, coding setting and the disk of each fragment, in an index that opens quickly, with names of any bytes except the zero byte and lookups by prefix. | Listing by a prefix returns exactly the 37 generated names that share it, in byte order, and a name with spaces, slashes and non-ASCII text round-trips. |
| Next, to stream objects through | Put and get should work in fixed-size pieces so a 6 MB object never needs more than a small buffer, with the checksum computed as it goes. | A 6 MB object is stored and fetched with a printed peak buffer under 1 MB and a matching checksum. |
| Should an object be put again under the same name | Decide what an overwrite means and make it safe: the old version stays readable until the new one is fully stored, then its fragments are released. | A reader started before an overwrite finishes gets the complete old content, a reader after gets the new, and the old fragments are gone afterwards. |
| Once overwrites are orderly | Let each object choose its own coding setting at put time, and store small objects below a threshold as plain copies on m plus 1 disks, since coding a 100-byte object is waste. | A store holding 4 plus 2, 10 plus 4 and copied small objects returns all of them correctly, and status prints the space overhead per setting. |
| For seeing what is where | Add an inspect command that shows, for an object, each fragment's disk, file, size and checksum state, and for a disk, the objects with a fragment on it. | Inspecting an object lists 9 fragments on 9 distinct disks, and the per-disk listing counts sum to 9 times the number of coded objects. |
| Before leaving the basic store | Read a byte range of an object without fetching all of it, touching only the data fragments that cover the range when they are healthy. | A 1,000-byte range from the middle of a 200,000 byte object matches the same slice of the original and the output shows only 1 or 2 fragments were read. |

### S3 — Metadata that survives interruption (reliability)

**Turn-1 intent:** Before failures of disks, I want the store safe against failures of the program. Go looking for every point where stopping halfway through a put, overwrite or delete could leave the store wrong: metadata pointing at fragments that are not there, fragments nobody points at, an index half-written. Put the metadata changes through a journal that is replayed on open, kill the operation at every step in tests, and fix whatever you find, telling me what it was.

**Fixtures:** A test layer over the file calls that can stop after the N-th write, rename or flush and can drop writes that were not flushed; a scripted workload of 400 puts, overwrites and deletes on a 12-disk store.

**Hidden checks:** For every stopping point in the workload, several thousand in all, reopening gives a store where each object is entirely the old or entirely the new version with a correct checksum, no metadata entry lacks its fragments, and orphan fragments are found and removed; the faults found are listed with their tests.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every stopping point reopens cleanly | Harden the journal itself: each record with a length and checksum, a torn last record ignored, a damaged record in the middle reported and not skipped silently. | Truncating the journal at every byte of its last record always reopens to the state before that record, and a flipped byte in a middle record stops the open with the record number. |
| With records protected | Stop the journal growing for ever: fold it into the index at intervals, safely against being interrupted during the fold, and keep open time flat. | After 20,000 operations the journal is under 1 MB, open time is printed as under 200 ms, and stopping at each step of a fold loses nothing. |
| Where metadata could itself be lost | The metadata area is one point of failure. Keep copies of the journal and index on three of the disks, agree by majority on open, and repair the laggard. | Removing the metadata from any one of the three disks, or damaging it, still opens the store with all objects listed, and the damaged copy is rewritten. |
| Should the metadata be gone entirely | Rebuild the index from the fragment headers on the disks alone, picking the newest complete version of each object, and report anything that cannot be made whole. | With all three metadata copies deleted, the rebuild recovers all 300 objects with matching checksums and lists zero unrecoverable. |
| Next, for two programs at once | Make sure a second process opening the store for writing is refused while the first holds it, that a stale lock left by a killed process is detected, and that read-only opens are allowed. | A second writer exits with a message naming the holder, a lock from a dead process id is taken over with a notice, and a read-only open lists objects during a write. |

### S4 — Disk loss, scrubbing and repair (add)

**Turn-1 intent:** Time to lose disks. I need commands to fail a simulated disk, wipe it, or flip bytes in some of its files without telling the store. Gets must still succeed from the surviving fragments, a scrub must walk every fragment verifying checksums and report what is missing or rotten, and a repair must rebuild lost fragments onto healthy disks until every object is back at full strength.

**Fixtures:** The 12-disk store with 300 objects, a script that fails 3 disks outright and flips single bytes in 50 fragment files on other disks, and the list of original object checksums.

**Hidden checks:** With 3 disks failed every get still returns the right checksum and reports itself as a degraded read; scrub lists exactly the 50 corrupted fragments plus those on failed disks; after repair onto the 9 healthy disks plus 3 fresh ones every object again has 9 good fragments on 9 distinct disks and a second scrub is clean.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After repair leaves a clean scrub | Order the repair by danger: objects with the fewest spare fragments left go first, and the report shows how many objects sat at each level of risk before and after. | With 3 disks lost the report shows a count of objects with zero spare fragments, those are repaired before any with one spare, and afterwards every object shows 3 spare. |
| With repair ordered by risk | Never let repair overwrite a good fragment or trust a bad one: verify every source fragment, verify the rebuilt fragment by decoding again, and write it under a temporary name first. | A repair run where one source fragment is silently wrong detects it, uses another source, and a test that stops repair midway leaves no partly written fragment in place. |
| Should a fourth disk fail during repair | Handle loss beyond what the code can bear honestly: say exactly which objects are unrecoverable and which fragments survive, keep the rest serving, and never report success. | Failing 4 disks at once prints the list of lost objects, whose count matches a calculation from the placement, and the exit code is non-zero. |
| Next, for a disk that comes back | A disk that was only unplugged may return with stale fragments of objects since overwritten or deleted. Recognise them by version and clear them out without touching current ones. | A disk taken out, during which 40 objects are overwritten and 20 deleted, returns and has exactly 60 stale fragments removed and its current ones kept. |
| Once returning disks are handled | Limit the load of scrub and repair: a rate in bytes per second I can set, resumable from where it stopped, with progress saved. | A scrub stopped at 40 percent resumes there and the measured rate stays within 10 percent of the limit set. |
| Given degraded reads working | Make a read that finds a bad fragment repair it on the spot when I enable that, so hot objects heal without waiting for a scrub. | Getting an object with one rotten fragment returns correct data, and a following inspect shows that fragment healthy with a new write time. |
| Unless every fragment of a disk is suspect | Track errors per disk and mark a disk as failing when its corruption count passes a threshold, steering new writes away and scheduling its contents for evacuation. | A disk with 30 planted corruptions is marked failing, receives none of the next 100 puts, and the evacuation list holds all of its fragments. |

### S5 — Failure-group placement and rebalancing (add)

**Turn-1 intent:** Taking disks in turn was fine to start with, but real disks sit in machines and racks that fail together, come in different sizes, and get added and retired. I need placement computed from the object name and a map of the disks, weighted by capacity, never putting two fragments of an object in the same failure group when there are enough groups, and moving as little data as possible when the map changes. Then a rebalance that carries out the moves safely.

**Fixtures:** A store of 24 disks in 8 groups of 3 with mixed capacities of 1 and 2 MB, 500 objects of up to 100,000 bytes with 6 plus 2 coding, and scripted changes: add a group, retire a disk, double one disk's weight.

**Hidden checks:** Every object has its 8 fragments in 8 different groups; fill levels of disks are within 10 percent of each other relative to capacity; after adding a ninth group the share of fragments that move is within a few points of the ideal one ninth; losing any whole group leaves every object readable.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After adding a group moves about a ninth | Make placement a pure calculation from the name and the map, with no per-object table needed to find fragments, and keep every past map so older objects are still found mid-move. | A test computes the location of all 4,000 fragments from names and map alone and matches the files on disk, both before and halfway through a rebalance. |
| With placement computed | Carry out a rebalance as copy, verify, switch, then delete, so an interruption at any point never reduces the number of good fragments of any object. | Stopping a rebalance at 200 random points and reopening shows every object with at least 8 good fragments each time, and it completes on resume. |
| Should there be fewer groups than fragments | Degrade gracefully: spread fragments as evenly over groups as possible, say what failures the layout can and cannot survive, and warn at store creation. | With 4 groups and 6 plus 2 coding each group holds exactly 2 fragments of every object and the status prints that one group loss is survivable and two are not. |
| Next, to retire a disk gracefully | Drain a disk that is to be removed by moving its fragments elsewhere first, without the redundancy of any object dropping during the drain. | Draining a disk holding 160 fragments ends with it empty and scrub clean, and a monitor in the test never observes an object below 8 good fragments. |
| Once drains work | Combine repair with placement: when a disk fails, rebuild its fragments at the places the new map says they belong, and avoid moving them twice when a replacement disk arrives later. | After failing a disk and later adding a replacement, the total bytes written by repair and rebalance are printed and are under 1.3 times the failed disk's contents. |
| For checking the spread of risk | Report how many objects share any given pair or triple of disks, since placement that reuses the same sets makes a few unlucky failures lose a lot. | The report prints the largest number of objects sharing any triple of groups, and it is within a factor of 2 of the even-spread figure. |

### S6 — Retiring the take-turns placement (remove)

**Turn-1 intent:** The original take-the-disks-in-turn placement and its per-object location table are still in the code beside the computed placement, and stores made in the early sessions still use them. I want that first method gone for good. Convert existing stores to computed placement, move everything that leaned on the old table, the inspect command, repair ordering, range reads and the metadata rebuild, onto the map, and delete the old code and its options.

**Fixtures:** Three stores created with the take-turns method (12 disks with 300 objects, one with 2 failed disks, one mid-repair), their object checksum lists, and the complete test suite.

**Hidden checks:** Each of the three stores converts in place, with interruptions at 100 points tested, and afterwards every object's checksum matches, scrub is clean and placement follows the map; the option and the code for the old method no longer exist, shown by a search of the source in a test; the index is smaller by a printed amount.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the three stores convert | Make opening an unconverted store with the new program a clear, safe event: refuse writes, allow reads, and print the one command that converts it. | Opening an old store read-only lists and gets objects correctly, a put is refused with the conversion command named, and nothing on disk changes. |
| With old stores handled on open | Move the metadata rebuild from fragment headers over to the map: it should now find fragments by computing where they ought to be and only sweep whole disks for strays. | Rebuilding the 500-object store reads a printed number of directories at least 5 times smaller than the full sweep and recovers every object. |
| Where tests still build stores the old way | Rewrite the test helpers and fixtures that created take-turns layouts so they describe disks and groups through the map, without thinning what the tests check. | The number of tests is not lower than before the session, all pass, and no test source mentions the removed option. |
| Once the old table is gone | Remove the fields that only the old method used from the index and fragment headers, with a version bump, and prove an index written before the session still opens. | An index file saved before the change opens and lists the same objects, and the new header is printed as 12 bytes shorter per fragment. |

### S7 — Striped large objects and local repair (add)

**Turn-1 intent:** Two things for bigger data. First, large objects should be cut into stripes that are coded independently, so a range read or a repair touches only the stripes it needs, and appends and partial overwrites become possible. Second, repairing one lost fragment currently reads k others; add a code with local groups, where each small group of data fragments has its own extra fragment, so a single loss is repaired from just the few fragments in its group, with global extra fragments for the worse cases.

**Fixtures:** Objects of 1 to 6 MB stored in stripes of 256 KB on the 24-disk store, and a code of 12 data fragments in 2 local groups of 6 with 2 local and 2 global extra fragments, with all 1,820 four-fragment loss patterns enumerated.

**Hidden checks:** A single lost fragment under the local code is repaired by reading 6 fragments, not 12, with the count printed; every 3-fragment loss pattern decodes; of the 1,820 four-fragment patterns the decoder recovers exactly those that are recoverable in principle, the number being confirmed by a separate matrix rank check; range reads touch only the covering stripes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the pattern counts agree | Choose the cheapest repair plan for any loss pattern: local repair where it suffices, global decoding otherwise, and report bytes read per byte repaired. | For one loss in each local group the plan uses two local repairs reading 12 fragments in total, and for two losses in one group it falls back to a global decode, with both plans printed. |
| With repair plans chosen | Support appending to a large object and overwriting a range in the middle, re-coding only the stripes touched, each stripe change being all-or-nothing through the journal. | Overwriting 10 bytes in a 6 MB object rewrites the fragments of 1 stripe only, and stopping at each step leaves that stripe entirely old or entirely new. |
| Should a partial overwrite change one data fragment | Update the coded fragments from the difference between old and new data without reading the other data fragments, and prove it equals a full re-encode. | After 1,000 random small overwrites updated by difference, every stripe's coded fragments are byte-identical to a fresh encode of the current data. |
| Next, to keep past versions | Keep earlier versions of an object when I ask, sharing unchanged stripes between versions, with a collection pass that frees stripes no version uses. | Five versions of a 4 MB object each changing one stripe use space for about 1 object plus 4 stripes, and deleting the middle versions frees exactly their unshared stripes. |
| Once versions share stripes | Pack many tiny objects together into shared stripes so they get coding without one set of fragment files each, with space reclaimed by compaction when objects are deleted. | Storing 5,000 objects of 200 bytes creates under 100 fragment files, all come back correct, and after deleting half and compacting the space used falls by more than 40 percent. |
| Given two code families | Move existing objects from one coding setting to another in the background, for example from 6 plus 2 to the local code, without a moment when an object has less protection than the weaker of the two. | Converting 200 objects with interruptions at 50 points keeps every object readable and at full strength of one code or the other at every reopen. |
| In case of doubt about the stored bytes | Keep a checksum per stripe and a tree of checksums per object so that any range can be verified without reading the whole object, and a single top value proves the object. | A range read verifies against at most a printed handful of checksum nodes, and changing one byte of one stripe changes the top value. |

### S8 — Coding throughput and parallel repair (optimise)

**Turn-1 intent:** Encoding, decoding and repair are now the slow part. Measure them on 64 MB of generated data held in memory and never written out, for 6 plus 3, 10 plus 4 and the local code, and also time a full-disk repair on the 24-disk store. Tell me where the time goes, the field multiplication, the matrix work, copying, checksums or file handling, then speed it up and report megabytes per second before and after with identical fragments.

**Fixtures:** 64 MB of seeded random bytes generated in memory for the coding measurements, and the 24-disk store with 500 objects for the repair timing; only a small results file is written.

**Hidden checks:** The results file gives encode, decode-with-losses and single-fragment repair speeds before and after for the three codes; all fragment checksums are identical to those recorded before the work; the full-disk repair time is lower by a printed factor.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first measurements | Multiply by a constant using two 16-entry tables indexed by the low and high half of each byte, laid out so the compiler can process many bytes per step, and process data in pieces that fit the cache. | Encode speed for 10 plus 4 rises at least threefold over the full-table version and the 65,536-pair multiplication test still passes. |
| With multiplication faster | Where a coding coefficient is 1 use a plain exclusive-or of whole machine words, and arrange the matrix so as many coefficients as possible are 1 without losing the any-k property. | The count of unit coefficients in the 6 plus 3 matrix is printed before and after, and the every-selection inversion test still finds no singular matrix. |
| Next, on the decode side | Keep inverted matrices for the loss patterns seen recently, since a failed disk produces the same pattern for thousands of stripes. | Repairing a failed disk performs a printed number of matrix inversions under 1 percent of the stripes repaired. |
| Should checksums take a large share | Speed up the checksum with a table-driven method that takes 8 bytes per step, keeping the values identical to the existing ones so stored fragments stay valid. | Checksum speed rises at least fourfold and all 4,000 stored fragment checksums still verify unchanged. |
| Once one thread is as fast as it gets | Encode stripes and repair objects on several threads with bounded memory, keeping the result independent of the thread count. | With 4 threads the full-disk repair takes under 40 percent of the single-thread time and the repaired store's scrub report is identical. |

### S9 — Untangling codes, layout and operations (refactor)

**Turn-1 intent:** Put, get, repair, scrub, rebalance and conversion each contain their own copy of the logic for which fragments to read, how to decode a stripe and how to write fragments safely, and the two code families are told apart by scattered conditions. Reorganise so that a code is one interface (encode, plan a repair for a loss pattern, decode), fragment reading and writing is one layer, and each operation is expressed on top of those. Adding a third code should then touch one place. Behaviour must not change at all.

**Fixtures:** Six saved stores from earlier sessions in known states (healthy, 2 disks failed, mid-rebalance, versioned objects, packed tiny objects, mixed codes) with recorded outputs of status, inspect, scrub and repair for each.

**Hidden checks:** The whole test suite passes; run on copies of the six stores, every command prints byte-identical output before and after apart from timings, and the fragment files written by a fixed workload are byte-identical; coding speeds are within 5 percent of the earlier results file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the six stores behave identically | Prove the code interface by adding a third code as a test of the shape: plain mirroring with n copies, expressed as a code like the others, replacing the special case for small objects. | Small objects stored through the mirroring code produce the same files as the old special case, the special case is deleted, and no operation's source changed to add the code. |
| With codes behind one interface | Give all the background operations, scrub, repair, rebalance, conversion and compaction, one shared way of saving progress, limiting rate and resuming. | Each of the five operations stops and resumes through the same progress record, and the rate limit test passes for all five with one shared helper. |
| Where errors are reported in many styles | Bring every failure into one set of error kinds with the object, stripe, fragment and disk attached where known, without changing which situations fail. | The messages for 25 recorded failure cases keep their meaning and exit codes, and each now prints the disk and fragment in the same position. |
| Once the layers are settled | Bring the notes on how the program is organised up to date: the layers, the on-disk formats with versions, the invariants every operation keeps, and the order of steps that makes each one interruptible. | The notes list each on-disk record kind with its version, and a test checks that every version number in the notes equals the constant in the code. |

### S10 — Long failure simulation and durability report (add)

**Turn-1 intent:** Last, the proof. I want a simulation that runs the real store through months of pretend time: disks failing at random at a rate I set, silent corruption, replacements arriving after a delay, a workload of puts, overwrites and deletes going on throughout, and scrub and repair working at their limited rates. A separate, simple record of what every object should contain is the judge. At the end, a durability report: objects lost, the closest calls, repair times, and an estimate of yearly loss chance compared with a calculation.

**Fixtures:** A 24-disk store of 1 MB disks with 400 small objects, a simulated year in hourly steps from fixed seeds, failure settings from mild (2 disk failures a year) to brutal (one a day with 3-day replacement), all within the scratch/ size rule.

**Hidden checks:** Under the mild setting the run ends with zero objects lost and every object matching the judge's checksum; under the brutal one the lost objects reported equal exactly those the judge finds unreadable; the same seed gives the same event list and report twice; the closest-call table shows the lowest spare-fragment count reached.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After both settings match the judge | Add correlated failures: a whole group going at once, a bad batch of disks that fail close together, and a failure arriving in the middle of a rebalance. | A run with one whole-group failure per simulated year loses nothing with 8 groups and 6 plus 2 coding, and the event list shows repairs completing before the next group failure. |
| With correlated failures in | Work out the expected yearly chance of losing an object from the failure rate, repair time and code by a chain-of-states calculation, and compare it with the frequency measured over many short simulated runs. | For a deliberately weak 2 plus 1 code with slow repair, the loss frequency over 2,000 simulated years is within a factor of 2 of the calculated figure, and both are printed. |
| Should the simulation find a real loss it should not | Make every run replayable to the exact step: save the event list, replay it to any hour, and shrink a failing list to the shortest one that still loses the object. | A planted fault, enabled only in a test, that skips one verification is caught by the simulation and its event list shrinks to under 10 events that still reproduce the loss. |
| Next, to stress the program's own crashes | Add process kills to the simulation at random file operations, using the fault layer from the journal work, so disk failures and interrupted operations combine. | A simulated year with 500 kills and mild disk failures ends with zero lost objects and a clean scrub, and the count of journal replays is printed as 500. |
| Once kills and disk loss combine | Compare coding choices on equal terms: for 3 copies, 6 plus 3, 10 plus 4 and the local code, report space overhead, mean repair bytes read, repair time and measured closest calls over the same event list. | The table shows the local code reading under 60 percent of the repair bytes of 10 plus 4 for single losses, and 3 copies using 3.0 times the space against 1.5 for 6 plus 3. |
| For a store someone hands me | Add a full audit command for any store: verify every stripe of every object against its checksums and the tree, confirm placement follows the map, and print one final line saying whether every object is whole. | On a healthy store the audit ends with "all 400 objects whole", and with one fragment altered it names the object, stripe and disk and exits non-zero. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
