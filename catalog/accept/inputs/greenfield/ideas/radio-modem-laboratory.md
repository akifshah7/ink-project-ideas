# radio-modem-laboratory — Radio modem laboratory

## Persona

Radio amateur who tests on realistic messages and noise levels and reports the measured numbers and any errors that came back.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I am a radio amateur and I want a bench on my own computer for trying out digital signalling modes without going on the air. It should turn messages into sound files, turn sound files back into messages, and let me add noise and fading in between to see what breaks. The hard parts are finding a weak tone in noise, working out where each symbol starts when the two ends do not share a clock, coping with a signal that is slightly off frequency, and measuring error rates fairly. The product needs tone tools, dot-and-dash keying, frequency-shift and phase-shift modes, message framing, error correction, a channel simulator, synchronisation, a many-carrier mode, and experiments that write reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Tone generation and detection** (add) | Start with tones. Write a WAV file with a tone at a chosen frequency, level and length, then read a WAV file and tell me which tones are in it and how strong each one is. | The analysis lists three tones within one analysis step of 600, 1000 and 1500 Hz, with strengths in the ratio 1.0 to 0.5 to 0.1 within 5 percent. | A generated two-second WAV file at 8000 samples per second holding three tones at 600, 1000 and 1500 Hz at levels 1.0, 0.5 and 0.1. | See S1 | None new |
| 2 | **Timed-code keying and decoding** (add) | Now the oldest mode: a tone switched on and off as short and long marks. Turn a text message into a keyed tone at a chosen speed, and decode such a sound file back to text. | Decoding the file prints the 40-character message exactly, and the measured short mark length matches the chosen speed within 2 percent. | A generated keyed-tone WAV file carrying a 40-character test message at 20 words per minute on a 700 Hz tone. | See S2 | None new |
| 3 | **Frequency-shift mode** (add) | Add a mode that sends bits by switching between two tones. Send a message at a chosen bit rate and tone spacing, and decode it back, printing the bits and the text. | The printed bits equal the bits sent and the decoded text equals the 60-character message. | A generated two-tone WAV file carrying a 60-character message at 50 bits per second with tones 170 Hz apart. | See S3 | None new |
| 4 | **Phase-shift mode** (add) | Add a mode that sends bits by flipping the phase of one steady tone. Send and decode a message, and print the phase measured for each symbol. | The decoded text equals the message, and each printed symbol phase is within 10 degrees of 0 or 180. | A generated single-tone WAV file at 1000 Hz carrying a 50-character message by phase flips at 31.25 symbols per second. | See S4 | None new |
| 5 | **Framing and checksums** (add) | Raw bits are not a message. Wrap data in frames with an opening pattern, a length, sender and receiver labels and a checksum, and decode a sound file holding 50 frames, listing which arrived intact. | The decoder lists 50 frames with 45 marked intact and the 5 damaged frame numbers marked failed, each with its sender and receiver labels. | A generated WAV file holding 50 frames of 32 data bytes each, with 5 frames deliberately damaged by flipped bits. | See S5 | None new |
| 6 | **Error correction** (add) | I want messages to survive some damage. Add extra bits that let the receiver fix errors, starting with a simple block code that fixes one wrong bit per block, and show the error counts before and after fixing. | The output prints the bit error count before fixing, near 1 percent of the bits, and a much lower count after fixing, with blocks holding a single error all corrected. | A generated stream of 100,000 random data bits with a seeded 1 percent of bits flipped after coding. | See S6 | None new |
| 7 | **Noise and fading channel** (add) | Build the bad radio path. Take a clean sound file and add noise at a chosen signal-to-noise ratio, then measure the ratio from the result to confirm it. | After adding noise at an asked ratio of 10 decibels the measured ratio from the output file is between 9.5 and 10.5 decibels. | A generated clean WAV file of ten seconds holding a 1000 Hz tone at a known level. | See S7 | None new |
| 8 | **Synchronisation** (add) | The receiver has to find things on its own. Given a sound file with silence, then a signal that begins at an unknown moment, find where it starts and where each symbol sits, and print the offsets found. | The printed start offset is within half a symbol of 1.37 seconds, and the printed symbol positions are spaced one symbol length apart. | A generated WAV file with 1.37 seconds of silence, then a 200-symbol signal at 50 symbols per second, with light noise. | See S8 | None new |
| 9 | **Multi-carrier mode** (add) | Add a mode that sends on many narrow tones at once. Split the data across, say, 32 carriers, send and decode a message, and print the bits recovered on each carrier. | The output prints the bits recovered on each of the 32 carriers, all equal to the bits sent, and the full message decodes exactly. | A generated 600-character message split across 32 carriers spaced evenly between 500 and 2500 Hz. | See S9 | None new |
| 10 | **Error-rate experiments and reports** (add) | Now let me compare everything. Run each mode across a range of signal-to-noise ratios with enough bits to trust the result, and write a table of bit error rate for each. | The table has one row per mode and ratio with a bit error rate, and for every mode the rate falls as the ratio rises. | A seeded stream of 200,000 random bits per mode, run at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps. | See S10 | None new |

