# tile-map-editor-and-level-toolkit — Tile map editor and level toolkit

## Persona

Game level designer who runs each feature on generated sample maps and reports the command output and file checks.

## Stack

- Language: C++
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C++ executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C++ standard library.

## Product thinking

I design levels for a tile-based game and need a toolkit that builds and checks maps from commands and files, so my work can be scripted and repeated. Tile maps look simple but the hard parts are real: edges and corners that must pick the right tile from their neighbours, very large maps that cannot all sit in memory, an undo history that must restore exactly, and proving that a level can actually be finished. I need map and tileset file formats, layers with editing commands, undo, auto-tiling rules, objects with properties, collision and path checks, chunked large maps, procedural fill tools, several export formats, and level validation reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Map and tileset formats** (add) | Start with the files. I need a tileset description (tile size, tile ids, names and properties like solid or water) and a map made of a grid of tile ids. Read, check, print and save both, and make sample maps to try it on. | Each map and the tileset load without errors, print their size and tile count, and saving then reloading gives files identical to the first save. | A generated tileset of 24 tiles with names and solid or water properties, and three sample maps of 20 by 15, 64 by 64 and 200 by 120 cells. | See S1 | None new |
| 2 | **Layers and editing commands** (add) | Maps need layers, like ground, decoration and overhead, and I need commands to edit them: set a tile, fill a rectangle, flood fill, and copy and paste a region. Run the commands from a script file. | After the script runs, the tile counts per layer equal the expected counts worked out from the commands, and a pasted region equals its source cell for cell. | A generated 100 by 80 map with ground, decoration and overhead layers, and a script file of 60 edit commands. | See S2 | None new |
| 3 | **Undo history** (add) | Every edit must be undoable. Add undo and redo across all the editing commands, and let me see the history. | After 50 undos the map checksum equals the starting checksum, after 50 redos it equals the edited checksum, and the history list prints 50 entries. | A generated 120 by 90 three-layer map and a script of 50 mixed edits (set, rectangle fill, flood fill, paste). | See S3 | None new |
| 4 | **Auto-tiling rules** (add) | Drawing coastlines and walls by hand is slow. I want to paint with a terrain like grass or water and have the right edge and corner tiles chosen from the neighbours automatically. | After painting, every cell on a grass and water border holds the tile whose edge pattern matches its neighbours, checked by a test over all cells with no mismatches. | A generated 60 by 60 terrain map of grass and water blobs, and a tileset with a full set of edge and corner tiles for the grass and water pair. | See S4 | None new |
| 5 | **Objects and properties** (add) | Levels need things as well as tiles: spawn points, doors, switches, enemies, trigger areas. Add an object layer with points, rectangles and polygons, each with a type and named properties. | The object list prints 120 objects with shape, type and properties, and it is unchanged after save and reload. | A generated 80 by 60 level with 120 objects (spawn points, doors, switches, enemies, trigger rectangles and polygons), each with a type and 2 to 5 properties. | See S5 | None new |
| 6 | **Collision and path checks** (add) | I need to know where the player can walk. Build a walkability picture from the tile properties and find routes between points. | The walkability grid prints as text with solid and water cells blocked, a route is found between the two marked cells, and no route is reported into the sealed room. | A generated 50 by 40 level with solid walls and water, built with a known open path between two marked cells and one sealed room. | See S6 | None new |
| 7 | **Large maps and chunks** (add) | Some of my worlds are huge, tens of thousands of tiles on a side. Split maps into chunks so only the parts being worked on are loaded. | The script runs with only the touched chunks loaded, as shown by a printed count, and the edited cells read back correctly after save and reopen. | A generated 8,192 by 8,192 world with terrain in scattered areas, and a script that edits 2,000 cells spread across it. | See S7 | None new |
| 8 | **Procedural fill tools** (add) | Give me generators to rough out a level quickly: caves, rooms joined by corridors, and scattered decoration, all repeatable from a seed. | Each generator writes a map for every seed and size, the same seed gives an identical checksum on a second run, and different seeds give different checksums. | Ten seeds and three target sizes (60 by 40, 120 by 80, 200 by 200) for cave, room and decoration generators. | See S8 | None new |
| 9 | **Export formats** (add) | The game cannot read my editing files directly. Export a map into forms a game can load quickly, and prove nothing was lost. | The export writes a level file, and reading it back gives layer cells and objects equal to the map's. | A generated 128 by 96 map with 4 layers, 80 objects, edit history and editor notes, using 60 of 200 tiles in its tileset. | See S9 | None new |
| 10 | **Level validation reports** (add) | Before a level ships I want one report that tells me everything wrong with it, and the same across a whole folder of levels. | The report for each faulty level lists exactly its planted faults with positions, the clean levels report none, and the folder run prints one line per level. | Twelve generated levels of about 80 by 60 cells, four clean and eight each planted with 3 to 6 known faults (unknown tile id, missing spawn point, dangling reference, unreachable exit). | See S10 | None new |

