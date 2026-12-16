# optical-character-recognition-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Twelve rendered pages of 800 by 1000 grey pixels, about 0.8 MB each in scratch/, each with 30 to 40 lines of text drawn from a built-in list of 2,000 common words plus seeded numbers and dates. |
| 2 | Forty pages rendered in memory with tilts from minus 5 to 5 degrees, grain, specks and fading light, with their clean versions and truth files. |
| 3 | The 40 cleaned pages from the previous step plus 20 two-column pages, all with truth files. |
| 4 | 200 pages of 1000 by 1000 rendered in memory one at a time and discarded after use, with the cleaned-page checksums and box lists of the first 40 saved as the reference. |
| 5 | 60,000 character samples rendered in memory over 80 characters, 9 typeface variants, 4 sizes and seeded damage, split by seed into 50,000 for training and 10,000 held back. |
| 6 | 10,000 seeded pairs of short strings for the scorer, 60 awkward pages rendered in memory, and 200 damaged picture and model files generated in memory. |
| 7 | Reference outputs saved in scratch/ before the work: recognised text, box lists and error rates for 60 pages across all typefaces and damage levels, about 3 MB. |
| 8 | 40 heavy-ink pages and 40 thin-ink pages rendered in memory in all three typefaces, plus the 60 reference pages to make sure clean text is not harmed. |
| 9 | The 80 damaged pages and 60 reference pages, the built-in 2,000-word list, 200,000 words of generated text for letter statistics, and 20 pages where a fifth of the words are numbers, invented names and codes. |
| 10 | A set of 300 pages rendered on demand from seeds across 3 typefaces, 5 damage levels and 4 tilts, at most 10 kept on disk at once, with outputs of about 6 MB in scratch/. |
