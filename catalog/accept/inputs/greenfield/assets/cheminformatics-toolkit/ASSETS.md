# cheminformatics-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generator, seeded, that builds 20,000 random valid molecules of 5 to 60 heavy atoms as graphs (chains, branches, rings, fused rings, charged and isotopic atoms) and writes each as a string along with its atom count, bond count, ring-bond count and formula known from construction; the file is about 1 MB. |
| 2 | A hand-built table of 120 ring systems with the expected answer for each (aromatic or not, and the number of aromatic atoms), covering five- and six-membered rings with nitrogen, oxygen and sulfur, fused systems, charged rings and rings with outside double bonds; plus 10,000 generated fused-ring molecules written both with alternating bonds and with lowercase atoms. |
| 3 | The generator extended to write each of 5,000 molecules 20 times with random atom order, random branch order and random ring digits, with and without stereo marks, and to emit 2,000 pairs of different molecules that are close relatives (same formula, different connections or opposite handedness). |
| 4 | The 20,000-molecule file, the 120-entry ring table and the 5,000 by 20 spellings set, with their formulas, aromatic sets and canonical strings saved before the reorganisation. |
| 5 | The generator extended to plant one of 60 known fragments (acid, amide, ester, nitro, halogen on an aromatic ring, fused ring pairs and so on) a known number of times into 20,000 molecules, recording per molecule which fragments it holds and how many times; about 1.5 MB. |
| 6 | A fuzzer that produces 200,000 strings by mutating valid ones (run in batches in memory, keeping only failures); 3,000 generated extreme molecules (500-atom chains, 30-ring fused sheets, cages, polycations, every element in the table); and a slow brute-force graph comparison used as the independent referee on molecules up to 12 atoms. |
| 7 | The 20,000-molecule file; 2,000 generated families of 6 close analogues each made by small edits to one parent; a hand-worked table of 40 molecules with expected descriptor values; and an atom-contribution table written into the project. |
| 8 | A generated incoming stream of 60,000 records with names, of which 12,000 are respellings of earlier ones, 3,000 are salts of earlier ones and 500 are invalid, delivered in 6 batch files of about 0.5 MB each; the library folder stays under 20 MB. |
| 9 | A generated library of 150,000 distinct molecules built in memory and written in segments of under 6 MB each, about 20 MB in the folder and removed after the measurements; 40 saved queries (20 substructure, 20 similarity) with their result lists recorded before the work. |
| 10 | A writer in the generator that emits 10,000 of the known molecules as connection-table records with 2 to 6 data fields each, in both the older fixed-column layout and the newer extended layout, about 6 MB per file and removed after each run; plus three small library folders saved by the builds of the previous two sessions. |
