# tracker-music-sequencer — Tracker music sequencer

## Persona

Hobby musician who tests on short realistic songs and reports the measured numbers and any errors that came back.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder holds a CMake project for one C executable, gridsong, with a CTest smoke test. The smoke check prints the project name and the number of samples in one row at 125 beats per minute, four rows per beat and 44100 samples per second, which must come out as 5292. Use only the C standard library, with no network access. Generated songs, sample sounds and rendered WAV files go in scratch/, which is not kept in the repository.

## Product thinking

I am a hobby musician and I want to write songs as grids of notes in text files and have them turned into sound files I can play anywhere. I cannot listen while I test, so every result has to be backed by numbers measured from the sound file: pitch, level, length and timing. The hard parts are keeping timing exact to the sample, avoiding clicks when notes start and stop, making pitch slides and other note effects behave the same at any tempo, and mixing many channels without distortion. The product needs a song format, built-in sound sources, a player that writes sound files, note effects, recorded-sound instruments, mixing, filters and echo, song arrangement, a compact binary song file, and reports that prove the render is right.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Song and pattern format** (add) | Let's write a tracker music sequencer in C called gridsong that takes songs written as grids of notes in text files and turns them into sound files. First, I want to write a song as text: patterns made of rows, each row holding a note, instrument, volume and effect for each of several channels. Define the format, read a sample song with four channels and 64-row patterns, and print it back in a neat table. | The printed table has 64 rows and four channel columns per pattern, and every cell matches the source file in a test. | A generated sample song text file with four channels and two 64-row patterns holding about 120 notes, 3 instruments, volumes and a few effects. | See S1 | None new |
| 2 | **Oscillators and envelopes** (add) | Give me basic sound sources: sine, square, sawtooth, triangle and noise at any pitch, written to a WAV file. Then read the file back and print the measured pitch and peak level so I can check them. | Reading each file back prints a measured pitch within 1 Hz of 440 for the four pitched waves and a peak level within 1 percent of half scale. | A generated set of five one-second WAV files at 440 Hz, one each for sine, square, sawtooth, triangle and noise, at half of full level. | See S2 | None new |
| 3 | **Pattern and song playback to a sound file** (add) | Now play a pattern. Turn the rows into sound at the song tempo, mix the channels, and write a WAV file; print the length in samples and the time at which each row starts. | The output prints a sample length equal to 64 rows times the samples per row, and each printed row start time equals the row number times the row length. | A generated one-pattern song of 64 rows on four channels at 125 beats per minute with a note every 4 rows. Plus a generated song with 8 patterns and an order list of 5 named sections, intro, verse, chorus, verse and outro, with two repeats. | See S3 | None new |
| 4 | **Speed pass on loading and rendering** (optimise) | Before I add more to the player, find out how fast it is. Generate a five-minute song with 16 channels and 200 patterns, time loading and rendering separately, and tell me where the time goes: reading the text, working out the wave values, the loudness shapes, mixing or writing the file. Speed up the worst parts and report before and after times, with the rendered file byte for byte the same. | The output shows time by part before and after for loading and for rendering, the render time after is lower and a small fraction of the song length, and the WAV files rendered before and after are identical byte for byte. | A generated five-minute, 16-channel, 200-pattern song built from a fixed seed in scratch/, plus the short songs from the earlier sessions to confirm that nothing else changed. | See S4 | None new |
| 5 | **Effects per note** (add) | I want the classic note effects: slide pitch up or down, glide to the next note, vibrato, and volume slide. Add them to the effect column and measure pitch and level over time from the output to show each one working. | Measured pitch over time rises or falls for the slide, reaches the target note for the glide and swings at the set rate for vibrato, and measured level drops steadily for the volume slide. | A generated test song with four short patterns, one each for pitch slide, glide, vibrato and volume slide, each on a single held note. | See S5 | None new |
| 6 | **Sampled instruments** (add) | Let me use recorded sounds as instruments. Load a WAV file as a sample, play it back at different pitches by changing its speed, and make a few sample files yourself to test with, such as a drum hit and a plucked note. | The plucked sample played one octave up measures 440 Hz within 1 Hz and lasts half as long, and the drum hit's length and peak read back as generated. | Three generated sample WAV files: a 0.2 second drum hit, a 0.5 second plucked note at 220 Hz and a one-second steady tone. | See S6 | None new |
| 7 | **Tidy-up of the player before mixing and tone shaping** (refactor) | The player has grown into one long routine that reads the row, works out the effects, makes the sound for oscillators and for samples, and adds it all into the output in the same loop. Next I want stereo mixing, filters and echo on each channel, and there is no clean place to put them. Split it so each channel is a voice that produces its own run of sound, a sound source is one kind of thing whether it is an oscillator or a sample, and the mix is a separate last step. Nothing may change in the output: render the sample songs first and keep the files, then show the whole test suite passes and the same songs render byte for byte identical. Bring the notes on how the program is organised up to date. | The whole test suite passes, all 12 songs render byte-identical to the files saved before, and the notes on how the program is organised describe voices, sound sources and the mix step as separate parts. | The 12 sample songs from the earlier sessions, covering oscillators, effects, sampled instruments and order lists, rendered to WAV and saved in scratch/ before the tidy-up starts. | See S7 | None new |
| 8 | **Mixing, filters and echo** (add) | I want a proper stereo mix and some tone shaping. Give each channel a level and a left-right position, mix to two-channel output, and print the peak and average level of each side. Then add a low-pass and a high-pass filter with a cutoff and a resonance setting on each channel, with proof from a noise test that the cutoff sits where I asked. | The output file has two channels, and the printed peak and average for each side match the values worked out from the levels and positions within 2 percent. The measured level of filtered noise is 3 decibels down within 10 percent of each asked cutoff frequency, below it for high-pass and above it for low-pass. | A generated four-channel song with one steady tone per channel at levels 1.0, 0.7, 0.5 and 0.3 and positions hard left, half left, centre and hard right. Plus a generated five-second white-noise WAV file to run through each filter, with cutoff settings of 500, 2000 and 8000 Hz. | See S8 | None new |
| 9 | **Compact song file and render reports** (add) | I need a compact binary song file that holds everything in one piece: patterns, order, instruments and the sample sounds. Design it, write a song out, read it back, and prove the render from both is identical. Then, since I check everything by numbers, give me a report for any rendered song: length, peak, average loudness over time, silence at start and end, and any clipping, written to a text file. | The song read back from the binary file renders to a WAV file identical byte for byte to the render from the text song. The text report for the third sample song shows the right length, 0.5 seconds of silence at start and end, and a clipping count of 20, with a loudness figure per second. | A generated song with 6 patterns, 4 instruments and 2 embedded samples, saved in both the text form and the new binary form. Plus three generated sample songs rendered to WAV: a quiet one, a normal one, and one with 0.5 seconds of silence at each end and 20 clipped samples. | See S9 | None new |
| 10 | **Hardening round across the whole program** (reliability) | To finish, go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with files that come from outside: every way a song text file, a WAV sample or a binary song file can be cut short, damaged, or carry lengths and offsets that are not true. Each must give a clear message saying what is wrong and where, never a crash and never a quietly wrong render. Tell me what you found. | Every broken input returns a message naming the field or line and the offset with no crash, the output lists each fault found next to its new test, and the sample songs still render byte-identical to their approved renders. | A generated folder in scratch/ of at least 150 broken inputs: 50 binary song files each cut short or with one damaged length, and 50 song text files and 50 WAV samples each broken in one named way, with the kind of message expected for each. | See S10 | None new |

