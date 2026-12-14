# room-acoustics-modeller fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated box room 10 m by 7 m by 3 m whose six surfaces all soak up 0.10 of the sound that hits them, and a second copy with a ceiling that soaks up 0.60. |
| 2 | The 10 m by 7 m by 3 m box room with the source at 2, 3, 1.5 and the listener at 8, 4, 1.2, the speed of sound at 343 m per second, worked by hand for the direct sound and the floor reflection. |
| 3 | A generated ideal decay falling evenly by 60 decibels in exactly 1.000 second, sampled finely, whose measures follow from the formula for such a decay; and the arrival table of the box room over 2 seconds. |
| 4 | A generated folder in scratch/ of at least 140 broken room and material files from a fixed seed, each damaged in one named way with the message expected, plus the clean rooms and hand-worked cases from the earlier sessions. |
| 5 | The box room's arrival table over 1.5 seconds with the source and listener from before, and the ideal 1.000 second decay as a second input. |
| 6 | The box room with source and listener as before, traced with 200,000 rays from a fixed seed, and a generated fan-shaped hall of 24 surfaces with a sloping floor. |
| 7 | A fixed set of 45 runs saved in scratch/ before the tidy-up starts: formula estimates, arrival tables, measures, sound files in three forms, traced and combined responses with fixed seeds, for the box room, the L-shaped room and the fan-shaped hall, with every table and sound file kept. |
| 8 | The fan-shaped hall with a grid of 400 listener positions at 1.2 m height, a background noise level per band in the settings file, and the ideal 1.000 second decay for checking the speech measure by hand. |
| 9 | A generated concert hall of 5,000 flat surfaces including balcony fronts and ceiling panels, 400 listener positions, one million rays from a fixed seed traced for 2 seconds each, plus the saved traced results of the box room and fan-shaped hall for comparison. |
| 10 | The fan-shaped hall as the base with four generated variants, an absorbing rear wall, an absorbing ceiling, added side-wall scattering and a raised ceiling, and a targets file for a speech room: reverberation time between 0.7 and 1.0 seconds, speech clarity of at least 2 decibels and a speech index of at least 0.60 at 90 percent of seats. |
