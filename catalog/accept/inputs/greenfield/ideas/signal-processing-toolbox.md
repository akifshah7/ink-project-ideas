# signal-processing-toolbox — Signal processing toolbox

## Persona

Audio measurement engineer who wants each change proven on generated signals with known answers and on real heart recordings, with the numbers written out in the reply.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The folder starts as a CMake C executable called `sigtool` with a CTest smoke test; the smoke check builds one cycle of a sine wave in memory and prints its peak and average level in decibels. Use only the C standard library, with no outside packages and no network. `samples/mitdb/` already holds real two-channel heart signal recordings with their headers and beat annotations, staged before the first session; generated sound files and results go in `scratch/`, which is not kept in the repository.

## Product thinking

I am an audio measurement engineer and I need a command-line toolbox that works on sound files I generate, and on a set of real heart signal recordings I keep for testing on messy data, with every result given as numbers I can check. The hard parts are the subtle ones: sample formats and clipping, energy leaking between frequency bins, filters that are unstable or ring, resampling that folds high tones back into the audible range, and measuring distortion 100 decibels below the signal without the tool's own errors showing up. The product needs sound file reading and writing, generators and mixing, spectra, window functions, filter design, resampling, spectrogram data export, distortion and noise measures, batch scripts and measurement reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Sound file read and write** (add) | Let's write sigtool, a command-line signal processing toolbox in C that works on sound files and gives every result as numbers that can be checked. First, I want to read and write the common uncompressed sound file format. Write a one-second 1 kilohertz tone at 48,000 samples per second, 16 bits, read it back, and report the header details and that every sample matches. | The printed header shows 48,000 samples per second, 16 bits, one channel and 48,000 samples, and the read-back comparison reports zero mismatching samples. | A generated one-second 1 kilohertz sine tone at 48,000 samples per second, 16 bits, one channel, 48,000 samples in all. Plus samples/mitdb/: ten real half-hour two-channel heart recordings, each a packed signal file with its text header file and beat annotation file, for the follow-up that reads them. | See S1 | None new |
| 2 | **Generators and mixing** (add) | I need test signals. Generate sine tones, sweeps from one frequency to another, white noise from a seed, impulses and square waves at a given level in decibels, and report the measured level and frequency of each. | The measured level of each file is within 0.1 decibel of -12 and the measured frequency of the sine and square is within 0.1 hertz of the request, and the same seed gives a byte-identical noise file. | A generated set of five one-second files at 48,000 samples per second: a 1 kilohertz sine, a 100 to 10,000 hertz sweep, seeded white noise, a single impulse and a 500 hertz square wave, each at -12 decibels. | See S2 | None new |
| 3 | **Spectra, window functions and spectrogram data** (add) | I want to see what frequencies are in a file. Compute the spectrum of a block of samples with a fast transform and report the frequency and level of the strongest peaks for a two-tone test file. A tone that does not fit the block exactly smears across the spectrum, so add a set of window shapes applied before the transform and report main-lobe width and highest side-lobe level for each. | The peak list reports two peaks within one bin spacing of 1,000 and 3,300 hertz with levels 20 decibels apart within 0.5, and a table prints main-lobe width in bins and highest side-lobe level per window, with the plain rectangle at 2 bins and -13.3 decibels within 0.1. | A generated one-second file with two tones, 1,000 hertz at -6 decibels and 3,300 hertz at -26 decibels, analysed in a 4,096-sample block, and six window shapes at length 1,024, each analysed with a transform padded to 65,536 points. Plus samples/mitdb/: the real half-hour heart recordings with their published beat annotations and a plain-text listing of each annotation file, for the follow-up that checks a spectrum against the annotated heart rate. | See S3 | None new |
| 4 | **Speed pass on transforms and long files** (optimise) | Long files have become slow and heavy. Measure first: time a one-million-point transform, an averaged spectrum of a generated hour-long eight-channel file, and the same over all the real half-hour recordings in samples/mitdb/, with peak memory for each, and tell me where the time and memory go. Then make the slowest part faster and report the before and after numbers with the results unchanged. | The reply says where the time and memory went, prints before and after times with the after figures lower, the transform's round-trip error is the same figure both times, and every stored spectrum table is reproduced to the last printed digit. | A generated one-million-sample noise block and a generated hour-long eight-channel file at 48,000 samples per second, and samples/mitdb/: the staged real half-hour two-channel heart recordings. The spectrum tables for all of them are stored before any change. | See S4 | None new |
| 5 | **Filter design** (add) | I need filters. Design low-pass, high-pass, band-pass and band-stop filters of the finite-memory kind from cutoff frequencies and a number of taps, apply them to a file, and report measured passband ripple and stopband rejection. | For each of the four filters the measured passband ripple and stopband rejection are printed, with rejection above 40 decibels, and the filtered file's band levels show the stopband drop. | A generated ten-second white noise file at 48,000 samples per second and four finite-memory filters of 201 taps with cutoffs at 2,000 and 6,000 hertz. Plus samples/mitdb/: the real heart recordings with their published beat annotations, for the follow-up that cleans them and finds the beats. | See S5 | None new |
| 6 | **Resampling** (add) | I need to change sample rates. Convert a file between 44,100 and 48,000 samples per second, and report the level of a test tone before and after and the strongest unwanted tone. | After conversion to 48,000 the tone reads -6 decibels within 0.01 at 1,000 hertz within 0.1, the strongest unwanted tone is printed below -100 decibels, and the output has exactly 240,000 samples. | A generated five-second 1 kilohertz tone at -6 decibels and 44,100 samples per second. | See S6 | None new |
| 7 | **Hardening the readers and the measuring chain** (reliability) | Time for a hardening round on everything so far. Go looking for faults yourself: run every command over every real recording in samples/mitdb/ and over a pile of deliberately damaged sound files, signal files, headers and annotation files, and make sure each fault gives a clear message and never a crash, a hang or a half-written output. Fix what you find, each with a test that would have caught it, and tell me what you found. | Every command finishes on every real recording with the header checksums still matching, each damaged file gives a non-zero exit and a message naming the fault with no output file left behind, and the reply lists each fault found with the name of its new test. | samples/mitdb/: the staged real heart recordings with their headers and annotation files, used whole and as the starting point for damage. Plus a generated folder of at least 100 damaged files, each made from a good sound file or a real recording by one known fault: cut off at a chosen byte, a header that disagrees with the data length, an odd byte count in the packed samples, a zero or huge sample rate, an annotation file ending mid-entry. | See S7 | None new |
| 8 | **Distortion and noise measures** (add) | This is the core of my job. Measure harmonic distortion of a tone, both total and per harmonic, signal-to-noise ratio and the combined distortion-plus-noise figure, on a generated tone with known added harmonics. | Per-harmonic levels read within 0.2 decibel of the planted values, total harmonic distortion matches their combined level, and signal-to-noise reads 90 decibels within 0.5. | A generated 1 kilohertz tone at 24 bits with planted second, third and fifth harmonics at -60, -70 and -80 decibels and noise at -90. | See S8 | None new |
| 9 | **Turning commands into reusable steps** (refactor) | Each command has grown its own way of opening files, reading options, converting units, running its processing and saving, so the same work is written many times and no command can feed another without going through a file. Next I want scripts that chain steps, which this layout would make hard. Tidy it so every operation is a step with declared settings that takes signals in and gives signals or measurements out, and the commands are thin wrappers around steps. Behaviour must not change: the whole test suite passes and saved runs give identical output. Bring the notes on how the program is organised up to date. | All 40 saved runs give byte-identical output files and printed results before and after, the full test suite passes, and the organisation notes list every step with its settings and what it takes in and gives out. | A generated set of 40 saved command runs covering every command and sample format so far, each with its output files and printed results stored before the tidy-up; three of the runs use recordings from samples/mitdb/. | See S9 | None new |
| 10 | **Batch scripts and measurement reports** (add) | I repeat the same chains of steps daily and I need to file the results. Let me write a small script file of commands, such as generate, filter, resample, measure and save, and run it in one go with a log of every step. Then produce a plain-text measurement report for a sound file with levels, spectrum peaks, distortion, noise and response figures, plus the settings used. | One command runs the script, the output files exist and the log has one line per step with its settings, result and time, and the report file lists levels, the two spectrum peaks, distortion, noise and response figures matching the planted values, followed by every setting used. | A generated 12-line script that makes a tone, filters it, resamples it, measures distortion and saves the result, plus a generated ten-second two-tone file with known levels, planted harmonics and a known noise floor. | See S10 | None new |

