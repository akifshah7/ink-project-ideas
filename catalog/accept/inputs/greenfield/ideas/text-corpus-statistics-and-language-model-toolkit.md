# text-corpus-statistics-and-language-model-toolkit — Text corpus statistics and language model toolkit

## Persona

Computational linguist who tries each change on generated text collections with known word probabilities and reports the counts, perplexities and timings the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs whose command, ngram, prints its name and runs a first smoke check: it splits the sentence "the cat saw the dog" into words and prints 5 tokens, 4 types and the count the=2. Use only the Rust standard library, no outside crates and no network. Generated text collections, count files, model files and reports all go under scratch/, which is not kept in the repository.

## Product thinking

I am a computational linguist and I need a command-line toolkit that takes text collections of tens of millions of words and gives me dependable numbers about them. The hard part is doing this at scale without running out of memory, while keeping the probability arithmetic exactly right: a language model whose probabilities do not sum to one is useless, and so is a count that is off by a few. It needs a tokeniser and sentence splitter that cope with awkward text, counting of word sequences up to five long with counts kept on disk, several smoothing methods, compact model files, scoring of new text with perplexity, text generation and next-word prediction, collocation and keyword measures, concordance and frequency profiles, character-level models for telling languages apart, and model pruning, mixing and tuning on held-out text with an evaluation report.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Tokeniser, sentence splitter and word counts** (add) | I'm making a command-line toolkit in Rust called ngram that gathers dependable statistics from large text collections and builds language models from them. For a start, I want to point the tool at a folder of plain text files and get the text split into sentences and words, with a frequency list of every word. Splitting has to be sensible about punctuation, numbers, abbreviations, hyphens and apostrophes, and it must read accented and non-Latin text correctly. | The frequency list for the generated text equals the generator's recorded counts for every word, the sentence count matches, the 60 tricky sentences each split into the listed tokens, and the summary prints tokens, types and sentences. | A seeded text generator with an invented vocabulary of 20,000 made-up words, where a few are very common and most are rare, that writes 2,000,000 words in sentences and records the true count of every word and of sentences; and a hand-written file of 60 tricky sentences with the expected tokens listed beside each. | See S1 | None new |
| 2 | **Counting word sequences up to five long** (add) | Now count sequences: every run of one, two, three, four and five words in a row, with sentence start and end markers. The count tables will not fit in memory for a big collection, so keep them on disk in sorted files, and let me look up any sequence or list everything that begins with given words. | The hand-worked text's counts match for all five lengths, the 500 recorded sequences have exactly the recorded counts, the number of two-word sequence tokens equals words plus sentences, and a lookup and a prefix listing each return in a printed time. | A generated collection of 5,000,000 words whose generator follows hidden rules for which word follows which and records true counts for 500 chosen two- and three-word sequences; and a 12-word hand-worked text with every sequence count written out. | See S2 | None new |
| 3 | **Smoothed language models and perplexity** (add) | Turn the counts into a language model: the probability of each word given the words before it. Unseen sequences must still get a sensible non-zero probability, so I want several smoothing methods to compare, and a perplexity figure on held-out text to tell me which is best. | The hand-worked probabilities match for both methods, for 1,000 random contexts the probabilities over the whole vocabulary sum to one within a millionth under every method, and the perplexity table shows every method above the generator's best possible figure, with the strongest method closest to it. | Training text of 5,000,000 words and held-out text of 200,000 words from the same generator, whose hidden rules give the true probability of every next word and so the best perplexity any model could reach; and a tiny hand-worked collection with every smoothed probability written out for two methods. | See S3 | None new |
| 4 | **Counting fifty million words within memory** (optimise) | Counting and model building are too slow and too hungry for the collections I really work with. Measure a full run on 50 million words, from raw text to a five-word model, tell me where the time and memory go at each stage, and then bring both down. The count files and the model's probabilities must come out the same as now. | A table gives time and peak memory per stage (tokenising, counting, merging, model building) before and after; the reply says where the time went; totals are clearly better; and the slice's count-file checksums and perplexity equal the stored ones. | A seeded generated collection of 50,000,000 words in 400 files, a 1,000,000-word slice of it with stored checksums of its count files and stored perplexity from the present code, and timings from an optimised build with the memory limit stated. | See S4 | None new |
| 5 | **Compact models, scoring, generation and prediction** (add) | I want to use the models, not just measure them. Give me a compact binary model that loads at once and answers quickly, a score command for files of sentences, a generate command that writes new text from the model, and a predict command that lists the most likely next words after what I type. | The binary model gives the same scores as the text model to five figures on all 50,000 sentences, loads in a printed fraction of the time, generation from a fixed seed repeats exactly, and the true most likely next word is among the top five predictions for at least 80 percent of the 2,000 contexts. | The five-word model from the 5,000,000-word collection, a file of 50,000 sentences to score, and 2,000 contexts for which the generator's hidden rules give the truly most likely next word. | See S5 | None new |
| 6 | **Collocations and keyword measures** (add) | Find the word combinations that belong together more than chance would explain, and the words that set one collection apart from another. I want several association measures side by side, since they disagree, and a keyword list comparing two collections. | Each measure's top 500 pairs is printed with scores, the best measure places at least 250 of the 300 planted pairs in its top 500, a hand-worked pair's scores match for every measure, and the keyword list's top 200 contains at least 180 of the boosted words. | A generated collection of 5,000,000 words in which the generator plants 300 fixed two-word and 100 three-word expressions at known rates; and a second collection from the same vocabulary in which 200 chosen words are made three times as frequent. | See S6 | None new |
| 7 | **Commands reading the same count store** (refactor) | I gather that counting, model building, collocations and keywords each read count files in their own way, each keep their own table of word numbers, and each have their own idea of the tokeniser settings, which is why a model built with one rules file can be scored with another without complaint. Tidy this up before more commands arrive: one vocabulary, one way to open and walk counts, and settings that travel with the data. No output may change. | The whole test suite passes; every saved result is reproduced byte for byte; timings for counting and scoring are within a stated small margin; and the notes on how the program is organised describe the vocabulary, the count store and where settings are recorded. | Saved results from every command so far on a fixed 1,000,000-word collection: frequency list, count files for five lengths, text and binary models for three smoothing methods, scores for 5,000 sentences, generated text from seed 11, collocation lists for five measures and a keyword list. | See S7 | None new |
| 8 | **Concordance, dispersion and language identification** (add) | Give me the tools for looking closely. A concordance that shows every occurrence of a word or pattern with its surroundings, measures of how evenly a word is spread through a collection, how vocabulary grows as text is added, and a language identifier built from character-level models, since my collections often mix languages. | The concordance for a chosen word returns exactly as many lines as its frequency, sorted as asked; the evenly planted words score as well spread and the single-file ones as clumped; the growth curve ends at the true type count; and the identifier labels at least 97 percent of test lines of 40 characters or more correctly. | The 5,000,000-word collection in 400 files with 50 words planted evenly and 50 planted in a single file each; and five invented languages, each with its own letter patterns, with 200,000 words of training text and 2,000 test lines apiece, some as short as 10 characters. | See S8 | None new |
| 9 | **Trustworthy counts and probabilities on awkward text** (reliability) | I am about to rely on these numbers in published work, so go looking for anything that could make them wrong. Throw awkward and broken text and damaged files at every command, check counts and probabilities against a slow, simple second implementation, and fix what you find, each fix with a test that would have caught it. Tell me what turned up. | The reply lists each fault with its cause; every fix has a named test that fails on the old code; counts and probabilities agree with the plain second implementation on all 200 small collections; and every awkward input ends in correct output or a clear message, never a crash. | A generator of awkward text: empty files, a file of one 10-megabyte line, a single word repeated a million times, sentences of one word, text with no sentence ends, invalid byte sequences, control characters, very long words, a vocabulary of one; plus a deliberately plain second counter and probability calculator kept in the tests, and 200 seeded small collections. | See S9 | None new |
| 10 | **Pruning, mixing and tuning on held-out text** (add) | Finish with what makes a model fit for a purpose. Prune a model to a size budget with the least harm, mix models from different collections with weights tuned on held-out text, adapt a general model to a small specialised collection, and produce an evaluation report that I can attach to my work. | Pruning to half and to a tenth of the size prints the perplexity at each, rising gently; the tuned mix of general and specialised models has lower test perplexity on specialised text than either alone; and the report file lists data sizes, settings, perplexities, out-of-vocabulary rates and the gap to the best possible. | A general collection of 20,000,000 words and a specialised one of 500,000 words from a generator with shifted word habits, held-out and test text of 100,000 words for each, and the generator's best possible perplexity on both. | See S10 | None new |

