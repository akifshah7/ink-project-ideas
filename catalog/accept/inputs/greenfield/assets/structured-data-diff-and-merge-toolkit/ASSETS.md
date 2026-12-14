# structured-data-diff-and-merge-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator writing the same 2,000 nested documents in all three formats, from ten nodes to 50,000 nodes each, plus 150 broken files, 50 per format, each with one planted mistake at a recorded line and column. |
| 2 | For each of 1,000 generated documents an edited copy with 1 to 200 planted edits (values changed, keys added, removed and renamed, subtrees added and removed, types changed) with keys reshuffled throughout, and the generator's exact list of edits. |
| 3 | For 500 generated documents, lists of 10 to 100,000 items, plain values and records, with planted insertions, removals, in-place changes and moves at recorded positions, including lists of records with an id field and lists without, and a brute-force shortest-edit reference in the tests for lists up to 200 items. |
| 4 | The 1,000 document pairs from the diff work with their patches, 300 drifted copies of old files with unrelated edits, and 100 drifted copies with edits that clash with the patch at recorded paths. |
| 5 | A seeded mutator producing 300,000 damaged files across the three formats and damaged patches, documents nested 100,000 deep, a single text value of 500 megabytes, keys named like built-in object properties, and a property test that generates 200,000 random tree pairs. |
| 6 | For 800 generated base documents, two edited copies each with 5 to 300 planted edits, arranged so that the generator knows the exact merged result and the exact set of conflicting paths, including clashes in lists, a delete on one side against a change on the other, and moves against edits. |
| 7 | A seeded pair of JSON files of 300 megabytes each (about 12,000,000 nodes, with a list of 1,000,000 records and 20,000 planted edits), a triple of 50-megabyte files for merging, and the stored diff, patch and merge outputs with checksums taken before any change. |
| 8 | Generated pairs of delimited tables of 1,000,000 rows and 30 columns with planted edits (5,000 rows added, 5,000 removed, 20,000 cells changed, two columns reordered, one renamed, one added), rows shuffled, with the generator's exact record of edits, plus 200 table triples for merging with known results. |
| 9 | Seventy saved runs from earlier sessions, diffs, patches, reversed patches, merges under the five merge policies, conflict listings and table reports across the three formats, with checksums stored before the tidy-up, plus the 200,000-pair property test and the large-file timing set. |
| 10 | Six hundred generated hand-styled files across the three formats with comments, varied indentation, blank lines and quoting, each with a patch of 1 to 50 edits; and a generated project of 400 files with a rules file whose effect on the diff the generator knows exactly. |