## Session plans

### S1 — Song and pattern format (add)

**Turn-1 intent:** Let's write a tracker music sequencer in C called gridsong that takes songs written as grids of notes in text files and turns them into sound files. First, I want to write a song as text: patterns made of rows, each row holding a note, instrument, volume and effect for each of several channels. Define the format, read a sample song with four channels and 64-row patterns, and print it back in a neat table.

**Fixtures:** A generated sample song text file with four channels and two 64-row patterns holding about 120 notes, 3 instruments, volumes and a few effects.

**Hidden checks:** The printed table has 64 rows and four channel columns per pattern, and every cell matches the source file in a test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Reject bad input with the line and column: unknown note names, instrument numbers that do not exist, too many channels in a row. | Three planted faults, an unknown note name, instrument 99 and a row with 5 channels, each give an error with the right line and column. |
| Where the printed song differs from the file read | Make reading and writing exact so a song saved and read again is identical, and add a check for it. | A check saves the song and reads it again, and the two files are identical byte for byte. |
| With errors reported clearly | Add song settings at the top of the file: tempo, rows per beat, number of channels, and a list of instrument definitions. | The output prints the tempo, rows per beat, channel count and 3 instrument definitions exactly as written at the top of the file. |
| Now that settings read correctly | Add commands to edit a song from the command line: set a cell, copy a block of rows, shift a block up or down by a number of semitones, and save. | After setting one cell, copying 16 rows and shifting a block up 3 semitones, the saved file shows exactly those cells changed and each shifted note 3 semitones higher. |
| Should a song with 200 patterns and 16 channels be slow to load | Speed up loading and print the time and memory used. | For a generated 200-pattern, 16-channel song the output prints load time and memory before and after, with the later time lower. |
| As soon as big songs load quickly | Add a summary command that prints the notes used on each channel, the lowest and highest pitch, and which patterns are never used. | The summary prints the notes used and lowest and highest pitch per channel, and names the 2 planted patterns that the order list never uses. |