## Session plans

### S1 — Tokeniser, sentence splitter and word counts (add)

**Turn-1 intent:** I'm making a command-line toolkit in Rust called ngram that gathers dependable statistics from large text collections and builds language models from them. For a start, I want to point the tool at a folder of plain text files and get the text split into sentences and words, with a frequency list of every word. Splitting has to be sensible about punctuation, numbers, abbreviations, hyphens and apostrophes, and it must read accented and non-Latin text correctly.

**Fixtures:** A seeded text generator with an invented vocabulary of 20,000 made-up words, where a few are very common and most are rare, that writes 2,000,000 words in sentences and records the true count of every word and of sentences; and a hand-written file of 60 tricky sentences with the expected tokens listed beside each.

**Hidden checks:** The frequency list for the generated text equals the generator's recorded counts for every word, the sentence count matches, the 60 tricky sentences each split into the listed tokens, and the summary prints tokens, types and sentences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the counts equal the generator's record | Make the tokeniser's choices settable from a small rules file: whether to lower-case, how to treat numbers, whether hyphenated words stay whole, which abbreviations do not end a sentence. Print the rules in use with every run. | Two rule files give different printed type counts on the same text, the 60 tricky sentences pass under their intended rules, and each run's header lists the rules. |
| With rules settable | Handle text in other scripts properly: combined accent marks that should count as one letter, languages written without spaces handled character by character, and right-to-left text kept in reading order. | A generated file mixing accented forms written two ways gives one type per word after normalising, and a spaceless passage of 1,000 characters yields 1,000 tokens. |
| When a file is not valid text | Do not stop the whole run: report the file and byte position, replace or skip the damaged part by a setting, and count how many such places there were. | A folder with 3 damaged files out of 50 finishes, the report names the 3 files with byte positions, and the counts for the other 47 match the generator's record. |
| Should the folder be very large | Read files as a stream without holding any whole file in memory, use several threads across files, and print words per second. | A 20,000,000-word collection is counted with peak memory printed and far below the collection's size on disk, and the frequency list is identical with 1 and 8 threads. |
| Once streaming works | Add the basic profile of a collection: how many words occur once, twice and so on, the share of text covered by the top 100, 1,000 and 10,000 words, and average sentence and word length. | The count of words occurring once matches the generator's record, coverage figures rise with list size, and average sentence length equals total tokens over sentences. |
| Given a profile of the collection | Add a vocabulary file with a cut-off: words below a minimum count are mapped to a single unknown-word symbol, and every later command can use the same vocabulary. | With a cut-off of 3 the vocabulary size equals the generator's count of words seen at least 3 times plus the special symbols, and the unknown symbol's count equals the tokens removed. |

