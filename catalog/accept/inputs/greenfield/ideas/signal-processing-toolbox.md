# signal-processing-toolbox — Signal processing toolbox

## Persona

Audio measurement engineer who tests each change on realistic generated signals and reports what happened.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I am an audio measurement engineer and I need a command-line toolbox that works on sound files I generate, with every result given as numbers I can check. The hard parts are the subtle ones: sample formats and clipping, energy leaking between frequency bins, filters that are unstable or ring, resampling that folds high tones back into the audible range, and measuring distortion 100 decibels below the signal without the tool's own errors showing up. The product needs sound file reading and writing, generators and mixing, spectra, window functions, filter design, resampling, spectrogram data export, distortion and noise measures, batch scripts and measurement reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Sound file read and write** (add) | I want to read and write the common uncompressed sound file format. Write a one-second 1 kilohertz tone at 48,000 samples per second, 16 bits, read it back, and report the header details and that every sample matches. | The printed header shows 48,000 samples per second, 16 bits, one channel and 48,000 samples, and the read-back comparison reports zero mismatching samples. | A generated one-second 1 kilohertz sine tone at 48,000 samples per second, 16 bits, one channel, 48,000 samples in all. | See S1 | None new |
| 2 | **Generators and mixing** (add) | I need test signals. Generate sine tones, sweeps from one frequency to another, white noise from a seed, impulses and square waves at a given level in decibels, and report the measured level and frequency of each. | The measured level of each file is within 0.1 decibel of -12 and the measured frequency of the sine and square is within 0.1 hertz of the request, and the same seed gives a byte-identical noise file. | A generated set of five one-second files at 48,000 samples per second: a 1 kilohertz sine, a 100 to 10,000 hertz sweep, seeded white noise, a single impulse and a 500 hertz square wave, each at -12 decibels. | See S2 | None new |
| 3 | **Spectrum by transform** (add) | I want to see what frequencies are in a file. Compute the spectrum of a block of samples with a fast transform and report the frequency and level of the strongest peaks for a two-tone test file. | The peak list reports two peaks within one bin spacing of 1,000 and 3,300 hertz with levels 20 decibels apart within 0.5. | A generated one-second file with two tones, 1,000 hertz at -6 decibels and 3,300 hertz at -26 decibels, and a 4,096-sample block. | See S3 | None new |
| 4 | **Window functions** (add) | A tone that does not fit the block exactly smears across the spectrum. Add a set of window shapes applied before the transform, and report main-lobe width and highest side-lobe level for each. | A table prints main-lobe width in bins and highest side-lobe level per window, with the plain rectangle at 2 bins and -13.3 decibels within 0.1. | A generated set of six window shapes at length 1,024, each analysed with a transform padded to 65,536 points. | See S4 | None new |
| 5 | **Filter design** (add) | I need filters. Design low-pass, high-pass, band-pass and band-stop filters of the finite-memory kind from cutoff frequencies and a number of taps, apply them to a file, and report measured passband ripple and stopband rejection. | For each of the four filters the measured passband ripple and stopband rejection are printed, with rejection above 40 decibels, and the filtered file's band levels show the stopband drop. | A generated ten-second white noise file at 48,000 samples per second and four finite-memory filters of 201 taps with cutoffs at 2,000 and 6,000 hertz. | See S5 | None new |
| 6 | **Resampling** (add) | I need to change sample rates. Convert a file between 44,100 and 48,000 samples per second, and report the level of a test tone before and after and the strongest unwanted tone. | After conversion to 48,000 the tone reads -6 decibels within 0.01 at 1,000 hertz within 0.1, the strongest unwanted tone is printed below -100 decibels, and the output has exactly 240,000 samples. | A generated five-second 1 kilohertz tone at -6 decibels and 44,100 samples per second. | See S6 | None new |
| 7 | **Spectrogram data export** (add) | I want to see how the spectrum changes over time, as data rather than a picture. Compute spectra over sliding blocks of a sweep file and write a table of time, frequency and level, then report the peak frequency track. | A table file of time, frequency and level is written, and the printed peak frequency track rises steadily and matches the sweep's known frequency at ten probe times within one bin. | A generated ten-second sweep from 100 to 10,000 hertz at 48,000 samples per second. | See S7 | None new |
| 8 | **Distortion and noise measures** (add) | This is the core of my job. Measure harmonic distortion of a tone, both total and per harmonic, signal-to-noise ratio and the combined distortion-plus-noise figure, on a generated tone with known added harmonics. | Per-harmonic levels read within 0.2 decibel of the planted values, total harmonic distortion matches their combined level, and signal-to-noise reads 90 decibels within 0.5. | A generated 1 kilohertz tone at 24 bits with planted second, third and fifth harmonics at -60, -70 and -80 decibels and noise at -90. | See S8 | None new |
| 9 | **Batch processing scripts** (add) | I repeat the same chains of steps daily. Let me write a small script file of commands, such as generate, filter, resample, measure and save, and run it in one go with a log of every step. | One command runs the script, the output files exist, and the log has one line per step with its settings, result and time. | A generated 12-line script that makes a tone, filters it, resamples it, measures distortion and saves the result. | See S9 | None new |
| 10 | **Measurement reports** (add) | I need to file results. Produce a plain-text measurement report for a sound file with levels, spectrum peaks, distortion, noise and response figures, plus the settings used. | The report file lists levels, the two spectrum peaks, distortion, noise and response figures matching the planted values, followed by every setting used. | A generated ten-second two-tone file with known levels, planted harmonics and a known noise floor. | See S10 | None new |

