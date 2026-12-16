# audio-fingerprinting-and-identification — Audio fingerprinting and identification

## Persona

A broadcast monitoring engineer who tries each change on generated recordings and degraded excerpts with known answers and reports the hit rates, timings and messages the commands printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The starting folder is a Go module with a main package that builds one command, earmark. Its first smoke check prints the name and the sample count, duration and peak level of a built-in one-second 440-cycle tone at 8,000 samples a second. Use only the Go standard library, with no outside code and no network access. Generated recordings, excerpts, index files and reports go under scratch/, which is not kept in the repository and is kept under 30 MB in total.

## Product thinking

I need a system that fingerprints a library of recordings and then names a short excerpt of any of them, saying which recording it is, where in it the excerpt starts and how sure the match is. The hard parts are that excerpts arrive noisy, band-limited, talked over and played a few percent fast or slow, that the index for thousands of recordings has to stay small and answer in milliseconds, that near-twin recordings must not be confused, and that the false-alarm rate has to be known and held low, not hoped for. It needs a seeded generator of music-like recordings and sound file handling, spectra and peak picking, hashes built from groups of peaks with voting on time offsets, a compact crash-safe index on disk that can grow and shrink, a bench of measured degradations, speed-tolerant matching, monitoring of long streams with start and end times, and measured hit and false-alarm rates.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Generated recordings and sound files** (add) | The plan is an audio fingerprinting system in Go, named earmark, that fingerprints a library of recordings and identifies short, noisy excerpts of them. It needs its own recordings first, since nothing can be fetched. Write a seeded generator of varied music-like recordings, with notes that have overtones and a rise and decay, chords, and rhythm made of noise bursts, and read and write them as uncompressed sound files with 16-bit samples. | Each file's header gives 8,000 samples a second, 1 channel, 16 bits and 160,000 samples, reading back gives the same sample checksum, the same seed gives the same file, and a 440-cycle test tone measured by counting zero crossings comes out at 440 within 1. | Twelve generated recordings of 20 seconds at 8,000 samples a second, one channel, about 320 KB each in scratch/. | See S1 | None new |
| 2 | **Spectra over time and peak picking** (add) | A fingerprint starts from which pitches are strong at which moments. Cut each recording into short overlapping frames, find the strength of each pitch band in each frame with a fast transform you write yourself, and pick out the peaks that stand above their surroundings in both time and pitch, at a steady number per second. | The 1,000-cycle tone puts its peak in band 64 of 256 in every frame, the two tones give two rows of peaks in the right bands, the sweep's peaks rise steadily, and each recording yields between 20 and 30 peaks a second. | The 12 recordings, a 1,000-cycle tone, a two-tone signal and a rising sweep, analysed in frames of 512 samples stepped by 128. | See S2 | None new |
| 3 | **Hashes from peak pairs and voting on offsets** (add) | Now turn peaks into something that can be looked up. Pair each peak with a few peaks that follow it, pack the two bands and the time gap into one number, and remember where in which recording it occurred. To identify an excerpt, look up its numbers and, for each recording that comes back, tally the difference between where the pair sits in the recording and where it sits in the excerpt: a real match piles up on one difference. | At least 99 percent of the 400 excerpts are identified with the offset within 0.1 second of the truth, none of the 100 outside excerpts is matched, and each answer prints its tally height. | A library of 200 generated recordings fingerprinted in memory, 400 clean 5-second excerpts with truth, and 100 excerpts from recordings outside the library. | See S3 | None new |
| 4 | **A compact index on disk** (add) | Fingerprinting the whole library at every start will not do for thousands of recordings. Store the fingerprints in an index on disk: entries sorted by hash, packed tightly, found without reading the whole file, and able to take new recordings and lose old ones later. It must survive being stopped in the middle of a change. | The 400 excerpts give the same answers from disk as from memory on a 200-recording library, the 2,000-recording index prints under 5 bytes per entry, and opening it reads only its header and table. | A library of 2,000 generated recordings giving about 3 million entries, held in index files of under 6 MB each and about 14 MB in all in scratch/. | See S4 | None new |
| 5 | **Second opinions and hostile files** (reliability) | Before the harder matching work, go looking for faults yourself. Check the index's answers against a completely separate, slow way of matching, feed it sound that is silent, constant or absurdly short, and damage sound files and index files in every way you can think of. Fix what turns up, each with a test that would have caught it, and tell me what you found. | The index and the slow matcher agree on recording and offset for all 500 excerpts or each difference is explained, no degenerate sound produces a match or a fault, every damaged file gives a clear message, and the reply lists each fault beside its test. | A 50-recording library with 500 excerpts for the slow comparison, 40 degenerate sounds generated in memory, 300 damaged sound files and 200 damaged index copies totalling under 6 MB. | See S5 | None new |
| 6 | **Retiring the in-memory fingerprint table** (remove) | The first way of matching, a table built in memory by fingerprinting the whole library at start-up, is still in the program behind an option, and the threshold tuning, the twin tests and several commands still lean on it. Now that the disk index is checked and safe, take the in-memory table out for good and move everything that used it onto the index. | After the removal the 400 answers, the table and the twin results are identical when produced through the index, the option is gone from the help text, and the source line count printed is lower than before. | The saved answers for the 400 clean excerpts, the noise and length table, and the twin results, all produced through the in-memory table before the removal. | See S6 | None new |
| 7 | **Excerpts that are noisy, narrow and off-speed** (add) | What comes off the air is not clean. It may be played a few percent fast or slow, squeezed into a narrow band, levelled, clipped or talked over. Build a bench that applies each of these to excerpts in measured, seeded amounts, and make matching hold up, above all against speed changes of up to 5 percent either way, which the present hashes cannot survive. | A table prints hit rate for every kind and amount of damage before and after the work, speed changes of 3 percent either way reach at least 90 percent after it, and at most 1 of the 500 outside excerpts raises a false alarm. | The 2,000-recording index and 1,000 excerpts of 8 seconds made in memory on a ladder: noise at 10, 5 and 0 decibels, speed from 5 percent slow to 5 percent fast in 1 percent steps, a 300 to 3,000 cycle band, clipping, levelling, and a generated voice-like buzz on top; plus 500 outside excerpts. | See S7 | None new |
| 8 | **Query time and index size at five thousand recordings** (optimise) | I need to know how this behaves on a bigger library. Build an index of 5,000 recordings in a temporary folder that is deleted when the run ends, and measure seconds of sound fingerprinted per second, the middle and slowest-in-a-hundred query times over 1,000 excerpts, and index bytes per recording. Tell me where the time goes between the transform, peak picking, index reads and voting, speed up the worst, and report before and after with the same answers. | A table prints fingerprinting speed, middle and 99th-in-100 query times and bytes per recording before and after with time split by stage, the after figures are better, and all 1,000 answers are identical. | A 5,000-recording library fingerprinted from seeds into a temporary folder removed after the run, 1,000 degraded excerpts made in memory, and the saved answers for those excerpts. | See S8 | None new |
| 9 | **Monitoring a long stream with start and end times** (add) | Here is the real job: a long stream in which library recordings begin and end, get cut short, repeat, cross-fade and sit under talk. Listen through it and write a log of what played: which recording, when it started and stopped in the stream, and which part of the recording it was. Score the log against the truth for hit rate, false alarms and timing error. | At least 95 percent of the plays in the truth logs are found with start and end within 1 second, false entries are at most 1 per hour of stream, and the timing errors are printed. | Four generated 30-minute streams at 8,000 samples a second, built in memory and never written, each with 60 plays of 5 to 40 seconds from the library with mild damage, separated by voice-like buzz and outside music, with a truth log. | See S9 | None new |
| 10 | **Four layers with narrow joins** (refactor) | The program has grown sideways. The two kinds of hash are threaded through the peak picker, the matcher reaches into the index's blocks, the stream monitor carries its own slightly different copy of the voting, and the damage bench has its own resampler. I want to be able to try another hash design or another index layout without touching the rest. Tidy it into four layers, signal, fingerprint, index and matcher, each used only through a small interface. No result may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the hit-rate table, the four logs and the index checksum are byte-identical before and after, and the notes describe the four layers and what each offers the next. | Reference outputs saved in scratch/ before the work: the hit-rate table for the 1,000 degraded excerpts, the logs for the four streams, and the index checksum for 200 recordings, about 2 MB. | See S10 | None new |

