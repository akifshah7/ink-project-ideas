# replicated-document-merge-library fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generated script of 20,000 changes spread over 5 copies touching 300 map keys that hold counters and registers, including 2,000 pairs of changes made to the same key without either having seen the other, plus the expected final document, which the generator works out from the merge rules written in the script header. |
| 2 | A seeded generated script of 60,000 list operations across 4 copies, including 500 places where two copies each insert a run of 20 items at the same index without seeing each other; the generator records for each such place the two runs, so that staying unbroken can be checked directly. |
| 3 | A seeded generated editing trace of 150,000 keystroke-level edits by 3 copies on a document that reaches 40,000 characters, with typing bursts, backspaces, pastes of up to 2,000 characters and 800 bursts typed at the same spot by two copies; and a deliberately slow second text type in the tests folder with one identity per character, used as the known answer. |
| 4 | The 30 scripts and traces saved from the first three sessions with the stored printed state and state checksum of every copy for each, and the seeds of the 2,000 randomised convergence runs with their stored checksums. |
| 5 | A seeded generated trace of 80,000 edits by 3 copies on a 30,000-character document with 6,000 formatting operations of 5 mark kinds and 400 overlapping concurrent add-and-remove pairs; and 60 hand-worked small cases, each a short text with a few marks and the expected runs of text with their marks written out. |
| 6 | A seeded generated trace of 200,000 keystroke edits by 3 copies with formatting; 20 pairs of copies that share a long history and then diverge by 5,000 changes each, where the generator records exactly which changes each side lacks. |
| 7 | 12 saved documents in the line form and 12 in the first binary version, produced by frozen copies of the old writers kept in the tests folder, each with its stored state checksum; and 20 current-format files with their stored bytes. |
| 8 | A seeded generated history of 120,000 changes by 4 authors with branches and merges and 50 labelled points; at each labelled point the generator saved the full text and marks as produced by the slow per-character version. |
| 9 | A seeded trace of 300,000 edits by 4 copies generated in memory on a document that reaches 120,000 characters, its history file of about 1 MB, and the state checksums and file bytes stored before any change; timing files are deleted straight after each run. |
| 10 | The checker with 5,000 seeded runs of 2 to 6 copies and 50 to 400 operations each over every type; and 300 damaged history files made from sound ones by flipped bits, cut-off tails, repeated chunks, swapped chunks and absurd length fields. |