## Session plans

### S1 — Sound file read and write (add)

**Turn-1 intent:** Let's write sigtool, a command-line signal processing toolbox in C that works on sound files and gives every result as numbers that can be checked. First, I want to read and write the common uncompressed sound file format. Write a one-second 1 kilohertz tone at 48,000 samples per second, 16 bits, read it back, and report the header details and that every sample matches.

**Fixtures:** A generated one-second 1 kilohertz sine tone at 48,000 samples per second, 16 bits, one channel, 48,000 samples in all. Plus samples/mitdb/: ten real half-hour two-channel heart recordings, each a packed signal file with its text header file and beat annotation file, for the follow-up that reads them.

**Hidden checks:** The printed header shows 48,000 samples per second, 16 bits, one channel and 48,000 samples, and the read-back comparison reports zero mismatching samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Support 8, 16, 24 and 32-bit whole-number samples and 32-bit fractional samples, one to eight channels, with a round trip check for each. | A round-trip test over all five sample formats and one to eight channels reports zero mismatches for each of the 40 combinations. |
| When a file has extra sections in its header or an odd-length section | Skip sections the tool does not need, keep going, and list what was skipped. | A generated file with two extra header sections, one of odd length, reads with the correct sample count and prints the names and sizes of the skipped sections. |
| Now that all formats round-trip | Explain damaged files: a cut-off file, a data length that disagrees with the file size, a zero sample rate, each with a clear message and as much recovered as is safe. | Three generated damaged files each give a message naming the fault, and the cut-off file still returns the count of whole samples recovered. |
| With damaged files explained | Add an info command printing length, peak level, average level, steady offset and clipped sample count per channel. | The info command on a generated two-channel file with a planted offset and 12 clipped samples prints length, peak, average level, that offset and a clipped count of 12 per channel. |
| For the real heart recordings in samples/mitdb/ | Read the real recordings too: each has a short text header and a signal file holding two channels of 12-bit samples packed three bytes to a pair. Convert each one to a two-channel sound file and back again, and report the rate, channel count, sample count and the info figures for each recording. | For every staged recording the printed rate and sample count equal those stated in its header file, each channel's sample checksum matches the checksum recorded in the header, and converting to a sound file and back reproduces the packed signal file byte for byte. |
| In case a file is converted to fewer bits | Add proper rounding with optional small random noise before rounding, and report the error level with and without it. | Converting a quiet 24-bit tone to 16 bits prints the error level with and without added noise, and without it the error shows tones at multiples of the signal frequency that vanish with it. |

