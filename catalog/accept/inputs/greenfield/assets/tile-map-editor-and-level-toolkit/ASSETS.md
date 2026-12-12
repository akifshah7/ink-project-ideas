# tile-map-editor-and-level-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated tileset of 24 tiles with names and solid or water properties, and three sample maps of 20 by 15, 64 by 64 and 200 by 120 cells. |
| 2 | A generated 120 by 90 map with ground, decoration and overhead layers, and a script file of 60 mixed edit commands (set, rectangle fill, flood fill, copy and paste). |
| 3 | A saved set of 40 scripts over three generated maps (every edit command, selections, stamps with flips and turns, resizes, layer changes, and long undo and redo runs), each with its printed output and the checksum of the saved map, recorded before the tidy-up. |
| 4 | A generated 60 by 60 terrain map of grass and water blobs, and a tileset with a full set of edge and corner tiles for the grass and water pair. |
| 5 | A generated 80 by 60 level with solid walls and water and 120 objects (spawn points, doors, switches, enemies, trigger rectangles and polygons), each with a type and 2 to 5 properties, built with a known open path between two marked cells and one sealed room. |
| 6 | A generated set of 80 awkward inputs with the expected outcome beside each: files with bad headers, wrong counts, ids out of range, stray bytes and cut-offs at twenty points; maps of 0 by 0, 1 by 1 and 1 by 100,000; scripts with commands at and beyond every edge, empty selections and stamps larger than the map; rules files with conflicts and loops; and objects with coordinates far outside the map or that are not numbers. |
| 7 | A generated 8,192 by 8,192 world with terrain in scattered areas, and a script that edits 2,000 cells spread across it. |
| 8 | Generated worlds from fixed seeds: an 8,192 by 8,192 chunked world with terrain and 50,000 objects, and a 20,000 by 20,000 sparse world, plus a saved set of 25 scripts and queries whose printed output and map checksums were recorded before any change. |
| 9 | Ten seeds and three target sizes (60 by 40, 120 by 80, 200 by 200) for cave, room and decoration generators. |
| 10 | A generated 128 by 96 map with 4 layers, 80 objects, edit history and editor notes, using 60 of 200 tiles in its tileset, plus twelve generated levels of about 80 by 60 cells, four clean and eight each planted with 3 to 6 known faults (unknown tile id, missing spawn point, dangling reference, unreachable exit). |
