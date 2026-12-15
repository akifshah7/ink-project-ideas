# radio-modem-laboratory — Radio modem laboratory

## Persona

Radio amateur who tests on realistic messages and noise levels and reports the measured numbers and any errors that came back.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project for one C executable, modembench, with a CTest smoke test. The smoke check prints the project name and the number of samples in a two-second tone at 8000 samples per second, which must come out as 16000. Use only the C standard library, with no network access. Generated sound files, channel settings and experiment tables go in scratch/, which is not kept in the repository.

## Product thinking

I am a radio amateur and I want a bench on my own computer for trying out digital signalling modes without going on the air. It should turn messages into sound files, turn sound files back into messages, and let me add noise and fading in between to see what breaks. The hard parts are finding a weak tone in noise, working out where each symbol starts when the two ends do not share a clock, coping with a signal that is slightly off frequency, and measuring error rates fairly. The product needs tone tools, dot-and-dash keying, frequency-shift and phase-shift modes, message framing, error correction, a channel simulator, synchronisation, a many-carrier mode, and experiments that write reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Tones and timed-code keying** (add) | I want a radio modem laboratory in C, named modembench, for trying out digital signalling modes on a computer: it turns messages into sound files, turns sound files back into messages, and adds noise and fading in between. Start with tones. Write a WAV file with a tone at a chosen frequency, level and length, then read a WAV file and tell me which tones are in it and how strong each one is. Then the oldest mode: a tone switched on and off as short and long marks. Turn a text message into a keyed tone at a chosen speed, and decode such a sound file back to text. | The analysis lists three tones within one analysis step of 600, 1000 and 1500 Hz, with strengths in the ratio 1.0 to 0.5 to 0.1 within 5 percent. Decoding the keyed file prints the 40-character message exactly, and the measured short mark length matches the chosen speed within 2 percent. | A generated two-second WAV file at 8000 samples per second holding three tones at 600, 1000 and 1500 Hz at levels 1.0, 0.5 and 0.1. Plus a generated keyed-tone WAV file carrying a 40-character test message at 20 words per minute on a 700 Hz tone. | See S1 | None new |
| 2 | **Frequency-shift and phase-shift modes** (add) | Add a mode that sends bits by switching between two tones. Send a message at a chosen bit rate and tone spacing, and decode it back, printing the bits and the text. Then add a second mode that sends bits by flipping the phase of one steady tone; send and decode a message, and print the phase measured for each symbol. | For the two-tone file the printed bits equal the bits sent and the decoded text equals the 60-character message. For the phase file the decoded text equals the message, and each printed symbol phase is within 10 degrees of 0 or 180. | A generated two-tone WAV file carrying a 60-character message at 50 bits per second with tones 170 Hz apart. Plus a generated single-tone WAV file at 1000 Hz carrying a 50-character message by phase flips at 31.25 symbols per second. | See S2 | None new |
| 3 | **Tidy-up of the sending and receiving code** (refactor) | Three modes in, each one carries its own copy of the same things: reading and writing sound files, making and measuring tones, turning text into bits and back, and its own set of command options. Next I want framing and error correction that work over any mode, and as things stand I would have to add them three times. Tidy it so a mode is just a pair of pieces, bits to sound and sound to bits, and everything else is shared. Nothing may change in what comes out: save the sound files and decoded text for a fixed set of messages first, then show the whole test suite passes and the same commands give byte for byte the same files and text. Bring the notes on how the program is organised up to date. | The whole test suite passes, every WAV file and decoded text for the 30 messages is byte-identical before and after, and the output lists each mode as one bits-to-sound piece and one sound-to-bits piece. | A fixed set of 30 messages sent in each mode and option so far, keyed tone at three speeds, two-tone, two-phase and four-phase, with the WAV files and decoded text saved in scratch/ before the tidy-up starts. | See S3 | None new |
| 4 | **Framing, checksums and error correction** (add) | Raw bits are not a message. Wrap data in frames with an opening pattern, a length, sender and receiver labels and a checksum, and decode a sound file holding 50 frames, listing which arrived intact. Then let messages survive some damage: add extra bits that let the receiver fix errors, starting with a simple block code that fixes one wrong bit per block, and show the error counts before and after fixing. | The decoder lists 50 frames with 45 marked intact and the 5 damaged frame numbers marked failed, each with its sender and receiver labels. For the coded stream the output prints the bit error count before fixing, near 1 percent of the bits, and a much lower count after fixing, with blocks holding a single error all corrected. | A generated WAV file holding 50 frames of 32 data bytes each, with 5 frames deliberately damaged by flipped bits. Plus a generated stream of 100,000 random data bits with a seeded 1 percent of bits flipped after coding. | See S4 | None new |
| 5 | **Noise and fading channel** (add) | Build the bad radio path. Take a clean sound file and add noise at a chosen signal-to-noise ratio, then measure the ratio from the result to confirm it. | After adding noise at an asked ratio of 10 decibels the measured ratio from the output file is between 9.5 and 10.5 decibels. | A generated clean WAV file of ten seconds holding a 1000 Hz tone at a known level. | See S5 | None new |
| 6 | **Hardening round on the receivers** (reliability) | Now that there is a channel to throw things through, go looking for faults in the receivers yourself and fix what you find, each with a test that would have caught it. Give every decoder the awkward cases: an empty file, pure silence, pure noise, a file that stops in the middle of a symbol or a frame, a signal clipped at full level, a message of zero characters and one of 100,000. Each must end with a decoded result or a clear message, never a crash, a hang or made-up text. Tell me what you found. | Every awkward file ends in a decoded result or a clear message within a stated time and with no crash, and the output lists each fault found next to the test added for it. | A generated folder in scratch/ of at least 60 awkward sound files per mode from fixed seeds: empty, silent, noise only, cut off mid-symbol and mid-frame, clipped, and very short and very long messages, each with the outcome expected. | See S6 | None new |
| 7 | **Synchronisation** (add) | The receiver has to find things on its own. Given a sound file with silence, then a signal that begins at an unknown moment, find where it starts and where each symbol sits, and print the offsets found. | The printed start offset is within half a symbol of 1.37 seconds, and the printed symbol positions are spaced one symbol length apart. | A generated WAV file with 1.37 seconds of silence, then a 200-symbol signal at 50 symbols per second, with light noise. | See S7 | None new |
| 8 | **Multi-carrier mode** (add) | Add a mode that sends on many narrow tones at once. Split the data across, say, 32 carriers, send and decode a message, and print the bits recovered on each carrier. | The output prints the bits recovered on each of the 32 carriers, all equal to the bits sent, and the full message decodes exactly. | A generated 600-character message split across 32 carriers spaced evenly between 500 and 2500 Hz. | See S8 | None new |
| 9 | **Error-rate experiments and reports** (add) | Now let me compare everything. Run each mode across a range of signal-to-noise ratios with enough bits to trust the result, and write a table of bit error rate for each. | The table has one row per mode and ratio with a bit error rate, and for every mode the rate falls as the ratio rises. | A seeded stream of 200,000 random bits per mode, run at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps. | See S9 | None new |
| 10 | **Speed and memory pass on the experiments** (optimise) | The full comparison is the thing I will run again and again, so find out where its time goes before changing anything. Time the whole sweep, every mode at seven noise levels with 200,000 bits each, and break it down: making the signal, the channel, finding the start, decoding and error correction. Tell me which parts cost the most, speed up the worst, and report before and after times with the tables identical for the same seeds. | The output prints the sweep time by part before and after, the total after is lower, and the two error-rate tables match row for row for the same seeds. | The seeded sweep of 200,000 random bits per mode at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps, plus a generated one-hour sound file in scratch/ for the memory measurements. | See S10 | None new |

