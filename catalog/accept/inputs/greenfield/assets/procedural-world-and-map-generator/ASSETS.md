# procedural-world-and-map-generator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Generated worlds of 512 by 256 cells from seeds 1 to 20 with a target of 35 percent land, and a hand-made 8 by 8 height grid with a known count of land masses, a known coastline length and a known highest point. |
| 2 | The seed 5 world of 512 by 256 cells, and a hand-built test world of 64 by 16 cells with a single north-south mountain wall in the middle, sea to the west and wind from the west, for which the wet side and dry side are known in advance. |
| 3 | The seed 5 world with climate, worlds from seeds 1 to 30 at 512 by 256, and a hand-built 10 by 10 tilted grid with one hollow, for which the course of the river, the lake's cells and its outflow point are worked out by hand. |
| 4 | The seed 5 world with rivers and resources, worlds from seeds 1 to 20, and a hand-built 12 by 12 land with scores written into each cell so that the three best sites and their order are known. |
| 5 | Sixteen saved world files from earlier sessions covering four presets, three sizes and wrapping and non-wrapping edges, with the stored text of every report command for each and the checksums of their height images. |
| 6 | The seed 5 world with about 400 settlements, and a hand-built 12 by 12 land with a mountain ridge, one pass, a river with one ford, and four towns, for which the cheapest routes and their costs are worked out by hand. |
| 7 | Seeds 5 and 6 at 4096 by 2048, 1024 by 512 and 512 by 256 cells, with the stored checksum of each stage's section of the world file for all six worlds taken before any change; timings come from an optimised build. |
| 8 | The seed 5 world run for 400 years from 12 founding settlements, the same from seed 6, and a hand-scripted 30-year history of two realms and five towns with a known sequence of events and a known end state. |
| 9 | 2,000 generated worlds from random seeds at sizes from 16 by 8 to 512 by 256 with settings drawn from the full legal ranges, including 1 percent and 99 percent land; 50 damaged world files made by cutting, flipping bytes and removing sections; and a harness that kills generation at 100 random moments. |
| 10 | The seed 5 world with history, and a hand-built 20 by 10 world with a known count of cells per biome, one river of 12 cells, one road of 9 cells, three settlements and two realms. |
