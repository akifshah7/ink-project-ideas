# tracker-music-sequencer — Tracker music sequencer

## Persona

Hobby musician who tests on short realistic songs and reports the measured numbers and any errors that came back.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I am a hobby musician and I want to write songs as grids of notes in text files and have them turned into sound files I can play anywhere. I cannot listen while I test, so every result has to be backed by numbers measured from the sound file: pitch, level, length and timing. The hard parts are keeping timing exact to the sample, avoiding clicks when notes start and stop, making pitch slides and other note effects behave the same at any tempo, and mixing many channels without distortion. The product needs a song format, built-in sound sources, a player that writes sound files, note effects, recorded-sound instruments, mixing, filters and echo, song arrangement, a compact binary song file, and reports that prove the render is right.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Song and pattern format** (add) | I want to write a song as text: patterns made of rows, each row holding a note, instrument, volume and effect for each of several channels. Define the format, read a sample song with four channels and 64-row patterns, and print it back in a neat table. | The printed table has 64 rows and four channel columns per pattern, and every cell matches the source file in a test. | A generated sample song text file with four channels and two 64-row patterns holding about 120 notes, 3 instruments, volumes and a few effects. | See S1 | None new |
| 2 | **Oscillators and envelopes** (add) | Give me basic sound sources: sine, square, sawtooth, triangle and noise at any pitch, written to a WAV file. Then read the file back and print the measured pitch and peak level so I can check them. | Reading each file back prints a measured pitch within 1 Hz of 440 for the four pitched waves and a peak level within 1 percent of half scale. | A generated set of five one-second WAV files at 440 Hz, one each for sine, square, sawtooth, triangle and noise, at half of full level. | See S2 | None new |
| 3 | **Pattern playback to a sound file** (add) | Now play a pattern. Turn the rows into sound at the song tempo, mix the channels, and write a WAV file; print the length in samples and the time at which each row starts. | The output prints a sample length equal to 64 rows times the samples per row, and each printed row start time equals the row number times the row length. | A generated one-pattern song of 64 rows on four channels at 125 beats per minute with a note every 4 rows. | See S3 | None new |
| 4 | **Effects per note** (add) | I want the classic note effects: slide pitch up or down, glide to the next note, vibrato, and volume slide. Add them to the effect column and measure pitch and level over time from the output to show each one working. | Measured pitch over time rises or falls for the slide, reaches the target note for the glide and swings at the set rate for vibrato, and measured level drops steadily for the volume slide. | A generated test song with four short patterns, one each for pitch slide, glide, vibrato and volume slide, each on a single held note. | See S4 | None new |
| 5 | **Sampled instruments** (add) | Let me use recorded sounds as instruments. Load a WAV file as a sample, play it back at different pitches by changing its speed, and make a few sample files yourself to test with, such as a drum hit and a plucked note. | The plucked sample played one octave up measures 440 Hz within 1 Hz and lasts half as long, and the drum hit's length and peak read back as generated. | Three generated sample WAV files: a 0.2 second drum hit, a 0.5 second plucked note at 220 Hz and a one-second steady tone. | See S5 | None new |
| 6 | **Mixing and panning** (add) | I want a proper stereo mix. Give each channel a level and a left-right position, mix to two-channel output, and print the peak and average level of each side. | The output file has two channels, and the printed peak and average for each side match the values worked out from the levels and positions within 2 percent. | A generated four-channel song with one steady tone per channel at levels 1.0, 0.7, 0.5 and 0.3 and positions hard left, half left, centre and hard right. | See S6 | None new |
| 7 | **Filters and delay** (add) | Add tone shaping. I want a low-pass and a high-pass filter with a cutoff and a resonance setting on each channel, and proof from a noise test that the cutoff sits where I asked. | The measured level of filtered noise is 3 decibels down within 10 percent of each asked cutoff frequency, below it for high-pass and above it for low-pass. | A generated five-second white-noise WAV file to run through each filter, with cutoff settings of 500, 2000 and 8000 Hz. | See S7 | None new |
| 8 | **Song arrangement** (add) | Help me put a full song together. I want an order list with named sections like intro, verse and chorus, each a run of patterns, with repeats, and a command that prints the whole plan with start times. | The printed plan lists every section with its patterns, repeat count and start time, and the last end time equals the rendered file length. | A generated song with 8 patterns and an order list of 5 named sections, intro, verse, chorus, verse and outro, with two repeats. | See S8 | None new |
| 9 | **Module import and export** (add) | I need a compact binary song file that holds everything in one piece: patterns, order, instruments and the sample sounds. Design it, write a song out, read it back, and prove the render from both is identical. | The song read back from the binary file renders to a WAV file identical byte for byte to the render from the text song. | A generated song with 6 patterns, 4 instruments and 2 embedded samples, saved in both the text form and the new binary form. | See S9 | None new |
| 10 | **Render checks and loudness reports** (add) | Since I check everything by numbers, give me a report for a rendered song: length, peak, average loudness over time, silence at start and end, and any clipping, written to a text file. | The text report for the third song shows the right length, 0.5 seconds of silence at start and end, and a clipping count of 20, with a loudness figure per second. | Three generated sample songs rendered to WAV: a quiet one, a normal one, and one with 0.5 seconds of silence at each end and 20 clipped samples. | See S10 | None new |