## Session plans

### S1 — Tones and timed-code keying (add)

**Turn-1 intent:** I want a radio modem laboratory in C, named modembench, for trying out digital signalling modes on a computer: it turns messages into sound files, turns sound files back into messages, and adds noise and fading in between. Start with tones. Write a WAV file with a tone at a chosen frequency, level and length, then read a WAV file and tell me which tones are in it and how strong each one is. Then the oldest mode: a tone switched on and off as short and long marks. Turn a text message into a keyed tone at a chosen speed, and decode such a sound file back to text.

**Fixtures:** A generated two-second WAV file at 8000 samples per second holding three tones at 600, 1000 and 1500 Hz at levels 1.0, 0.5 and 0.1. Plus a generated keyed-tone WAV file carrying a 40-character test message at 20 words per minute on a 700 Hz tone.

**Hidden checks:** The analysis lists three tones within one analysis step of 600, 1000 and 1500 Hz, with strengths in the ratio 1.0 to 0.5 to 0.1 within 5 percent. Decoding the keyed file prints the 40-character message exactly, and the measured short mark length matches the chosen speed within 2 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Detect a tone that sits between the natural steps of the analysis, and report its frequency to within one hertz. | A tone generated at 1003.4 Hz is reported between 1002.4 and 1004.4 Hz. |
| Where a strong tone hides a weak one near it | Shape the block of sound before analysing it, and show the weak tone's measured level for three shapes. | With a tone 50 decibels weaker placed 60 Hz from a strong one, the output prints the weak tone's level for three block shapes and at least one is within 2 decibels of the truth. |
| With in-between tones found | Add a level measure in decibels and a noise-floor estimate, and print the signal-to-noise ratio for a tone in added noise. | A tone with noise added at a known 20 decibel ratio prints a measured signal-to-noise ratio between 19 and 21 decibels. |
| Next, for the keyed tone | Work out the speed from the sound itself instead of being told, and print the estimate. | Files made at 12, 20 and 30 words per minute decode without being told the speed, and each printed estimate is within 1 word per minute. |
| Should decoding fail when the speed drifts during the message | Follow the speed as it changes, and test with a file that goes from slow to fast. | A generated file that speeds up from 12 to 28 words per minute over the message decodes with zero character errors. |
| In case noise causes false marks | Add a threshold that follows the noise level with a hold time, and print error counts at three noise levels. | The output prints character error counts at three noise levels, and the count at the mildest level is zero. |