## Session plans

### S1 — Generated recordings and sound files (add)

**Turn-1 intent:** The plan is an audio fingerprinting system in Go, named earmark, that fingerprints a library of recordings and identifies short, noisy excerpts of them. It needs its own recordings first, since nothing can be fetched. Write a seeded generator of varied music-like recordings, with notes that have overtones and a rise and decay, chords, and rhythm made of noise bursts, and read and write them as uncompressed sound files with 16-bit samples.

**Fixtures:** Twelve generated recordings of 20 seconds at 8,000 samples a second, one channel, about 320 KB each in scratch/.

**Hidden checks:** Each file's header gives 8,000 samples a second, 1 channel, 16 bits and 160,000 samples, reading back gives the same sample checksum, the same seed gives the same file, and a 440-cycle test tone measured by counting zero crossings comes out at 440 within 1.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the twelve files read back with matching checksums | Make recordings differ in the ways that matter: tempo, key, the mix of overtones of each voice, and loudness over time. Also make some awkward on purpose: pairs that share the same rhythm part, and recordings whose middle section repeats. | A table lists tempo, key and voices for 200 seeds with no two rows alike, the generator records 20 twin pairs and 20 recordings with a repeated section, and the measured likeness between unrelated recordings is far below that between twins, both printed. |
| With variety in the library | Read sound files as they really come: chunks of kinds the program does not know, which must be skipped, padding after odd-length chunks, 8-bit and 16-bit samples, and two channels mixed down to one. Give a clear message when the header does not match the data. | Ten awkward but valid files load with the right sample counts and checksums, and 10 invalid ones each give a message naming the chunk and byte offset. |
| For files at other sample rates | Convert any rate to 8,000 samples a second with a proper low-pass filter first, so high tones are removed and not folded down into the wrong place. | A 3,000-cycle tone at 16,000 samples a second comes through within 1 decibel of its level, and a 5,000-cycle tone is cut by at least 40 decibels and does not appear at 3,000. |
| To measure levels and differences | Add measures in decibels: average level, peak, and the ratio of a signal to the difference between it and another. | A full-scale sine prints an average level 3.01 decibels below its peak, a signal against itself prints an infinite ratio without a fault, and a copy with noise added at a 10 decibel ratio measures 10 within 0.1. |
| Once levels can be measured | Cut excerpts: from a given time for a given length, by hand or seeded, writing a truth file that records the source recording and the offset for every excerpt. | 400 seeded excerpts of 5 seconds give a truth file of 400 lines, each excerpt's samples equal the source from the recorded offset, and no excerpt runs off the end of its source. |
| Since a large library cannot sit on disk | Make any recording available on demand from the library seed and its number, without storing it, and list a library's recordings with their lengths. | Recording 1,537 of a 2,000-recording library generated alone has the same checksum as when the whole library is generated in order, and the list prints 2,000 lines with nothing written to scratch/. |