## Session plans

### S1 — Map and tileset formats (add)

**Turn-1 intent:** Start with the files. I need a tileset description (tile size, tile ids, names and properties like solid or water) and a map made of a grid of tile ids. Read, check, print and save both, and make sample maps to try it on.

**Fixtures:** A generated tileset of 24 tiles with names and solid or water properties, and three sample maps of 20 by 15, 64 by 64 and 200 by 120 cells.

**Hidden checks:** Each map and the tileset load without errors, print their size and tile count, and saving then reloading gives files identical to the first save.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print a map as text using a symbol per tile, with a region option for part of the map and a count of each tile used. | The text print has one symbol per cell, the region option prints only the asked rows and columns, and the per-tile counts sum to the cell count. |
| If a map that refers to a tile id not in the tileset loads without complaint | Report every unknown id with its position and refuse to save until fixed or a fallback tile is named. | A map planted with seven unknown ids lists all seven with row and column, save is refused, and naming a fallback tile lets it save. |
| Once unknown ids are caught | Let a map use several tilesets with id ranges that must not overlap, and renumber safely when a tileset grows. | Two tilesets with overlapping id ranges are refused, and after one tileset grows by eight tiles the printed map is unchanged while the stored ids have shifted. |
| Once several tilesets work | Add a compact saved form that stores runs of the same tile briefly, with a checksum, alongside the readable text form, converting both ways without loss. | Converting to the run-based form and back gives an identical map, and the compact file is smaller for a map with long runs. |
| If a cut-off or altered file loads as a smaller map | Detect it from the header and checksum and say exactly where the data ends. | A compact file cut at a known byte is refused with a message giving that byte offset, and one with a flipped byte fails the checksum. |
| Once damage is detected | Add tile flips and quarter-turns stored per cell, and write a small picture file of the map in a plain uncompressed format, verified by reading its size and pixel colours back. | Flips and turns per cell survive save and reload, and the picture file read back has width and height equal to map size times tile size and the expected colour at ten sampled cells. |

### S2 — Layers and editing commands (add)

**Turn-1 intent:** Maps need layers, like ground, decoration and overhead, and I need commands to edit them: set a tile, fill a rectangle, flood fill, and copy and paste a region. Run the commands from a script file.

**Fixtures:** A generated 100 by 80 map with ground, decoration and overhead layers, and a script file of 60 edit commands.