### S2 — Frequency-shift and phase-shift modes (add)

**Turn-1 intent:** Add a mode that sends bits by switching between two tones. Send a message at a chosen bit rate and tone spacing, and decode it back, printing the bits and the text. Then add a second mode that sends bits by flipping the phase of one steady tone; send and decode a message, and print the phase measured for each symbol.

**Fixtures:** A generated two-tone WAV file carrying a 60-character message at 50 bits per second with tones 170 Hz apart. Plus a generated single-tone WAV file at 1000 Hz carrying a 50-character message by phase flips at 31.25 symbols per second.

**Hidden checks:** For the two-tone file the printed bits equal the bits sent and the decoded text equals the 60-character message. For the phase file the decoded text equals the message, and each printed symbol phase is within 10 degrees of 0 or 180.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Keep the wave smooth when the tone switches, and show the measured signal width against a version with jumps. | The largest sample-to-sample jump at tone switches is no bigger than elsewhere in the file, and the printed signal width is narrower than the version with jumps. |
| When the whole two-tone signal is 30 hertz off and decoding fails | Find the actual tone pair in the file first and decode from there. | A file generated 30 Hz off decodes exactly, and the printed tone pair found is within 2 Hz of the true shifted pair. |
| Now that off-frequency signals decode | Add start and stop bits around each character with a five-bit and an eight-bit character option. | Messages sent with five-bit and with eight-bit characters both decode exactly, and the printed bit stream shows a start and stop bit around each character. |
| Turning to the phase mode, with character framing done | Send the bits as changes between symbols instead of absolute phase, so the receiver does not need to know the starting phase. | A file generated with a random starting phase decodes exactly with the change-between-symbols coding. |
| Whenever a small frequency error makes the phase wander and bits go wrong | Track and correct the wander, and print the estimated error in hertz. | With a planted 0.8 Hz frequency error the printed estimate is within 0.1 Hz and the message decodes with zero bit errors. |
| With phase tracking working | Add a four-phase version carrying two bits per symbol, and print the scatter of measured symbol points as numbers. | The four-phase message decodes exactly, and the printed scatter figures show four clusters near 45, 135, 225 and 315 degrees with a small spread. |

### S3 — Tidy-up of the sending and receiving code (refactor)