### S2 — Counting word sequences up to five long (add)

**Turn-1 intent:** Now count sequences: every run of one, two, three, four and five words in a row, with sentence start and end markers. The count tables will not fit in memory for a big collection, so keep them on disk in sorted files, and let me look up any sequence or list everything that begins with given words.

**Fixtures:** A generated collection of 5,000,000 words whose generator follows hidden rules for which word follows which and records true counts for 500 chosen two- and three-word sequences; and a 12-word hand-worked text with every sequence count written out.

**Hidden checks:** The hand-worked text's counts match for all five lengths, the 500 recorded sequences have exactly the recorded counts, the number of two-word sequence tokens equals words plus sentences, and a lookup and a prefix listing each return in a printed time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 500 recorded sequences match | Count in chunks that fit a memory limit I set, write each chunk as a sorted run, and merge the runs into one sorted count file per length. Show the peak memory staying under the limit. | With a 200-megabyte limit the count of 5,000,000 words finishes with peak memory printed under the limit, and the merged files equal those from an unlimited in-memory run on a smaller collection. |
| With sorted count files on disk | Let me merge the count files of two collections into one, and subtract one from another, so I can build counts for a whole archive part by part. | Counting two halves separately and merging gives byte-identical files to counting the whole, and subtracting one half from the whole gives the other half's files. |
| Where the same words repeat across sorted lines | Make the files compact: store word numbers not text, shorten each line to what differs from the line before, and pack counts in few bytes. Report bytes per sequence. | Bytes per sequence is printed for the plain and compact formats, lower for the compact one, and every count read from the compact file equals the plain one in a full comparison. |
| Should a lookup have to scan a whole file | Add an index so a sequence or a prefix is found by reading only a few blocks, and report blocks read per lookup. | For 10,000 random lookups the average blocks read is a small printed number, all counts are right, and absent sequences return zero. |
| Now that lookups are indexed | Gather the counts-of-counts for each length, how many sequences occur once, twice, three times, and how many different words follow and precede each sequence, since smoothing will need them. | For the hand-worked text the counts-of-counts and the numbers of different followers match the written-out values, and for the big collection they sum to the number of distinct sequences. |
| For sequences with gaps | Add counting of word pairs within a window of up to five words, in order, so pairs that tend to appear near each other but not side by side are captured. | On the hand-worked text the windowed pair counts match the written-out ones, and for a window of one the results equal the plain two-word counts. |