### S2 — Spectra over time and peak picking (add)

**Turn-1 intent:** A fingerprint starts from which pitches are strong at which moments. Cut each recording into short overlapping frames, find the strength of each pitch band in each frame with a fast transform you write yourself, and pick out the peaks that stand above their surroundings in both time and pitch, at a steady number per second.

**Fixtures:** The 12 recordings, a 1,000-cycle tone, a two-tone signal and a rising sweep, analysed in frames of 512 samples stepped by 128.

**Hidden checks:** The 1,000-cycle tone puts its peak in band 64 of 256 in every frame, the two tones give two rows of peaks in the right bands, the sweep's peaks rise steadily, and each recording yields between 20 and 30 peaks a second.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the test tones land in the right bands | Prove the transform. Compare it with the slow direct sum on random input, check that total energy is the same before and after, and use the fact that the input is real to halve the work. | The fast and slow results agree to 9 decimal places for sizes from 8 to 4,096, energy matches to the same precision, and a size that is not a power of two is refused with a message. |
| For tones that fall between two bands | Shape each frame with a bell-shaped taper before transforming so a tone does not smear across the spectrum, and measure the smear with and without it. | For a tone halfway between two bands, the strength 10 bands away is at least 30 decibels lower with the taper than without, both printed. |
| With clean spectra | Pick peaks carefully: a peak must beat everything in a neighbourhood of frames and bands and clear a threshold that rises after a loud moment and decays again, and the peaks must be spread over low, middle and high bands. | In every 5-second window of the 12 recordings the peak count is within 10 percent of the target rate, and each of 4 pitch ranges holds at least 10 percent of the peaks. |
| To know whether peaks survive noise | Add noise to a recording at ratios of 20, 10, 5 and 0 decibels and count how many of the original peaks are still found within one frame and one band. | A table prints the surviving share at each ratio over the 12 recordings, at least 60 percent at 10 decibels, falling as noise rises. |
| Where a finer pitch estimate is needed | Refine each peak's pitch between bands by fitting a curve through the peak band and its two neighbours. | A tone at 1,007 cycles is estimated within 1 cycle, against the 15.6-cycle width of a band, over 100 frames. |
| So the analysis can be inspected | Write the spectrum over time as a plain grey picture file and the peaks as a list file of time, band and strength. | For the 1,000-cycle tone the brightest row of the picture is row 64, the picture's width equals the frame count, and the list file has as many lines as the printed peak count. |