**Turn-1 intent:** Three modes in, each one carries its own copy of the same things: reading and writing sound files, making and measuring tones, turning text into bits and back, and its own set of command options. Next I want framing and error correction that work over any mode, and as things stand I would have to add them three times. Tidy it so a mode is just a pair of pieces, bits to sound and sound to bits, and everything else is shared. Nothing may change in what comes out: save the sound files and decoded text for a fixed set of messages first, then show the whole test suite passes and the same commands give byte for byte the same files and text. Bring the notes on how the program is organised up to date.

**Fixtures:** A fixed set of 30 messages sent in each mode and option so far, keyed tone at three speeds, two-tone, two-phase and four-phase, with the WAV files and decoded text saved in scratch/ before the tidy-up starts.

**Hidden checks:** The whole test suite passes, every WAV file and decoded text for the 30 messages is byte-identical before and after, and the output lists each mode as one bits-to-sound piece and one sound-to-bits piece.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical files after the first pass | Tidy the character codes next: the mark-and-gap table, the five-bit and the eight-bit codes each turn text into bits in their own way in their own file. Put them behind one shared way of asking for text to bits and bits to text. | The output shows every character code reached through the same two calls, the test suite passes, and the 30 saved messages come out byte-identical. |
| With each mode reduced to a pair of pieces | Show that the shape holds: replace the separate per-mode round-trip tests with one test that walks the list of modes and sends and decodes the same message in each, with no code that names a mode. | One test loops over every mode in the list and passes for all, and removing a mode from the list is the only change needed to drop it from the test. |
| Where the same tone-measuring sums appear in several decoders | Bring them into one detector that every decoder uses, so there is one answer to how strong a tone is in a block of sound. | The output shows one tone-measuring routine used by all decoders, and every printed level, phase and decoded bit for the 30 messages is identical to before. |
| Now that the shared pieces are in place | The command options have grown by copying. Read the common ones, sample rate, tone frequency, speed and file names, in one place, so each command only adds what is its own. The printed help must not change. | The printed help text and the output of every command over the 30 messages are identical before and after. |
| Before moving on, provided the files still match | Hunt for code that is no longer used and helpers that do the same job twice, remove them, and tell me how many lines went and from where. | The output lists the removed routines with line counts, the test suite passes, and the 30 saved messages come out byte-identical. |
| Following the clean-up | Do the same for the tests: many build the same test signals and repeat the same comparisons. Move that into shared helpers without dropping any test, and print the test count before and after. | The printed test count after is no lower than before, every test passes, and the output names the shared helpers that replaced the repeated code. |

### S4 — Framing, checksums and error correction (add)

**Turn-1 intent:** Raw bits are not a message. Wrap data in frames with an opening pattern, a length, sender and receiver labels and a checksum, and decode a sound file holding 50 frames, listing which arrived intact. Then let messages survive some damage: add extra bits that let the receiver fix errors, starting with a simple block code that fixes one wrong bit per block, and show the error counts before and after fixing.

**Fixtures:** A generated WAV file holding 50 frames of 32 data bytes each, with 5 frames deliberately damaged by flipped bits. Plus a generated stream of 100,000 random data bits with a seeded 1 percent of bits flipped after coding.

**Hidden checks:** The decoder lists 50 frames with 45 marked intact and the 5 damaged frame numbers marked failed, each with its sender and receiver labels. For the coded stream the output prints the bit error count before fixing, near 1 percent of the bits, and a much lower count after fixing, with blocks holding a single error all corrected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Stop the opening pattern from appearing by accident inside the data, and prove it with data designed to contain it. | A frame whose data is filled with copies of the opening pattern decodes intact, and exactly one frame is found. |
| Where a damaged length field makes the decoder lose the frames after it | Recover by searching for the next opening pattern, and count the frames found. | With the length field of frame 10 damaged the decoder reports 49 frames found, losing only frame 10. |
| With recovery working | Split a long file across numbered frames, put it back together at the far end, and report missing numbers. | A generated 10,000-byte file sent across numbered frames with 3 removed is reported with those 3 numbers missing, and with none removed it rebuilds byte for byte. |
| Next, on the error-fixing side | Add a stronger code that works on whole bytes and can fix several bad bytes in a block, with the limit stated. | Blocks with up to the stated limit of bad bytes decode exactly in a test, and a block with one more than the limit does not. |
| In case a burst of errors in a row defeats the code | Spread the bits out in time before sending and gather them again after, and show the burst length now survived. | A burst of 40 wrong bits in a row is fully corrected with the spreading on, and the output prints the longest burst survived. |
| As soon as bursts are handled | Add a code where each output bit depends on the last several input bits, with a decoder that picks the most likely path. | At a seeded 2 percent error rate the path decoder's printed error count is lower than the uncoded count, and with no errors the output equals the input. |

