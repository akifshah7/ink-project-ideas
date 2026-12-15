# tile-map-editor-and-level-toolkit — Tile map editor and level toolkit

## Persona

Game level designer who asks for each feature to be shown on generated sample maps and goes by the command output and file checks the reply reports.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake project that builds one C++ executable called `tilekit`, with a CTest smoke test. The smoke check makes a 4 by 3 map in memory, sets one tile, undoes it and prints `tilekit: 4x3 map, 1 layer, 12 cells, 1 edit undone ok`. Use only the C++ standard library, with no network access. Generated maps, tilesets, scripts and worlds go under `scratch/`, which is not kept in the repository.

## Product thinking

I design levels for a tile-based game and need a toolkit that builds and checks maps from commands and files, so my work can be scripted and repeated. Tile maps look simple but the hard parts are real: edges and corners that must pick the right tile from their neighbours, very large maps that cannot all sit in memory, an undo history that must restore exactly, and proving that a level can actually be finished. I need map and tileset file formats, layers with editing commands, undo, auto-tiling rules, objects with properties, collision and path checks, chunked large maps, procedural fill tools, several export formats, and level validation reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map and tileset formats** (add) | I need a tile map and level toolkit in C++ called tilekit that builds and checks maps for a tile-based game from commands and files, so the work can be scripted and repeated. Start with the files. I need a tileset description (tile size, tile ids, names and properties like solid or water) and a map made of a grid of tile ids. Read, check, print and save both, and make sample maps to try it on. | Each map and the tileset load without errors, print their size and tile count, and saving then reloading gives files identical to the first save. | A generated tileset of 24 tiles with names and solid or water properties, and three sample maps of 20 by 15, 64 by 64 and 200 by 120 cells. | See S1 | None new |
| 2 | **Layers, editing commands and undo** (add) | Maps need layers, like ground, decoration and overhead, and I need commands to edit them: set a tile, fill a rectangle, flood fill, and copy and paste a region, all run from a script file. Every edit must be undoable, so add undo and redo across all the editing commands and let me see the history. | After the script runs, the tile counts per layer equal the expected counts worked out from the commands and a pasted region equals its source cell for cell; after 60 undos the map checksum equals the starting checksum, after 60 redos it equals the edited checksum, and the history list prints 60 entries. | A generated 120 by 90 map with ground, decoration and overhead layers, and a script file of 60 mixed edit commands (set, rectangle fill, flood fill, copy and paste). | See S2 | None new |
| 3 | **One path for every change to a map** (refactor) | The editing commands have each grown their own way of changing cells: set, fills, paste, stamps and resize write into the layers directly, each clips to the map in its own code, and each records its own undo data. That is already awkward and it will get in the way of auto-tiling, which has to know exactly which cells changed and must be undoable like everything else. Pull this into one path: a command describes its change as a set of cell changes, and one place clips it, applies it, records it for undo and reports what changed. Nothing the tool prints or saves may differ, and the notes on how the program is organised need bringing up to date. | The whole CTest suite passes, the 40 saved scripts give byte-identical output and map files before and after, and the organisation notes describe the single change path and list the commands that go through it. | A saved set of 40 scripts over three generated maps (every edit command, selections, stamps with flips and turns, resizes, layer changes, and long undo and redo runs), each with its printed output and the checksum of the saved map, recorded before the tidy-up. | See S3 | None new |
| 4 | **Auto-tiling rules** (add) | Drawing coastlines and walls by hand is slow. I want to paint with a terrain like grass or water and have the right edge and corner tiles chosen from the neighbours automatically. | After painting, every cell on a grass and water border holds the tile whose edge pattern matches its neighbours, checked by a test over all cells with no mismatches. | A generated 60 by 60 terrain map of grass and water blobs, and a tileset with a full set of edge and corner tiles for the grass and water pair. | See S4 | None new |
| 5 | **Objects, collision and path checks** (add) | Levels need things as well as tiles: spawn points, doors, switches, enemies, trigger areas. Add an object layer with points, rectangles and polygons, each with a type and named properties. Then I need to know where the player can walk: build a walkability picture from the tile properties and find routes between points. | The object list prints 120 objects with shape, type and properties and is unchanged after save and reload; the walkability grid prints as text with solid and water cells blocked, a route is found between the two marked cells, and no route is reported into the sealed room. | A generated 80 by 60 level with solid walls and water and 120 objects (spawn points, doors, switches, enemies, trigger rectangles and polygons), each with a type and 2 to 5 properties, built with a known open path between two marked cells and one sealed room. | See S5 | None new |
| 6 | **Hardening files, edits and rules** (reliability) | Before the maps get huge I want you to go looking for faults yourself and fix what you find. Go through every way a tileset, map, rules, type or script file can be malformed or cut off, every edit at the edges and corners of a map and at sizes of zero and one, undo and redo in every order including after structural changes, auto-tiling on borders, and routes on degenerate maps. Each fault gets a fix and a test that would have caught it, and the tests should also be run with the compiler's memory and undefined-behaviour checks switched on. Tell me what you found. | The reply lists each fault found with the test now covering it, all 80 awkward inputs give the expected message or result with no crash, the CTest suite passes in a build with the memory and undefined-behaviour checks on with nothing reported, and the normal build passes too. | A generated set of 80 awkward inputs with the expected outcome beside each: files with bad headers, wrong counts, ids out of range, stray bytes and cut-offs at twenty points; maps of 0 by 0, 1 by 1 and 1 by 100,000; scripts with commands at and beyond every edge, empty selections and stamps larger than the map; rules files with conflicts and loops; and objects with coordinates far outside the map or that are not numbers. | See S6 | None new |
| 7 | **Large maps and chunks** (add) | Some of my worlds are huge, tens of thousands of tiles on a side. Split maps into chunks so only the parts being worked on are loaded. | The script runs with only the touched chunks loaded, as shown by a printed count, and the edited cells read back correctly after save and reopen. | A generated 8,192 by 8,192 world with terrain in scattered areas, and a script that edits 2,000 cells spread across it. | See S7 | None new |
| 8 | **Speed and memory pass on huge worlds** (optimise) | Now that worlds can be huge, measure how the toolkit copes. On the 8,192 by 8,192 chunked world and a 20,000 by 20,000 sparse one, time opening, a flood fill of a large area, auto-tiling a 1,000 by 1,000 terrain, a long route, region listing, an object query among 50,000 objects, and a save after scattered edits, with peak memory for each. Tell me where the time and memory go, make the worst ones faster, and report before and after numbers with identical maps and answers. | The reply holds a table of time and peak memory before and after for each timed operation, at least the three slowest are faster afterwards, and the 25 recorded outputs and map checksums are identical before and after. | Generated worlds from fixed seeds: an 8,192 by 8,192 chunked world with terrain and 50,000 objects, and a 20,000 by 20,000 sparse world, plus a saved set of 25 scripts and queries whose printed output and map checksums were recorded before any change. | See S8 | None new |
| 9 | **Procedural fill tools** (add) | Give me generators to rough out a level quickly: caves, rooms joined by corridors, and scattered decoration, all repeatable from a seed. | Each generator writes a map for every seed and size, the same seed gives an identical checksum on a second run, and different seeds give different checksums. | Ten seeds and three target sizes (60 by 40, 120 by 80, 200 by 200) for cave, room and decoration generators. | See S9 | None new |
| 10 | **Export formats and level validation reports** (add) | The game cannot read my editing files directly. Export a map into a form a game can load quickly, and prove nothing was lost. And before a level ships I want one report that tells me everything wrong with it, and the same across a whole folder of levels. | The export writes a level file and reading it back gives layer cells and objects equal to the map's; the report for each faulty level lists exactly its planted faults with positions, the clean levels report none, and the folder run prints one line per level. | A generated 128 by 96 map with 4 layers, 80 objects, edit history and editor notes, using 60 of 200 tiles in its tileset, plus twelve generated levels of about 80 by 60 cells, four clean and eight each planted with 3 to 6 known faults (unknown tile id, missing spawn point, dangling reference, unreachable exit). | See S10 | None new |