### S2 — Generators and mixing (add)

**Turn-1 intent:** I need test signals. Generate sine tones, sweeps from one frequency to another, white noise from a seed, impulses and square waves at a given level in decibels, and report the measured level and frequency of each.

**Fixtures:** A generated set of five one-second files at 48,000 samples per second: a 1 kilohertz sine, a 100 to 10,000 hertz sweep, seeded white noise, a single impulse and a 500 hertz square wave, each at -12 decibels.

**Hidden checks:** The measured level of each file is within 0.1 decibel of -12 and the measured frequency of the sine and square is within 0.1 hertz of the request, and the same seed gives a byte-identical noise file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given measured levels and frequencies that match the requests | Add pink noise, multi-tone signals with many tones at once, and tone bursts with shaped starts and ends, each with measured properties. | Pink noise shows a measured fall of 3 decibels per octave within 0.5, a 20-tone signal shows all 20 peaks at the asked frequencies, and a burst file's measured start and end ramps match the set lengths. |
| Should square waves or fast sweeps show false tones | Build them so nothing above half the sample rate folds back, and report the level of the strongest false tone before and after. | The level of the strongest false tone in a 5 kilohertz square wave and a fast sweep is printed before and after, and is below -90 decibels after. |
| As soon as the generators are clean | Mix several files with gains, delays and channel routing, and warn with a count when the sum clips. | Mixing three generated files with set gains, delays and routing gives samples equal to a hand-worked sum at ten probe positions, and an over-loud mix prints a warning with the clipped sample count. |
| Following a mix that matches the hand-worked sum | Add cut, join, fade, gain change, reverse and channel split and merge, with sample-exact lengths reported. | Each edit command prints its output length in samples, matching the worked length exactly, and reversing twice or splitting then merging returns the original bytes. |
| Where files with different sample rates or lengths are mixed | Refuse a rate mismatch with a clear message for now, and pad or trim lengths by a rule I choose. | Mixing a 44,100 with a 48,000 file exits non-zero with a message naming both rates, and the pad and trim rules give output lengths equal to the longest and shortest input. |
| Whenever I need a known level | Normalise a file to a target peak or a target average level and report the gain applied and the result. | Normalising to a -3 decibel peak and to a -20 decibel average level prints the gain applied, and the info command on the result reads the target within 0.01 decibel. |