### S3 — Hashes from peak pairs and voting on offsets (add)

**Turn-1 intent:** Now turn peaks into something that can be looked up. Pair each peak with a few peaks that follow it, pack the two bands and the time gap into one number, and remember where in which recording it occurred. To identify an excerpt, look up its numbers and, for each recording that comes back, tally the difference between where the pair sits in the recording and where it sits in the excerpt: a real match piles up on one difference.

**Fixtures:** A library of 200 generated recordings fingerprinted in memory, 400 clean 5-second excerpts with truth, and 100 excerpts from recordings outside the library.

**Hidden checks:** At least 99 percent of the 400 excerpts are identified with the offset within 0.1 second of the truth, none of the 100 outside excerpts is matched, and each answer prints its tally height.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After clean excerpts are identified | Tune the make-up of the hash: how finely bands and time gaps are rounded, how far ahead a peak may pair, and how many partners each peak gets. Show what each choice costs and buys. | A table for 6 settings prints hashes per second of sound, the share of hashes that occur in more than one recording, and the hit rate on the 400 excerpts. |
| With a hash layout chosen | Make the score mean something. Work out how tall a pile chance alone would produce for the number of hashes looked up, and set the threshold for a stated false-alarm rate. | Over 2,000 outside excerpts at most 2 exceed the threshold set for one in a thousand, and the tallest chance pile seen is printed beside the predicted figure. |
| When noise is added to the excerpts | Measure hit rate against noise at 10, 5 and 0 decibels and against excerpt length from 1 to 10 seconds. | A table of 3 noise levels by 5 lengths prints hit rates from 400 excerpts per cell, rising with length and falling with noise, and offsets of the hits stay within 0.1 second. |
| For near twins and repeated sections | Pick the right one of two recordings that share a rhythm part, list the runner-up with its score, and when a recording repeats a section report every offset that fits. | On excerpts from the 20 twin pairs the right recording is chosen at least 95 percent of the time, and excerpts from repeated sections report both offsets. |
| Where only part of an excerpt belongs to a recording | Report which stretch of the excerpt matched, from the first to the last pair that agrees with the winning offset. | For excerpts made of 3 seconds of outside sound followed by 4 seconds of a library recording, the reported matching stretch starts within 0.3 second of the join. |
| To keep answers the same from run to run | Fix the order in which ties between recordings and offsets are broken, so that nothing depends on the order a map happens to be walked in. | The 400 queries run 20 times give byte-identical output, including runner-up lists. |