**Hidden checks:** After the script runs, the tile counts per layer equal the expected counts worked out from the commands, and a pasted region equals its source cell for cell.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add layer order, visibility, locking and per-layer offset, with a command that prints the stack and a flattened view of what ends up on top at each cell. | The stack print shows order, visibility, lock and offset per layer, edits to a locked layer are refused, and the flattened view shows the topmost visible tile at sampled cells. |
| If a command that goes outside the map corrupts or crashes | Clip to the map with a note saying how many cells were outside, and name the script line of any bad command. | A rectangle fill that runs past the edge reports how many cells fell outside, and a bad command is reported with its script line number while the map stays valid. |
| Once clipping works | Add line, hollow rectangle, ellipse and polygon outline tools that are exact and symmetric, tested by counting cells. | Tests count cells for each shape: a line of known length, a hollow rectangle's border, and an ellipse and polygon outline that are the same when mirrored. |
| Once shape tools work | Add selections by rectangle, by matching tile, and by connected area, combinable with add, subtract and intersect, that later commands act on. | The cell counts of selections made by rectangle, matching tile and connected area, and of their add, subtract and intersect, match expected numbers, and a fill changes only selected cells. |
| If flood fill on a 2,000 by 2,000 map is slow or runs out of stack | Fill by scan lines without deep recursion and report the time. | Flood fill of an open 2,000 by 2,000 map changes four million cells, finishes without a stack error and prints its time. |
| Once fills are fast | Add stamps: save a region with all its layers as a named stamp, paste it with flip and rotation, and resize the map from any side while keeping content in place. | A stamp pasted with flip and rotation matches the transformed source on every layer, and after growing the map from the left each old cell is found shifted by the added width. |

### S3 — Undo history (add)

**Turn-1 intent:** Every edit must be undoable. Add undo and redo across all the editing commands, and let me see the history.

**Fixtures:** A generated 120 by 90 three-layer map and a script of 50 mixed edits (set, rectangle fill, flood fill, paste).

**Hidden checks:** After 50 undos the map checksum equals the starting checksum, after 50 redos it equals the edited checksum, and the history list prints 50 entries.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prove it: run several hundred random edits from a seed, undo them all, and show the map is identical to the start by checksum; then redo and compare with the edited one. | A run of 500 seeded random edits prints matching checksums after undoing all and again after redoing all. |
| If each history step stores a full copy of the map | Store only the changed cells per step and report the memory used for a thousand edits on a large map. | Reported history memory for 1,000 small edits on a 2,000 by 2,000 map is a tiny fraction of 1,000 full map copies. |
| Once steps are compact | Group the edits of one script block or one stamp paste into a single undo step, with a name shown in the history list. | A script block of 12 commands and a stamp paste each show as one named history entry, and one undo reverts all of it. |
| Once grouping works | Save the history with the map so undo still works after closing and reopening, with a limit on its size. | After saving and reopening, undo still restores the earlier checksum, and the saved history stays under the set size limit by dropping the oldest steps. |
| If undo after a map resize or a layer delete restores wrongly | Make structural changes such as resize, add, delete and reorder layers fully undoable, with tests. | Tests undo a resize, a layer add, a layer delete and a reorder, and each returns the map to its earlier checksum with layer contents intact. |
| Once structural undo works | Keep branches: after undoing and making a new edit, keep the old future as a named branch I can list and return to. | After undoing five steps and making a new edit, the branch list shows the old future by name, and switching to it restores its checksum. |

### S4 — Auto-tiling rules (add)

**Turn-1 intent:** Drawing coastlines and walls by hand is slow. I want to paint with a terrain like grass or water and have the right edge and corner tiles chosen from the neighbours automatically.

**Fixtures:** A generated 60 by 60 terrain map of grass and water blobs, and a tileset with a full set of edge and corner tiles for the grass and water pair.

**Hidden checks:** After painting, every cell on a grass and water border holds the tile whose edge pattern matches its neighbours, checked by a test over all cells with no mismatches.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support the 16-case edge set and the 47-case edge-and-corner set, described in a rules file that maps each neighbour pattern to a tile. | With the 16-case and the 47-case rules files loaded in turn, every neighbour pattern on a test map that contains all cases maps to the tile the file names. |
| If editing one cell leaves stale edges around it | Re-evaluate the neighbours of every changed cell, and make the result the same whatever order the cells were painted in. | Painting the same cells in three different orders gives the same checksum, and changing one cell updates its neighbours with no stale edge found by the full check. |
| Once results are order-independent | Handle transitions between more than two terrains with a priority order, and report pairs that have no transition tiles. | A three-terrain map uses the transition set of the higher-priority terrain at each border, and a terrain pair with no tiles is listed in a report. |
| Once multi-terrain works | Add general pattern rules: match a small neighbourhood with wildcards and replace it, applied repeatedly until nothing changes, with a guard against rules that never settle. | A wildcard rule set applied until stable gives the expected result on a small map, and a pair of rules that undo each other stops at the guard with a message. |
| If a rules file with two rules for the same pattern is accepted | Check the rules file for conflicts and gaps and list the neighbour patterns that no rule covers. | A rules file with two rules for one pattern is refused naming both lines, and the gap report lists the patterns no rule covers. |
| Once rule checks work | Add random variants with weights for a pattern, repeatable from a seed and stable under undo, and time auto-tiling a full 1,000 by 1,000 terrain. | Variant counts over a large area are close to the set weights, the same seed gives the same map, undo and redo keep the same variants, and the 1,000 by 1,000 time is printed. |