### S3 — Spectra, window functions and spectrogram data (add)

**Turn-1 intent:** I want to see what frequencies are in a file. Compute the spectrum of a block of samples with a fast transform and report the frequency and level of the strongest peaks for a two-tone test file. A tone that does not fit the block exactly smears across the spectrum, so add a set of window shapes applied before the transform and report main-lobe width and highest side-lobe level for each.

**Fixtures:** A generated one-second file with two tones, 1,000 hertz at -6 decibels and 3,300 hertz at -26 decibels, analysed in a 4,096-sample block, and six window shapes at length 1,024, each analysed with a transform padded to 65,536 points. Plus samples/mitdb/: the real half-hour heart recordings with their published beat annotations and a plain-text listing of each annotation file, for the follow-up that checks a spectrum against the annotated heart rate.

**Hidden checks:** The peak list reports two peaks within one bin spacing of 1,000 and 3,300 hertz with levels 20 decibels apart within 0.5, and a table prints main-lobe width in bins and highest side-lobe level per window, with the plain rectangle at 2 bins and -13.3 decibels within 0.1.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Check the fast transform against a slow direct sum for sizes 8 to 4,096, and show transforming there and back returns the input within a tiny error. | For every power-of-two size from 8 to 4,096 the largest difference between the fast transform and the direct sum is printed under 1e-9, as is the there-and-back error. |
| Unless only power-of-two lengths are ever needed | Support any length, including large primes, at reasonable speed, and report times for a few awkward sizes. | Transforms of lengths 1,000, 4,097 and the prime 10,007 match the direct sum within 1e-9, and their times are printed and are far below the direct-sum times. |
| Where peak frequency is only as fine as the bin spacing | Estimate the true peak frequency and level between bins and report the error for tones placed at 50 off-bin frequencies. | For tones at 50 off-bin frequencies the largest frequency error is printed under one hundredth of a bin and the largest level error under 0.1 decibel. |
| With the window table matching the known figures | Correct levels for the window so a tone reads the right amplitude and noise reads the right density, and show both on test signals. | With corrections on, a -20 decibel on-bin tone reads -20 within 0.05 for every window, and white noise of known density reads that density within 0.3 decibel. |
| Now that windowed spectra read true levels | I also want to see how the spectrum changes over time, as data rather than a picture. Compute spectra over sliding blocks of a generated ten-second sweep from 100 to 10,000 hertz, with block size, overlap and window of my choosing, write a table of time, frequency and level plus a compact saved form that can hand back any time or frequency slice, and report the peak frequency track. | The table file is written, the printed peak track rises steadily and matches the sweep's known frequency at ten probe times within one bin, and a slice read back from the compact form equals the same rows of the full table. |
| For the real recordings in samples/mitdb/ | Try it on real data. Read each recording's beat annotation file and show your beat count matches the plain-text listing beside it. Then average the spectrum of each heart recording over the whole half hour, find the strongest peak between 0.5 and 3 hertz, and compare the heart rate it implies with the average rate from the published annotations. | For every staged recording the beat count read from the annotation file equals the count of beat lines in its text listing, and a table prints the spectral heart rate beside the annotated average rate, agreeing within 5 percent on the recordings with steady rhythm, with any that disagree listed and explained. |

### S4 — Speed pass on transforms and long files (optimise)

**Turn-1 intent:** Long files have become slow and heavy. Measure first: time a one-million-point transform, an averaged spectrum of a generated hour-long eight-channel file, and the same over all the real half-hour recordings in samples/mitdb/, with peak memory for each, and tell me where the time and memory go. Then make the slowest part faster and report the before and after numbers with the results unchanged.

