# signal-processing-toolbox fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated one-second 1 kilohertz sine tone at 48,000 samples per second, 16 bits, one channel, 48,000 samples in all. Plus samples/mitdb/: ten real half-hour two-channel heart recordings, each a packed signal file with its text header file and beat annotation file, for the follow-up that reads them. |
| 2 | A generated set of five one-second files at 48,000 samples per second: a 1 kilohertz sine, a 100 to 10,000 hertz sweep, seeded white noise, a single impulse and a 500 hertz square wave, each at -12 decibels. |
| 3 | A generated one-second file with two tones, 1,000 hertz at -6 decibels and 3,300 hertz at -26 decibels, analysed in a 4,096-sample block, and six window shapes at length 1,024, each analysed with a transform padded to 65,536 points. Plus samples/mitdb/: the real half-hour heart recordings with their published beat annotations and a plain-text listing of each annotation file, for the follow-up that checks a spectrum against the annotated heart rate. |
| 4 | A generated one-million-sample noise block and a generated hour-long eight-channel file at 48,000 samples per second, and samples/mitdb/: the staged real half-hour two-channel heart recordings. The spectrum tables for all of them are stored before any change. |
| 5 | A generated ten-second white noise file at 48,000 samples per second and four finite-memory filters of 201 taps with cutoffs at 2,000 and 6,000 hertz. Plus samples/mitdb/: the real heart recordings with their published beat annotations, for the follow-up that cleans them and finds the beats. |
| 6 | A generated five-second 1 kilohertz tone at -6 decibels and 44,100 samples per second. |
| 7 | samples/mitdb/: the staged real heart recordings with their headers and annotation files, used whole and as the starting point for damage. Plus a generated folder of at least 100 damaged files, each made from a good sound file or a real recording by one known fault: cut off at a chosen byte, a header that disagrees with the data length, an odd byte count in the packed samples, a zero or huge sample rate, an annotation file ending mid-entry. |
| 8 | A generated 1 kilohertz tone at 24 bits with planted second, third and fifth harmonics at -60, -70 and -80 decibels and noise at -90. |
| 9 | A generated set of 40 saved command runs covering every command and sample format so far, each with its output files and printed results stored before the tidy-up; three of the runs use recordings from samples/mitdb/. |
| 10 | A generated 12-line script that makes a tone, filters it, resamples it, measures distortion and saves the result, plus a generated ten-second two-tone file with known levels, planted harmonics and a known noise floor. |