## Session plans

### S1 — Song and pattern format (add)

**Turn-1 intent:** I want to write a song as text: patterns made of rows, each row holding a note, instrument, volume and effect for each of several channels. Define the format, read a sample song with four channels and 64-row patterns, and print it back in a neat table.

**Fixtures:** A generated sample song text file with four channels and two 64-row patterns holding about 120 notes, 3 instruments, volumes and a few effects.

**Hidden checks:** The printed table has 64 rows and four channel columns per pattern, and every cell matches the source file in a test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Reject bad input with the line and column: unknown note names, instrument numbers that do not exist, too many channels in a row. | Three planted faults, an unknown note name, instrument 99 and a row with 5 channels, each give an error with the right line and column. |
| If the printed song differs from the file read | Make reading and writing exact so a song saved and read again is identical, and add a check for it. | A check saves the song and reads it again, and the two files are identical byte for byte. |
| Once errors are clear | Add song settings at the top of the file: tempo, rows per beat, number of channels, and a list of instrument definitions. | The output prints the tempo, rows per beat, channel count and 3 instrument definitions exactly as written at the top of the file. |
| Once settings read correctly | Add commands to edit a song from the command line: set a cell, copy a block of rows, shift a block up or down by a number of semitones, and save. | After setting one cell, copying 16 rows and shifting a block up 3 semitones, the saved file shows exactly those cells changed and each shifted note 3 semitones higher. |
| If a song with 200 patterns and 16 channels is slow to load | Speed up loading and print the time and memory used. | For a generated 200-pattern, 16-channel song the output prints load time and memory before and after, with the later time lower. |
| Once big songs load quickly | Add a summary command that prints the notes used on each channel, the lowest and highest pitch, and which patterns are never used. | The summary prints the notes used and lowest and highest pitch per channel, and names the 2 planted patterns that the order list never uses. |

### S2 — Oscillators and envelopes (add)

**Turn-1 intent:** Give me basic sound sources: sine, square, sawtooth, triangle and noise at any pitch, written to a WAV file. Then read the file back and print the measured pitch and peak level so I can check them.

**Fixtures:** A generated set of five one-second WAV files at 440 Hz, one each for sine, square, sawtooth, triangle and noise, at half of full level.

**Hidden checks:** Reading each file back prints a measured pitch within 1 Hz of 440 for the four pitched waves and a peak level within 1 percent of half scale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a loudness shape for each note with attack, decay, sustain and release times, and print the measured level at several moments. | The measured level at 5 moments in a note matches the attack, decay, sustain and release settings within 5 percent. |
| If the measured pitch is off by more than a small fraction of a semitone | Find the cause, fix it, and show a table of asked and measured pitch across seven octaves. | A table of asked and measured pitch across seven octaves shows every row within 0.05 of a semitone. |
| Once loudness shapes work | Make note starts and stops free of clicks, and measure the largest jump between neighbouring samples to prove it. | The largest jump between neighbouring samples at note start and stop is printed and is below a stated small fraction of full scale. |
| Once clicks are gone | Add a pulse wave with adjustable width and a slow wobble of pitch with rate and depth, and measure the wobble from the file. | The measured share of time the pulse wave sits high matches the set width within 2 percent, and the measured wobble rate and depth match the settings within 5 percent. |
| If high notes on the square or sawtooth contain false low tones | Reduce them, and print the strength of the worst false tone before and after. | The strength of the worst false low tone on a 5 kHz square wave is printed before and after, and the after figure is at least 20 decibels lower. |
| Once false tones are reduced | Let an instrument stack two or three sources with separate tuning and level, and save instruments in the song file. | A two-source instrument tuned 7 semitones apart shows two measured peaks at the expected frequencies and levels, and the instrument reads back from the song file unchanged. |

### S3 — Pattern playback to a sound file (add)

**Turn-1 intent:** Now play a pattern. Turn the rows into sound at the song tempo, mix the channels, and write a WAV file; print the length in samples and the time at which each row starts.