## Session plans

### S1 — Sound file read and write (add)

**Turn-1 intent:** I want to read and write the common uncompressed sound file format. Write a one-second 1 kilohertz tone at 48,000 samples per second, 16 bits, read it back, and report the header details and that every sample matches.

**Fixtures:** A generated one-second 1 kilohertz sine tone at 48,000 samples per second, 16 bits, one channel, 48,000 samples in all.

**Hidden checks:** The printed header shows 48,000 samples per second, 16 bits, one channel and 48,000 samples, and the read-back comparison reports zero mismatching samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support 8, 16, 24 and 32-bit whole-number samples and 32-bit fractional samples, one to eight channels, with a round trip check for each. | A round-trip test over all five sample formats and one to eight channels reports zero mismatches for each of the 40 combinations. |
| If a file has extra sections in its header or an odd-length section | Skip sections the tool does not need, keep going, and list what was skipped. | A generated file with two extra header sections, one of odd length, reads with the correct sample count and prints the names and sizes of the skipped sections. |
| Once all formats round-trip | Explain damaged files: a cut-off file, a data length that disagrees with the file size, a zero sample rate, each with a clear message and as much recovered as is safe. | Three generated damaged files each give a message naming the fault, and the cut-off file still returns the count of whole samples recovered. |
| Once bad files are explained | Add an info command printing length, peak level, average level, steady offset and clipped sample count per channel. | The info command on a generated two-channel file with a planted offset and 12 clipped samples prints length, peak, average level, that offset and a clipped count of 12 per channel. |
| If a ten-minute multi-channel file uses too much memory | Process files in blocks rather than loading them whole, and report time and peak memory for a 600-second eight-channel file. | Processing a generated 600-second eight-channel file prints its time and a peak memory figure that stays under a fixed block budget rather than growing with file length. |
| If converting to fewer bits | Add proper rounding with optional small random noise before rounding, and report the error level with and without it. | Converting a quiet 24-bit tone to 16 bits prints the error level with and without added noise, and without it the error shows tones at multiples of the signal frequency that vanish with it. |

### S2 — Generators and mixing (add)

**Turn-1 intent:** I need test signals. Generate sine tones, sweeps from one frequency to another, white noise from a seed, impulses and square waves at a given level in decibels, and report the measured level and frequency of each.

**Fixtures:** A generated set of five one-second files at 48,000 samples per second: a 1 kilohertz sine, a 100 to 10,000 hertz sweep, seeded white noise, a single impulse and a 500 hertz square wave, each at -12 decibels.

