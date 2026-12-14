# formant-speech-synthesiser fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generator command that writes 60 seeded test sounds at 16,000 and 22,050 samples per second: pure tones from 60 to 4,000 Hz, pulse trains from 70 to 400 Hz, white noise at 5 levels, tones with slow pitch glides, and mixtures, each with a side file of the true values built into the generator. |
| 2 | A built-in table of 15 vowel sounds with first to fourth resonance frequencies, widths and levels for one adult voice; a generated test list that asks for each vowel held for 400 ms at pitches of 90, 120 and 180 Hz; and 3 single-resonator cases whose response is worked out by hand. |
| 3 | A built-in table of 24 consonants with source type, noise band, resonance targets, burst and silence lengths; a generated list of 360 consonant-vowel and vowel-consonant pairs covering every consonant with 5 vowels; and written expectations per consonant class from the table. |
| 4 | A saved set of 450 sound files made before the tidy-up, the 45 held vowels, 360 pairs and 45 phoneme strings, with their label files and measurement tables. |
| 5 | A built-in exception list of about 3,000 common irregular words and a rule set of several hundred letter-pattern rules, both written for this project; a generated test list of 2,000 ordinary words with expected sounds derived from a second, independently written rule table for regular spelling patterns; 300 number, date, time and money strings with expected word forms from a generator. |
| 6 | A built-in table of basic and shortest lengths for the 39 sounds; a generated set of 200 sentences of 4 to 25 words with punctuation; and 10 short phrases where the expected length of each sound is worked out by hand from the rules. |
| 7 | A seeded generator of 5,000 awkward inputs: empty text, only punctuation, a single letter, one word of 10,000 letters, text with bytes that are not valid characters, control characters, 500 digits in a row, nested brackets, a 2-million-character line, and settings at and beyond their limits for pitch, rate and resonances. |
| 8 | A generated text of 200,000 words in 12,000 sentences, about 20 hours of speech at 160 words per minute and roughly 1.15 billion samples at 16,000 per second; a second input of 50,000 separate short prompts; and, as the reference, the 650 sound files that exist by now: the 450 kept from the tidy-up and the 200 timing-model sentences, rendered at the level pitch they have before any tune is added. |
| 9 | The 200 generated sentences, of which 60 are yes-or-no questions, 40 are questions starting with a question word and 100 are statements, half with commas; and 8 short phrases with a hand-worked target pitch at each stressed syllable. |
| 10 | 6 voice definition files written for this project, two lower adult voices, two higher adult voices, a child-like voice and a whisper; a generated prompt script of 400 lines with markup on a third of them; and 20 marked-up lines whose expected effects are written out as measurable targets. |
