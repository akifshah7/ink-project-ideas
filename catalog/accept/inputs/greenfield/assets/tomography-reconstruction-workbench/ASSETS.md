# tomography-reconstruction-workbench fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A built-in head-like test object of ten ellipses with densities differing by 1 to 2 percent in the interior, a generated object of 30 random ellipses, and a single centred disc; scans of 720 angles over half a turn by 729 detector positions, saved as a numeric file of about 4 MB and as a 16-bit grey picture. |
| 2 | The 720 by 729 scans of the disc, the head-like object and the 30-ellipse object from the first session, with truth images at 512 by 512; rebuilt slices are saved as 16-bit grey files of about 0.5 MB each. |
| 3 | Fan-beam scans of the head-like object and the disc with the source 500 mm from the centre and the detector 1,000 mm from the source, 720 angles over a full turn and 800 detector elements, in arc and flat variants; and short scans over half a turn plus the fan angle. |
| 4 | The parallel and fan-beam scans of the head-like object at 720 angles and a 512 by 512 grid, generated in memory; and the 24 slices saved in earlier sessions as the reference for unchanged results. |
| 5 | Scans of a 200 mm water-like disc with five low-contrast inserts of 0.3 to 2 percent and a thin wire, at 1e4, 1e5 and 1e6 photons per ray; a five-energy beam with water-like and bone-like absorption tables set in the project; all noise from a seeded generator written in the project. |
| 6 | Scans of the head-like object and a piecewise-flat object of 12 regions at 256 by 256: 30 and 60 angles without noise, 360 angles at 1e4 photons, and a 120-degree limited arc; filtered back-projection slices of the same data as the baseline. |
| 7 | Random images and random measurement sets of 128 by 128 and 180 by 185 for the mirror test in each geometry; 40 measurement and geometry files broken in different ways (cut off, wrong sizes, non-numbers, angles repeated or unsorted); and iterative runs of 200 iterations with state saved every 20. |
| 8 | Scans of the water disc with inserts at 720 angles with planted faults: 12 elements with gain errors of 1 to 3 percent, 4 dead elements, two metal pins, an axis offset of 3.4 elements, and a detector cut to 70 percent of the object's width; each fault's size and place known from the simulator. |
| 9 | The 50 slices, measurement files, correction outputs and quality tables saved from earlier sessions across all three geometries, recorded before the reorganisation, plus the in-memory timing benchmark. |
| 10 | A three-dimensional head-like object of 10 ellipsoids and a stack of flat discs; cone-beam scans of 180 angles on a 192 by 160 detector held in memory; volumes of 128 by 128 by 96 saved as 16-bit data of about 3 MB; and a study description of 4 doses by 3 angle counts by 2 methods with 5 noise realisations each, saving only tables. |