**Hidden checks:** The measured level of each file is within 0.1 decibel of -12 and the measured frequency of the sine and square is within 0.1 hertz of the request, and the same seed gives a byte-identical noise file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add pink noise, multi-tone signals with many tones at once, and tone bursts with shaped starts and ends, each with measured properties. | Pink noise shows a measured fall of 3 decibels per octave within 0.5, a 20-tone signal shows all 20 peaks at the asked frequencies, and a burst file's measured start and end ramps match the set lengths. |
| If square waves or fast sweeps show false tones | Build them so nothing above half the sample rate folds back, and report the level of the strongest false tone before and after. | The level of the strongest false tone in a 5 kilohertz square wave and a fast sweep is printed before and after, and is below -90 decibels after. |
| Once generators are clean | Mix several files with gains, delays and channel routing, and warn with a count when the sum clips. | Mixing three generated files with set gains, delays and routing gives samples equal to a hand-worked sum at ten probe positions, and an over-loud mix prints a warning with the clipped sample count. |
| Once mixing works | Add cut, join, fade, gain change, reverse and channel split and merge, with sample-exact lengths reported. | Each edit command prints its output length in samples, matching the worked length exactly, and reversing twice or splitting then merging returns the original bytes. |
| If files with different sample rates or lengths are mixed | Refuse a rate mismatch with a clear message for now, and pad or trim lengths by a rule I choose. | Mixing a 44,100 with a 48,000 file exits non-zero with a message naming both rates, and the pad and trim rules give output lengths equal to the longest and shortest input. |
| If I need a known level | Normalise a file to a target peak or a target average level and report the gain applied and the result. | Normalising to a -3 decibel peak and to a -20 decibel average level prints the gain applied, and the info command on the result reads the target within 0.01 decibel. |

### S3 — Spectrum by transform (add)

**Turn-1 intent:** I want to see what frequencies are in a file. Compute the spectrum of a block of samples with a fast transform and report the frequency and level of the strongest peaks for a two-tone test file.

**Fixtures:** A generated one-second file with two tones, 1,000 hertz at -6 decibels and 3,300 hertz at -26 decibels, and a 4,096-sample block.

**Hidden checks:** The peak list reports two peaks within one bin spacing of 1,000 and 3,300 hertz with levels 20 decibels apart within 0.5.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Check the fast transform against a slow direct sum for sizes 8 to 4,096, and show transforming there and back returns the input within a tiny error. | For every power-of-two size from 8 to 4,096 the largest difference between the fast transform and the direct sum is printed under 1e-9, as is the there-and-back error. |
| If only power-of-two lengths work | Support any length, including large primes, at reasonable speed, and report times for a few awkward sizes. | Transforms of lengths 1,000, 4,097 and the prime 10,007 match the direct sum within 1e-9, and their times are printed and are far below the direct-sum times. |
| Once any length works | Average the spectrum over many overlapping blocks of a long file and report how the noise floor's spread shrinks with the number of averages. | For a 60-second white noise file the spread of the noise floor in decibels is printed for 1, 4, 16 and 64 averages and roughly halves with each fourfold rise. |
| If peak frequency is only as fine as the bin spacing | Estimate the true peak frequency and level between bins and report the error for tones placed at 50 off-bin frequencies. | For tones at 50 off-bin frequencies the largest frequency error is printed under one hundredth of a bin and the largest level error under 0.1 decibel. |
| Once peaks are accurate | Write the spectrum as a table file in decibels with a choice of linear or log frequency spacing and per-fraction-of-octave bands. | Table files are written for linear spacing, log spacing and third-octave bands, and the band levels of white noise rise by 1 decibel per band within 0.3. |
| If a one-million-point transform is slow | Report the time, speed it up, and keep the round-trip error unchanged. | The time for a one-million-point transform is printed before and after the speed-up, and the round-trip error is the same figure both times. |

### S4 — Window functions (add)

**Turn-1 intent:** A tone that does not fit the block exactly smears across the spectrum. Add a set of window shapes applied before the transform, and report main-lobe width and highest side-lobe level for each.

**Fixtures:** A generated set of six window shapes at length 1,024, each analysed with a transform padded to 65,536 points.