### S2 — Oscillators and envelopes (add)

**Turn-1 intent:** Give me basic sound sources: sine, square, sawtooth, triangle and noise at any pitch, written to a WAV file. Then read the file back and print the measured pitch and peak level so I can check them.

**Fixtures:** A generated set of five one-second WAV files at 440 Hz, one each for sine, square, sawtooth, triangle and noise, at half of full level.

**Hidden checks:** Reading each file back prints a measured pitch within 1 Hz of 440 for the four pitched waves and a peak level within 1 percent of half scale.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Add a loudness shape for each note with attack, decay, sustain and release times, and print the measured level at several moments. | The measured level at 5 moments in a note matches the attack, decay, sustain and release settings within 5 percent. |
| Whenever the measured pitch is off by more than a small fraction of a semitone | Find the cause, fix it, and show a table of asked and measured pitch across seven octaves. | A table of asked and measured pitch across seven octaves shows every row within 0.05 of a semitone. |
| With loudness shapes working | Make note starts and stops free of clicks, and measure the largest jump between neighbouring samples to prove it. | The largest jump between neighbouring samples at note start and stop is printed and is below a stated small fraction of full scale. |
| Having got rid of the clicks | Add a pulse wave with adjustable width and a slow wobble of pitch with rate and depth, and measure the wobble from the file. | The measured share of time the pulse wave sits high matches the set width within 2 percent, and the measured wobble rate and depth match the settings within 5 percent. |
| In case high notes on the square or sawtooth contain false low tones | Reduce them, and print the strength of the worst false tone before and after. | The strength of the worst false low tone on a 5 kHz square wave is printed before and after, and the after figure is at least 20 decibels lower. |
| Next, with false tones reduced | Let an instrument stack two or three sources with separate tuning and level, and save instruments in the song file. | A two-source instrument tuned 7 semitones apart shows two measured peaks at the expected frequencies and levels, and the instrument reads back from the song file unchanged. |

### S3 — Pattern and song playback to a sound file (add)

**Turn-1 intent:** Now play a pattern. Turn the rows into sound at the song tempo, mix the channels, and write a WAV file; print the length in samples and the time at which each row starts.

**Fixtures:** A generated one-pattern song of 64 rows on four channels at 125 beats per minute with a note every 4 rows. Plus a generated song with 8 patterns and an order list of 5 named sections, intro, verse, chorus, verse and outro, with two repeats.

