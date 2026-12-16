# multi-user-text-world-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated world file of 400 rooms in six areas with about 1,500 exits and 2,000 objects including nested containers; a transcript script of 3,000 player commands with the expected reply to each, built by the generator from its own simple model of the world. |
| 2 | A generated set of 300 test scripts with expected output covering every language feature, 60 scripts with deliberate syntax and runtime mistakes with the expected message and line, and a world of 400 rooms where 150 things carry handlers. |
| 3 | A generated world of 400 rooms with 600 creatures of 20 kinds and weapon and armour tables; three hand-worked fights with fixed dice; 5,000 seeded fights between set pairs of fighters; a 10,000-tick run of the world with no players. |
| 4 | 200,000 generated random and mutated player command lines, 50,000 generated random and mutated scripts built from valid ones, a set of 80 hand-built hostile scripts, a world file of 400 rooms with 100 planted structural faults, all run with the compiler's address and undefined-behaviour checks on. |
| 5 | Scripted transcripts for 8 players whose paths cross, with the lines each should see; a load script of 200 scripted players issuing 100,000 commands in total through the in-process driver; a loopback test with 20 connections, some of which stall, flood or drop mid-line. |
| 6 | A world of 20,000 rooms, 50,000 creatures and 150,000 objects generated in memory and never written to disk, driven for 2,000 ticks by 200 in-process scripted players; the saved transcripts and world checksums from earlier sessions. |
| 7 | The 400-room world driven by 50 scripted players for 5,000 ticks; a kill test that stops the engine at 300 random points including during saves; a save of about 4 MB for a mid-sized generated world. |
| 8 | A generated world with 30 shops, 80 item kinds, 40 crafting recipes and loot tables; 100 scripted players trading and crafting for 20,000 ticks; a builder transcript of 400 commands that creates a new 25-room area with objects, creatures and scripts. |
| 9 | Generated world files and saves in each earlier layout, three for worlds and two for saves, 10 of each with a known expected converted result; 20 files with a damaged or unknown version marker; today's saved transcripts and world checksums. |
| 10 | Every saved transcript from earlier sessions, about 60 files, the 300 feature scripts with their expected output, the world checksums after the standard runs, and the complete test suite. |