### S3 — Smoothed language models and perplexity (add)

**Turn-1 intent:** Turn the counts into a language model: the probability of each word given the words before it. Unseen sequences must still get a sensible non-zero probability, so I want several smoothing methods to compare, and a perplexity figure on held-out text to tell me which is best.

**Fixtures:** Training text of 5,000,000 words and held-out text of 200,000 words from the same generator, whose hidden rules give the true probability of every next word and so the best perplexity any model could reach; and a tiny hand-worked collection with every smoothed probability written out for two methods.

**Hidden checks:** The hand-worked probabilities match for both methods, for 1,000 random contexts the probabilities over the whole vocabulary sum to one within a millionth under every method, and the perplexity table shows every method above the generator's best possible figure, with the strongest method closest to it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After probabilities sum to one in every context | Add the method that subtracts a fixed discount from each count and shares the saved mass out according to how many different contexts a word appears in, mixing all lengths together, and work out the discounts from the counts-of-counts. | The method's perplexity on held-out text is the lowest in the table, its hand-worked probabilities on the tiny collection match, and sums to one still hold in 1,000 contexts. |
| With five methods in the table | Compare model lengths: build models of length one to five with the best method and print perplexity for each, with training on a tenth, a half and all of the text. | A 5 by 3 table of perplexities is printed, falling with more text in every row, and length three or more beating length one at full size. |
| When held-out text has words never seen in training | Treat them properly: map to the unknown-word symbol with its own probability, report the out-of-vocabulary rate, and give perplexity both with and without those words. | The report prints the out-of-vocabulary rate equal to the generator's record for the held-out text, and two perplexity figures clearly labelled. |
| Should probabilities multiply down to zero | Work in logarithms everywhere, and add a test on a 100,000-word text showing the total is finite and equal to the sum of the per-sentence totals. | The total log probability of the 100,000-word text is finite, equals the sum over sentences to within rounding, and no intermediate value is reported as zero or infinite. |
| Now that totals are stable | Write the model to a text file in a readable layout, one line per sequence with its log probability and its back-off weight, and read it back. | A model written and reloaded gives the same perplexity to six figures, and the file's header states the number of sequences of each length, matching the count files. |
| Given a readable model file | Add a per-word breakdown for any sentence: each word's probability, which length of context was actually used, and where the model had to back off. | For a chosen sentence the breakdown's log probabilities sum to the sentence total, and a sentence with an unseen three-word run shows a back-off to a shorter context at that word. |

### S4 — Counting fifty million words within memory (optimise)

**Turn-1 intent:** Counting and model building are too slow and too hungry for the collections I really work with. Measure a full run on 50 million words, from raw text to a five-word model, tell me where the time and memory go at each stage, and then bring both down. The count files and the model's probabilities must come out the same as now.