**Hidden checks:** The output prints a sample length equal to 64 rows times the samples per row, and each printed row start time equals the row number times the row length.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Make a new note on a channel cut the old one cleanly, and add a note-off mark that starts the release. | When a second note cuts the first on one channel the first note's pitch is absent after the cut point, and the level after a note-off mark falls along the release time. |
| When the file length is off by even one sample from what the tempo says | Fix the timing so rows start on exact sample positions with no drift over ten minutes. | The file length equals the tempo's sample count exactly, and a ten-minute render shows the last row start within 0 samples of the computed position. |
| Now that timing is exact | Play a whole song by following its order list of patterns, and print a timeline of pattern starts. | For a 6-entry order list the printed timeline has 6 pattern starts, each equal to the sum of the pattern lengths before it. |
| With whole songs playing | Help me put a full song together. Let the order list hold named sections like intro, verse and chorus, each a run of patterns with repeats, and add a command that prints the whole plan with start times. If a section refers to a pattern that does not exist, list all such problems together. | The printed plan lists every section with its patterns, repeat count and start time, the last end time equals the rendered file length, and a song with 3 sections pointing at missing patterns prints all 3 problems with section name and position. |
| Once the plan prints correctly | Add a volume column, with levels from silent to full, and a tempo-change command inside patterns. | Measured peak levels for volume column values of 0, half and full are silent, half and full within 2 percent, and row start times after the tempo change use the new row length. |
| Following a correct volume column | Add rendering of just a row range or a single channel on its own, and check that the single-channel files add up to the full mix. | The sum of the four single-channel files equals the full mix sample for sample, and a row-range render has exactly that range's sample count. |

### S4 — Speed pass on loading and rendering (optimise)

**Turn-1 intent:** Before I add more to the player, find out how fast it is. Generate a five-minute song with 16 channels and 200 patterns, time loading and rendering separately, and tell me where the time goes: reading the text, working out the wave values, the loudness shapes, mixing or writing the file. Speed up the worst parts and report before and after times, with the rendered file byte for byte the same.

**Fixtures:** A generated five-minute, 16-channel, 200-pattern song built from a fixed seed in scratch/, plus the short songs from the earlier sessions to confirm that nothing else changed.

**Hidden checks:** The output shows time by part before and after for loading and for rendering, the render time after is lower and a small fraction of the song length, and the WAV files rendered before and after are identical byte for byte.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the worst part is faster | Look at the sound sources next. Time 16 channels each of sine, square, sawtooth, pulse and noise for one minute, say which wave costs the most per second of sound and why, and make it cheaper without changing a single sample. | The output prints the cost per second of sound for each wave before and after, the dearest one is faster after, and each one-minute file is byte-identical to the one from before. |
| Next, for memory | Measure the peak memory used to render a one-hour song. If the whole song is held in memory before writing, render and write it in blocks instead, and report the peak before and after. | The output prints peak memory before and after for a one-hour render, the figure after no longer grows with song length, and the first five minutes are byte-identical to the five-minute render. |
| Should loading still take a noticeable share of the whole run | Speed up reading the song text, and print load time and memory before and after for the 200-pattern song. | The output prints load time and memory before and after for the 200-pattern, 16-channel song with the later time lower, and the song printed back is identical to the source file. |
| With rendering quick | Time the measuring side: reading a five-minute file back and working out pitch and level for every note. Say where that time goes and speed it up, with the same numbers printed. | The output prints the measuring time before and after for a five-minute file, the time after is lower, and the printed pitch and level tables are identical. |
| Where single-channel renders repeat the same work 16 times | Write all the single-channel files in one pass over the song instead of one pass each, and show the time for both ways. | The output prints the time for 16 single-channel files before and after, and the sum of the 16 files still equals the full mix sample for sample. |
| Provided every file still matches | Add a timing command that prints these figures for any song, and save today's figures to a file so later work can be compared against them. | The timing command prints load, render and measuring times with a time-by-part breakdown, and a test reads the saved figures file back. |

### S5 — Effects per note (add)

**Turn-1 intent:** I want the classic note effects: slide pitch up or down, glide to the next note, vibrato, and volume slide. Add them to the effect column and measure pitch and level over time from the output to show each one working.

**Fixtures:** A generated test song with four short patterns, one each for pitch slide, glide, vibrato and volume slide, each on a single held note.