### S4 — A compact index on disk (add)

**Turn-1 intent:** Fingerprinting the whole library at every start will not do for thousands of recordings. Store the fingerprints in an index on disk: entries sorted by hash, packed tightly, found without reading the whole file, and able to take new recordings and lose old ones later. It must survive being stopped in the middle of a change.

**Fixtures:** A library of 2,000 generated recordings giving about 3 million entries, held in index files of under 6 MB each and about 14 MB in all in scratch/.

**Hidden checks:** The 400 excerpts give the same answers from disk as from memory on a 200-recording library, the 2,000-recording index prints under 5 bytes per entry, and opening it reads only its header and table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After disk and memory give the same answers | Lay the file out as a header, a table that leads to blocks by hash, and blocks in which each entry is stored as its difference from the one before in as few bytes as it needs, with a check value per block. | Every entry of the 2,000-recording library is found in the file and nothing else is, bytes per entry are printed, and a changed byte is reported by block number. |
| For recordings that arrive later | Add them as new small index files that queries consult alongside the old, and merge files into larger ones when there are too many, reading them in step in hash order. | After 10 additions of 50 recordings and a merge, 500 queries give the same answers before and after the merge, and the file count falls. |
| When a recording is withdrawn | Mark it removed so it stops matching at once, and drop its entries for good at the next merge. | A removed recording is no longer returned for its own excerpts, and after the merge the index is smaller by about its number of entries. |
| In case a change is cut off halfway | Switch from the old set of files to the new in one step, and clear leftovers on opening. | A test stops an addition and a merge at 30 seeded points; each time the index reopens with either all or none of the change, passes its check, and answers the 400 queries correctly for the recordings it holds. |
| With the index able to change safely | Keep a table of recordings in the index: number, title, length and hash count, shown in answers and in a listing. | The listing prints 2,000 rows whose hash counts add up to the entry count, and answers show titles. |
| Where a few hashes turn up everywhere | Find the hashes that occur in a large share of recordings, which cost time and tell little, and leave the commonest out of lookups. | Leaving out the commonest 0.1 percent of hashes cuts entries read per query by a printed share, and the hit rate on the noisy excerpts moves by under 0.5 points. |
| So memory stays small as the library grows | Read blocks from the file as they are needed through a small cache, never the whole index. | During 400 queries on the 14 MB index, heap in use stays under 4 MB and the cache's hit rate is printed. |

### S5 — Second opinions and hostile files (reliability)

**Turn-1 intent:** Before the harder matching work, go looking for faults yourself. Check the index's answers against a completely separate, slow way of matching, feed it sound that is silent, constant or absurdly short, and damage sound files and index files in every way you can think of. Fix what turns up, each with a test that would have caught it, and tell me what you found.

**Fixtures:** A 50-recording library with 500 excerpts for the slow comparison, 40 degenerate sounds generated in memory, 300 damaged sound files and 200 damaged index copies totalling under 6 MB.