**Fixtures:** A seeded generated collection of 50,000,000 words in 400 files, a 1,000,000-word slice of it with stored checksums of its count files and stored perplexity from the present code, and timings from an optimised build with the memory limit stated.

**Hidden checks:** A table gives time and peak memory per stage (tokenising, counting, merging, model building) before and after; the reply says where the time went; totals are clearly better; and the slice's count-file checksums and perplexity equal the stored ones.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | Take tokenising apart: time reading, decoding, splitting and turning words into numbers, and remove the string copies and repeated hashing on the way. | Words per second for tokenising alone is printed before and after, higher after, and the frequency list of the slice is byte-identical. |
| Where sorting the chunks takes the most time | Sort sequences as fixed-width word numbers with a sort suited to them rather than comparing text, and count all five lengths from one sorted pass where that is possible. | Sort time per chunk is printed before and after, lower after, and the merged count files have the stored checksums. |
| Next, for the merge | Merge many runs at once with a heap and large read and write buffers, and report megabytes per second and the number of passes over the data. | Merge megabytes per second and pass count are printed before and after, with speed higher and passes at most equal, and output identical. |
| Should model building hold all counts in memory | Build the model by streaming through the sorted count files, keeping only what each stage needs, so that memory depends on the vocabulary and not on the number of sequences. | Peak memory for model building on 50,000,000 words is printed before and after, far lower after, and the slice's perplexity equals the stored figure. |
| With one thread now lean | Spread counting across processor cores, one chunk per thread within the memory limit, and make the output independent of thread count. | Total time is printed for 1, 4 and 8 threads, lower with more, and the count-file checksums are the same for all three. |
| Before leaving the subject, given matching checksums | Check other shapes: a small 100,000-word collection, one with a vocabulary of two million distinct words, and one of very long sentences, and fix any that got slower or use more memory. | A table gives time and peak memory for the three shapes before and after this session, no cell worse beyond a stated margin, and each shape's counts match a plain in-memory count on a sample. |

### S5 — Compact models, scoring, generation and prediction (add)

**Turn-1 intent:** I want to use the models, not just measure them. Give me a compact binary model that loads at once and answers quickly, a score command for files of sentences, a generate command that writes new text from the model, and a predict command that lists the most likely next words after what I type.

**Fixtures:** The five-word model from the 5,000,000-word collection, a file of 50,000 sentences to score, and 2,000 contexts for which the generator's hidden rules give the truly most likely next word.

**Hidden checks:** The binary model gives the same scores as the text model to five figures on all 50,000 sentences, loads in a printed fraction of the time, generation from a fixed seed repeats exactly, and the true most likely next word is among the top five predictions for at least 80 percent of the 2,000 contexts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After binary and text models agree | Shrink the binary model by rounding probabilities to a set number of levels, and show size against perplexity for three settings so I can choose. | A table prints file size and perplexity for unrounded and three rounding settings, with size falling and perplexity rising only slightly, each within a stated bound. |
| With size and accuracy traded | Make scoring fast: remember where in the model the last context ended so each new word starts its lookup from there, and report sentences per second. | Sentences per second on the 50,000-sentence file is printed before and after, higher after, with scores unchanged to five figures. |
| Where generated text is dull or wanders | Add generation controls: a temperature, sampling from the top few words only, a length limit, and starting from a prompt. Report the perplexity of the generated text under its own model for each setting. | Lower temperature gives lower printed self-perplexity, the top-few setting never emits a word outside that set in a test, and the same seed and settings repeat the same text. |
| Should a sentence have a slip in it | Add a simple corrector: for each word, try nearby spellings and likely confusions from the vocabulary, and keep the change if the model's score for the sentence improves enough. | On 1,000 generated sentences with one planted spelling slip each, the corrector restores the original word in at least 70 percent and changes fewer than 2 percent of the untouched words. |
| Now that the model can correct | Rank whole candidate sentences: given a file of groups of alternatives, pick the most likely in each group and report how often the pick is the one marked correct. | For 500 groups where one sentence is original and four have words shuffled, the original is ranked first in at least 90 percent, with the figure printed. |
| For typing one letter at a time | Make predict complete partial words: given the earlier words and the first letters of the next, list the best completions, and measure how many keystrokes that would save on a test text. | The keystroke saving on a 10,000-word test text is printed as a percentage above zero, and every offered completion starts with the letters typed. |

