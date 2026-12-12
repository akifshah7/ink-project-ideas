# dungeon-exploration-game fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A hand-built test level of 80 by 24 cells with 5 rooms joined by corridors and a hero start, plus a script file of 40 movement commands covering all eight directions and two bumps into walls. |
| 2 | Levels of 80 by 40 cells generated from seeds 1 to 20, each with 6 to 12 rooms, corridors and one pair of stairs. |
| 3 | A hand-built 40 by 20 level with two rooms, a connecting corridor and a pillar in the first room, with the hero standing in the first room and a sight radius of 8. |
| 4 | A hand-built 30 by 12 arena level with the hero and 3 monsters at set cells, fixed attack, defence and damage numbers for each, random seed 7 and a script of 25 commands. |
| 5 | Seeds 1 to 200 for 200 by 100 levels, a generated open cave with a 500-step script, and a generated 200 by 100 level with 300 monsters and a 100-turn script, all in scratch/speed/, with level texts, visible-cell counts per step and final monster positions saved before the pass. |
| 6 | A hand-built level with 12 items placed at set cells (2 weapons, 2 armour pieces, 3 food, 3 potions, 2 scrolls), a carrying limit of 10 and a script of 30 commands. |
| 7 | 40 seeded scripted runs of 200 to 500 commands in scratch/before/, between them covering combat, each monster behaviour, every item kind, every spell and every timed effect, with full message logs and final state dumps captured before the tidy-up starts. |
| 8 | A generated dungeon of 12 levels grouped into 4 themed zones of 3 levels each from seed 5, with a zone table setting generator numbers, monster list, hazards and item list per zone. |
| 9 | Seeds 1 to 2,000 for random-command runs of up to 1,000 commands each on generated dungeons, plus a generated folder scratch/broken/ of at least 30 broken level, monster, item, spell and zone files with the expected message for each. |
| 10 | A seeded scripted run of 300 turns that visits 3 levels, picks up 6 items, leaves 2 monsters wounded and has one active effect on the hero, saved on quitting. |