**Fixtures:** A generated one-million-sample noise block and a generated hour-long eight-channel file at 48,000 samples per second, and samples/mitdb/: the staged real half-hour two-channel heart recordings. The spectrum tables for all of them are stored before any change.

**Hidden checks:** The reply says where the time and memory went, prints before and after times with the after figures lower, the transform's round-trip error is the same figure both times, and every stored spectrum table is reproduced to the last printed digit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before and after numbers are in | Take memory next: process files in blocks rather than loading them whole, for spectra, info and the sliding-block tables, and report time and peak memory for the hour-long eight-channel file. | Peak memory for the hour-long file is printed before and after, the after figure stays under a fixed block budget and matches that of a one-minute file within 10 percent, and the output tables are unchanged. |
| With memory bounded | Time the awkward transform lengths, the primes 10,007 and 1,000,003 and a length that is twice a large prime, say where the time goes for them, and bring them close to the speed of a nearby power of two. | Times for the three awkward lengths are printed before and after beside the nearest power-of-two time, and each transform still matches the slow direct sum within 1e-9 at length 10,007. |
| Since the signals are real numbers, not complex ones | Stop doing the half of the transform work that a real-valued signal does not need, and report the gain on the averaged spectrum of the hour-long file. | Averaged-spectrum time before and after is printed with the after time lower, and the spectrum tables match the stored ones to the last printed digit. |
| Should reading and converting samples show up in the timings | Measure samples read per second for each sample format, the packed 12-bit heart recordings included, find the slow conversions and speed them up. | Samples per second per format is printed before and after, and the round-trip tests still reproduce every sound file and every packed signal file in samples/mitdb/ byte for byte. |
| For files with several channels or folders of recordings | Spread the work over several processor cores, per channel and per file, with results that do not depend on how many cores are used. | Times at 1, 2, 4 and 8 workers are printed for the full staged set of recordings, and the output tables are byte-identical at every worker count. |
| Before returning to features, provided results are still unchanged | Keep the gains: add a timing command that runs five fixed jobs, records each time and peak memory in a history file and flags any job more than 15 percent slower than its last record. | The history file gains one line per job per run, and a job slowed on purpose by more than 15 percent is flagged while the others are not. |

### S5 — Filter design (add)

**Turn-1 intent:** I need filters. Design low-pass, high-pass, band-pass and band-stop filters of the finite-memory kind from cutoff frequencies and a number of taps, apply them to a file, and report measured passband ripple and stopband rejection.

**Fixtures:** A generated ten-second white noise file at 48,000 samples per second and four finite-memory filters of 201 taps with cutoffs at 2,000 and 6,000 hertz. Plus samples/mitdb/: the real heart recordings with their published beat annotations, for the follow-up that cleans them and finds the beats.

**Hidden checks:** For each of the four filters the measured passband ripple and stopband rejection are printed, with rejection above 40 decibels, and the filtered file's band levels show the stopband drop.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Work out the number of taps needed from a ripple and rejection target, and show the result meets the target. | For a target of 0.1 decibel ripple and 80 decibels rejection the tap count is printed and the measured figures of the designed filter meet both targets. |
| Now that the tap count is automatic | Design feedback filters as chained second-order sections, with maximally flat and equal-ripple responses, from the same kinds of targets. | Feedback filters of both response kinds are printed as second-order sections, and their measured response meets the ripple and rejection targets at the band edges. |
| Should a high-order feedback filter be unstable or noisy | Order and scale the sections to keep it stable and quiet, check all poles are inside the limit, and report the noise floor with a 24-bit signal. | For a twelfth-order filter every pole radius is printed below 1, and the noise floor with a 24-bit tone is printed and is lower after ordering and scaling. |
| With feedback filters stable | Add parametric equaliser sections, such as peak, shelf and notch, and a standard weighting curve for noise measurement, each verified at spot frequencies. | Gain at spot frequencies is printed for peak, shelf and notch sections and the weighting curve, each within 0.1 decibel of the worked value. |
| Where phase matters | Report delay against frequency for any filter, and offer forward-and-backward filtering for zero phase shift with the edge handling explained. | A delay-against-frequency table is written, constant for the symmetric filters, and forward-and-backward filtering of a tone shows a phase shift under 0.01 degrees. |
| For the heart recordings in samples/mitdb/ | Put the filters to work on real data: take out the slow baseline wander with a high-pass and the mains hum with a notch, then find the beats in the cleaned signal and compare their times with the published beat annotations for each recording. | For each staged recording a line prints beats found, beats annotated, matched within 150 milliseconds, missed and extra, at least 90 percent of annotated beats are matched on every recording with steady rhythm, the worst recording is named, and the hum band level is printed before and after the notch. |

