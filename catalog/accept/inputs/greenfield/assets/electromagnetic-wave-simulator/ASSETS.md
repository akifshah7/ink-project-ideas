# electromagnetic-wave-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated run description for a 2,000-cell line with a 1 mm cell, a Gaussian pulse 30 steps wide launched at cell 200, and probes at cells 600 and 1,400; the expected arrival steps are worked out by hand from the cell size and the speed of light. |
| 2 | A generated scene of 400 by 400 cells with a point source in the middle, and a second scene of 600 by 300 cells holding a dielectric half-space of relative permittivity 4; field pictures are 8-bit grey files of at most 600 by 600 pixels. |
| 3 | A generated 200 by 200 cell test scene with a point pulse off-centre, and the same scene embedded in a 1,000 by 1,000 cell grid run in memory as the echo-free reference; nothing from the large run is saved. |
| 4 | A generated set of 60 scene files, 40 of them deliberately broken in different ways (cut off halfway, numbers out of range, overlapping edge settings, zero-sized grids, non-numbers), plus closed-box scenes of 80 by 80 cells for the conservation checks. |
| 5 | Generated scenes of 300 by 300 cells: an empty one for leakage, one with a dielectric slab 40 cells thick of relative permittivity 4, and one with a quarter-wave matching layer of permittivity 2 in front of a half-space of permittivity 4 designed for 10 GHz. |
| 6 | A generated 1,000 by 1,000 cell scene with three materials, a 10-cell absorbing layer and 16 probes, run for 2,000 steps entirely in memory; and the 30 saved probe tables of the earlier test scenes as the reference for unchanged results. |
| 7 | A generated waveguide scene 46 by 20 by 240 cells with a 0.5 mm cell, giving a guide 22.86 mm by 10.16 mm in section within half a cell, driven over 7 to 13 GHz; and a closed box of 40 by 30 by 20 cells for the resonance check. Field slices are saved as grey pictures under 100 KB each. |
| 8 | A generated dipole scene of 60 by 60 by 100 cells with a 5 mm cell and a wire 0.5 mm in radius, lengths of 0.1 and 0.5 wavelength at 300 MHz, driven through 50 ohms with a pulse covering 100 to 500 MHz; pattern tables hold 37 by 72 directions. |
| 9 | The 45 saved scenes built up so far across one, two and three dimensions, each with its probe tables, spectra, pattern tables and state files recorded before the reorganisation. |
| 10 | Generated scenes with a relaxing half-space (static permittivity 80, high-frequency 5, relaxation time 9 picoseconds), a free-electron metal slab and a single-resonance absorber, each with exact reflection worked out from the frequency-dependent formula; and a sweep description varying dipole length over 41 values. |
