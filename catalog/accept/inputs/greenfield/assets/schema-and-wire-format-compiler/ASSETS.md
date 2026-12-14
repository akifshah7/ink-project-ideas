# schema-and-wire-format-compiler fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated schema of 120 messages and 30 enumerations with about 1,500 fields in total, nested up to four deep, plus 40 generated broken schemas each with one known mistake and the line and column where it sits. |
| 2 | A generated schema of 25 messages and a generated file of 100,000 messages in text form covering every type, with negative numbers, empty lists, long text and nested messages, plus 30 hand-worked small messages whose exact bytes are written out in the tests. |
| 3 | The 25-message schema and its 100,000 text messages from before, a second generated schema of 300 messages to stress the generator, and a throwaway Go module under scratch/ into which the generated files are written and built. |
| 4 | A seeded mutator producing 500,000 damaged variants of valid messages (flipped bits, cut tails, lengths changed to huge values, repeated and reordered fields), 5,000 mutated schema files, a message nested 100,000 deep, a length prefix claiming 4 gigabytes, and a slow, simple reference decoder written independently of the other two. |
| 5 | A generated base schema of 80 messages and 60 generated edits of it, each a single known change (field added, removed, renumbered, retyped, renamed, moved, enumeration value added or dropped) with the generator's verdict of safe or breaking in each direction, plus 20,000 messages encoded under the base schema. |
| 6 | A generated set of 12 schema files importing one another, using every new feature, with 50,000 text messages for them; 40 new single-edit schema changes involving the new features with known verdicts; and hand-worked byte examples for a map, a choice and a packed list. |
| 7 | A seeded set of 1,000,000 messages in three shapes (small flat records, wide records with 60 fields, and deep records with nested lists and maps), their encoded files with stored checksums taken before any change, and the benchmark support of the standard Go testing package run with a fixed iteration count. |
| 8 | A generated chain of 15 schema versions each a safe edit of the one before, 15 record files of 100,000 messages written under each version, and three candidate next versions of which one is breaking against version 4 only. |
| 9 | Forty saved runs from earlier sessions: schemas, text messages, encoded files, generated Go files, compat reports and fingerprints, each with a stored checksum taken before the tidy-up, plus the full mutated-input set from the fault hunt. |
| 10 | The 12-file schema set with its 50,000 messages, a second copy of the record file with 300 messages changed, 20 removed and 20 added at known places, and a generated schema with 45 known lint findings across 9 rules. |