## Session plans

### S1 — Map and tileset formats (add)

**Turn-1 intent:** I need a tile map and level toolkit in C++ called tilekit that builds and checks maps for a tile-based game from commands and files, so the work can be scripted and repeated. Start with the files. I need a tileset description (tile size, tile ids, names and properties like solid or water) and a map made of a grid of tile ids. Read, check, print and save both, and make sample maps to try it on.

**Fixtures:** A generated tileset of 24 tiles with names and solid or water properties, and three sample maps of 20 by 15, 64 by 64 and 200 by 120 cells.

**Hidden checks:** Each map and the tileset load without errors, print their size and tile count, and saving then reloading gives files identical to the first save.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print a map as text using a symbol per tile, with a region option for part of the map and a count of each tile used. | The text print has one symbol per cell, the region option prints only the asked rows and columns, and the per-tile counts sum to the cell count. |
| Whenever a map that refers to a tile id not in the tileset loads without complaint | Report every unknown id with its position and refuse to save until fixed or a fallback tile is named. | A map planted with seven unknown ids lists all seven with row and column, save is refused, and naming a fallback tile lets it save. |
| With unknown ids caught | Let a map use several tilesets with id ranges that must not overlap, and renumber safely when a tileset grows. | Two tilesets with overlapping id ranges are refused, and after one tileset grows by eight tiles the printed map is unchanged while the stored ids have shifted. |
| Now that several tilesets work | Add a compact saved form that stores runs of the same tile briefly, with a checksum, alongside the readable text form, converting both ways without loss. | Converting to the run-based form and back gives an identical map, and the compact file is smaller for a map with long runs. |
| Should a cut-off or altered file load as a smaller map | Detect it from the header and checksum and say exactly where the data ends. | A compact file cut at a known byte is refused with a message giving that byte offset, and one with a flipped byte fails the checksum. |
| As soon as damage is detected | Add tile flips and quarter-turns stored per cell, and write a small picture file of the map in a plain uncompressed format, verified by reading its size and pixel colours back. | Flips and turns per cell survive save and reload, and the picture file read back has width and height equal to map size times tile size and the expected colour at ten sampled cells. |