**Hidden checks:** The index and the slow matcher agree on recording and offset for all 500 excerpts or each difference is explained, no degenerate sound produces a match or a fault, every damaged file gives a clear message, and the reply lists each fault beside its test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the two matchers set side by side | Write the slow matcher on its own lines: slide the excerpt's peak map along every recording's peak map and count how many peaks line up at each shift, with no hashing at all. | On 500 excerpts the two agree on the recording every time and on the offset within one frame, and each disagreement found along the way is listed with its cause. |
| For sound with nothing to grip | Try silence, a constant level, a single steady tone, full-scale noise, a full-scale square wave and excerpts shorter than one frame. | Silence and constant level give zero peaks and no match, the very short excerpt gives a message, no division by zero occurs anywhere, and the steady tone does not match recordings that merely contain that pitch. |
| Against damaged index files | Flip bytes in blocks, cut files short, remove a file the index expects, and corrupt the table of recordings. | All 200 damaged copies are detected with the file and block named, queries on undamaged blocks still answer, and a check command lists exactly the damaged blocks. |
| Against sound files that lie | Chunk lengths larger than the file, a declared length of billions of samples, a sample rate of zero, an odd number of bytes for 16-bit data. | All 300 damaged sound files give a message naming the field, and the largest allocation made while reading them is bounded by the real file size. |
| While the index changes under load | Run queries from 8 goroutines while recordings are added, removed and merged, with the toolchain's data race checker switched on. | Every answer during the run is correct for a state the index was in at the time, the race checker reports nothing, and no file is deleted while a query still reads it. |

### S6 — Retiring the in-memory fingerprint table (remove)

**Turn-1 intent:** The first way of matching, a table built in memory by fingerprinting the whole library at start-up, is still in the program behind an option, and the threshold tuning, the twin tests and several commands still lean on it. Now that the disk index is checked and safe, take the in-memory table out for good and move everything that used it onto the index.

**Fixtures:** The saved answers for the 400 clean excerpts, the noise and length table, and the twin results, all produced through the in-memory table before the removal.

**Hidden checks:** After the removal the 400 answers, the table and the twin results are identical when produced through the index, the option is gone from the help text, and the source line count printed is lower than before.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Before the table is deleted | Tests build the in-memory table because it is quick. Give the index a way to live in memory behind the same reading interface, so tests stay fast without a second kind of matcher. | The test suite's running time is printed before and after and is no more than half again as long, with every test now going through the index reader. |
| Where tools counted hashes by walking the table | Threshold tuning and the hash layout comparison read their counts straight from the table. Have them scan the index instead. | The false-alarm threshold and the 6-row layout comparison come out with the same numbers as the saved ones. |
| With nothing left that uses it | Delete the table, its option and its tests, and bring the notes on how the program is organised up to date. | A search of the source finds no mention of the removed option, the whole suite passes, and line counts before and after are printed. |
| Since commands used to fall back to building the table | A command run with no index must now say plainly that one has to be built, and building one for a large library must be able to stop and carry on. | A query with no index gives a message and a non-zero exit code, and a 2,000-recording build killed after 900 and resumed gives, after a full merge, the same index checksum as an uninterrupted build. |

### S7 — Excerpts that are noisy, narrow and off-speed (add)

**Turn-1 intent:** What comes off the air is not clean. It may be played a few percent fast or slow, squeezed into a narrow band, levelled, clipped or talked over. Build a bench that applies each of these to excerpts in measured, seeded amounts, and make matching hold up, above all against speed changes of up to 5 percent either way, which the present hashes cannot survive.

**Fixtures:** The 2,000-recording index and 1,000 excerpts of 8 seconds made in memory on a ladder: noise at 10, 5 and 0 decibels, speed from 5 percent slow to 5 percent fast in 1 percent steps, a 300 to 3,000 cycle band, clipping, levelling, and a generated voice-like buzz on top; plus 500 outside excerpts.

