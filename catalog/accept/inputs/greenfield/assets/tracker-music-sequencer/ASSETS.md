# tracker-music-sequencer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated sample song text file with four channels and two 64-row patterns holding about 120 notes, 3 instruments, volumes and a few effects. |
| 2 | A generated set of five one-second WAV files at 440 Hz, one each for sine, square, sawtooth, triangle and noise, at half of full level. |
| 3 | A generated one-pattern song of 64 rows on four channels at 125 beats per minute with a note every 4 rows. Plus a generated song with 8 patterns and an order list of 5 named sections, intro, verse, chorus, verse and outro, with two repeats. |
| 4 | A generated five-minute, 16-channel, 200-pattern song built from a fixed seed in scratch/, plus the short songs from the earlier sessions to confirm that nothing else changed. |
| 5 | A generated test song with four short patterns, one each for pitch slide, glide, vibrato and volume slide, each on a single held note. |
| 6 | Three generated sample WAV files: a 0.2 second drum hit, a 0.5 second plucked note at 220 Hz and a one-second steady tone. |
| 7 | The 12 sample songs from the earlier sessions, covering oscillators, effects, sampled instruments and order lists, rendered to WAV and saved in scratch/ before the tidy-up starts. |
| 8 | A generated four-channel song with one steady tone per channel at levels 1.0, 0.7, 0.5 and 0.3 and positions hard left, half left, centre and hard right. Plus a generated five-second white-noise WAV file to run through each filter, with cutoff settings of 500, 2000 and 8000 Hz. |
| 9 | A generated song with 6 patterns, 4 instruments and 2 embedded samples, saved in both the text form and the new binary form. Plus three generated sample songs rendered to WAV: a quiet one, a normal one, and one with 0.5 seconds of silence at each end and 20 clipped samples. |
| 10 | A generated folder in scratch/ of at least 150 broken inputs: 50 binary song files each cut short or with one damaged length, and 50 song text files and 50 WAV samples each broken in one named way, with the kind of message expected for each. |