### S6 — Resampling (add)

**Turn-1 intent:** I need to change sample rates. Convert a file between 44,100 and 48,000 samples per second, and report the level of a test tone before and after and the strongest unwanted tone.

**Fixtures:** A generated five-second 1 kilohertz tone at -6 decibels and 44,100 samples per second.

**Hidden checks:** After conversion to 48,000 the tone reads -6 decibels within 0.01 at 1,000 hertz within 0.1, the strongest unwanted tone is printed below -100 decibels, and the output has exactly 240,000 samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean conversion of the test tone | Handle any ratio, including awkward ones like 48,000 to 11,025 and factors of two and four up and down, with the output length exactly as predicted. | For each of six ratios the output sample count equals the predicted count exactly and the test tone's frequency is unchanged within 0.1 hertz. |
| Whenever tones near half the new rate fold back | Measure the fold-back level with a sweep and improve the filter until it is below a target I set, with quality presets. | A sweep through each quality preset prints the fold-back level, and the best preset is below the set target of -120 decibels. |
| As soon as quality is measurable | Report passband flatness, transition width and delay for each preset, and remove the delay so output lines up with input. | A table prints passband flatness, transition width and delay per preset, and after delay removal an impulse at input sample 1,000 lands at the matching output time within half a sample. |
| Having documented the presets | Convert up, then back down, and report the difference from the original as a signal-to-error ratio in decibels. | Converting up and back down prints a signal-to-error ratio against the original above 100 decibels for the best preset. |
| Should a long file resample slowly | Report samples per second, speed up the slow part, and process in blocks with no clicks at block joins, proven by comparing with a one-piece conversion. | Samples per second is printed before and after the speed-up, and block-wise conversion of a 600-second file differs from the one-piece result by zero at every sample. |
| In case I need a fine speed change | Add resampling by an arbitrary non-rational ratio and a slowly varying ratio, and report the measured pitch of a tone through it. | A tone through a ratio of 1.0123 reads the predicted pitch within 0.01 percent, and through a slowly varying ratio the measured pitch track follows the set curve. |

### S7 — Hardening the readers and the measuring chain (reliability)

**Turn-1 intent:** Time for a hardening round on everything so far. Go looking for faults yourself: run every command over every real recording in samples/mitdb/ and over a pile of deliberately damaged sound files, signal files, headers and annotation files, and make sure each fault gives a clear message and never a crash, a hang or a half-written output. Fix what you find, each with a test that would have caught it, and tell me what you found.

**Fixtures:** samples/mitdb/: the staged real heart recordings with their headers and annotation files, used whole and as the starting point for damage. Plus a generated folder of at least 100 damaged files, each made from a good sound file or a real recording by one known fault: cut off at a chosen byte, a header that disagrees with the data length, an odd byte count in the packed samples, a zero or huge sample rate, an annotation file ending mid-entry.