**Hidden checks:** A table prints hit rate for every kind and amount of damage before and after the work, speed changes of 3 percent either way reach at least 90 percent after it, and at most 1 of the 500 outside excerpts raises a false alarm.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the hit-rate table exists | Prove each kind of damage does what it says: a speed change by resampling, noise at a stated ratio, a band filter, hard clipping at a stated level. | A 1,000-cycle tone played 4 percent fast measures 1,040 within 1, added noise measures within 0.2 decibels of the ratio asked for, and the band filter cuts tones at 100 and 3,800 cycles by at least 30 decibels. |
| Because a speed change moves pitches and time gaps together | Build hashes that do not care: put pitch on a scale where a speed change is a constant shift, form the hash from differences on that scale and from the ratio of two time gaps among three peaks, and let the vote also estimate the speed. | Hit rate at 5 percent fast and slow is at least 85 percent, and the estimated speed is within 0.5 percent of the truth for at least 90 percent of the matched excerpts. |
| For sound stretched in time with pitch kept | Generate that damage by overlapping and adding short windowed pieces, and match it by looking for votes that fall along a sloping line, whose slope is the tempo, not on one offset. | At tempo changes of 5 percent either way the hit rate is at least 85 percent and the estimated tempo is within 1 percent of the truth. |
| Once a candidate has been found | Verify it: line the excerpt's peaks up against the recording's using the estimated offset and speed, and score the share that coincide. Use that stricter score to decide. | At the same hit rate the false alarms over 2,000 outside excerpts fall, and a table of hit rate against false-alarm rate is printed for both scores. |
| Where a voice or a second recording lies on top | Match excerpts under a voice-like buzz of equal level, and mixtures of two library recordings, reporting both. | Under the buzz the hit rate is at least 80 percent, and in 200 mixtures both recordings are named in at least 70 percent. |
| For narrow-band and clipped sound | Pick peaks band by band so that what survives filtering still gives enough hashes, and keep clipping from flooding the top bands with false peaks. | Hit rate through the 300 to 3,000 cycle band is at least 90 percent, and with hard clipping at half scale at least 85 percent. |
| Given that sturdier hashes cost space and time | Print index bytes per recording and time per query for the old and new hashes at several settings and choose one that keeps the 2,000-recording index under 20 MB. | A table of 5 settings prints index size, query time and hit rate at 3 percent speed change, and the chosen setting's index is under 20 MB in files of under 8 MB each. |

### S8 — Query time and index size at five thousand recordings (optimise)

**Turn-1 intent:** I need to know how this behaves on a bigger library. Build an index of 5,000 recordings in a temporary folder that is deleted when the run ends, and measure seconds of sound fingerprinted per second, the middle and slowest-in-a-hundred query times over 1,000 excerpts, and index bytes per recording. Tell me where the time goes between the transform, peak picking, index reads and voting, speed up the worst, and report before and after with the same answers.

**Fixtures:** A 5,000-recording library fingerprinted from seeds into a temporary folder removed after the run, 1,000 degraded excerpts made in memory, and the saved answers for those excerpts.

**Hidden checks:** A table prints fingerprinting speed, middle and 99th-in-100 query times and bytes per recording before and after with time split by stage, the after figures are better, and all 1,000 answers are identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first measurements | Speed up the transform: tables worked out once, the half-size method for real input, buffers reused between frames. | Seconds of sound analysed per second are printed before and after, higher after, and peak lists for the 12 recordings are identical. |
| If voting is the largest part of a query | Replace per-recording maps of offsets with a sort of the matched pairs and a count of runs, and stop early once one candidate is beyond doubt. | Voting time per query is printed before and after, lower after, and winners, offsets and runner-up lists are unchanged. |
| For the size of the index | Pack entries more tightly: group by hash, then store recording numbers and times as small differences in just the bits they need. | Bytes per entry are printed before and after, lower after, the same entries read back, and query answers are unchanged. |
| Since recordings are fingerprinted independently | Fingerprint on all processor cores with index output that is the same whatever the number of workers. | Builds with 1, 2, 4 and 8 workers give the same merged index checksum, and build time falls from 1 worker to 4. |
| Where most excerpts are easy | Answer in two steps: shortlist from the first 2 seconds, then confirm with the rest only for the shortlist. | Middle query time is printed before and after and is lower, and decisions on all 1,000 excerpts are the same. |

### S9 — Monitoring a long stream with start and end times (add)

**Turn-1 intent:** Here is the real job: a long stream in which library recordings begin and end, get cut short, repeat, cross-fade and sit under talk. Listen through it and write a log of what played: which recording, when it started and stopped in the stream, and which part of the recording it was. Score the log against the truth for hit rate, false alarms and timing error.