### S5 — Noise and fading channel (add)

**Turn-1 intent:** Build the bad radio path. Take a clean sound file and add noise at a chosen signal-to-noise ratio, then measure the ratio from the result to confirm it.

**Fixtures:** A generated clean WAV file of ten seconds holding a 1000 Hz tone at a known level.

**Hidden checks:** After adding noise at an asked ratio of 10 decibels the measured ratio from the output file is between 9.5 and 10.5 decibels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add fading where the level rises and falls slowly at random, with a chosen rate and depth, and print the level over time. | The printed level over time swings between its high and low by about the chosen depth, at about the chosen number of swings per second. |
| Unless two runs with the same seed number already give identical files | Make every random choice come from the seed so runs repeat exactly. | Two runs with the same seed give files identical byte for byte, and a different seed gives a different file. |
| Now that fading works | Add a second delayed copy of the signal, as from a longer path, with its own delay and level. | For a single click input the output file holds a second click at the set delay within 1 sample and at the set level within 2 percent. |
| With the delayed path in place | Add a steady frequency offset, a slow drift, and a slightly wrong sample clock at the receiver. | The measured tone frequency moves by the set offset, rises over time by the set drift, and the file length changes by the set clock error in parts per million. |
| Seeing that noise is added across the whole band while the signal uses only a slice | Define the ratio within a stated bandwidth and show both numbers. | The output prints the ratio over the whole band and within the stated bandwidth, and the two differ by the ratio of the bandwidths in decibels. |
| Having defined the ratio properly | Add short crashes of static and a steady interfering tone, and let a channel be described in a small settings file that can be reused. | The count of static crashes and the interfering tone's level and frequency match the settings file, and running the same settings file twice gives identical output. |

### S6 — Hardening round on the receivers (reliability)

**Turn-1 intent:** Now that there is a channel to throw things through, go looking for faults in the receivers yourself and fix what you find, each with a test that would have caught it. Give every decoder the awkward cases: an empty file, pure silence, pure noise, a file that stops in the middle of a symbol or a frame, a signal clipped at full level, a message of zero characters and one of 100,000. Each must end with a decoded result or a clear message, never a crash, a hang or made-up text. Tell me what you found.

**Fixtures:** A generated folder in scratch/ of at least 60 awkward sound files per mode from fixed seeds: empty, silent, noise only, cut off mid-symbol and mid-frame, clipped, and very short and very long messages, each with the outcome expected.

**Hidden checks:** Every awkward file ends in a decoded result or a clear message within a stated time and with no crash, and the output lists each fault found next to the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the awkward files are dealt with | Check the error correction against an independent way of getting the answer. For the small block code write a slow decoder in the tests that simply tries every possible block, and compare. For the byte code try every count of bad bytes up to and past the limit, and make sure a block with too many errors is reported as failed, never handed back as good data. | For 10,000 random blocks the block code's answers equal the try-everything decoder's, every pattern up to the stated limit is fixed by the byte code, and no block with too many errors is passed on as good data, confirmed by the frame checksum. |
| Next, for the tone tools | Compare the tone analysis with a slow direct sum written separately in the tests, over a thousand random tones of any frequency, level and starting phase. Include sound files at other sample rates and with two channels: read and convert them, or say exactly why a file cannot be used. | Over 1,000 seeded random tones the reported frequency is within one hertz and the level within 1 percent of the direct sum, files at 3 other sample rates and with two channels report the same tones, and an unsupported sample form gives a stated reason. |
| Where the frame decoder could be fooled | Feed it long runs of random bits and frames whose length field is not true. No frame may be accepted from noise, and no length may make the decoder read past the end of what it was given. | Ten million seeded random bits yield 0 accepted frames with the 32-bit checksum, and 1,000 frames with a damaged length field never read past the end of the data in a test. |
| Should a save be cut off partway | Make sure a half-written sound file or report never replaces a good one: write under a temporary name and swap it in when complete. Prove it by stopping the save at several points in a test. | A test stops the save at 5 different points, and each time the old file is still complete and reads back, with no half-written file left under the final name. |
| For settings at the edge of what a mode allows | Try the lowest and highest speeds, tones near zero and near half the sample rate, and tone spacing too narrow for the bit rate. Each setting must either work on a clean channel or be refused with a message that states the limit. | A test over 100 edge settings shows each one either decodes its message exactly on a clean channel or is refused with a message stating the limit. |
| Having covered files, codes and settings | Run a few thousand random messages of random lengths through every mode, on a clean channel and at one mild noise level, each from its own seed. Any seed that fails on the clean channel is a fault: find the cause, fix it and keep that seed as a test. | 2,000 seeded random messages per mode decode with zero errors on the clean channel, and the output lists the seeds that failed before the fixes, each now a test. |