## Session plans

### S1 — Tone generation and detection (add)

**Turn-1 intent:** Start with tones. Write a WAV file with a tone at a chosen frequency, level and length, then read a WAV file and tell me which tones are in it and how strong each one is.

**Fixtures:** A generated two-second WAV file at 8000 samples per second holding three tones at 600, 1000 and 1500 Hz at levels 1.0, 0.5 and 0.1.

**Hidden checks:** The analysis lists three tones within one analysis step of 600, 1000 and 1500 Hz, with strengths in the ratio 1.0 to 0.5 to 0.1 within 5 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect a tone that sits between the natural steps of the analysis, and report its frequency to within one hertz. | A tone generated at 1003.4 Hz is reported between 1002.4 and 1004.4 Hz. |
| If a strong tone hides a weak one near it | Shape the block of sound before analysing it, and show the weak tone's measured level for three shapes. | With a tone 50 decibels weaker placed 60 Hz from a strong one, the output prints the weak tone's level for three block shapes and at least one is within 2 decibels of the truth. |
| Once in-between tones are found | Add a cheap detector for one known frequency and compare its speed with the full analysis. | The single-frequency detector's level for a 1000 Hz tone agrees with the full analysis within 1 percent, and both run times are printed with the detector faster. |
| Once the single-tone detector works | Report tones over time: a table of which tones are present in each short slice of a ten-second file. | For a ten-second file where tones switch every 2 seconds the table shows each tone present only in the slices where it was generated. |
| If sound files with other sample rates or two channels are rejected | Read them and convert, or explain exactly why a file cannot be used. | Generated files at 3 other sample rates and with two channels report the same tone frequencies after converting, and a file with an unsupported sample form gives a stated reason. |
| Once more files load | Add a level measure in decibels and a noise-floor estimate, and print the signal-to-noise ratio for a tone in added noise. | A tone with noise added at a known 20 decibel ratio prints a measured signal-to-noise ratio between 19 and 21 decibels. |

### S2 — Timed-code keying and decoding (add)

**Turn-1 intent:** Now the oldest mode: a tone switched on and off as short and long marks. Turn a text message into a keyed tone at a chosen speed, and decode such a sound file back to text.

**Fixtures:** A generated keyed-tone WAV file carrying a 40-character test message at 20 words per minute on a 700 Hz tone.

**Hidden checks:** Decoding the file prints the 40-character message exactly, and the measured short mark length matches the chosen speed within 2 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Work out the speed from the sound itself instead of being told, and print the estimate. | Files made at 12, 20 and 30 words per minute decode without being told the speed, and each printed estimate is within 1 word per minute. |
| If decoding fails when the speed drifts during the message | Follow the speed as it changes, and test with a file that goes from slow to fast. | A generated file that speeds up from 12 to 28 words per minute over the message decodes with zero character errors. |
| Once speed is found from the sound | Shape the starts and stops of the tone so they do not click, and measure how wide the signal is with and without shaping. | The measured signal width is printed with and without shaped edges, and the shaped figure is the narrower. |
| Once shaping is measured | Decode a hand-sent style message where mark and gap lengths vary by up to 30 percent, using a sample you generate. | A generated file with mark and gap lengths varied at random by up to 30 percent, from a fixed seed, decodes with zero character errors. |
| If noise causes false marks | Add a threshold that follows the noise level with a hold time, and print error counts at three noise levels. | The output prints character error counts at three noise levels, and the count at the mildest level is zero. |
| Once noisy decoding works | Handle digits, punctuation and procedure signs, and print unknown patterns as a clear mark instead of dropping them. | A message holding all ten digits, 6 punctuation marks and 2 procedure signs decodes exactly, and a planted invalid pattern prints as one clear mark. |

### S3 — Frequency-shift mode (add)

**Turn-1 intent:** Add a mode that sends bits by switching between two tones. Send a message at a chosen bit rate and tone spacing, and decode it back, printing the bits and the text.