### S5 — Objects and properties (add)

**Turn-1 intent:** Levels need things as well as tiles: spawn points, doors, switches, enemies, trigger areas. Add an object layer with points, rectangles and polygons, each with a type and named properties.

**Fixtures:** A generated 80 by 60 level with 120 objects (spawn points, doors, switches, enemies, trigger rectangles and polygons), each with a type and 2 to 5 properties.

**Hidden checks:** The object list prints 120 objects with shape, type and properties, and it is unchanged after save and reload.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Define object types in a file with typed properties, defaults and allowed ranges, and check every object against its type. | With a type file loaded, objects missing a property show the default, and 10 planted wrong-type or out-of-range values are reported. |
| If an object placed outside the map or with a misspelt property passes | Report it with the object id, name and position, and suggest the nearest valid property name. | An object outside the map and one with a misspelt property are reported with id, name and position, and the nearest valid property name is suggested. |
| Once objects are checked | Let properties refer to other objects, like a switch that opens a door, and report references to missing objects and unused targets. | A switch pointing at a door resolves to it, three planted references to missing objects are reported, and two doors that nothing points at are listed as unused. |
| Once references work | Add object templates: an object made from a template inherits its properties and overrides some, and changing the template updates all of them. | Objects made from a template show its values, their overrides stay, and changing the template changes the printed value on all 30 objects that did not override it. |
| If finding objects in a region scans all of them | Index objects by area so region queries stay fast with 50,000 objects, and report timings. | With 50,000 generated objects, region queries return the same ids as a full scan and the printed query time is far lower with the index. |
| Once queries are fast | Add commands to move, copy, align and snap objects to the tile grid, all undoable, and include objects in stamps and in map resize. | After snap every object coordinate is a multiple of the tile size, each move, copy and align is reversed by undo, and objects inside a stamp or a resized map keep their relative positions. |

### S6 — Collision and path checks (add)

**Turn-1 intent:** I need to know where the player can walk. Build a walkability picture from the tile properties and find routes between points.

**Fixtures:** A generated 50 by 40 level with solid walls and water, built with a known open path between two marked cells and one sealed room.

**Hidden checks:** The walkability grid prints as text with solid and water cells blocked, a route is found between the two marked cells, and no route is reported into the sealed room.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find the shortest route between two cells with four-way or eight-way movement, without cutting corners past solid tiles, and print its length and cells. | The four-way and eight-way route lengths match a brute-force search, and no eight-way step passes diagonally between two solid cells. |
| If every walkable tile costs the same | Give tiles a movement cost, such as slow mud, and one-way tiles, and find the cheapest route. | With a mud strip of cost 5 the cheapest route goes round it at the planted cost, and a one-way tile is never crossed against its direction. |
| Once costs work | List the separate walkable regions and say which objects sit in each, so I can see an unreachable item at once. | The region list shows the planted number of regions with sizes, and the item placed in the sealed room is listed under its own region. |
| Once regions are listed | Model doors and keys from the object layer: work out whether the exit can be reached from the start, collecting keys in a workable order, and print that order. | On a level with three keys and three doors the output says the exit is reachable and prints a key order that a test replays successfully, and with one key behind its own door it says unreachable. |
| If a route on a 2,000 by 2,000 map takes seconds | Speed route finding up with a coarser grid of regions on top, and report timing and how close the route is to the true shortest. | On a 2,000 by 2,000 map the times with and without the coarse grid are printed, and the fast route's length is within the stated percentage of the true shortest. |
| Once fast routes work | Add a side-view mode with gravity: given jump height and distance, work out which platforms can be reached from which, and list ledges that cannot be reached. | For a side-view level with planted platforms the reach table matches expected links for the given jump height and distance, and the two planted unreachable ledges are listed. |