**Hidden checks:** Measured pitch over time rises or falls for the slide, reaches the target note for the glide and swings at the set rate for vibrato, and measured level drops steadily for the volume slide.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a clean first run | Add a fast chord effect that cycles through three notes within a row, and a retrigger effect that restarts the note several times in a row. | Pitch measured in thirds of a row shows the three chord notes in turn, and the count of level onsets within a retrigger row equals the set number. |
| Where slides change speed when the tempo changes | Decide and state the rule, make it consistent, and add a check at three tempos. | A check at three tempos shows the total pitch change per row matches the stated rule at each tempo. |
| With the chord and retrigger effects working | Add note delay and note cut by a fraction of a row, and a tremolo effect on volume. | The measured note onset sits at the set fraction of the row within 1 millisecond, the cut point likewise, and the measured tremolo rate matches the setting. |
| As soon as delays and cuts work | Add pattern flow commands: jump to a position, break to the next pattern at a given row, and repeat a section a number of times. | The printed play order of rows for a song with a jump, a break and a 3-times repeat matches the hand-worked order. |
| Whenever a song with a jump would loop forever | Detect it, stop after one full pass, and report where the loop is. | A song with a backward jump ends after one pass, and the output names the pattern and row where the loop was found. |
| Having seen loops detected | Let an effect remember its last value when given as zero, and print a table of every effect with its meaning and range. | A slide given as zero after a slide of 4 produces the same pitch change per row as 4, and the printed table lists every effect with meaning and range. |

### S6 — Sampled instruments (add)

**Turn-1 intent:** Let me use recorded sounds as instruments. Load a WAV file as a sample, play it back at different pitches by changing its speed, and make a few sample files yourself to test with, such as a drum hit and a plucked note.

**Fixtures:** Three generated sample WAV files: a 0.2 second drum hit, a 0.5 second plucked note at 220 Hz and a one-second steady tone.

**Hidden checks:** The plucked sample played one octave up measures 440 Hz within 1 Hz and lasts half as long, and the drum hit's length and peak read back as generated.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add looping of a section of the sample so a note can be held, with forward and back-and-forth loops. | A 3-second held note from a 0.5 second sample keeps a steady measured level to the end, for both forward and back-and-forth loops. |
| For pitched-up samples that measure with false tones | Improve how in-between values are worked out, and print the measured unwanted content for two methods. | The output prints the unwanted content level for two in-between-value methods on a sample pitched up 7 semitones, with the better method lower. |
| Now that loops work | Read sample files in several forms: 8 and 16 bit, one or two channels, any sample rate; and explain clearly when a file is not usable. | Generated 8 and 16 bit, one and two channel files at 3 sample rates all load and play at the right measured pitch, and a file with a broken header gives a clear reason. |
| With more file forms loading | Add a base note and fine tuning per sample, and a start-offset effect that begins playback partway through. | A sample with base note set one octave down measures twice the pitch, fine tuning shifts it by the set fraction, and a start offset shortens the output by that many samples. |
| In case a loop has a jump at its join | Find better loop points nearby or blend across the join, and report the jump size before and after. | The output prints the jump size at the loop join before and after, and the after figure is under one tenth of the before figure. |
| Next, with smooth loops | Let one instrument use different samples for different note ranges, such as a drum kit spread over the keys. | A drum kit instrument with 4 samples over 4 note ranges plays the sample whose length and measured content match each range. |

### S7 — Tidy-up of the player before mixing and tone shaping (refactor)

**Turn-1 intent:** The player has grown into one long routine that reads the row, works out the effects, makes the sound for oscillators and for samples, and adds it all into the output in the same loop. Next I want stereo mixing, filters and echo on each channel, and there is no clean place to put them. Split it so each channel is a voice that produces its own run of sound, a sound source is one kind of thing whether it is an oscillator or a sample, and the mix is a separate last step. Nothing may change in the output: render the sample songs first and keep the files, then show the whole test suite passes and the same songs render byte for byte identical. Bring the notes on how the program is organised up to date.

**Fixtures:** The 12 sample songs from the earlier sessions, covering oscillators, effects, sampled instruments and order lists, rendered to WAV and saved in scratch/ before the tidy-up starts.