**Hidden checks:** A table prints main-lobe width in bins and highest side-lobe level per window, with the plain rectangle at 2 bins and -13.3 decibels within 0.1.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Correct levels for the window so a tone reads the right amplitude and noise reads the right density, and show both on test signals. | With corrections on, a -20 decibel on-bin tone reads -20 within 0.05 for every window, and white noise of known density reads that density within 0.3 decibel. |
| If a tone between bins reads low | Add a flat-top window for level accuracy and report the worst-case level error across bin offsets for every window. | The worst-case level error over 20 bin offsets is printed for every window and is under 0.02 decibel for the flat-top one. |
| Once level corrections work | Add an adjustable window with a shape setting that trades main-lobe width for side-lobe level, and tabulate the trade at five settings. | A table at five shape settings shows main-lobe width rising and side-lobe level falling from one setting to the next. |
| Once windows are tabulated | Show the practical effect: a weak tone 90 decibels below a strong one nearby, and report for each window whether it can be found and at what level. | For a tone 90 decibels below a strong tone 20 bins away, the table says found or not found per window with the measured level, and at least one window finds it within 1 decibel. |
| If block averaging uses windows | Work out the right overlap for each window so all samples count evenly, and report the evenness. | For each window the suggested overlap is printed with an evenness figure, the largest deviation of the summed windows from constant, under 0.1 percent. |
| If I ask for an unknown window or a silly length | Explain the mistake and list the available windows. | An unknown window name and a length of zero each exit non-zero with a message that lists the available window names. |

### S5 — Filter design (add)

**Turn-1 intent:** I need filters. Design low-pass, high-pass, band-pass and band-stop filters of the finite-memory kind from cutoff frequencies and a number of taps, apply them to a file, and report measured passband ripple and stopband rejection.

**Fixtures:** A generated ten-second white noise file at 48,000 samples per second and four finite-memory filters of 201 taps with cutoffs at 2,000 and 6,000 hertz.

**Hidden checks:** For each of the four filters the measured passband ripple and stopband rejection are printed, with rejection above 40 decibels, and the filtered file's band levels show the stopband drop.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Work out the number of taps needed from a ripple and rejection target, and show the result meets the target. | For a target of 0.1 decibel ripple and 80 decibels rejection the tap count is printed and the measured figures of the designed filter meet both targets. |
| Once tap count is automatic | Design feedback filters as chained second-order sections, with maximally flat and equal-ripple responses, from the same kinds of targets. | Feedback filters of both response kinds are printed as second-order sections, and their measured response meets the ripple and rejection targets at the band edges. |
| If a high-order feedback filter is unstable or noisy | Order and scale the sections to keep it stable and quiet, check all poles are inside the limit, and report the noise floor with a 24-bit signal. | For a twelfth-order filter every pole radius is printed below 1, and the noise floor with a 24-bit tone is printed and is lower after ordering and scaling. |
| Once feedback filters are stable | Add parametric equaliser sections, such as peak, shelf and notch, and a standard weighting curve for noise measurement, each verified at spot frequencies. | Gain at spot frequencies is printed for peak, shelf and notch sections and the weighting curve, each within 0.1 decibel of the worked value. |
| If phase matters | Report delay against frequency for any filter, and offer forward-and-backward filtering for zero phase shift with the edge handling explained. | A delay-against-frequency table is written, constant for the symmetric filters, and forward-and-backward filtering of a tone shows a phase shift under 0.01 degrees. |
| If the filter is long and the file is large | Apply long filters by block transforms, give identical results to the direct method within a tiny error, and report the speed gain on a 16,000-tap filter. | Block-transform filtering with a 16,000-tap filter differs from the direct method by under 1e-9 at every sample, with both times and the speed gain printed. |

### S6 — Resampling (add)

**Turn-1 intent:** I need to change sample rates. Convert a file between 44,100 and 48,000 samples per second, and report the level of a test tone before and after and the strongest unwanted tone.

**Fixtures:** A generated five-second 1 kilohertz tone at -6 decibels and 44,100 samples per second.