### S7 — Large maps and chunks (add)

**Turn-1 intent:** Some of my worlds are huge, tens of thousands of tiles on a side. Split maps into chunks so only the parts being worked on are loaded.

**Fixtures:** A generated 8,192 by 8,192 world with terrain in scattered areas, and a script that edits 2,000 cells spread across it.

**Hidden checks:** The script runs with only the touched chunks loaded, as shown by a printed count, and the edited cells read back correctly after save and reopen.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Store the map as chunk files with an index, load a chunk on first touch, and report how many chunks an operation loaded. | The map folder holds chunk files and an index, and reading one cell reports one chunk loaded while a region across four chunks reports four. |
| If memory keeps growing as a script walks across the map | Keep a limit on loaded chunks and write out and drop the least recently used, without losing edits. | A script that walks the whole map keeps the loaded chunk count at or under the limit throughout, and every edit is still present at the end. |
| Once the memory limit holds | Make edits, fills, stamps and auto-tiling work correctly across chunk borders, with tests placed exactly on the borders. | A fill, a stamp and an auto-tile edit placed exactly across a chunk border give the same result as on an unchunked copy of the same area. |
| Once borders are correct | Make undo work for edits in chunks that have since been dropped from memory. | Undo of an edit in a chunk that has since been dropped restores the old cells, confirmed by checksum after reload. |
| If saving a large map rewrites every chunk | Write only changed chunks, and make a save all-or-nothing so a cut-off save cannot leave a mix of old and new. | After editing one chunk, a save changes the modified time of only that chunk file and the index, and a save cut off partway leaves the old map loading intact. |
| Once saves are safe | Do not store empty chunks at all, support maps that grow in any direction, and run route finding and region listing across chunks on a 20,000 by 20,000 sample with timings. | No file exists for an all-empty chunk, writing at negative coordinates grows the map, and route and region runs on a 20,000 by 20,000 sample print their timings. |

### S8 — Procedural fill tools (add)

**Turn-1 intent:** Give me generators to rough out a level quickly: caves, rooms joined by corridors, and scattered decoration, all repeatable from a seed.

**Fixtures:** Ten seeds and three target sizes (60 by 40, 120 by 80, 200 by 200) for cave, room and decoration generators.

**Hidden checks:** Each generator writes a map for every seed and size, the same seed gives an identical checksum on a second run, and different seeds give different checksums.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make caves by repeated neighbour smoothing of random fill, then join or remove cut-off pockets so everything open is connected, and report the open share. | Each cave has exactly one open region by the region count, and the printed open share lies within the set band. |
| If rooms overlap or corridors miss doors | Place rooms without overlap by splitting the area, join them so every room is reachable, and add a set share of extra loops. | No two room rectangles overlap, every room is reachable from the first, and the number of extra loop corridors matches the set share. |
| Once rooms connect | Generate smooth height and moisture fields from layered random values and turn them into terrain bands that feed the auto-tiling. | Neighbouring cells of the height and moisture fields differ by less than a set step, and each terrain band's cell count is within the expected range. |
| Once terrain bands work | Scatter decoration with a minimum spacing and only on allowed terrain, and place stamps such as buildings where they fit. | Every decoration sits on allowed terrain, no two are closer than the minimum spacing, and placed buildings overlap neither each other nor blocked cells. |
| If generated levels are sometimes unfinishable | Place start, exit, keys and doors using the reachability check, and regenerate only the failing part. | All 100 seeded levels pass the reachability check from start to exit with keys, and the log names the regenerated parts. |
| Once levels are always finishable | Restrict any generator to a selection so I can regenerate one area, keep the whole run undoable as one step, and generate a 4,000 by 4,000 world chunk by chunk with matching borders. | With a selection set only cells inside it change, one undo reverts the whole run, and cells along chunk borders of the 4,000 by 4,000 world match a single-pass run on a sample region. |