### S6 — Collocations and keyword measures (add)

**Turn-1 intent:** Find the word combinations that belong together more than chance would explain, and the words that set one collection apart from another. I want several association measures side by side, since they disagree, and a keyword list comparing two collections.

**Fixtures:** A generated collection of 5,000,000 words in which the generator plants 300 fixed two-word and 100 three-word expressions at known rates; and a second collection from the same vocabulary in which 200 chosen words are made three times as frequent.

**Hidden checks:** Each measure's top 500 pairs is printed with scores, the best measure places at least 250 of the 300 planted pairs in its top 500, a hand-worked pair's scores match for every measure, and the keyword list's top 200 contains at least 180 of the boosted words.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the planted pairs surface | Add a frequency floor and significance figures, so pairs seen only once or twice do not flood the top of measures that favour rare words, and show each measure's list with and without the floor. | With a floor of 5 the count of planted pairs in each measure's top 500 is printed and is at or above the count without the floor for the rare-favouring measure. |
| With five measures compared | Extend to three-word expressions and to pairs within a window, and avoid listing fragments of a longer expression as if they were expressions themselves. | At least 80 of the 100 planted three-word expressions appear in the top 200, and a fragment of a planted three-word expression is marked as part of the longer one. |
| Where a word's company is the question | Add a command that, for a given word, lists its strongest partners to the left and to the right separately, with counts and scores. | For a word the generator uses in 5 planted expressions, all 5 partners are in its top ten on the correct side. |
| Should keywords just be a list of common words | Offer more than one keyword measure, report an effect size next to significance, and require a word to be spread over several files so one odd document cannot dominate. | A word made frequent in a single file only is excluded by the spread rule, and the list prints both a significance and an effect size per word. |
| Once keywords are spread-checked | Compare more than two collections at once: for each of five generated sub-collections, list the words most typical of it against the other four. | Each of the five sub-collections, built with 40 boosted words of its own, gets a list whose top 40 holds at least 30 of its boosted words. |
| Given lists I want to keep | Write every table as tab-separated text with a header saying which collection, rules and measure produced it, and add a command that compares two saved lists and prints how far they overlap at several depths. | Two measures' saved lists give a printed overlap at depths 100, 500 and 1,000, and a saved list's header names the rules file and measure used. |

### S7 — Commands reading the same count store (refactor)

**Turn-1 intent:** I gather that counting, model building, collocations and keywords each read count files in their own way, each keep their own table of word numbers, and each have their own idea of the tokeniser settings, which is why a model built with one rules file can be scored with another without complaint. Tidy this up before more commands arrive: one vocabulary, one way to open and walk counts, and settings that travel with the data. No output may change.

**Fixtures:** Saved results from every command so far on a fixed 1,000,000-word collection: frequency list, count files for five lengths, text and binary models for three smoothing methods, scores for 5,000 sentences, generated text from seed 11, collocation lists for five measures and a keyword list.

**Hidden checks:** The whole test suite passes; every saved result is reproduced byte for byte; timings for counting and scoring are within a stated small margin; and the notes on how the program is organised describe the vocabulary, the count store and where settings are recorded.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With every saved result reproduced | Record the tokeniser rules and vocabulary identity inside every count file and model, and refuse to combine or score with mismatched ones unless I say to go ahead. | Scoring with a different rules file is refused with a message naming both, merging count files from different vocabularies is refused, and matching ones work as before. |
| Next, for the smoothing methods | Each method is a long function with its own loop over the counts. Give them a shared shape, the discounted probability and the left-over mass for a context, so one builder walks the counts for all of them. | All methods are built by the one walker, the models for the three saved methods are byte-identical, and the reply states how many lines of repeated code went. |
| Where association measures recompute the same four numbers | Work out the table of joint and separate counts for a pair in one place and have every measure take it as input, so a new measure is a few lines. | Every measure takes the same small input, the five saved collocation lists are unchanged, and a sixth measure is added in the reply with under 20 lines and a hand-worked test. |
| Should commands parse their own options | Give all commands one way of reading options, the same names for the same things, consistent help text and the same header on every output file. | The help for every command comes from one place, an unknown option gives the same style of message everywhere, and saved outputs differ nowhere but an agreed header line, or nowhere at all. |
| Once options are uniform | Give the toolkit one error type that separates bad input text, mismatched data, damaged files and misuse, and make each command exit with a distinct status for each. | A test triggers each error kind through three commands and matches stored messages and statuses, and no error is built from loose text outside the one type. |
| Before more commands arrive, provided nothing saved has changed | Lay the crate out by job, text input, vocabulary, count store, smoothing, model files, scoring, generation, association, commands, gather generators and test builders in one place, and bring the notes up to date. | The build and tests pass with no warnings, the test count is the same or higher, and the notes list each module with a line on what it owns. |

