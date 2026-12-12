# turn-based-tactics-game fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated 24 by 16 map with open ground, a patch of rough ground, 3 wall runs and a strip of water, two squads of 4 soldiers each, and a script file of 20 move commands. |
| 2 | The 24 by 16 sample map with two soldiers placed 6 cells apart in the open, one rifle-type weapon with a set range and damage of 3 to 5, and random seed 42. |
| 3 | Two squads of 4 soldiers, one of each class (medic, scout, heavy, specialist), on the sample map, with one soldier wounded to half health and a script of 12 commands that uses each ability once. |
| 4 | 30 scripted matches in scratch/before/ with fixed seeds, between them covering movement over every ground type, every weapon, cover and flanking, watch shots, grenades, each ability and each lasting effect, with the full printed logs captured before the reshaping starts. |
| 5 | The sample map with cover objects added, 4 soldiers per side with the other squad run by the computer, 2 of my soldiers placed out of its sight, and seeds 1 to 20. |
| 6 | The sample map with seeds 1 to 500 and a generated 100 by 100 map with 20 soldiers per side in scratch/speed/, with a checksum of every match log saved before the pass. |
| 7 | Five small generated missions on 16 by 12 maps, one per kind (exit zone, hold point for 4 turns, escort a carrier, destroy a target, survive 10 turns), each with a scripted winning line and a scripted losing line. |
| 8 | A generated folder scratch/broken/ with at least 60 bad command lines and at least 30 broken files across the five file kinds, each with a one-line note of the expected message. |
| 9 | A generated campaign of 5 short missions with a squad of 6 named soldiers and scripted play in which 2 soldiers die in mission 2. |
| 10 | Three generated maps and 4 squad line-ups, played computer against computer for 2,400 seeded matches (100 per map, line-up pairing and side). |
