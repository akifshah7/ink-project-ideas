# point-cloud-processing-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated scan of a 6.0 by 4.0 by 2.7 metre room with a 0.9 metre door opening and one 0.3 metre square column, 150,000 points from one station with 2 mm range noise, written in both formats (binary about 3 MB, text about 7 MB), with the generator's own record of the room dimensions and the station pose. |
| 2 | The single-room scan of 150,000 points with 1,500 stray points added at random positions inside and outside the room and a patch scanned twice so that its density is four times the rest; a generated flat wall and a generated cylinder of 20,000 points each with their true normals recorded by the generator. |
| 3 | Two generated scans of the same furnished room from stations 2.5 m apart, 120,000 points each with about 60 per cent overlap, the second scan saved in its own station frame with the true transform recorded; a second pair taken in a long plain corridor where sliding along the corridor is poorly constrained. |
| 4 | A cloud of 600,000 points and a pair of 300,000-point scans, generated in memory for the measurement and never written to disk; the saved outputs of the earlier cleaning recipe and the furnished-room alignment for comparison. |
| 5 | A generated scan of 200,000 points of an L-shaped room with eight wall faces, floor, a ceiling with a 15 cm step, two boxes standing on the floor, three pipes of 5, 8 and 11 cm diameter, and the generator's true label for every point and true parameters for every plane and pipe. |
| 6 | Four generated station files of the two-room scene in the gridded form, each a grid of 500 by 250 cells (125,000 cells, about 2 MB each) with around 8 per cent empty cells, a header record, a pose record and row records; the same four scans as plain clouds; and the saved outputs of earlier sessions. |
| 7 | A generated loop of 10 stations round four rooms and a corridor, 40,000 points per station, each station's pose known to the generator and each starting pose given with errors of up to 5 cm and 2 degrees; six sphere targets seen by two or more stations. |
| 8 | A generated set of awkward clouds: empty, one point, all points identical, all on one line, all on one plane, 50,000 points with not-a-number coordinates mixed in, coordinates near 1e7 metres, two scans with no overlap at all, and 40 damaged or cut-off files of each format. |
| 9 | The merged L-shaped room cloud with true floor area 31.50 square metres and volume 82.35 cubic metres known to the generator; a generated spoil heap of 80,000 points over a flat yard with a true volume worked out by the generator from its height formula; a wall leaning 9 mm over 2.7 m and a floor falling 14 mm across 6 m. |
| 10 | Forty saved command lines covering every command with their saved outputs from before the session, and the complete test suite. |