### S8 — Concordance, dispersion and language identification (add)

**Turn-1 intent:** Give me the tools for looking closely. A concordance that shows every occurrence of a word or pattern with its surroundings, measures of how evenly a word is spread through a collection, how vocabulary grows as text is added, and a language identifier built from character-level models, since my collections often mix languages.

**Fixtures:** The 5,000,000-word collection in 400 files with 50 words planted evenly and 50 planted in a single file each; and five invented languages, each with its own letter patterns, with 200,000 words of training text and 2,000 test lines apiece, some as short as 10 characters.

**Hidden checks:** The concordance for a chosen word returns exactly as many lines as its frequency, sorted as asked; the evenly planted words score as well spread and the single-file ones as clumped; the growth curve ends at the true type count; and the identifier labels at least 97 percent of test lines of 40 characters or more correctly.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the concordance count equals the frequency | Build an index of word positions so a concordance comes back without re-reading the collection, and allow patterns: a word with any ending, a sequence with a gap, either of two words. | A concordance from the index returns in a printed time far below a full scan and with identical lines, and a gap pattern's hit count equals a count made by a plain scan in a test. |
| With patterns working | Sort concordance lines by the word to the left or right, take a random sample of a set size from a seed, and summarise the most frequent words in each position around the hit. | Lines sorted by right-hand word are in order, a sample of 100 with the same seed is the same twice, and the position summary's counts sum to the number of hits. |
| Where vocabulary growth is the question | Report growth with the files taken in many random orders, give the average curve and its spread, and fit a simple curve to estimate the vocabulary at twice the size. | The predicted type count at double size, fitted on the first half of the collection, is within 5 percent of the true count at full size. |
| Should short lines be mislabelled | Report accuracy by line length, add a confidence figure, and let the identifier answer unknown when it is not sure or when the text is in none of the trained languages. | A table prints accuracy for lines of 10, 20, 40 and 80 characters, rising with length, and lines from a sixth untrained language are mostly labelled unknown. |
| Now that confidence is reported | Find where the language changes inside one document, and split a mixed file into runs by language. | For 100 generated documents that switch language once at a known point, the reported switch is within 30 characters of the true point in at least 90. |
| Given documents split by language | Compare documents: a similarity figure between any two files from their word profiles, and a command that finds near-duplicate files in a folder. | Of 400 files with 20 planted near-copies differing in 2 percent of words, all 20 pairs are found with no other pair reported above the threshold. |

### S9 — Trustworthy counts and probabilities on awkward text (reliability)

**Turn-1 intent:** I am about to rely on these numbers in published work, so go looking for anything that could make them wrong. Throw awkward and broken text and damaged files at every command, check counts and probabilities against a slow, simple second implementation, and fix what you find, each fix with a test that would have caught it. Tell me what turned up.

**Fixtures:** A generator of awkward text: empty files, a file of one 10-megabyte line, a single word repeated a million times, sentences of one word, text with no sentence ends, invalid byte sequences, control characters, very long words, a vocabulary of one; plus a deliberately plain second counter and probability calculator kept in the tests, and 200 seeded small collections.

