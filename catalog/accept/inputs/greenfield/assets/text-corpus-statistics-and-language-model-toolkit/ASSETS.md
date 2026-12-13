# text-corpus-statistics-and-language-model-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded text generator with an invented vocabulary of 20,000 made-up words, where a few are very common and most are rare, that writes 2,000,000 words in sentences and records the true count of every word and of sentences; and a hand-written file of 60 tricky sentences with the expected tokens listed beside each. |
| 2 | A generated collection of 5,000,000 words whose generator follows hidden rules for which word follows which and records true counts for 500 chosen two- and three-word sequences; and a 12-word hand-worked text with every sequence count written out. |
| 3 | Training text of 5,000,000 words and held-out text of 200,000 words from the same generator, whose hidden rules give the true probability of every next word and so the best perplexity any model could reach; and a tiny hand-worked collection with every smoothed probability written out for two methods. |
| 4 | A seeded generated collection of 50,000,000 words in 400 files, a 1,000,000-word slice of it with stored checksums of its count files and stored perplexity from the present code, and timings from an optimised build with the memory limit stated. |
| 5 | The five-word model from the 5,000,000-word collection, a file of 50,000 sentences to score, and 2,000 contexts for which the generator's hidden rules give the truly most likely next word. |
| 6 | A generated collection of 5,000,000 words in which the generator plants 300 fixed two-word and 100 three-word expressions at known rates; and a second collection from the same vocabulary in which 200 chosen words are made three times as frequent. |
| 7 | Saved results from every command so far on a fixed 1,000,000-word collection: frequency list, count files for five lengths, text and binary models for three smoothing methods, scores for 5,000 sentences, generated text from seed 11, collocation lists for five measures and a keyword list. |
| 8 | The 5,000,000-word collection in 400 files with 50 words planted evenly and 50 planted in a single file each; and five invented languages, each with its own letter patterns, with 200,000 words of training text and 2,000 test lines apiece, some as short as 10 characters. |
| 9 | A generator of awkward text: empty files, a file of one 10-megabyte line, a single word repeated a million times, sentences of one word, text with no sentence ends, invalid byte sequences, control characters, very long words, a vocabulary of one; plus a deliberately plain second counter and probability calculator kept in the tests, and 200 seeded small collections. |
| 10 | A general collection of 20,000,000 words and a specialised one of 500,000 words from a generator with shifted word habits, held-out and test text of 100,000 words for each, and the generator's best possible perplexity on both. |