**Fixtures:** A generated two-tone WAV file carrying a 60-character message at 50 bits per second with tones 170 Hz apart.

**Hidden checks:** The printed bits equal the bits sent and the decoded text equals the 60-character message.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep the wave smooth when the tone switches, and show the measured signal width against a version with jumps. | The largest sample-to-sample jump at tone switches is no bigger than elsewhere in the file, and the printed signal width is narrower than the version with jumps. |
| If decoding fails when the whole signal is 30 hertz off | Find the actual tone pair in the file first and decode from there. | A file generated 30 Hz off decodes exactly, and the printed tone pair found is within 2 Hz of the true shifted pair. |
| Once off-frequency signals decode | Add start and stop bits around each character with a five-bit and an eight-bit character option. | Messages sent with five-bit and with eight-bit characters both decode exactly, and the printed bit stream shows a start and stop bit around each character. |
| Once character framing works | Add a version with four or more tones carrying two or more bits each, and print the symbol table. | The printed symbol table lists 4 tones with 2 bits each, and a message sent in the four-tone form decodes exactly in half the symbols. |
| If the bit decisions sit close to the threshold | Print a quality figure for each bit and for the whole message, so I can see how much margin there is. | The output prints a quality figure per bit and a whole-message figure, and the message figure falls when noise is added. |
| Once the quality figure exists | Add a matched detector for each tone and compare its error count against the simple one at the same noise level. | At one fixed noise level and seed the output prints both error counts over 10,000 bits, and the matched detector's count is no higher. |

### S4 — Phase-shift mode (add)

**Turn-1 intent:** Add a mode that sends bits by flipping the phase of one steady tone. Send and decode a message, and print the phase measured for each symbol.

**Fixtures:** A generated single-tone WAV file at 1000 Hz carrying a 50-character message by phase flips at 31.25 symbols per second.

**Hidden checks:** The decoded text equals the message, and each printed symbol phase is within 10 degrees of 0 or 180.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Send the bits as changes between symbols instead of absolute phase, so the receiver does not need to know the starting phase. | A file generated with a random starting phase decodes exactly with the change-between-symbols coding. |
| If a small frequency error makes the phase wander and bits go wrong | Track and correct the wander, and print the estimated error in hertz. | With a planted 0.8 Hz frequency error the printed estimate is within 0.1 Hz and the message decodes with zero bit errors. |
| Once phase tracking works | Shape the symbols so the signal is narrow, and measure the width against the unshaped version. | The measured signal width is printed for shaped and unshaped symbols, and the shaped figure is under half the unshaped. |
| Once the signal is narrow | Add a four-phase version carrying two bits per symbol, and print the scatter of measured symbol points as numbers. | The four-phase message decodes exactly, and the printed scatter figures show four clusters near 45, 135, 225 and 315 degrees with a small spread. |
| If the four-phase decode comes out rotated by a quarter turn | Resolve it with a known opening pattern or difference coding, and state which. | A file generated with a quarter-turn rotation decodes exactly, and the output states which method resolved it. |
| Once the rotation is resolved | Add a variable-length character code where common letters are shorter, and compare message length with the fixed code. | The output prints the symbol count for the same message under both codes, and the variable-length count is the smaller for ordinary text. |

### S5 — Framing and checksums (add)

**Turn-1 intent:** Raw bits are not a message. Wrap data in frames with an opening pattern, a length, sender and receiver labels and a checksum, and decode a sound file holding 50 frames, listing which arrived intact.

**Fixtures:** A generated WAV file holding 50 frames of 32 data bytes each, with 5 frames deliberately damaged by flipped bits.

**Hidden checks:** The decoder lists 50 frames with 45 marked intact and the 5 damaged frame numbers marked failed, each with its sender and receiver labels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Stop the opening pattern from appearing by accident inside the data, and prove it with data designed to contain it. | A frame whose data is filled with copies of the opening pattern decodes intact, and exactly one frame is found. |
| If a damaged length field makes the decoder lose the frames after it | Recover by searching for the next opening pattern, and count the frames found. | With the length field of frame 10 damaged the decoder reports 49 frames found, losing only frame 10. |
| Once recovery works | Offer a 16-bit and a 32-bit checksum and measure how many of a million random damages each one misses. | The output prints the number of missed damages out of a million for the 16-bit and the 32-bit checksum, and the 32-bit count is no higher. |
| Once the checksums are measured | Split a long file across numbered frames, put it back together at the far end, and report missing numbers. | A generated 10,000-byte file sent across numbered frames with 3 removed is reported with those 3 numbers missing, and with none removed it rebuilds byte for byte. |
| If frames arrive twice or out of order | Put them in order, drop the repeats, and say so in the report. | A received set with 4 repeats and shuffled order rebuilds the file exactly, and the report says 4 repeats were dropped and how many frames were reordered. |
| Once reassembly is steady | Add a text dump of each frame's fields and a save file for received frames that reopens later. | The text dump shows every field of each frame, and the save file reopens to list the same 50 frames. |