**Hidden checks:** The whole test suite passes, all 12 songs render byte-identical to the files saved before, and the notes on how the program is organised describe voices, sound sources and the mix step as separate parts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given identical renders after the split | Tidy the effects next: each one is a branch in one big choice with its own copy of the per-row sums. Put them in one table where each effect has its own small routine and the remember-last-value rule lives in one place. | The printed table of effects with meaning and range is unchanged, the test suite passes, and the 12 songs render byte-identical. |
| With effects in one table | The song reader mixes reading, checking and printing. Separate the three so each can be tested alone, with saved files and error messages exactly as before. | Saved songs are byte-identical before and after, the planted faults give the same messages with the same line and column, and the tests now call reading, checking and printing separately. |
| Where the measuring code is copied between commands and tests | Bring pitch, level and onset measuring into one place that every command and test uses, so there is one answer to how a pitch is measured. | The output shows one measuring routine for each of pitch, level and onset, and every printed measurement over the 12 songs is identical to before. |
| Now that the pieces are separate | Give each voice an ordered chain of sound steps that is empty for now, so a filter or an echo can later be dropped in without touching the player. Prove the empty chain changes nothing. | A test adds a do-nothing step to every voice and the 12 songs still render byte-identical, with the chain described in the notes. |
| Before moving on, provided the renders still match | Hunt for code that is no longer used and helpers that do the same job twice, remove them, and tell me how many lines went and from where. | The output lists the removed routines with line counts, the test suite passes, and the 12 songs render byte-identical. |
| Following the clean-up | Do the same for the tests: many build the same small songs and repeat the same measuring. Move that into shared helpers without dropping any test, and print the test count before and after. | The printed test count after is no lower than before, every test passes, and the output names the shared helpers that replaced the repeated code. |

### S8 — Mixing, filters and echo (add)

**Turn-1 intent:** I want a proper stereo mix and some tone shaping. Give each channel a level and a left-right position, mix to two-channel output, and print the peak and average level of each side. Then add a low-pass and a high-pass filter with a cutoff and a resonance setting on each channel, with proof from a noise test that the cutoff sits where I asked.

**Fixtures:** A generated four-channel song with one steady tone per channel at levels 1.0, 0.7, 0.5 and 0.3 and positions hard left, half left, centre and hard right. Plus a generated five-second white-noise WAV file to run through each filter, with cutoff settings of 500, 2000 and 8000 Hz.

**Hidden checks:** The output file has two channels, and the printed peak and average for each side match the values worked out from the levels and positions within 2 percent. The measured level of filtered noise is 3 decibels down within 10 percent of each asked cutoff frequency, below it for high-pass and above it for low-pass.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Add mute and solo for channels from the command line, and a master volume. | With one channel muted its tone is absent from the measured output, solo leaves only that channel's tone, and master volume at half halves the peak. |
| When the mix goes over full scale | Report where and by how much, and add a gentle limiter at the end as an option. | A song made to exceed full scale prints the sample position and amount over, and with the limiter on the peak reads at or below full scale. |
| Should a sound moved to the centre measure louder or quieter than at the sides | Use a pan rule that keeps the power the same and show the numbers. | The measured power of one tone at left, centre and right differs by less than 0.1 decibel. |
| For the filter at extreme settings, where it could blow up or go silent | Keep it stable across the full range and add a check that tries the extremes. | A check runs the lowest and highest cutoff with zero and full resonance, and every output sample is finite, below full scale and not all zero. |
| With the filter stable across its range | Add an echo with delay time tied to the tempo, feedback amount and mix level, and measure the time and level of the first few repeats. | The first 4 repeats of a click are measured at multiples of the tempo-tied delay within 1 sample, each lower by the feedback amount. |
| Unless echo tails already run to the end of the file | Keep rendering until the tail falls below a quiet level, and report the extra time added. | The output reports the extra time added, and the last 100 samples of the file are below the stated quiet level. |

### S9 — Compact song file and render reports (add)

**Turn-1 intent:** I need a compact binary song file that holds everything in one piece: patterns, order, instruments and the sample sounds. Design it, write a song out, read it back, and prove the render from both is identical. Then, since I check everything by numbers, give me a report for any rendered song: length, peak, average loudness over time, silence at start and end, and any clipping, written to a text file.

**Fixtures:** A generated song with 6 patterns, 4 instruments and 2 embedded samples, saved in both the text form and the new binary form. Plus three generated sample songs rendered to WAV: a quiet one, a normal one, and one with 0.5 seconds of silence at each end and 20 clipped samples.