### S2 — Layers, editing commands and undo (add)

**Turn-1 intent:** Maps need layers, like ground, decoration and overhead, and I need commands to edit them: set a tile, fill a rectangle, flood fill, and copy and paste a region, all run from a script file. Every edit must be undoable, so add undo and redo across all the editing commands and let me see the history.

**Fixtures:** A generated 120 by 90 map with ground, decoration and overhead layers, and a script file of 60 mixed edit commands (set, rectangle fill, flood fill, copy and paste).

**Hidden checks:** After the script runs, the tile counts per layer equal the expected counts worked out from the commands and a pasted region equals its source cell for cell; after 60 undos the map checksum equals the starting checksum, after 60 redos it equals the edited checksum, and the history list prints 60 entries.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Where a command that goes outside the map could corrupt or crash | Clip to the map with a note saying how many cells were outside, and name the script line of any bad command. | A rectangle fill that runs past the edge reports how many cells fell outside, and a bad command is reported with its script line number while the map stays valid. |
| With clipping working | Add selections by rectangle, by matching tile, and by connected area, combinable with add, subtract and intersect, that later commands act on. | The cell counts of selections made by rectangle, matching tile and connected area, and of their add, subtract and intersect, match expected numbers, and a fill changes only selected cells. |
| Now that selections combine | Add stamps: save a region with all its layers as a named stamp, paste it with flip and rotation, and resize the map from any side while keeping content in place. | A stamp pasted with flip and rotation matches the transformed source on every layer, and after growing the map from the left each old cell is found shifted by the added width. |
| Next, provided stamps and resizing keep content in place | Prove it: run several hundred random edits from a seed, undo them all, and show the map is identical to the start by checksum; then redo and compare with the edited one. | A run of 500 seeded random edits prints matching checksums after undoing all and again after redoing all. |
| Should each history step store a full copy of the map | Store only the changed cells per step and report the memory used for a thousand edits on a large map. | Reported history memory for 1,000 small edits on a 2,000 by 2,000 map is a tiny fraction of 1,000 full map copies. |
| As soon as steps are compact | Make structural changes such as resize, add, delete and reorder layers fully undoable, with tests. | Tests undo a resize, a layer add, a layer delete and a reorder, and each returns the map to its earlier checksum with layer contents intact. |