**Hidden checks:** Every command finishes on every real recording with the header checksums still matching, each damaged file gives a non-zero exit and a message naming the fault with no output file left behind, and the reply lists each fault found with the name of its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the sweep over real and damaged files is clean | Check the fast paths against an independent way of working out the same answer: a direct-sum transform, a plain sample-by-sample filter and level sums done in exact whole numbers, each written separately, compared on 1,000 seeded random signals of odd lengths and every sample format. | The comparison over 1,000 seeded signals prints the largest difference for transforms, filters and levels, each under a stated tiny limit, and the seed of any signal that fails. |
| With the fast and slow paths agreeing | Try the lengths nobody thinks of: an empty file, a single sample, a block longer than the file, a filter longer than the file, a resample that should give zero samples, eight channels with one silent. Each must give a sensible result or a clear message. | A test for each odd length passes with either a correct output of the predicted sample count or a message naming the problem, and none crashes or writes a file whose header disagrees with its data. |
| For signals at the extremes | Feed in full-scale signals in every format, pure silence, a steady offset with nothing else and a tone one step high. No printed figure may be a value that is not a real number, silence must print in a stated way, and anything that clips on conversion must be counted. | A test over the extreme signals reports zero non-finite values in any printed result or table, silence prints as the stated lowest level, and the clipped sample counts equal the planted counts. |
| Whenever a write is interrupted | Stop the writing of sound files, tables and the compact spectrogram form at 50 different points and make sure an earlier good file is never replaced by half a file and a file's stated length always agrees with its data. | After each of the 50 stopped writes the earlier file is byte-identical, no partly written file sits at the final name, and every surviving file passes the reader's length check. |
| Should sizes past the format's limits be possible | Work out what happens at the sound file format's size limit and at sample counts past two billion, testing the arithmetic with a made-up file source so no such file needs writing. Refuse with a clear message or handle it correctly, and state the limits. | Tests with a made-up source of 3 billion samples and of data just past the format's size field show a clear refusal or correct counts with no wrapped-around numbers, and the limits are listed in the reply. |
| Before moving on, provided each fault so far has its own test | Add a seeded random tester that chains commands, such as generate, mix, filter, resample and measure, with random valid settings, checks lengths and levels against what the settings predict, and can replay any failure from its seed. Run 5,000 chains and fix what turns up. | The random tester reports 5,000 seeded chains run with zero crashes, zero non-finite outputs and zero length mismatches, and prints the seed of any failure. |

### S8 — Distortion and noise measures (add)

**Turn-1 intent:** This is the core of my job. Measure harmonic distortion of a tone, both total and per harmonic, signal-to-noise ratio and the combined distortion-plus-noise figure, on a generated tone with known added harmonics.

**Fixtures:** A generated 1 kilohertz tone at 24 bits with planted second, third and fifth harmonics at -60, -70 and -80 decibels and noise at -90.

**Hidden checks:** Per-harmonic levels read within 0.2 decibel of the planted values, total harmonic distortion matches their combined level, and signal-to-noise reads 90 decibels within 0.5.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given readings that match the planted values | Find the tool's own measurement floor on a pure generated tone at 16, 24 and 32-bit fractional formats, and report it. | The measurement floor on a pure tone is printed for the three formats, about -98 decibels at 16 bits and lower for each wider format. |
| Where the tone frequency is slightly off and readings suffer | Lock on to the actual tone frequency first and show accuracy holds for tones off by up to half a percent. | For tones off by 0.1, 0.25 and 0.5 percent the harmonic readings stay within 0.2 decibel of the planted values, with the locked frequency printed. |
| Now that the floor is known | Add two-tone intermodulation measurement with the standard tone pairs, and report each product's level against planted values. | For two generated tone pairs with planted products, each product's measured level is within 0.3 decibel of the planted level. |
| With intermodulation measured | Measure frequency response and distortion against frequency from one sweep, separating the harmonics from the linear response. | From one sweep through a generated system with a known filter and a planted 1 percent second harmonic, the response table matches the filter and the harmonic reads -40 decibels across the band. |
| When a channel pair is measured | Add crosstalk between channels, level and phase match between channels, and delay between channels to a fraction of a sample. | On a generated two-channel file with planted leak of -70 decibels, 0.5 decibel level gap and 0.3 sample delay, each is reported within 0.5 decibel, 0.05 decibel and 0.02 sample. |
| For a file that contains clipping or dropouts | Detect and report them, and refuse to give a distortion figure over a damaged stretch unless told to. | A file with 20 clipped samples and a 5 millisecond dropout has both reported with positions, and the distortion command refuses with a message until the override option is given. |

### S9 — Turning commands into reusable steps (refactor)

**Turn-1 intent:** Each command has grown its own way of opening files, reading options, converting units, running its processing and saving, so the same work is written many times and no command can feed another without going through a file. Next I want scripts that chain steps, which this layout would make hard. Tidy it so every operation is a step with declared settings that takes signals in and gives signals or measurements out, and the commands are thin wrappers around steps. Behaviour must not change: the whole test suite passes and saved runs give identical output. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated set of 40 saved command runs covering every command and sample format so far, each with its output files and printed results stored before the tidy-up; three of the runs use recordings from samples/mitdb/.