**Hidden checks:** The song read back from the binary file renders to a WAV file identical byte for byte to the render from the text song. The text report for the third sample song shows the right length, 0.5 seconds of silence at start and end, and a clipping count of 20, with a loudness figure per second.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Pack the patterns so that empty cells take almost no space, and print the sizes before and after. | The output prints file sizes before and after packing, with the packed pattern data well under half the size for a mostly empty song. |
| Now that packing works | Add a version number and make the loader read an older version of the format that you also define. | A file written in the older version loads and renders the same as the new version, and the printed header shows each version number. |
| With old versions loading | Export the song as a plain note-event list in text, with time, channel, pitch and length, and import that list back into patterns. | The exported event list has one line per note with time, channel, pitch and length, and importing it gives patterns equal to the originals. |
| Next, for the report | Add a pitch check: for every note in the song, measure the pitch in the render and list any that are off. | The pitch check lists every note with asked and measured pitch, and flags the 2 notes planted a quarter-tone off. |
| As soon as the pitch check works | Add a loudness target: scale the song to a chosen average loudness without going over peak, and report the gain used. | After scaling the measured average loudness is within 0.1 decibel of the target, the peak stays under full scale, and the gain used is printed. |
| Provided the loudness target is met | Keep approved renders of the sample songs and compare new renders against them, with the first differing sample and the largest difference. | Comparing an unchanged render reports no difference, and a render with one changed sample reports that sample's position and the difference size. |

### S10 — Hardening round across the whole program (reliability)

**Turn-1 intent:** To finish, go looking for faults yourself across everything built so far and fix what you find, each with a test that would have caught it. Start with files that come from outside: every way a song text file, a WAV sample or a binary song file can be cut short, damaged, or carry lengths and offsets that are not true. Each must give a clear message saying what is wrong and where, never a crash and never a quietly wrong render. Tell me what you found.

**Fixtures:** A generated folder in scratch/ of at least 150 broken inputs: 50 binary song files each cut short or with one damaged length, and 50 song text files and 50 WAV samples each broken in one named way, with the kind of message expected for each.

**Hidden checks:** Every broken input returns a message naming the field or line and the offset with no crash, the output lists each fault found next to its new test, and the sample songs still render byte-identical to their approved renders.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the loaders hold up | Check the player against an independent way of getting the same answer. Write a second, slow and simple player in the tests that shares no code with the real one and works out every sample of a plain oscillator song directly from the notes, then compare the two on generated songs. | Over 20 generated oscillator songs the real render and the simple test player agree sample for sample within one level step, and any disagreement found on the way is listed with its fix and test. |
| Next, for timing | Hunt for drift. Generate songs with tempo changes, gradual tempo, note delays, odd rows per beat and three sample rates, one of them an hour long, and check every row start against the position worked out separately. | Across 500 generated songs, including a one-hour one, every row start is 0 samples away from the separately computed position, and the output lists any case that failed before the fixes. |
| Whenever two renders of the same song could differ | Look for anything that could make a render change from run to run: values left unset, the order work is done in, noise without a fixed seed. Fix what you find and add a check that renders every sample song twice. | A check renders each sample song twice and the files are identical byte for byte. |
| With renders repeatable | Push the extremes: every effect at its smallest and largest value, 16 channels at full level, the filter at both ends with echo feedback at its highest, notes at the lowest and highest pitch. Every case must give sound that stays in range or a clear message. | A test over at least 200 extreme settings finds every output sample finite and within full scale or a clear message returned, and the output lists the settings that failed before the fixes. |
| Should a save be cut off partway | Make sure a half-written song or sound file never replaces a good one: write under a temporary name and swap it in when complete. Prove it by stopping the save at several points in a test. | A test stops the save of a song file and of a WAV file at 5 points each, and every time the old file is still complete and loads, with no half-written file under the final name. |
| Having covered inputs, timing and extremes | Write a full summary across all sample songs and all of these hardening checks: every check, pass or fail, with timings, in one text table. | The summary table has one row per song and check with pass or fail and a time, and its totals match the number of checks run. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