### S3 — One path for every change to a map (refactor)

**Turn-1 intent:** The editing commands have each grown their own way of changing cells: set, fills, paste, stamps and resize write into the layers directly, each clips to the map in its own code, and each records its own undo data. That is already awkward and it will get in the way of auto-tiling, which has to know exactly which cells changed and must be undoable like everything else. Pull this into one path: a command describes its change as a set of cell changes, and one place clips it, applies it, records it for undo and reports what changed. Nothing the tool prints or saves may differ, and the notes on how the program is organised need bringing up to date.

**Fixtures:** A saved set of 40 scripts over three generated maps (every edit command, selections, stamps with flips and turns, resizes, layer changes, and long undo and redo runs), each with its printed output and the checksum of the saved map, recorded before the tidy-up.

**Hidden checks:** The whole CTest suite passes, the 40 saved scripts give byte-identical output and map files before and after, and the organisation notes describe the single change path and list the commands that go through it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved scripts match byte for byte | The readable text form and the run-based compact form each have their own reading, writing and checking code, with the header rules written twice. Put the map file layout in one part with both forms on top of shared checks, and show old files still open. | Five map files of each form saved before the change load and save again byte-identically, the messages for the saved damaged files are unchanged, and the organisation notes describe the layout once. |
| With one file layer | The script reader is a long chain of comparisons with each command picking its own arguments apart. Make it a table of commands with declared arguments, so a new command is one entry, keeping every error message and line number as now. | The error output for 25 saved bad script lines is byte-identical, and a CTest case walks the command table and checks every command has help text and an argument description. |
| Where code reaches into the cell storage through raw indexes | Give the map a small clear interface (cell at, set cell, layer by name, size, tile lookup) and make the rest of the code go through it instead of reaching into the storage. That will also be needed when maps are split into pieces later. | The reply confirms from a search that no code outside the map part touches the cell storage directly, the saved scripts still match, and the time of the 2,000 by 2,000 flood fill is printed before and after and is no more than a tenth slower. |
| Given a clean map interface | The text print, the tile counts and the picture writer each walk the layers with their own loops. Give them one shared way of visiting the cells of a region across layers. | Every printed map, count and picture file in the saved runs is byte-identical, and the reply lists the loops that were replaced. |
| Before auto-tiling goes in, provided nothing printed or saved has changed | The tests set up maps by hand in many places. Give them one shared seeded map maker and one helper that compares two maps and prints the first differing cell. | The CTest suite passes with the same number of tests, a deliberately broken edit makes the helper print the first differing layer, row and column, and the reply names the test files that lost duplicated set-up code. |
| Having moved the tests over | Clear out what is left: functions nothing calls, the per-command clipping and undo code, and options nothing reads, and get the build free of compiler warnings at the strict level. List what went. | The reply lists each removed function and option, the build prints no warnings with the strict warning flags on, and the CTest suite and the 40 saved scripts still pass unchanged. |

### S4 — Auto-tiling rules (add)

**Turn-1 intent:** Drawing coastlines and walls by hand is slow. I want to paint with a terrain like grass or water and have the right edge and corner tiles chosen from the neighbours automatically.

**Fixtures:** A generated 60 by 60 terrain map of grass and water blobs, and a tileset with a full set of edge and corner tiles for the grass and water pair.