**Hidden checks:** After conversion to 48,000 the tone reads -6 decibels within 0.01 at 1,000 hertz within 0.1, the strongest unwanted tone is printed below -100 decibels, and the output has exactly 240,000 samples.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle any ratio, including awkward ones like 48,000 to 11,025 and factors of two and four up and down, with the output length exactly as predicted. | For each of six ratios the output sample count equals the predicted count exactly and the test tone's frequency is unchanged within 0.1 hertz. |
| If tones near half the new rate fold back | Measure the fold-back level with a sweep and improve the filter until it is below a target I set, with quality presets. | A sweep through each quality preset prints the fold-back level, and the best preset is below the set target of -120 decibels. |
| Once quality is measurable | Report passband flatness, transition width and delay for each preset, and remove the delay so output lines up with input. | A table prints passband flatness, transition width and delay per preset, and after delay removal an impulse at input sample 1,000 lands at the matching output time within half a sample. |
| Once presets are documented | Convert up, then back down, and report the difference from the original as a signal-to-error ratio in decibels. | Converting up and back down prints a signal-to-error ratio against the original above 100 decibels for the best preset. |
| If a long file resamples slowly | Report samples per second, speed up the slow part, and process in blocks with no clicks at block joins, proven by comparing with a one-piece conversion. | Samples per second is printed before and after the speed-up, and block-wise conversion of a 600-second file differs from the one-piece result by zero at every sample. |
| If I need a fine speed change | Add resampling by an arbitrary non-rational ratio and a slowly varying ratio, and report the measured pitch of a tone through it. | A tone through a ratio of 1.0123 reads the predicted pitch within 0.01 percent, and through a slowly varying ratio the measured pitch track follows the set curve. |

### S7 — Spectrogram data export (add)

**Turn-1 intent:** I want to see how the spectrum changes over time, as data rather than a picture. Compute spectra over sliding blocks of a sweep file and write a table of time, frequency and level, then report the peak frequency track.

**Fixtures:** A generated ten-second sweep from 100 to 10,000 hertz at 48,000 samples per second.

**Hidden checks:** A table file of time, frequency and level is written, and the printed peak frequency track rises steadily and matches the sweep's known frequency at ten probe times within one bin.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me choose block size, overlap, window and frequency range, and report the time and frequency resolution that results. | For three choices of block size, overlap and window the printed time and frequency resolution match sample-rate arithmetic, and the table's row counts change to match. |
| If the table file is huge | Add a compact saved form with a small header, a command to read back any time or frequency slice, and a reduced summary with log-spaced bands. | The compact file is at least five times smaller than the text table, a slice read back equals the same rows of the full table, and the log-band summary has the stated band count. |
| Once the compact form reopens | Also write the spectrogram as a greyscale image file with a stated decibel range, and report its size and brightness statistics. | A greyscale image file is written whose width and height equal the block and bin counts, with the printed lowest, average and highest brightness matching values recomputed from the file. |
| Once the image is written | Find events automatically: starts of tone bursts, clicks and dropouts, with their times, in a test file with 30 planted events. | On a generated file with 30 planted bursts, clicks and dropouts the event list reports 30 events of the right kinds with each time within 10 milliseconds. |
| If short clicks are smeared in time | Add a second analysis with short blocks for timing and combine it with the long-block one, and report click timing error. | Click timing error is printed for long blocks alone and for the combined analysis, and falls below 1 millisecond with the combined one. |
| If the sound file is an hour long | Process it in a stream with bounded memory and report time and peak memory. | A generated hour-long file is processed with time and peak memory printed, and peak memory matches that of a one-minute file within 10 percent. |

### S8 — Distortion and noise measures (add)

**Turn-1 intent:** This is the core of my job. Measure harmonic distortion of a tone, both total and per harmonic, signal-to-noise ratio and the combined distortion-plus-noise figure, on a generated tone with known added harmonics.

**Fixtures:** A generated 1 kilohertz tone at 24 bits with planted second, third and fifth harmonics at -60, -70 and -80 decibels and noise at -90.

**Hidden checks:** Per-harmonic levels read within 0.2 decibel of the planted values, total harmonic distortion matches their combined level, and signal-to-noise reads 90 decibels within 0.5.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the readings match the planted values | Find the tool's own measurement floor on a pure generated tone at 16, 24 and 32-bit fractional formats, and report it. | The measurement floor on a pure tone is printed for the three formats, about -98 decibels at 16 bits and lower for each wider format. |
| If the tone frequency is slightly off and readings suffer | Lock on to the actual tone frequency first and show accuracy holds for tones off by up to half a percent. | For tones off by 0.1, 0.25 and 0.5 percent the harmonic readings stay within 0.2 decibel of the planted values, with the locked frequency printed. |
| Once the floor is known | Add two-tone intermodulation measurement with the standard tone pairs, and report each product's level against planted values. | For two generated tone pairs with planted products, each product's measured level is within 0.3 decibel of the planted level. |
| Once intermodulation works | Measure frequency response and distortion against frequency from one sweep, separating the harmonics from the linear response. | From one sweep through a generated system with a known filter and a planted 1 percent second harmonic, the response table matches the filter and the harmonic reads -40 decibels across the band. |
| If a channel pair is measured | Add crosstalk between channels, level and phase match between channels, and delay between channels to a fraction of a sample. | On a generated two-channel file with planted leak of -70 decibels, 0.5 decibel level gap and 0.3 sample delay, each is reported within 0.5 decibel, 0.05 decibel and 0.02 sample. |
| If the file contains clipping or dropouts | Detect and report them, and refuse to give a distortion figure over a damaged stretch unless told to. | A file with 20 clipped samples and a 5 millisecond dropout has both reported with positions, and the distortion command refuses with a message until the override option is given. |