### S6 — Error correction (add)

**Turn-1 intent:** I want messages to survive some damage. Add extra bits that let the receiver fix errors, starting with a simple block code that fixes one wrong bit per block, and show the error counts before and after fixing.

**Fixtures:** A generated stream of 100,000 random data bits with a seeded 1 percent of bits flipped after coding.

**Hidden checks:** The output prints the bit error count before fixing, near 1 percent of the bits, and a much lower count after fixing, with blocks holding a single error all corrected.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a stronger code that works on whole bytes and can fix several bad bytes in a block, with the limit stated. | Blocks with up to the stated limit of bad bytes decode exactly in a test, and a block with one more than the limit does not. |
| If a burst of errors in a row defeats the code | Spread the bits out in time before sending and gather them again after, and show the burst length now survived. | A burst of 40 wrong bits in a row is fully corrected with the spreading on, and the output prints the longest burst survived. |
| Once bursts are handled | Add a code where each output bit depends on the last several input bits, with a decoder that picks the most likely path. | At a seeded 2 percent error rate the path decoder's printed error count is lower than the uncoded count, and with no errors the output equals the input. |
| Once the path decoder works | Let it use the quality figure of each bit instead of plain ones and zeros, and compare error counts. | At one noise level and seed the output prints both error counts, and the decoder using quality figures has the lower one. |
| If a block has more errors than the code can fix | Report it as failed instead of handing back wrong data, and check with the frame checksum. | A block with too many errors is reported as failed, and the frame checksum test confirms no failed block is passed on as good data. |
| Once failures are reported honestly | Print a table of data rate against protection for every code and combination on offer. | The table has one row per code and combination with data rate and bits or bytes fixable, and the rates match bits in over bits out. |

### S7 — Noise and fading channel (add)

**Turn-1 intent:** Build the bad radio path. Take a clean sound file and add noise at a chosen signal-to-noise ratio, then measure the ratio from the result to confirm it.

**Fixtures:** A generated clean WAV file of ten seconds holding a 1000 Hz tone at a known level.

**Hidden checks:** After adding noise at an asked ratio of 10 decibels the measured ratio from the output file is between 9.5 and 10.5 decibels.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add fading where the level rises and falls slowly at random, with a chosen rate and depth, and print the level over time. | The printed level over time swings between its high and low by about the chosen depth, at about the chosen number of swings per second. |
| If two runs with the same seed number give different files | Make every random choice come from the seed so runs repeat exactly. | Two runs with the same seed give files identical byte for byte, and a different seed gives a different file. |
| Once fading works | Add a second delayed copy of the signal, as from a longer path, with its own delay and level. | For a single click input the output file holds a second click at the set delay within 1 sample and at the set level within 2 percent. |
| Once the delayed path works | Add a steady frequency offset, a slow drift, and a slightly wrong sample clock at the receiver. | The measured tone frequency moves by the set offset, rises over time by the set drift, and the file length changes by the set clock error in parts per million. |
| If noise is added across the whole band while the signal uses only a slice | Define the ratio within a stated bandwidth and show both numbers. | The output prints the ratio over the whole band and within the stated bandwidth, and the two differ by the ratio of the bandwidths in decibels. |
| Once the ratio is well defined | Add short crashes of static and a steady interfering tone, and let a channel be described in a small settings file that can be reused. | The count of static crashes and the interfering tone's level and frequency match the settings file, and running the same settings file twice gives identical output. |

### S8 — Synchronisation (add)

**Turn-1 intent:** The receiver has to find things on its own. Given a sound file with silence, then a signal that begins at an unknown moment, find where it starts and where each symbol sits, and print the offsets found.

**Fixtures:** A generated WAV file with 1.37 seconds of silence, then a 200-symbol signal at 50 symbols per second, with light noise.