**Hidden checks:** After painting, every cell on a grass and water border holds the tile whose edge pattern matches its neighbours, checked by a test over all cells with no mismatches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Support the 16-case edge set and the 47-case edge-and-corner set, described in a rules file that maps each neighbour pattern to a tile. | With the 16-case and the 47-case rules files loaded in turn, every neighbour pattern on a test map that contains all cases maps to the tile the file names. |
| Whenever editing one cell leaves stale edges around it | Re-evaluate the neighbours of every changed cell, and make the result the same whatever order the cells were painted in. | Painting the same cells in three different orders gives the same checksum, and changing one cell updates its neighbours with no stale edge found by the full check. |
| With results independent of painting order | Handle transitions between more than two terrains with a priority order, and report pairs that have no transition tiles. | A three-terrain map uses the transition set of the higher-priority terrain at each border, and a terrain pair with no tiles is listed in a report. |
| Following multi-terrain transitions | Add general pattern rules: match a small neighbourhood with wildcards and replace it, applied repeatedly until nothing changes, with a guard against rules that never settle. | A wildcard rule set applied until stable gives the expected result on a small map, and a pair of rules that undo each other stops at the guard with a message. |
| In case a rules file with two rules for the same pattern is accepted | Check the rules file for conflicts and gaps and list the neighbour patterns that no rule covers. | A rules file with two rules for one pattern is refused naming both lines, and the gap report lists the patterns no rule covers. |
| Once rule checks work | Add random variants with weights for a pattern, repeatable from a seed and stable under undo, and time auto-tiling a full 1,000 by 1,000 terrain. | Variant counts over a large area are close to the set weights, the same seed gives the same map, undo and redo keep the same variants, and the 1,000 by 1,000 time is printed. |

### S5 — Objects, collision and path checks (add)

**Turn-1 intent:** Levels need things as well as tiles: spawn points, doors, switches, enemies, trigger areas. Add an object layer with points, rectangles and polygons, each with a type and named properties. Then I need to know where the player can walk: build a walkability picture from the tile properties and find routes between points.

**Fixtures:** A generated 80 by 60 level with solid walls and water and 120 objects (spawn points, doors, switches, enemies, trigger rectangles and polygons), each with a type and 2 to 5 properties, built with a known open path between two marked cells and one sealed room.

**Hidden checks:** The object list prints 120 objects with shape, type and properties and is unchanged after save and reload; the walkability grid prints as text with solid and water cells blocked, a route is found between the two marked cells, and no route is reported into the sealed room.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Define object types in a file with typed properties, defaults and allowed ranges, and check every object against its type. | With a type file loaded, objects missing a property show the default, and 10 planted wrong-type or out-of-range values are reported. |
| Where an object outside the map or with a misspelt property passes | Report it with the object id, name and position, and suggest the nearest valid property name. | An object outside the map and one with a misspelt property are reported with id, name and position, and the nearest valid property name is suggested. |
| With objects checked against their types | Let properties refer to other objects, like a switch that opens a door, and report references to missing objects and unused targets. | A switch pointing at a door resolves to it, three planted references to missing objects are reported, and two doors that nothing points at are listed as unused. |
| Next, provided references to missing objects are reported | Find the shortest route between two cells with four-way or eight-way movement, without cutting corners past solid tiles, and print its length and cells. | The four-way and eight-way route lengths match a brute-force search, and no eight-way step passes diagonally between two solid cells. |
| As soon as shortest routes match the brute-force search | List the separate walkable regions and say which objects sit in each, so I can see an unreachable item at once. | The region list shows the planted number of regions with sizes, and the item placed in the sealed room is listed under its own region. |
| Now that regions are listed | Model doors and keys from the object layer: work out whether the exit can be reached from the start, collecting keys in a workable order, and print that order. | On a level with three keys and three doors the output says the exit is reachable and prints a key order that a test replays successfully, and with one key behind its own door it says unreachable. |

### S6 — Hardening files, edits and rules (reliability)