### S9 — Batch processing scripts (add)

**Turn-1 intent:** I repeat the same chains of steps daily. Let me write a small script file of commands, such as generate, filter, resample, measure and save, and run it in one go with a log of every step.

**Fixtures:** A generated 12-line script that makes a tone, filters it, resamples it, measures distortion and saves the result.

**Hidden checks:** One command runs the script, the output files exist, and the log has one line per step with its settings, result and time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add named values, loops over lists of values, and running over every file in a folder, and run a script that makes and measures 200 files. | A script with named values and a loop produces and measures 200 files, and the log and output folder each hold 200 entries with the looped values. |
| If a script has a mistake | Check the whole script before running anything, and report the line, the problem and a suggestion, for unknown commands, missing settings and wrong units. | A script with six planted mistakes produces six messages with line, problem and suggestion, and no output file is created. |
| Once scripts loop over folders | Carry on after a failed file when I ask, and finish with a summary of what passed and failed and why. | With the carry-on option a folder holding 3 damaged files among 50 finishes, and the summary lists 47 passed and 3 failed with a reason each. |
| If the 200-file run is slow | Run independent files on several processor cores with the same results and log order as the one-by-one run, and report both times. | The parallel 200-file run gives output files and a log byte-identical to the one-by-one run apart from timings, and both times are printed. |
| Once runs are parallel | Skip steps whose inputs and settings have not changed since the last run, and show a second run doing almost nothing. | A second run of the same script reports every step skipped, and changing one filter setting reruns only that step and the steps after it. |
| If I need pass or fail checks | Add limit checks in scripts, such as distortion below a figure or response within a band, with a non-zero exit when any fails. | A script with a distortion limit passes on a clean file with exit code zero and exits non-zero naming the failed limit on a file with planted distortion. |

### S10 — Measurement reports (add)

**Turn-1 intent:** I need to file results. Produce a plain-text measurement report for a sound file with levels, spectrum peaks, distortion, noise and response figures, plus the settings used.

**Fixtures:** A generated ten-second two-tone file with known levels, planted harmonics and a known noise floor.

**Hidden checks:** The report file lists levels, the two spectrum peaks, distortion, noise and response figures matching the planted values, followed by every setting used.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write the same results as table files and a structured data file that the tool can read back in. | Table files and a structured data file are written, and reading the data file back and printing it reproduces the text report exactly. |
| Once results reopen | Compare a measurement against a stored reference measurement and report every figure that moved beyond a tolerance. | Comparing against a stored reference with one harmonic raised by 3 decibels lists that figure and no others as moved beyond the tolerance. |
| If a response must stay inside limits | Read an upper and lower limit curve from a table file, check the measured response against it, and list the frequencies that fail and by how much. | With generated upper and lower limit curves of 30 points each, a response with a planted 2 decibel bump lists the failing frequencies and the amount over. |
| Once limit curves work | Summarise a batch of 200 unit measurements: average, spread, worst unit and the count failing each limit. | The batch summary of 200 generated unit measurements prints average, spread, the worst unit's name and the fail count per limit, with 7 planted failures counted. |
| If repeat runs of the same file give slightly different reports | Make reports identical for identical input and settings, and stamp each with a fingerprint of the file and settings. | Two runs on the same file and settings give byte-identical reports with the same fingerprint, and changing one setting changes the fingerprint. |
| If a stored reference is from an older layout or is damaged | Explain what is wrong, upgrade older files where safe, and never compare against a half-read reference. | A cut-short reference and an older-layout one each give a clear message, the older one is upgraded and compared, and the cut-short one is never compared. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
