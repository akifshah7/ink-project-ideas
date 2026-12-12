# radio-modem-laboratory fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated two-second WAV file at 8000 samples per second holding three tones at 600, 1000 and 1500 Hz at levels 1.0, 0.5 and 0.1. Plus a generated keyed-tone WAV file carrying a 40-character test message at 20 words per minute on a 700 Hz tone. |
| 2 | A generated two-tone WAV file carrying a 60-character message at 50 bits per second with tones 170 Hz apart. Plus a generated single-tone WAV file at 1000 Hz carrying a 50-character message by phase flips at 31.25 symbols per second. |
| 3 | A fixed set of 30 messages sent in each mode and option so far, keyed tone at three speeds, two-tone, two-phase and four-phase, with the WAV files and decoded text saved in scratch/ before the tidy-up starts. |
| 4 | A generated WAV file holding 50 frames of 32 data bytes each, with 5 frames deliberately damaged by flipped bits. Plus a generated stream of 100,000 random data bits with a seeded 1 percent of bits flipped after coding. |
| 5 | A generated clean WAV file of ten seconds holding a 1000 Hz tone at a known level. |
| 6 | A generated folder in scratch/ of at least 60 awkward sound files per mode from fixed seeds: empty, silent, noise only, cut off mid-symbol and mid-frame, clipped, and very short and very long messages, each with the outcome expected. |
| 7 | A generated WAV file with 1.37 seconds of silence, then a 200-symbol signal at 50 symbols per second, with light noise. |
| 8 | A generated 600-character message split across 32 carriers spaced evenly between 500 and 2500 Hz. |
| 9 | A seeded stream of 200,000 random bits per mode, run at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps. |
| 10 | The seeded sweep of 200,000 random bits per mode at signal-to-noise ratios from 0 to 12 decibels in 2-decibel steps, plus a generated one-hour sound file in scratch/ for the memory measurements. |