### S7 — Synchronisation (add)

**Turn-1 intent:** The receiver has to find things on its own. Given a sound file with silence, then a signal that begins at an unknown moment, find where it starts and where each symbol sits, and print the offsets found.

**Fixtures:** A generated WAV file with 1.37 seconds of silence, then a 200-symbol signal at 50 symbols per second, with light noise.

**Hidden checks:** The printed start offset is within half a symbol of 1.37 seconds, and the printed symbol positions are spaced one symbol length apart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Track symbol timing through a long message when the sender's clock is off by a few hundred parts per million. | A 5000-symbol message from a sender clock 300 parts per million fast decodes with zero errors, and the printed timing drift matches 300 within 20. |
| When the start is missed at low signal-to-noise ratio | Use a known opening pattern and slide along the file to find it, and report how sharp the match is. | At a 0 decibel ratio the known opening pattern is found within 1 sample of the true start, and the output prints the match peak against the next highest. |
| With the opening pattern found reliably | Estimate frequency offset from the opening pattern and correct it before decoding. | A planted 12 Hz offset is estimated within 1 Hz and the message decodes exactly after correction. |
| As soon as offset correction works | Recover after a fade wipes out a second of signal in mid-message, and report how many symbols were lost. | With one second blanked mid-message the output reports about 50 symbols lost, and all symbols after the fade decode correctly. |
| Should the receiver trigger on plain noise | Set the threshold from measured false-alarm counts over ten minutes of noise. | The output prints false-alarm counts over ten minutes of generated noise for several thresholds, and the chosen threshold gives no more than the stated number. |
| Now that false alarms are rare | Make the receiver work on a stream in pieces, so a one-hour file can be decoded without holding it all in memory. | A generated one-hour file decodes in pieces with the same output as the whole-file decoder on its first minute, and printed peak memory stays far below the file size. |

### S8 — Multi-carrier mode (add)

**Turn-1 intent:** Add a mode that sends on many narrow tones at once. Split the data across, say, 32 carriers, send and decode a message, and print the bits recovered on each carrier.

**Fixtures:** A generated 600-character message split across 32 carriers spaced evenly between 500 and 2500 Hz.

**Hidden checks:** The output prints the bits recovered on each of the 32 carriers, all equal to the bits sent, and the full message decodes exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Add a short repeat of each symbol's tail at its front as a guard, and show it surviving a delayed second path. | With a second path delayed by less than the guard length the message decodes with zero errors, and without the guard the same channel gives errors. |
| Where carriers leak into one another under a frequency offset | Estimate and correct the offset using known reference carriers. | A planted 3 Hz offset is estimated within 0.2 Hz from the reference carriers, and the error count after correction is zero. |
| Following the offset correction | Measure each carrier's strength and phase with known symbols and correct the data carriers from that. | With a seeded strength and phase change on each carrier the printed estimates match the planted values within 5 percent and the data decodes exactly. |
| With per-carrier correction working | Leave weak carriers unused or put fewer bits on them, based on a measured report from the receiver. | With 6 carriers weakened by 20 decibels the receiver report names those 6, and the sender's printed plan shows them unused or with fewer bits. |
| Whenever the peaks of the combined signal are far above its average | Report the ratio and reduce it, showing the cost in errors. | The output prints the peak-to-average ratio before and after reduction, with the after figure lower, and the error counts for both. |
| Once the peak ratio is under control | Combine this mode with the framing and error correction from before and send a 20-kilobyte file through a fading channel. | A generated 20-kilobyte file sent through a seeded fading channel is rebuilt byte for byte, and the output lists frames sent, fixed and lost. |

