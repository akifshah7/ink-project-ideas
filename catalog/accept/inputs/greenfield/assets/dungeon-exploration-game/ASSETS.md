# dungeon-exploration-game fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A hand-built test level of 80 by 24 cells with 5 rooms joined by corridors and a hero start, plus a script file of 40 movement commands covering all eight directions and two bumps into walls. |
| 2 | Levels of 80 by 40 cells generated from seeds 1 to 20, each with 6 to 12 rooms, corridors and one pair of stairs. |
| 3 | A hand-built 40 by 20 level with two rooms, a connecting corridor and a pillar in the first room, with the hero standing in the first room and a sight radius of 8. |
| 4 | A hand-built 30 by 12 arena level with the hero and 3 monsters at set cells, fixed attack, defence and damage numbers for each, random seed 7 and a script of 25 commands. |
| 5 | A hand-built level with 12 items placed at set cells (2 weapons, 2 armour pieces, 3 food, 3 potions, 2 scrolls), a carrying limit of 10 and a script of 30 commands. |
| 6 | A hand-built 40 by 15 level with the hero at 20 mana, 4 monsters in a corridor and a room, and a data file defining 4 spells with cost, range and power. |
| 7 | A hand-built 50 by 20 level with one monster of each of five behaviours (hunter, archer, coward, sleeper, guard) at set cells and a 60-turn hero script. |
| 8 | A generated dungeon of 12 levels grouped into 4 themed zones of 3 levels each from seed 5, with a zone table setting generator numbers, monster list, hazards and item list per zone. |
| 9 | A seeded scripted run of 300 turns that visits 3 levels, picks up 6 items, leaves 2 monsters wounded and has one active effect on the hero, saved on quitting. |
| 10 | A recorded run from seed 11 with 500 commands, stored as a replay file together with the final state dump from the original play. |