**Fixtures:** A generated one-pattern song of 64 rows on four channels at 125 beats per minute with a note every 4 rows.

**Hidden checks:** The output prints a sample length equal to 64 rows times the samples per row, and each printed row start time equals the row number times the row length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make a new note on a channel cut the old one cleanly, and add a note-off mark that starts the release. | When a second note cuts the first on one channel the first note's pitch is absent after the cut point, and the level after a note-off mark falls along the release time. |
| If the file length is off by even one sample from what the tempo says | Fix the timing so rows start on exact sample positions with no drift over ten minutes. | The file length equals the tempo's sample count exactly, and a ten-minute render shows the last row start within 0 samples of the computed position. |
| Once timing is exact | Play a whole song by following its order list of patterns, and print a timeline of pattern starts. | For a 6-entry order list the printed timeline has 6 pattern starts, each equal to the sum of the pattern lengths before it. |
| Once whole songs play | Add a volume column, with levels from silent to full, and a tempo-change command inside patterns. | Measured peak levels for volume column values of 0, half and full are silent, half and full within 2 percent, and row start times after the tempo change use the new row length. |
| If a five-minute song with 16 channels takes more than a few seconds to render | Speed it up and print the render time compared with the song length. | The output prints the render time and the song length for a five-minute 16-channel song, with the render time a small fraction of the song length. |
| Once rendering is fast | Add rendering of just a row range or a single channel on its own, and check that the single-channel files add up to the full mix. | The sum of the four single-channel files equals the full mix sample for sample, and a row-range render has exactly that range's sample count. |

### S4 — Effects per note (add)

**Turn-1 intent:** I want the classic note effects: slide pitch up or down, glide to the next note, vibrato, and volume slide. Add them to the effect column and measure pitch and level over time from the output to show each one working.

**Fixtures:** A generated test song with four short patterns, one each for pitch slide, glide, vibrato and volume slide, each on a single held note.

**Hidden checks:** Measured pitch over time rises or falls for the slide, reaches the target note for the glide and swings at the set rate for vibrato, and measured level drops steadily for the volume slide.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a fast chord effect that cycles through three notes within a row, and a retrigger effect that restarts the note several times in a row. | Pitch measured in thirds of a row shows the three chord notes in turn, and the count of level onsets within a retrigger row equals the set number. |
| If slides change speed when the tempo changes | Decide and state the rule, make it consistent, and add a check at three tempos. | A check at three tempos shows the total pitch change per row matches the stated rule at each tempo. |
| Once the chord and retrigger effects work | Add note delay and note cut by a fraction of a row, and a tremolo effect on volume. | The measured note onset sits at the set fraction of the row within 1 millisecond, the cut point likewise, and the measured tremolo rate matches the setting. |
| Once delays and cuts work | Add pattern flow commands: jump to a position, break to the next pattern at a given row, and repeat a section a number of times. | The printed play order of rows for a song with a jump, a break and a 3-times repeat matches the hand-worked order. |
| If a song with a jump loops forever | Detect it, stop after one full pass, and report where the loop is. | A song with a backward jump ends after one pass, and the output names the pattern and row where the loop was found. |
| Once loops are detected | Let an effect remember its last value when given as zero, and print a table of every effect with its meaning and range. | A slide given as zero after a slide of 4 produces the same pitch change per row as 4, and the printed table lists every effect with meaning and range. |

### S5 — Sampled instruments (add)

**Turn-1 intent:** Let me use recorded sounds as instruments. Load a WAV file as a sample, play it back at different pitches by changing its speed, and make a few sample files yourself to test with, such as a drum hit and a plucked note.

**Fixtures:** Three generated sample WAV files: a 0.2 second drum hit, a 0.5 second plucked note at 220 Hz and a one-second steady tone.

**Hidden checks:** The plucked sample played one octave up measures 440 Hz within 1 Hz and lasts half as long, and the drum hit's length and peak read back as generated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add looping of a section of the sample so a note can be held, with forward and back-and-forth loops. | A 3-second held note from a 0.5 second sample keeps a steady measured level to the end, for both forward and back-and-forth loops. |
| If pitched-up samples sound rough or measure with false tones | Improve how in-between values are worked out, and print the measured unwanted content for two methods. | The output prints the unwanted content level for two in-between-value methods on a sample pitched up 7 semitones, with the better method lower. |
| Once loops work | Read sample files in several forms: 8 and 16 bit, one or two channels, any sample rate; and explain clearly when a file is not usable. | Generated 8 and 16 bit, one and two channel files at 3 sample rates all load and play at the right measured pitch, and a file with a broken header gives a clear reason. |
| Once more file forms load | Add a base note and fine tuning per sample, and a start-offset effect that begins playback partway through. | A sample with base note set one octave down measures twice the pitch, fine tuning shifts it by the set fraction, and a start offset shortens the output by that many samples. |
| If a loop clicks at its join | Find better loop points nearby or blend across the join, and report the jump size before and after. | The output prints the jump size at the loop join before and after, and the after figure is under one tenth of the before figure. |
| Once loops are smooth | Let one instrument use different samples for different note ranges, such as a drum kit spread over the keys. | A drum kit instrument with 4 samples over 4 note ranges plays the sample whose length and measured content match each range. |

