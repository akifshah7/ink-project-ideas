# memory-allocator-and-collector-laboratory fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated trace of 200,000 events (about 110,000 allocations of 16 to 4,096 bytes and 90,000 frees) from a printed seed, with the generator's own record of which objects are live at the end and their total size; and a hand-worked trace of 12 events whose final heap layout is written out in a test. |
| 2 | The four generated profile traces of 100,000 events each from the first session, a generated 500,000-event mixed trace, and a hand-worked buddy case on a 1,024-byte heap with seven requests whose split tree is written out in a test. |
| 3 | A generated graph trace of 300,000 events that builds linked lists, trees and a few cycles, drops roots as it goes, and records at 20 checkpoints the exact set of reachable object numbers; and a hand-drawn nine-object graph with one unreachable cycle described in a test. |
| 4 | A seeded generated trace of 50,000,000 events for the allocators and a seeded graph trace of 20,000,000 events for mark-sweep, with the full end-of-run summaries and fragmentation series files stored before any change; timings come from an optimised build. |
| 5 | The 300,000-event graph trace with its 20 reachable-set checkpoints, extended so that each object's payload carries its own object number and a checksum of its pointer targets; and a hand-worked six-object case with the expected addresses after one copy and after one compaction. |
| 6 | The summaries, dumps and series files for every allocator and collector on six saved traces (four profiles, the mixed trace and the graph trace), 42 outputs in all, stored before the tidy-up; and the timing table from the speed session. |
| 7 | A generated graph trace of 1,000,000 events in which 90 percent of objects become unreachable within 2,000 events of creation, about 30,000 stores plant a pointer from a long-lived object to a fresh one, and reachable sets are recorded at 40 checkpoints. |
| 8 | A checker run after every event on 100,000-event traces and after every collection on the long ones; a plain reference model that tracks live objects in an ordinary map with no heap at all; 300 seeded random traces of 20,000 events per strategy; and a set of awkward traces: zero-byte requests, one object filling the whole heap, a million one-word objects, self-pointing objects and an empty trace. |
| 9 | The 1,000,000-event generational trace and a generated 2,000,000-event trace that keeps rewiring a live graph of about 200,000 objects while allocating, with reachable sets recorded at 40 checkpoints each; pause units are words visited or copied, so the same run always gives the same figures. |
| 10 | Six generated traces (four profiles, the mixed trace and the rewiring graph trace) and nine strategies; a hand-built heap of 64 blocks with a known pattern of used, free and pinned stretches for the picture test. |
