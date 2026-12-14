# procedural-texture-generator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Generated test cards at 16, 256, 1024 and 4096 pixels square with 1, 3 and 4 channels (a horizontal ramp, a vertical ramp, a checkerboard of 8-pixel squares and a seeded random field), each with the checksum of its raw values recorded by the generator. |
| 2 | A generated matrix of 240 renders: four noise kinds by five scales (2, 4, 8, 16 and 32 cells across) by four seeds by three sizes (256, 512 and 1024), with reference checksums stored from the first accepted run and a hand-worked 4 by 4 lattice case for value noise. |
| 3 | A generated set of 160 pattern renders: eight pattern kinds by five parameter sets by sizes 256 and 1024 and two rotations of 0 and 90 degrees, with expected coverage figures computed by the generator from the geometry (for example the mortar share of a brick wall with given brick and gap sizes). |
| 4 | A generated set of 300 valid graph files from 5 to 200 nodes built from the sources so far plus simple arithmetic nodes (add, multiply, mix, invert, threshold), each with its expected output checksum recorded from evaluating the same recipe by direct function calls in a test, and 150 invalid graphs with one recorded mistake each. |
| 5 | Three generated benchmark graphs of 20, 60 and 150 nodes mixing every source kind and the arithmetic nodes, rendered at 1024, 2048 and 4096 pixels square with a fixed seed, with the checksum of every output stored before any change; timings from an optimised build on a stated number of cores. |
| 6 | A generated set of 200 filter graphs, each a seamless source followed by one to five filters with seeded settings, plus exact cases with known answers: a single bright pixel for blur (the result must be the blur's own weights), a two-level step for edge finding, and a ramp for levels and curves. |
| 7 | A generated set of 2,000 mutated graph files (deleted characters, swapped tokens, huge numbers, negative sizes, 10,000-character names, 5,000-node chains, deeply nested includes), 600 damaged image files of each format (truncated at every chunk boundary, flipped bits, impossible sizes, wrong checksums), and a reference evaluator in the tests that computes 40 small graphs pixel by pixel with no shared code. |
| 8 | Generated height fields with known answers at 512 and 1024 pixels: a flat plane, a plane tilted by a known angle wrapped as a sawtooth, a grid of hemispherical bumps of known radius, and sine ripples of known wavelength and height, plus 50 material graphs with five named outputs each. |
| 9 | A generated set of 500 images with known properties: 100 seamless noises, 100 deliberately non-tiling versions of the same, 100 patterns with a known repeat count, 100 with a known dominant feature size, and 100 with a planted visible seam of stated strength; plus 20 material graphs each rendered for 50 seeds. |
| 10 | A saved set of 80 graphs covering every node kind and every material role, with all outputs and the complete text output of check mode and analyse stored before the work starts; the full test suite; and the benchmark timings from the speed session. |