### S6 — Mixing and panning (add)

**Turn-1 intent:** I want a proper stereo mix. Give each channel a level and a left-right position, mix to two-channel output, and print the peak and average level of each side.

**Fixtures:** A generated four-channel song with one steady tone per channel at levels 1.0, 0.7, 0.5 and 0.3 and positions hard left, half left, centre and hard right.

**Hidden checks:** The output file has two channels, and the printed peak and average for each side match the values worked out from the levels and positions within 2 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a pan effect in the pattern and a pan setting per instrument, with a stated rule for which wins. | A note with a pan effect measures the left-right level ratio of the effect, not the instrument setting, matching the stated rule. |
| If the mix goes over full scale | Report where and by how much, and add a gentle limiter at the end as an option. | A song made to exceed full scale prints the sample position and amount over, and with the limiter on the peak reads at or below full scale. |
| Once panning works everywhere | Add mute and solo for channels from the command line, and a master volume. | With one channel muted its tone is absent from the measured output, solo leaves only that channel's tone, and master volume at half halves the peak. |
| Once mute and solo work | Add groups: send several channels to a group with its own level, and print level meters per channel and per group for the whole song. | The meter table has one row per channel and per group, and halving a group's level halves the measured level of its member tones only. |
| If a sound moved to the centre measures louder or quieter than at the sides | Use a pan rule that keeps the power the same and show the numbers. | The measured power of one tone at left, centre and right differs by less than 0.1 decibel. |
| Once the pan rule is right | Add output at different sample rates and bit depths, with light noise added when reducing bit depth, and check the files read back. | Output files at 3 sample rates and 2 bit depths read back with the right header values, and the 8-bit file's noise level sits near the expected light-noise amount. |

### S7 — Filters and delay (add)

**Turn-1 intent:** Add tone shaping. I want a low-pass and a high-pass filter with a cutoff and a resonance setting on each channel, and proof from a noise test that the cutoff sits where I asked.

**Fixtures:** A generated five-second white-noise WAV file to run through each filter, with cutoff settings of 500, 2000 and 8000 Hz.

**Hidden checks:** The measured level of filtered noise is 3 decibels down within 10 percent of each asked cutoff frequency, below it for high-pass and above it for low-pass.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let the cutoff be moved by a pattern effect and by a loudness-style shape per note, and measure the sweep. | The measured cutoff at 8 points across a sweep follows the effect values and the per-note shape within 10 percent. |
| If the filter blows up or goes silent at extreme settings | Keep it stable across the full range and add a check that tries the extremes. | A check runs the lowest and highest cutoff with zero and full resonance, and every output sample is finite, below full scale and not all zero. |
| Once filter sweeps work | Add an echo with delay time tied to the tempo, feedback amount and mix level, and measure the time and level of the first few repeats. | The first 4 repeats of a click are measured at multiples of the tempo-tied delay within 1 sample, each lower by the feedback amount. |
| Once the echo measures right | Add a simple room effect built from several echoes, and a send level per channel into it. | The room effect's measured tail holds several distinct echo times and decays, and a channel with send level zero adds nothing to it. |
| If echo tails are cut off at the end of the song | Keep rendering until the tail falls below a quiet level, and report the extra time added. | The output reports the extra time added, and the last 100 samples of the file are below the stated quiet level. |
| Once tails are kept | Add a chorus effect and a distortion effect, each with measured before and after numbers. | The chorus output shows measured side tones around a steady tone that the dry signal lacks, and the distortion output shows printed overtone levels above the before figures. |

### S8 — Song arrangement (add)

**Turn-1 intent:** Help me put a full song together. I want an order list with named sections like intro, verse and chorus, each a run of patterns, with repeats, and a command that prints the whole plan with start times.

**Fixtures:** A generated song with 8 patterns and an order list of 5 named sections, intro, verse, chorus, verse and outro, with two repeats.