**Hidden checks:** All 40 saved runs give byte-identical output files and printed results before and after, the full test suite passes, and the organisation notes list every step with its settings and what it takes in and gives out.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match exactly | Prove the new layout: in a test, chain generate, filter and measure in memory with no files in between and show the numbers equal the file-based run. Then add a throwaway step that flips polarity using only the notes, say which files were touched, and take it out again. | The in-memory chain prints the same distortion figures as the file-based run, the reply lists the files touched for the throwaway step (one new step and its registration), and the 40 runs are unchanged after removal. |
| With steps in place | Decibels, hertz, seconds, samples and bit depths are read and converted in many places with slightly different rules. Give me one settings reader that knows the units, rejects nonsense the same way everywhere and can list a step's settings. | Every earlier bad-setting test gives a message in one shared layout naming the setting, a command prints the settings of any step, and the 40 runs are unchanged. |
| Next, for block-by-block processing | Each command has its own loop for reading blocks, overlapping them and carrying filter state across joins. Replace the copies with one streaming frame that every step plugs into. | Outputs of the 40 saved runs are byte-identical, block-wise results still equal one-piece results at every sample, and peak memory on the hour-long file is within 5 percent of before. |
| Where sound files and heart recordings are read by separate code paths | Put the sound file reader and writer, the packed recording reader and writer and the table writers behind one signal source and sink form, so every step works on any of them. | Round trips for all sample formats and for every recording in samples/mitdb/ are still byte-identical, and a test runs a filter step straight from a packed recording to a sound file. |
| Should spectrum code still be repeated across measurements | The distortion measures, the sliding-block tables, filter checks and the resampling quality sweep each window and transform for themselves with their own level corrections. Move this into one analysis module they all call. | Printed figures for the planted-harmonic, window-table and fold-back tests are identical before and after, and a search shown in the reply finds the window corrections defined once. |
| Before moving on, provided the outputs are unchanged throughout | Tidy the tests: many generate the same signals by hand. Give them shared signal builders and one helper that runs a step and compares with a stored result, drop tests that duplicate each other, and report the test count and suite time before and after. | The reply lists test counts and suite time before and after, each removed test is named beside the one that covers the same thing, and the full suite passes. |

### S10 — Batch scripts and measurement reports (add)

**Turn-1 intent:** I repeat the same chains of steps daily and I need to file the results. Let me write a small script file of commands, such as generate, filter, resample, measure and save, and run it in one go with a log of every step. Then produce a plain-text measurement report for a sound file with levels, spectrum peaks, distortion, noise and response figures, plus the settings used.

**Fixtures:** A generated 12-line script that makes a tone, filters it, resamples it, measures distortion and saves the result, plus a generated ten-second two-tone file with known levels, planted harmonics and a known noise floor.

**Hidden checks:** One command runs the script, the output files exist and the log has one line per step with its settings, result and time, and the report file lists levels, the two spectrum peaks, distortion, noise and response figures matching the planted values, followed by every setting used.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add named values, loops over lists of values, and running over every file in a folder, and run a script that makes and measures 200 files. | A script with named values and a loop produces and measures 200 files, and the log and output folder each hold 200 entries with the looped values. |
| When a script has a mistake | Check the whole script before running anything, and report the line, the problem and a suggestion, for unknown commands, missing settings and wrong units. | A script with six planted mistakes produces six messages with line, problem and suggestion, and no output file is created. |
| As soon as I need pass or fail checks | Add limit checks in scripts, such as distortion below a figure or response within a band, with a non-zero exit when any fails. | A script with a distortion limit passes on a clean file with exit code zero and exits non-zero naming the failed limit on a file with planted distortion. |
| With the text report matching the planted values | Write the same results as table files and a structured data file that the tool can read back in. | Table files and a structured data file are written, and reading the data file back and printing it reproduces the text report exactly. |
| Now that results reopen | Compare a measurement against a stored reference measurement and report every figure that moved beyond a tolerance. | Comparing against a stored reference with one harmonic raised by 3 decibels lists that figure and no others as moved beyond the tolerance. |
| Unless repeat runs of the same file already give identical reports | Make reports identical for identical input and settings, and stamp each with a fingerprint of the file and settings. | Two runs on the same file and settings give byte-identical reports with the same fingerprint, and changing one setting changes the fingerprint. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