### S9 — Export formats (add)

**Turn-1 intent:** The game cannot read my editing files directly. Export a map into forms a game can load quickly, and prove nothing was lost.

**Fixtures:** A generated 128 by 96 map with 4 layers, 80 objects, edit history and editor notes, using 60 of 200 tiles in its tileset.

**Hidden checks:** The export writes a level file, and reading it back gives layer cells and objects equal to the map's.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Export a compact binary level with a documented layout, a version number and fixed byte order, and write a loader that reads it back for a round-trip test. | The binary file's header fields sit at the documented offsets with the version number, and the loader's round-trip test matches every cell and object. |
| If the export still contains editor-only data | Leave out hidden layers, history and editor notes, and drop unused tiles while renumbering the rest. | The export holds no hidden layer, history or notes, its tile table has 60 entries, and the renumbered cells map back to the original tiles. |
| Once exports are trimmed | Export text forms too: a nested text data form and delimited text per layer, each with a matching import. | Importing the nested text form and the per-layer delimited files each rebuilds a map equal to the original. |
| Once the text forms round-trip | Merge the walkability data into rectangles to cut the number of collision shapes, and report the count before and after. | The printed rectangle count is lower than the solid cell count, and the rectangles cover every solid cell and no open cell without overlap. |
| If the picture export is only a flat tile-colour image | Compose the layers in order with transparency, at a chosen scale, into a picture file, and verify by reading back pixel values at known cells. | The picture file has width and height equal to map size times scale, and pixels at ten known cells equal the expected blended colours. |
| Once pictures are verified | Export a tile atlas containing only the used tiles with a mapping table, and a batch export of a folder of 200 maps with a summary of sizes and times. | The atlas holds only the 60 used tiles with a mapping table covering each, and the batch run on 200 maps prints a summary of 200 rows with size and time. |

### S10 — Level validation reports (add)

**Turn-1 intent:** Before a level ships I want one report that tells me everything wrong with it, and the same across a whole folder of levels.

**Fixtures:** Twelve generated levels of about 80 by 60 cells, four clean and eight each planted with 3 to 6 known faults (unknown tile id, missing spawn point, dangling reference, unreachable exit).

**Hidden checks:** The report for each faulty level lists exactly its planted faults with positions, the clean levels report none, and the folder run prints one line per level.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run every check from the earlier work on one map, covering ids, rules, objects, references and reachability, and print findings grouped by severity with positions. | The single-map report covers ids, rules, objects, references and reachability, grouped under severity headings with a position for each finding. |
| If the rules for what counts as a valid level are fixed in the tool | Put them in a rules file: required objects and counts, forbidden tile neighbours, limits on size and object numbers, and layer naming. | Editing the rules file to require two spawn points makes a level with one fail, and a forbidden tile neighbour pair is reported at its planted cells. |
| Once the rules file works | Add design checks: dead ends longer than a limit, items that cannot be reached, doors without a key that can be reached first, and areas the player can enter but never leave. | Planted dead ends over the limit, an unreachable item, a door whose key is behind it and a one-way pit are each reported by position. |
| Once design checks work | Report level figures: route length from start to exit, share of the map reachable, object density, and a rough difficulty figure from them. | The printed start-to-exit route length, reachable share and object density match values worked out separately, and the difficulty figure rises on a harder planted level. |
| If every warning must be fixed or seen again each time | Let me accept a known finding with a reason stored in the map, and list accepted findings separately. | An accepted finding with a stored reason moves to its own list on the next run and no longer counts towards failure. |
| Once accepted findings work | Validate a folder of 300 generated levels into a summary table with a failure exit code, and compare against the previous run to show new and fixed findings. | The run over 300 generated levels prints a summary table, exits non-zero when any level fails, and the comparison with the previous run lists the planted new and fixed findings. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
