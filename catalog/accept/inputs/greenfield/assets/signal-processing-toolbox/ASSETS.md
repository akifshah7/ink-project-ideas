# signal-processing-toolbox fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated one-second 1 kilohertz sine tone at 48,000 samples per second, 16 bits, one channel, 48,000 samples in all. |
| 2 | A generated set of five one-second files at 48,000 samples per second: a 1 kilohertz sine, a 100 to 10,000 hertz sweep, seeded white noise, a single impulse and a 500 hertz square wave, each at -12 decibels. |
| 3 | A generated one-second file with two tones, 1,000 hertz at -6 decibels and 3,300 hertz at -26 decibels, and a 4,096-sample block. |
| 4 | A generated set of six window shapes at length 1,024, each analysed with a transform padded to 65,536 points. |
| 5 | A generated ten-second white noise file at 48,000 samples per second and four finite-memory filters of 201 taps with cutoffs at 2,000 and 6,000 hertz. |
| 6 | A generated five-second 1 kilohertz tone at -6 decibels and 44,100 samples per second. |
| 7 | A generated ten-second sweep from 100 to 10,000 hertz at 48,000 samples per second. |
| 8 | A generated 1 kilohertz tone at 24 bits with planted second, third and fifth harmonics at -60, -70 and -80 decibels and noise at -90. |
| 9 | A generated 12-line script that makes a tone, filters it, resamples it, measures distortion and saves the result. |
| 10 | A generated ten-second two-tone file with known levels, planted harmonics and a known noise floor. |