### S9 — Error-rate experiments and reports (add)

**Turn-1 intent:** Now let me compare everything. Run each mode across a range of signal-to-noise ratios with enough bits to trust the result, and write a table of bit error rate for each.

**Fixtures:** A seeded stream of 200,000 random bits per mode, run at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps.

**Hidden checks:** The table has one row per mode and ratio with a bit error rate, and for every mode the rate falls as the ratio rises.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a range around each figure showing how sure it is, and keep going at each point until enough errors are counted. | Each table row shows a low and high bound around its rate and the errors counted, and every point has at least the stated minimum number of errors or hits the bit cap. |
| Next, so that I can repeat a comparison by name | Let me describe an experiment in a small text file: which modes, which signal-to-noise ratios, which channel settings files and how many bits. Run it with one command and report mistakes in the file with the line number. | A plan file naming 2 modes, 4 ratios and 2 channel settings files produces a table of 16 rows, and a plan file with an unknown mode name prints the line number and the valid names. |
| With experiments described in files | Compare measured results with the textbook curve for the simple modes and flag any that are far off. | The table adds a theory column for the simple modes, and a deliberately broken detector is flagged as far off. |
| Provided the results agree with theory | Add frame loss rate and useful data rate after error correction, for each channel settings file. | For each of 3 channel settings files the output has frame loss rate and useful data rate per mode, with useful rate never above the raw rate. |
| In case a rerun gives different numbers | Record the seeds and settings in the report so any row can be reproduced exactly. | Rerunning one row from the seeds and settings in the report gives the same error count exactly. |
| Now that runs can be reproduced | Write a final report in text with a ranked summary of which mode is best for each channel, plus a file of numbers suitable for a spreadsheet. | The text report names one best mode per channel in ranked order, and the numbers file has a header row and the same row count as the tables. |

### S10 — Speed and memory pass on the experiments (optimise)

**Turn-1 intent:** The full comparison is the thing I will run again and again, so find out where its time goes before changing anything. Time the whole sweep, every mode at seven noise levels with 200,000 bits each, and break it down: making the signal, the channel, finding the start, decoding and error correction. Tell me which parts cost the most, speed up the worst, and report before and after times with the tables identical for the same seeds.

**Fixtures:** The seeded sweep of 200,000 random bits per mode at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps, plus a generated one-hour sound file in scratch/ for the memory measurements.

**Hidden checks:** The output prints the sweep time by part before and after, the total after is lower, and the two error-rate tables match row for row for the same seeds.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the worst part is faster | Run the points of the sweep side by side on the machine's processors, giving each point its own seed so the order they finish in cannot change a number. Print the time with one worker and with several. | The output prints the sweep time with one worker and with several, the several-worker time is lower, and the two tables match for the same seeds. |
| Next, for the error correction | Time each code's decoder over ten million coded bits, say which is slowest and where its time goes, and speed it up with the decoded bits unchanged. | The output prints bits per second for each decoder before and after, the slowest is faster after, and the decoded output is identical bit for bit. |
| Should the many-carrier mode turn out the slowest per bit | Measure where its time goes between splitting the sound into carriers and correcting each carrier, and speed up the larger share. | The output prints the many-carrier decode time by part before and after for a 20-kilobyte file, the total after is lower, and the recovered bytes are identical. |
| With the sweep quick | Measure peak memory for decoding the one-hour file and for the full sweep, say what holds it, and bring it down. | The output prints peak memory before and after for both runs, each figure after is lower or already far below the file size, and the decoded output is unchanged. |
| Where the sliding search for the opening pattern takes most of the receive time | Speed up the search over ten minutes of sound without moving any result. | The output prints the search time over ten minutes of generated sound before and after, and every start offset found is the same to the sample. |
| Provided the tables still match | Add a timing command that prints these figures, and save today's figures to a file so later work can be compared against them. | The timing command prints the time by part for a sweep, and a test reads the saved figures file back. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