**Hidden checks:** The printed plan lists every section with its patterns, repeat count and start time, and the last end time equals the rendered file length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add commands to insert, remove, copy and move sections, and to make a changed copy of a pattern while leaving the first one alone. | After insert, remove, copy and move commands the printed plan shows the new order, and the first pattern's cells are unchanged after its copy is edited. |
| If a section refers to a pattern that does not exist | Say which and where, and list all such problems together. | A song with 3 sections pointing at missing patterns prints all 3 problems together with section name and position. |
| Once sections can be edited | Let patterns have different lengths and let a section shift all its notes up or down by a number of semitones. | A 48-row pattern shortens the printed start times after it, and a section shifted up 5 semitones measures every note 5 semitones higher. |
| Once shifted sections play | Add a fade-in and fade-out over a chosen range, and a tempo that changes gradually across a section. | Measured level rises from silent over the fade-in range and falls to silent by the end of the fade-out, and row lengths in the gradual-tempo section change step by step between the two tempos. |
| If two patterns are the same or nearly the same | Report them so I can merge, with a count of differing cells. | Two planted pairs, one identical and one differing in 3 cells, are reported with differing-cell counts of 0 and 3. |
| Once duplicates are reported | Add a generator that fills a pattern with a drum beat or bass line from a short rule, so I can make a 3-minute sample song quickly. | A generated 3-minute song has drum and bass notes on the rows the rule names, and the rendered length is 180 seconds within one row. |

### S9 — Module import and export (add)

**Turn-1 intent:** I need a compact binary song file that holds everything in one piece: patterns, order, instruments and the sample sounds. Design it, write a song out, read it back, and prove the render from both is identical.

**Fixtures:** A generated song with 6 patterns, 4 instruments and 2 embedded samples, saved in both the text form and the new binary form.

**Hidden checks:** The song read back from the binary file renders to a WAV file identical byte for byte to the render from the text song.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Pack the patterns so that empty cells take almost no space, and print the sizes before and after. | The output prints file sizes before and after packing, with the packed pattern data well under half the size for a mostly empty song. |
| If a damaged or cut-short file crashes the loader | Check every length and offset, and report what is wrong and where instead. | A check loads 50 files, each cut short or with one damaged length, and every one returns an error naming the field and offset with no crash. |
| Once packing works | Add a version number and make the loader read an older version of the format that you also define. | A file written in the older version loads and renders the same as the new version, and the printed header shows each version number. |
| Once old versions load | Export the song as a plain note-event list in text, with time, channel, pitch and length, and import that list back into patterns. | The exported event list has one line per note with time, channel, pitch and length, and importing it gives patterns equal to the originals. |
| If importing a note list puts notes on the wrong rows | Snap to the nearest row with a stated rule and report how many notes were moved and by how much. | Importing a list with 12 notes nudged off the grid reports 12 notes moved with the amount for each, and every note lands on the row the stated rule gives. |
| Once the note list goes both ways | Add an option to store samples at lower bit depth or squeezed without loss, and print the file size and the measured difference in sound. | The output prints file size and measured sound difference for each storage option, with exactly zero difference for the lossless option. |

### S10 — Render checks and loudness reports (add)

**Turn-1 intent:** Since I check everything by numbers, give me a report for a rendered song: length, peak, average loudness over time, silence at start and end, and any clipping, written to a text file.

**Fixtures:** Three generated sample songs rendered to WAV: a quiet one, a normal one, and one with 0.5 seconds of silence at each end and 20 clipped samples.

**Hidden checks:** The text report for the third song shows the right length, 0.5 seconds of silence at start and end, and a clipping count of 20, with a loudness figure per second.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a pitch check: for every note in the song, measure the pitch in the render and list any that are off. | The pitch check lists every note with asked and measured pitch, and flags the 2 notes planted a quarter-tone off. |
| If the report takes longer than the render | Speed up the measurements and print the times. | The output prints render time and report time, and the report time is the smaller of the two. |
| Once the pitch check works | Add a loudness target: scale the song to a chosen average loudness without going over peak, and report the gain used. | After scaling the measured average loudness is within 0.1 decibel of the target, the peak stays under full scale, and the gain used is printed. |
| Once the loudness target is met | Keep approved renders of the sample songs and compare new renders against them, with the first differing sample and the largest difference. | Comparing an unchanged render reports no difference, and a render with one changed sample reports that sample's position and the difference size. |
| If two renders of the same song differ | Find the source of the change and make output repeatable bit for bit. | A check renders each sample song twice and the files are identical byte for byte. |
| Once renders are repeatable | Write a full summary across all sample songs: every check, pass or fail, with timings, in one text table. | The summary table has one row per song and check with pass or fail and a time, and its totals match the number of checks run. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