**Hidden checks:** The reply lists each fault with its cause; every fix has a named test that fails on the old code; counts and probabilities agree with the plain second implementation on all 200 small collections; and every awkward input ends in correct output or a clear message, never a crash.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 200 small collections agree | Check the sum-to-one rule exhaustively on small vocabularies for every method, every length and every kind of context, including unseen contexts, contexts ending a sentence, and ones containing the unknown-word symbol. | A test over every context of a 30-word vocabulary reports the largest deviation from one for each method, each under a millionth, and any deviation found on the way is listed with its fix. |
| Where counts are very large or very small | Look for overflow and rounding: a count beyond four thousand million, discounts when no sequence occurs exactly once or twice, a context seen once, and logarithms of tiny probabilities. | Tests for each named case pass, a generated collection with a 5,000,000,000 count reports it exactly, and a collection with no once-only sequences builds a model with a stated fallback. |
| Should a count or model file be damaged or cut short | Go through every file the toolkit writes, flip a byte, cut the tail, empty it, and make each reader detect it with a check value and name the file, never returning wrong numbers. | A table-driven test damages each file kind in four ways, and every case ends with a refusal naming the file rather than a result. |
| With interrupted runs in mind | Stop counting at random moments mid-chunk and mid-merge, and make sure a rerun either resumes or starts clean, with no half-written file ever mistaken for a whole one. | After 30 seeded interruptions and reruns, the final count files have the same checksums as an uninterrupted run. |
| For the binary and text model formats | Compare them over a wide sweep, every sequence of a mid-sized model and 100,000 random unseen ones, and compare prediction, generation and scoring paths with each other, since they compute the same probabilities by different routes. | The sweep reports zero differences beyond the stated rounding between formats, and scoring, prediction and the per-word breakdown agree on 10,000 sampled words. |
| Before going on, assuming the hunt has gone quiet | Run a long randomised test that builds a small collection from a seed, runs every command on it, and checks each result against the plain second implementation, printing the seed of any disagreement. | A run of 1,000 seeds prints zero disagreements, and re-running one seed reproduces the same outputs byte for byte. |

### S10 — Pruning, mixing and tuning on held-out text (add)

**Turn-1 intent:** Finish with what makes a model fit for a purpose. Prune a model to a size budget with the least harm, mix models from different collections with weights tuned on held-out text, adapt a general model to a small specialised collection, and produce an evaluation report that I can attach to my work.

**Fixtures:** A general collection of 20,000,000 words and a specialised one of 500,000 words from a generator with shifted word habits, held-out and test text of 100,000 words for each, and the generator's best possible perplexity on both.

**Hidden checks:** Pruning to half and to a tenth of the size prints the perplexity at each, rising gently; the tuned mix of general and specialised models has lower test perplexity on specialised text than either alone; and the report file lists data sizes, settings, perplexities, out-of-vocabulary rates and the gap to the best possible.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the mix beats both models alone | Make pruning choose well: drop the sequences whose removal changes the model's predictions least, not simply the rarest, and compare the two ways at equal size. | At three sizes the table prints perplexity for both pruning ways, with the careful way lower at each, and probabilities still summing to one after pruning in 1,000 contexts. |
| With pruning compared | Tune mixing weights automatically by repeated re-estimation on held-out text, allow different weights for frequent and rare contexts, and show held-out likelihood rising each round. | The printed held-out log likelihood rises every round until it levels off, and the final weights give test perplexity at or below a grid search over single weights. |
| Where words behave alike | Group words into classes by the company they keep, build a class-based model, and mix it with the word model. | With 200 classes, words the generator gave the same hidden role end up together more often than chance by a printed score, and the mix lowers perplexity when training text is cut to a tenth. |
| Should recent words matter more | Add a cache that raises the probability of words seen in the last few hundred words of the same document, with its weight tuned on held-out text. | On documents generated with topic bursts the cached model's perplexity is lower than without, and on text without bursts the tuned weight is near zero. |
| Now that there are many model variants | Say whether differences are real: split the test text into 50 parts, give per-part results, and report whether one model beats another more often than chance could explain. | The report prints wins out of 50 parts and a significance figure for three model pairs, and two builds of the same model are reported as not different. |
| To end with the full chain | Run a drill from raw text to report on 50,000,000 words: tokenise, count, build, prune, mix, tune and evaluate, printing the time, peak memory and file sizes of every stage. | The drill prints a line per stage with time, memory and size, finishes within the memory limit, and the report's perplexity is within a stated margin of the generator's best possible. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/RUST_50.md)