**Turn-1 intent:** Before the maps get huge I want you to go looking for faults yourself and fix what you find. Go through every way a tileset, map, rules, type or script file can be malformed or cut off, every edit at the edges and corners of a map and at sizes of zero and one, undo and redo in every order including after structural changes, auto-tiling on borders, and routes on degenerate maps. Each fault gets a fix and a test that would have caught it, and the tests should also be run with the compiler's memory and undefined-behaviour checks switched on. Tell me what you found.

**Fixtures:** A generated set of 80 awkward inputs with the expected outcome beside each: files with bad headers, wrong counts, ids out of range, stray bytes and cut-offs at twenty points; maps of 0 by 0, 1 by 1 and 1 by 100,000; scripts with commands at and beyond every edge, empty selections and stamps larger than the map; rules files with conflicts and loops; and objects with coordinates far outside the map or that are not numbers.

**Hidden checks:** The reply lists each fault found with the test now covering it, all 80 awkward inputs give the expected message or result with no crash, the CTest suite passes in a build with the memory and undefined-behaviour checks on with nothing reported, and the normal build passes too.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the list of faults comes back with a test for each | Now check the editing commands against an independent model: write a deliberately simple map in the tests (one plain array per layer, every command done the slow obvious way) and compare it with the real one after long random scripts with undo and redo mixed in. | A test runs 500 random scripts of 300 commands from fixed seeds and after every command the real map equals the simple model cell for cell, with any difference found on the way listed beside its fix. |
| Whenever a save can be cut off partway | Stop every save at every write: map, tileset, history, stamps and object files. The earlier file must always still load, and a half-written one must never load as a smaller map. | A test interrupts each kind of save at every write point, and each time the earlier file loads with its old checksum or the partial file is refused with the byte offset where the data ends. |
| With saves safe at every point | Feed the readers random damage: take valid files of every kind and flip, delete and insert bytes a few thousand times each. Every damaged file must be refused with a message or load as a valid map, never crash or hang. | A test makes 5,000 damaged copies of each file kind from fixed seeds, none crashes, hangs or trips the memory checks, and every accepted file passes the full map check. |
| For auto-tiling at its awkward spots | Compare the cell-by-cell auto-tiling updates with a full re-evaluation of the whole map after random paint, erase, paste, resize and undo sequences, including at map edges and with several terrains meeting at one corner. | After each of 300 random edit sequences the map as updated along the way equals a full re-evaluation by checksum, and the full check finds no stale edge. |
| Should routes or regions be able to go wrong on degenerate levels | Check path finding where it is easiest to get wrong: start equal to goal, start or goal inside a wall, a map with no walkable cell, corridors one cell wide with diagonal gaps, and keys locked behind their own doors. | A test table of 20 degenerate levels prints the stated outcome for each, every found route is replayed step by step as legal, and every not-reachable verdict agrees with a brute-force search. |
| Now that degenerate levels are covered | Push the sizes within one map held in memory: 8,000 by 8,000 cells, 64 layers, 200,000 objects, a history of a million small edits and a script of a million lines. Each should work in stated time and memory or be refused with a clear limit. | For each of the five extreme cases the output prints either a correct result with time and peak memory or a refusal naming the limit, and none crashes. |

### S7 — Large maps and chunks (add)

**Turn-1 intent:** Some of my worlds are huge, tens of thousands of tiles on a side. Split maps into chunks so only the parts being worked on are loaded.

**Fixtures:** A generated 8,192 by 8,192 world with terrain in scattered areas, and a script that edits 2,000 cells spread across it.