**Fixtures:** Four generated 30-minute streams at 8,000 samples a second, built in memory and never written, each with 60 plays of 5 to 40 seconds from the library with mild damage, separated by voice-like buzz and outside music, with a truth log.

**Hidden checks:** At least 95 percent of the plays in the truth logs are found with start and end within 1 second, false entries are at most 1 per hour of stream, and the timing errors are printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After plays are found within a second | Analyse the stream as it goes, in overlapping windows, without redoing spectra already computed and without memory growing with the stream's length. | Heap in use is the same at minute 5 and minute 30 of a stream, and the stream is processed faster than real time by a printed factor. |
| With windows matched one after another | Join window matches of the same recording whose offsets advance in step into one play, and split where the offset jumps because the recording was edited or looped. | A stream in which a recording skips 10 seconds forward halfway through yields two log entries with the right positions in the recording, and an unbroken play yields one. |
| For exact boundaries | Find each play's start and end finely by looking at where agreeing peaks begin and stop, including under a cross-fade into the next play. | The middle boundary error over the four streams is under 0.3 second, and cross-faded neighbours are both logged, with a printed overlap. |
| To score a log against the truth | Pair logged plays with true plays by how much they overlap in time, and report hits, misses, false alarms per hour and the spread of timing errors, across a range of thresholds. | A log scored against itself gives all hits and no false alarms, and a table of hit rate against false alarms per hour for 6 thresholds is printed with the working point marked. |
| When a play is very short | Measure detection against play length for station signatures of 2 to 5 seconds. | A table from 400 short plays prints hit rate at 2, 3, 4 and 5 seconds, rising with length, with false alarms per hour unchanged. |
| Should the library hold two versions of one recording | Report a play that fits both, a full version and a shortened edit, as one play with the alternatives named, not as two. | With 30 such pairs in the library each play of them gives one log entry listing both numbers, and the play count equals the truth. |
| So that monitoring can run unattended | Follow a sound file that is still growing, write each log entry within a bounded delay of the play ending, and save enough state that a restart neither repeats nor loses entries. | A run killed at minute 12 and restarted produces a final log identical to an uninterrupted run, and the longest delay between a play's end and its log entry is printed. |

### S10 — Four layers with narrow joins (refactor)

**Turn-1 intent:** The program has grown sideways. The two kinds of hash are threaded through the peak picker, the matcher reaches into the index's blocks, the stream monitor carries its own slightly different copy of the voting, and the damage bench has its own resampler. I want to be able to try another hash design or another index layout without touching the rest. Tidy it into four layers, signal, fingerprint, index and matcher, each used only through a small interface. No result may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** Reference outputs saved in scratch/ before the work: the hit-rate table for the 1,000 degraded excerpts, the logs for the four streams, and the index checksum for 200 recordings, about 2 MB.

**Hidden checks:** The whole test suite passes, the hit-rate table, the four logs and the index checksum are byte-identical before and after, and the notes describe the four layers and what each offers the next.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the references come out identical | Make one implementation of voting and verification serve both single excerpts and the stream monitor. | Only one voting routine remains in the source, and the 1,000 excerpt answers and four stream logs are unchanged. |
| With one voting routine | Tuning numbers are spread about as constants. Gather them into one settings record with today's values as defaults, printed with every report. | With defaults every reference output is identical, and a changed peak rate shows in the report header and in the printed peaks per second. |
| Now the commands | Generate, fingerprint, query, monitor, damage and score each read options and report errors in their own way. Give them one shared way. | Fifty saved invocations, right and wrong, give the same outputs and exit codes as before, and every command's help follows one layout. |
| To hold the layers apart from now on | Arrange the packages so the matcher cannot see inside the index and the fingerprint layer cannot see the matcher, and show the whole path can be used as a library. | A test fails if the matcher imports the index's internal package, and an example test fingerprints two recordings, indexes them and identifies an excerpt using only the four interfaces. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/new-220/catalog/MORE_50.md)