**Hidden checks:** The printed start offset is within half a symbol of 1.37 seconds, and the printed symbol positions are spaced one symbol length apart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Track symbol timing through a long message when the sender's clock is off by a few hundred parts per million. | A 5000-symbol message from a sender clock 300 parts per million fast decodes with zero errors, and the printed timing drift matches 300 within 20. |
| If the start is missed at low signal-to-noise ratio | Use a known opening pattern and slide along the file to find it, and report how sharp the match is. | At a 0 decibel ratio the known opening pattern is found within 1 sample of the true start, and the output prints the match peak against the next highest. |
| Once the opening pattern is found reliably | Estimate frequency offset from the opening pattern and correct it before decoding. | A planted 12 Hz offset is estimated within 1 Hz and the message decodes exactly after correction. |
| Once offset correction works | Recover after a fade wipes out a second of signal in mid-message, and report how many symbols were lost. | With one second blanked mid-message the output reports about 50 symbols lost, and all symbols after the fade decode correctly. |
| If the receiver triggers on plain noise | Set the threshold from measured false-alarm counts over ten minutes of noise. | The output prints false-alarm counts over ten minutes of generated noise for several thresholds, and the chosen threshold gives no more than the stated number. |
| Once false alarms are rare | Make the receiver work on a stream in pieces, so a one-hour file can be decoded without holding it all in memory. | A generated one-hour file decodes in pieces with the same output as the whole-file decoder on its first minute, and printed peak memory stays far below the file size. |

### S9 — Multi-carrier mode (add)

**Turn-1 intent:** Add a mode that sends on many narrow tones at once. Split the data across, say, 32 carriers, send and decode a message, and print the bits recovered on each carrier.

**Fixtures:** A generated 600-character message split across 32 carriers spaced evenly between 500 and 2500 Hz.

**Hidden checks:** The output prints the bits recovered on each of the 32 carriers, all equal to the bits sent, and the full message decodes exactly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a short repeat of each symbol's tail at its front as a guard, and show it surviving a delayed second path. | With a second path delayed by less than the guard length the message decodes with zero errors, and without the guard the same channel gives errors. |
| If carriers leak into one another when there is a frequency offset | Estimate and correct the offset using known reference carriers. | A planted 3 Hz offset is estimated within 0.2 Hz from the reference carriers, and the error count after correction is zero. |
| Once the offset is corrected | Measure each carrier's strength and phase with known symbols and correct the data carriers from that. | With a seeded strength and phase change on each carrier the printed estimates match the planted values within 5 percent and the data decodes exactly. |
| Once per-carrier correction works | Leave weak carriers unused or put fewer bits on them, based on a measured report from the receiver. | With 6 carriers weakened by 20 decibels the receiver report names those 6, and the sender's printed plan shows them unused or with fewer bits. |
| If the peaks of the combined signal are far above its average | Report the ratio and reduce it, showing the cost in errors. | The output prints the peak-to-average ratio before and after reduction, with the after figure lower, and the error counts for both. |
| Once the peak ratio is controlled | Combine this mode with the framing and error correction from before and send a 20-kilobyte file through a fading channel. | A generated 20-kilobyte file sent through a seeded fading channel is rebuilt byte for byte, and the output lists frames sent, fixed and lost. |

### S10 — Error-rate experiments and reports (add)

**Turn-1 intent:** Now let me compare everything. Run each mode across a range of signal-to-noise ratios with enough bits to trust the result, and write a table of bit error rate for each.

**Fixtures:** A seeded stream of 200,000 random bits per mode, run at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps.

**Hidden checks:** The table has one row per mode and ratio with a bit error rate, and for every mode the rate falls as the ratio rises.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a range around each figure showing how sure it is, and keep going at each point until enough errors are counted. | Each table row shows a low and high bound around its rate and the errors counted, and every point has at least the stated minimum number of errors or hits the bit cap. |
| If the full sweep takes many minutes | Speed up the slowest parts and run points side by side, with times printed. | The output prints the sweep time before and after, and the two tables match for the same seeds. |
| Once the sweep is fast | Compare measured results with the textbook curve for the simple modes and flag any that are far off. | The table adds a theory column for the simple modes, and a deliberately broken detector is flagged as far off. |
| Once the results agree with theory | Add frame loss rate and useful data rate after error correction, for each channel settings file. | For each of 3 channel settings files the output has frame loss rate and useful data rate per mode, with useful rate never above the raw rate. |
| If a rerun gives different numbers | Record the seeds and settings in the report so any row can be reproduced exactly. | Rerunning one row from the seeds and settings in the report gives the same error count exactly. |
| Once runs can be reproduced | Write a final report in text with a ranked summary of which mode is best for each channel, plus a file of numbers suitable for a spreadsheet. | The text report names one best mode per channel in ranked order, and the numbers file has a header row and the same row count as the tables. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