**Hidden checks:** The script runs with only the touched chunks loaded, as shown by a printed count, and the edited cells read back correctly after save and reopen.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Store the map as chunk files with an index, load a chunk on first touch, and report how many chunks an operation loaded. | The map folder holds chunk files and an index, and reading one cell reports one chunk loaded while a region across four chunks reports four. |
| Should memory keep growing as a script walks across the map | Keep a limit on loaded chunks and write out and drop the least recently used, without losing edits. | A script that walks the whole map keeps the loaded chunk count at or under the limit throughout, and every edit is still present at the end. |
| With the memory limit holding | Make edits, fills, stamps and auto-tiling work correctly across chunk borders, with tests placed exactly on the borders. | A fill, a stamp and an auto-tile edit placed exactly across a chunk border give the same result as on an unchunked copy of the same area. |
| Having seen borders come out the same as on an unchunked copy | Make undo work for edits in chunks that have since been dropped from memory. | Undo of an edit in a chunk that has since been dropped restores the old cells, confirmed by checksum after reload. |
| Where saving a large map rewrites every chunk | Write only changed chunks, and make a save all-or-nothing so a cut-off save cannot leave a mix of old and new. | After editing one chunk, a save changes the modified time of only that chunk file and the index, and a save cut off partway leaves the old map loading intact. |
| Now that saves are safe | Do not store empty chunks at all, support maps that grow in any direction, and run route finding and region listing across chunks on a 20,000 by 20,000 sample with timings. | No file exists for an all-empty chunk, writing at negative coordinates grows the map, and route and region runs on a 20,000 by 20,000 sample print their timings. |

### S8 — Speed and memory pass on huge worlds (optimise)

**Turn-1 intent:** Now that worlds can be huge, measure how the toolkit copes. On the 8,192 by 8,192 chunked world and a 20,000 by 20,000 sparse one, time opening, a flood fill of a large area, auto-tiling a 1,000 by 1,000 terrain, a long route, region listing, an object query among 50,000 objects, and a save after scattered edits, with peak memory for each. Tell me where the time and memory go, make the worst ones faster, and report before and after numbers with identical maps and answers.

**Fixtures:** Generated worlds from fixed seeds: an 8,192 by 8,192 chunked world with terrain and 50,000 objects, and a 20,000 by 20,000 sparse world, plus a saved set of 25 scripts and queries whose printed output and map checksums were recorded before any change.

**Hidden checks:** The reply holds a table of time and peak memory before and after for each timed operation, at least the three slowest are faster afterwards, and the 25 recorded outputs and map checksums are identical before and after.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before and after table is printed | Routes across a huge map should not search cell by cell. Speed route finding up with a coarser grid of regions on top, and report timing and how close the route is to the true shortest. | On a 2,000 by 2,000 area the times with and without the coarse grid are printed, and the fast route's length is within the stated percentage of the true shortest. |
| Should object queries still scan every object | Index objects by area so region queries stay fast with 50,000 objects, and report timings. | With 50,000 generated objects, region queries return the same ids as a full scan and the printed query time is far lower with the index. |
| With routes and object queries faster | Look at chunk loading and saving: how long reading and writing one chunk takes and how big the chunk files are on disk. Pack chunks more tightly and cut the time, converting old chunk files the first time a world is opened. | Chunk read and write times and the total world size on disk are printed before and after and are lower, a world in the old chunk layout is converted with a notice, and the recorded checksums still match. |
| When auto-tiling a large terrain re-evaluates cells that did not change | Auto-tiling the 1,000 by 1,000 terrain: measure it, work only on the changed cells and their neighbours, and look neighbour patterns up in a prepared table instead of testing rules one by one. | The 1,000 by 1,000 auto-tile time is printed before and after and is lower, the number of cells evaluated is printed, and the resulting map checksum is unchanged. |
| Given faster auto-tiling | Use several processor cores for work that splits by chunk, such as region listing and the full map check, with the same output whatever the number of threads. | Runs with 1, 2 and 8 threads print byte-identical output, and the printed times fall as threads are added on the 8,192 by 8,192 world. |
| Before moving on, provided every checksum still matches | Bring down memory per loaded chunk and per history step and say what the largest remaining holder is. Then keep the timing run as a command, with a CTest case that fails if a small-map operation becomes more than twice as slow as its saved figure. | Memory per loaded chunk and per 1,000 history steps is printed before and after and is lower, the timing command writes one line per operation to a dated file, and a test with a deliberately slowed fill fails naming it. |

### S9 — Procedural fill tools (add)

**Turn-1 intent:** Give me generators to rough out a level quickly: caves, rooms joined by corridors, and scattered decoration, all repeatable from a seed.

