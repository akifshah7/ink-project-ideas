# modular-sound-synthesiser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Generated one-second sound files at 48,000 samples a second: sines at 100, 440 and 5,000 hertz at half level, the four wave shapes at 220 hertz, and white noise from a fixed seed. |
| 2 | Generated patches: one sine straight to the output, two oscillators at 440 and 660 hertz mixed at set levels, a slow sine at 2 hertz driving the level of a 1,000 hertz tone, and a chain of 20 amplifiers each halving the signal. |
| 3 | A generated patch of one voice with an envelope of 10 milliseconds attack, 100 decay, half sustain and 200 release, a single one-second note, and a generated phrase of 16 notes with known start times and pitches. |
| 4 | A generated patch of 300 modules, 200 oscillators into mixers with 50 envelopes, and a generated ten-minute piece of 16 tracks with 12,000 notes, with checksums of both renders saved in scratch/ before any change. |
| 5 | Generated patches that send white noise and stepped sine tones through each filter type at cutoffs of 200, 1,000 and 5,000 hertz, and a patch with the cutoff swept by an envelope from 200 to 5,000 hertz. |
| 6 | Generated patches: a 440 hertz tone with its pitch wobbled at 6 hertz by 20 cents, a 1,000 hertz carrier driven by a 100 hertz tone at 3 depths, two tones of 700 and 300 hertz multiplied, and a phrase of four-note chords with long releases. |
| 7 | 3,000 generated patches from fixed seeds with 2 to 60 modules each, random connections including feedback loops, and controls drawn from the whole allowed range including the extremes, each rendered for two seconds. |
| 8 | Generated test signals: a single click, a short burst of noise, a steady 440 hertz sine and a sine at 1,000 hertz at several input levels, each sent through every effect. |
| 9 | A generated library of 40 patches from the earlier sessions each with a small expectations file, 5 of them deliberately wrong by a known amount, and a generated 30-second piece with recorded note times, pitches and levels. |
| 10 | A fixed set of 80 patches and pieces rendered to scratch/ before the tidy-up starts, covering every module kind, feedback, many voices, sends and the two long pieces, with every sound file and analysis report kept. |