**Fixtures:** Ten seeds and three target sizes (60 by 40, 120 by 80, 200 by 200) for cave, room and decoration generators.

**Hidden checks:** Each generator writes a map for every seed and size, the same seed gives an identical checksum on a second run, and different seeds give different checksums.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Make caves by repeated neighbour smoothing of random fill, then join or remove cut-off pockets so everything open is connected, and report the open share. | Each cave has exactly one open region by the region count, and the printed open share lies within the set band. |
| Where rooms overlap or corridors miss doors | Place rooms without overlap by splitting the area, join them so every room is reachable, and add a set share of extra loops. | No two room rectangles overlap, every room is reachable from the first, and the number of extra loop corridors matches the set share. |
| With rooms connected | Generate smooth height and moisture fields from layered random values and turn them into terrain bands that feed the auto-tiling. | Neighbouring cells of the height and moisture fields differ by less than a set step, and each terrain band's cell count is within the expected range. |
| Following the terrain bands | Scatter decoration with a minimum spacing and only on allowed terrain, and place stamps such as buildings where they fit. | Every decoration sits on allowed terrain, no two are closer than the minimum spacing, and placed buildings overlap neither each other nor blocked cells. |
| In case generated levels are sometimes unfinishable | Place start, exit, keys and doors using the reachability check, and regenerate only the failing part. | All 100 seeded levels pass the reachability check from start to exit with keys, and the log names the regenerated parts. |
| Once levels are always finishable | Restrict any generator to a selection so I can regenerate one area, keep the whole run undoable as one step, and generate a 4,000 by 4,000 world chunk by chunk with matching borders. | With a selection set only cells inside it change, one undo reverts the whole run, and cells along chunk borders of the 4,000 by 4,000 world match a single-pass run on a sample region. |

### S10 — Export formats and level validation reports (add)

**Turn-1 intent:** The game cannot read my editing files directly. Export a map into a form a game can load quickly, and prove nothing was lost. And before a level ships I want one report that tells me everything wrong with it, and the same across a whole folder of levels.

**Fixtures:** A generated 128 by 96 map with 4 layers, 80 objects, edit history and editor notes, using 60 of 200 tiles in its tileset, plus twelve generated levels of about 80 by 60 cells, four clean and eight each planted with 3 to 6 known faults (unknown tile id, missing spawn point, dangling reference, unreachable exit).

**Hidden checks:** The export writes a level file and reading it back gives layer cells and objects equal to the map's; the report for each faulty level lists exactly its planted faults with positions, the clean levels report none, and the folder run prints one line per level.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Export a compact binary level with a documented layout, a version number and fixed byte order, and write a loader that reads it back for a round-trip test. | The binary file's header fields sit at the documented offsets with the version number, and the loader's round-trip test matches every cell and object. |
| Where the export still contains editor-only data | Leave out history and editor notes, and drop unused tiles while renumbering the rest. | The export holds no history or notes, its tile table has 60 entries, and the renumbered cells map back to the original tiles. |
| With exports trimmed | Export text forms too: a nested text data form and delimited text per layer, each with a matching import. | Importing the nested text form and the per-layer delimited files each rebuilds a map equal to the original. |
| Next, provided the text forms rebuild an equal map | Run every check from the earlier work on one map, covering ids, rules, objects, references and reachability, and print findings grouped by severity with positions. | The single-map report covers ids, rules, objects, references and reachability, grouped under severity headings with a position for each finding. |
| Should the rules for a valid level be fixed inside the tool | Put them in a rules file: required objects and counts, forbidden tile neighbours, limits on size and object numbers, and layer naming. | Editing the rules file to require two spawn points makes a level with one fail, and a forbidden tile neighbour pair is reported at its planted cells. |
| Now that the rules file works | Add design checks: dead ends longer than a limit, items that cannot be reached, doors without a key that can be reached first, and areas the player can enter but never leave. | Planted dead ends over the limit, an unreachable item, a door whose key is behind it and a one-way pit are each reported by position. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
