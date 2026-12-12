# spelling-and-grammar-checker — Spelling and grammar checker

## Persona

Manuscript editor who tests each change on realistic made-up chapters with planted mistakes and reports what the checker printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am an editor who checks book-length manuscripts on a machine with no connection, and I need a checker I can run from the command line. Good suggestions are hard: the right word has to come first among hundreds of near misses, word forms multiply the dictionary, and mistakes such as their for there are real words that only the surrounding words reveal. It also has to cope with quotes, abbreviations, numbers and invented names without drowning me in false alarms, and get through a 200,000-word manuscript in seconds. The product needs dictionaries with word-form rules, ranked suggestions, sentence splitting, a grammar rule language, context checks, house style lists, personal dictionaries, batch runs, and correction reports with safe apply and undo.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Dictionary format and lookup** (add) | I want a dictionary file format and a command that tells me which words in a text file are not in the dictionary, with line and column. Build a starter word list of a few thousand common English words yourself and write a sample chapter with planted mistakes. | The command lists the 25 planted words, each with the line and column given in the answer file, and reports no word that is in the dictionary. | A self-written word list of about 4,000 common English words, a sample chapter of 2,000 words with 25 planted misspellings listed in an answer file, and a generated 300,000-entry dictionary for timing. | See S1 | None new |
| 2 | **Suggestions by edit distance** (add) | For each unknown word, suggest corrections: the closest dictionary words by number of single-letter changes, with two swapped neighbouring letters counted as one change. | For each of the 60 unknown words the suggestions are printed in order of fewest changes, the intended word is among them, and a word with two neighbouring letters swapped lists its correction at one change. | The 4,000-word list with a frequency number on each entry, a list of 60 unknown words with their intended words, and the 300,000-entry dictionary for timing. | See S2 | None new |
| 3 | **Word forms and affix rules** (add) | Listing every form of every word is hopeless. Let the dictionary hold base words with flags, and a rules file that says how endings and prefixes attach, so walk, walks, walked and walking come from one entry. | Walks, walked and walking are accepted from the single entry walk, and the 600-form test list gives accept or reject as marked. | A dictionary of 1,500 base words with flags, a rules file of 30 ending and prefix rules, and a test list of 600 forms marked right or wrong. | See S3 | None new |
| 4 | **Tokenising sentences** (add) | Grammar checks need the text cut into sentences and words properly. Split a manuscript into sentences and words and print them with their positions. | The output lists 180 sentences and every word with its line and column, and cutting the text at each printed position gives back the printed word. | A generated manuscript chapter of 3,000 words with a known count of 180 sentences, an abbreviation list of 50 entries, 300 hand-tagged sentences written for the test, and a generated 200,000-word manuscript. | See S4 | None new |
| 5 | **Grammar rule language** (add) | I want to write grammar rules as text rather than have them built in: a pattern over words and word classes, a message and a suggested replacement. Start with doubled words, a versus an, and subject and verb agreement in simple cases. | The checker reports the 37 planted mistakes, each with position, the rule's message and a suggested replacement, and reports nothing in the correct sentences. | A rule file with 3 starter rules, a test text of 200 sentences holding 15 doubled words, 12 wrong uses of a or an and 10 agreement mistakes, and a generated set of 500 rules for timing. | See S5 | None new |
| 6 | **Context-sensitive confusions** (add) | Catch real words used wrongly: their, there and they're; its and it's; affect and effect; then and than; to and too. Use the words around them to decide. | On 50 clear sentences per confusion set the wrong uses are flagged with the right word suggested and the right uses are left alone, as scored against the answer file. | A written set of 400 sentences using the five confusion sets, half right and half wrong with an answer file, and a folder of generated plain text of about 300,000 words for learning counts. | See S6 | None new |
| 7 | **House style lists** (add) | Our house has style rules: preferred spellings such as organise not organize, banned words and phrases, and terms that must be written one way. Let me keep these in a style file and have breaches reported. | The 60 planted breaches are reported with position, the style entry that was broken and the preferred form. | A style file with 40 preferred spellings, 25 banned words and phrases and 15 fixed terms, and a generated chapter of 4,000 words holding 60 planted breaches. | See S7 | None new |
| 8 | **Personal dictionaries and ignore rules** (add) | A novel has invented names and places. Let me add words to a personal dictionary per manuscript, and ignore a finding once or everywhere. | After a name is added to the personal dictionary it is no longer reported, a finding ignored once stays hidden only at that place, and one ignored everywhere disappears from the whole report. | A generated novel chapter of 5,000 words with 30 invented names and places used 400 times in all and 12 planted near-variants of those names, plus two editors' personal dictionaries of 50 words that differ on 8. | See S8 | None new |
| 9 | **Whole-manuscript batch run** (add) | Run everything over a whole book: a folder of 40 chapter files, about 200,000 words. Give me one combined result with counts by kind and by chapter. Generate such a manuscript with planted errors. | One run over the folder prints a combined result with a table of counts by kind and by chapter, where the row totals and column totals both equal the overall total. | A generated manuscript folder of 40 chapter files totalling about 200,000 words with 800 planted errors of 6 kinds recorded in an answer file. | See S9 | None new |
| 10 | **Correction reports and apply-with-undo** (add) | Write a report of findings I can go through, and let me apply chosen corrections to the files, with an undo that puts everything back exactly. | The report file lists all 150 findings with ids, after applying 40 chosen corrections the files hold the corrected words at those places, and after undo every file's fingerprint equals the original. | A generated folder of 5 chapter files of 3,000 words each with 150 findings, 20 of them on shared lines, and fingerprints of the original files. | See S10 | None new |

## Session plans

### S1 — Dictionary format and lookup (add)

**Turn-1 intent:** I want a dictionary file format and a command that tells me which words in a text file are not in the dictionary, with line and column. Build a starter word list of a few thousand common English words yourself and write a sample chapter with planted mistakes.

**Fixtures:** A self-written word list of about 4,000 common English words, a sample chapter of 2,000 words with 25 planted misspellings listed in an answer file, and a generated 300,000-entry dictionary for timing.

**Hidden checks:** The command lists the 25 planted words, each with the line and column given in the answer file, and reports no word that is in the dictionary.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle capitals properly: a word at the start of a sentence, headings in all capitals, and names that must be capitalised, so a place name in lower case is flagged. | A known word capitalised at the start of a sentence and words in an all-capitals heading are not reported, while a place name written in lower case is. |
| If words with apostrophes or hyphens are reported wrongly | Handle contractions, possessives and hyphenated compounds, treating curly and straight apostrophes the same. | A test list of 40 contractions, possessives and hyphenated compounds gives the same result with curly and with straight apostrophes, and none is split into wrong pieces in the output. |
| Once those are right | Skip things that are not words (numbers, dates, email-style addresses, file paths, words containing digits) with a setting for each. | A paragraph with numbers, dates, address-like strings, file paths and words containing digits gives no findings with the skip settings on, and each kind is reported again when its setting is turned off. |
| Once skipping works | Pack the dictionary into a compact file that loads fast, and refuse a damaged or outdated packed file with a clear message. | The packed file is smaller than the text dictionary and gives the same findings on the chapter, and a packed file with one changed byte or an old version number is refused with a message. |
| Once the packed file reopens | Support several dictionaries at once, such as general plus medical terms, and say which dictionary a word was found in. | With a general and a 200-entry medical dictionary loaded, a medical term is accepted, and the lookup output names which dictionary each word was found in. |
| If lookup against a generated 300,000-entry dictionary is slow or heavy on memory | Make it quick and lean, and report words checked per second and memory used. | The report prints words checked per second and memory used against the 300,000-entry dictionary before and after, with speed higher and memory lower. |

### S2 — Suggestions by edit distance (add)

**Turn-1 intent:** For each unknown word, suggest corrections: the closest dictionary words by number of single-letter changes, with two swapped neighbouring letters counted as one change.

**Fixtures:** The 4,000-word list with a frequency number on each entry, a list of 60 unknown words with their intended words, and the 300,000-entry dictionary for timing.

**Hidden checks:** For each of the 60 unknown words the suggestions are printed in order of fewest changes, the intended word is among them, and a word with two neighbouring letters swapped lists its correction at one change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Rank suggestions better: prefer common words using a frequency number in the dictionary, and prefer slips between keys that sit next to each other on a keyboard. | For a misspelling with two candidates at the same distance the more common word is printed first, and a slip between two neighbouring keys ranks above a slip between distant keys. |
| If the right word is often not first | Build a test list of 500 misspellings with known answers, report how often the right word is first and in the top five, and then improve the score. | The report on a written list of 500 misspellings prints the share where the right word is first and in the top five, before and after the improvement, with both shares higher afterwards. |
| Once ranking is measured | Add sound-alike suggestions, so a word spelt the way it sounds still finds the right entry. | A list of 40 words spelt the way they sound each has the right entry among its suggestions, though it is more than two changes away. |
| Once sound-alikes work | Suggest splitting words that were run together and joining words that were wrongly split. | Thirty run-together pairs get the split form as a suggestion, and thirty wrongly split words get the joined form. |
| Once splitting and joining work | Keep the capital pattern of the original word in suggestions, and never offer a word from a do-not-suggest list. | A misspelling with a capital first letter and one in all capitals get suggestions in the same pattern, and a word on the do-not-suggest list never appears in the output for the 500-word test list. |
| If a suggestion against the 300,000-entry dictionary takes more than a few thousandths of a second | Make suggestions quick without losing answers on the test list, and report timings. | The timing report shows time per suggestion against the 300,000-entry dictionary before and after, with the after time under the stated limit and the test list scores no lower. |

### S3 — Word forms and affix rules (add)

**Turn-1 intent:** Listing every form of every word is hopeless. Let the dictionary hold base words with flags, and a rules file that says how endings and prefixes attach, so walk, walks, walked and walking come from one entry.

**Fixtures:** A dictionary of 1,500 base words with flags, a rules file of 30 ending and prefix rules, and a test list of 600 forms marked right or wrong.

**Hidden checks:** Walks, walked and walking are accepted from the single entry walk, and the 600-form test list gives accept or reject as marked.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle spelling changes at the join (doubled consonants, a dropped e, y turning to ies) with conditions on how the base word ends. | Stopped, making and carries are accepted while stoped, makeing and carrys are rejected. |
| If wrong forms such as goed are accepted | Support irregular forms and let an entry forbid specific generated forms. | Went is accepted and goed is rejected, and an entry that forbids one generated form no longer accepts that form. |
| Once irregular forms work | Allow a prefix and an ending together and two endings in a row, with rules about which combinations are allowed. | A form with a prefix and an ending and a form with two endings in a row are accepted, while a combination the rules do not allow is rejected. |
| Once combinations work | Add a command that lists all forms of a base word, and one that explains how a given word was recognised: its base and the rules used. | The forms command for a base word prints the full expected list, and the explain command prints the base word and the names of the rules used for a given form. |
| Once the explain command works | Add compound words made by joining dictionary words, with rules on which words may come first, in the middle or last and a minimum part length, so nonsense is not accepted. | Twenty compounds built from allowed parts are accepted, and twenty nonsense joins with a part too short or in a wrong position are rejected. |
| Once compounds work | Make suggestions work through the rules, so a misspelt form of a base word is still corrected, without expanding the whole dictionary in memory. | A misspelt form such as walkking gets walking as a suggestion, and the report shows memory use stays close to the size of the base dictionary rather than the full list of forms. |

### S4 — Tokenising sentences (add)

**Turn-1 intent:** Grammar checks need the text cut into sentences and words properly. Split a manuscript into sentences and words and print them with their positions.

**Fixtures:** A generated manuscript chapter of 3,000 words with a known count of 180 sentences, an abbreviation list of 50 entries, 300 hand-tagged sentences written for the test, and a generated 200,000-word manuscript.

**Hidden checks:** The output lists 180 sentences and every word with its line and column, and cutting the text at each printed position gives back the printed word.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Do not break sentences at abbreviations, initials, decimal numbers and ellipses; use an abbreviation list I can extend. | A test paragraph with 30 abbreviations, initials, decimal numbers and ellipses splits into the expected 12 sentences, and adding a new abbreviation to the list removes one wrong break. |
| If quoted speech is split wrongly | Handle sentences that end inside quotation marks and brackets, and dialogue with a speaker tag after the quote. | Twenty dialogue cases, with sentences ending inside quotation marks or brackets and with a speaker tag after the quote, split into the expected sentences. |
| Once dialogue splits well | Keep exact positions through awkward text (tabs, accented letters, characters stored in several bytes, different line endings) so line and column are always right. | For a file with tabs, accented letters, several-byte characters and both kinds of line ending, the line and column of every word match values worked out by a separate simple counter. |
| Once positions hold | Recognise structure: headings, list items, block quotes, and passages marked to be left alone. | On a file with 5 headings, 12 list items, 3 block quotes and 2 passages marked to be left alone, the output labels each kind with the right count. |
| Once structure works | Tag each word with a likely word class such as noun, verb or adjective, from marks in the dictionary plus simple context rules, and measure accuracy on 300 hand-tagged sentences you write. | The tagger's accuracy on the 300 hand-tagged sentences is printed as a percentage and is at or above the stated target. |
| If a 200,000-word manuscript takes more than a couple of seconds to split | Make it quick and report words per second. | The timing report prints words per second for the 200,000-word manuscript before and after, with the after time under two seconds. |

### S5 — Grammar rule language (add)

**Turn-1 intent:** I want to write grammar rules as text rather than have them built in: a pattern over words and word classes, a message and a suggested replacement. Start with doubled words, a versus an, and subject and verb agreement in simple cases.

**Fixtures:** A rule file with 3 starter rules, a test text of 200 sentences holding 15 doubled words, 12 wrong uses of a or an and 10 agreement mistakes, and a generated set of 500 rules for timing.

**Hidden checks:** The checker reports the 37 planted mistakes, each with position, the rule's message and a suggested replacement, and reports nothing in the correct sentences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let patterns use optional words, alternatives, gaps of up to a set number of words, word classes, base forms and negation. | Test rules using an optional word, alternatives, a gap of up to three words, a word class, a base form and negation each match their listed example sentences and not their counter-examples. |
| If a rule fires on correct sentences | Add exceptions to rules, and good and bad example sentences inside each rule that are checked automatically. | A rule with an exception stops firing on the correct sentence it used to flag, and a rule whose own good or bad example gives the wrong result is reported when rules are loaded. |
| Once examples are checked | Let suggestions be built from the matched words: change the form of a matched verb, reorder words, keep capitals. | Suggestions built from the match change a verb to the right form, swap two words and keep a capital first letter, for 15 test sentences with expected output. |
| Once built suggestions work | Report mistakes in a rule file with line numbers, and flag rules that can never match. | A rule file with 4 planted mistakes prints each with its line number, and a rule whose pattern can never match is flagged. |
| Once rule files are checked | Add punctuation and spacing rules: a space before a comma, a missing space after a full stop, unpaired brackets and quotes, mixed quote styles. | A text with a space before a comma, a missing space after a full stop, an unpaired bracket, an unpaired quote and mixed quote styles gives one finding for each. |
| If 500 rules make checking slow | Make checking with 500 rules quick on the 200,000-word manuscript and report timings. | The timing report shows checking time with 500 rules on the 200,000-word manuscript before and after, with the after time lower and the same findings. |

### S6 — Context-sensitive confusions (add)

**Turn-1 intent:** Catch real words used wrongly: their, there and they're; its and it's; affect and effect; then and than; to and too. Use the words around them to decide.

**Fixtures:** A written set of 400 sentences using the five confusion sets, half right and half wrong with an answer file, and a folder of generated plain text of about 300,000 words for learning counts.

**Hidden checks:** On 50 clear sentences per confusion set the wrong uses are flagged with the right word suggested and the right uses are left alone, as scored against the answer file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Use the word classes around the word, not just the neighbouring words themselves. | Sentences where the neighbouring words were not seen before but their word classes decide are now flagged correctly, raising the printed hit count on the test set. |
| If correct uses are flagged too often | Build a test set of 400 sentences, half right and half wrong, report hits and false alarms per word pair, and tune until false alarms are under a stated rate. | The report on the 400 sentences prints hits and false alarms per word pair, and the false alarm rate is under the stated figure. |
| Once results are measured | Learn counts of word pairs and triples from any folder of plain text, save them compactly, and use them to score which word of a confusion set fits best. | After learning from the text folder, the saved counts file is smaller than the stated limit and the scores on the 400 sentences are no lower than before. |
| Once counts are used | Give each finding a confidence and let me set a threshold below which nothing is reported. | Every finding prints a confidence between 0 and 1, and raising the threshold never increases the number of findings. |
| Once confidence works | Let me define my own confusion sets in a file, including typing slips that make real words, such as form and from or trail and trial. | With a file defining form and from, and trail and trial, 20 planted wrong uses of those words are reported. |
| Once my own sets work | Catch wrong word forms after helper verbs, such as could of and have went, and less used with things that are counted. | Sentences with could of and have went are flagged with could have and have gone suggested, and less used with a counted noun is flagged with fewer suggested. |

### S7 — House style lists (add)

**Turn-1 intent:** Our house has style rules: preferred spellings such as organise not organize, banned words and phrases, and terms that must be written one way. Let me keep these in a style file and have breaches reported.

**Fixtures:** A style file with 40 preferred spellings, 25 banned words and phrases and 15 fixed terms, and a generated chapter of 4,000 words holding 60 planted breaches.

**Hidden checks:** The 60 planted breaches are reported with position, the style entry that was broken and the preferred form.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Apply a preferred spelling to all forms of a word, so one entry covers organise, organised, organising and organisation. | With one entry for organise, the forms organized, organizing and organization are each reported with the matching preferred form. |
| If quoted material and titles are flagged | Skip direct quotations, titles and marked passages, each of which I can switch on or off. | Breaches inside direct quotations, titles and marked passages are not reported with skipping on, and are reported again when each switch is turned off. |
| Once skipping works | Add number and date style: spell out one to nine, thousands separators, date format, ranges, and units with or without a space. | A test paragraph with 20 number and date style breaches (digits under ten, missing thousands separators, wrong date form, ranges and unit spacing) gives 20 findings. |
| Once number style works | Add consistency checks that need no rule: the same word hyphenated two ways, capitalised two ways or spelt two ways in one manuscript, reporting the less common uses. | A manuscript using one word hyphenated two ways, capitalised two ways and spelt two ways gets a finding for the less common form of each, with counts of both forms. |
| Once consistency checks work | Add punctuation style: the comma before and in a list, single or double quotes with nesting, dash style, and full stops in abbreviations. | A test text gives findings for a missing list comma, wrong nested quote marks, the wrong dash and full stops in abbreviations according to the style file's settings. |
| Once punctuation style works | Support layered style files (house, imprint and book) where later ones override earlier ones, and report which file each finding came from. | With house, imprint and book style files, a term set differently in the book file follows the book setting, and each finding names the file it came from. |

### S8 — Personal dictionaries and ignore rules (add)

**Turn-1 intent:** A novel has invented names and places. Let me add words to a personal dictionary per manuscript, and ignore a finding once or everywhere.

**Fixtures:** A generated novel chapter of 5,000 words with 30 invented names and places used 400 times in all and 12 planted near-variants of those names, plus two editors' personal dictionaries of 50 words that differ on 8.

**Hidden checks:** After a name is added to the personal dictionary it is no longer reported, a finding ignored once stays hidden only at that place, and one ignored everywhere disappears from the whole report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Added words should take endings: adding a name accepts its possessive and plural, and I can give a model word for other forms. | After a name is added, its possessive and plural are accepted, and a word added with a model word accepts the same endings as the model. |
| If an ignore stops working after the text is edited | Tie each ignore to the surrounding words rather than the position, so it survives edits. | After 10 lines are inserted above an ignored finding and the text is rechecked, the finding is still ignored. |
| Once ignores survive edits | Support marks inside the manuscript that turn checking off and on for a passage or for a single rule. | Findings inside a passage between off and on marks are not reported, and a mark for a single rule hides only that rule's findings there. |
| Once marks in the text work | Propose candidates for the personal dictionary, meaning unknown capitalised words used many times the same way, and flag near-variants of them as probable misspellings of the name. | The candidate list holds the unknown capitalised words used at least 5 times, and the 12 planted near-variants are flagged as probable misspellings of the name they resemble. |
| Once candidates are proposed | Merge personal dictionaries from two editors and report where they disagree. | Merging the two editors' dictionaries gives one file with every agreed word and a report listing the 8 words on which they disagree. |
| Once merging works | Keep settings in a project file (which dictionaries, style files, rules on or off, severity per rule) checked on load with clear errors. | A project file naming dictionaries, style files and rule settings is applied on load, and one with an unknown rule name or a missing file is refused with a message naming the entry. |

### S9 — Whole-manuscript batch run (add)

**Turn-1 intent:** Run everything over a whole book: a folder of 40 chapter files, about 200,000 words. Give me one combined result with counts by kind and by chapter. Generate such a manuscript with planted errors.

**Fixtures:** A generated manuscript folder of 40 chapter files totalling about 200,000 words with 800 planted errors of 6 kinds recorded in an answer file.

**Hidden checks:** One run over the folder prints a combined result with a table of counts by kind and by chapter, where the row totals and column totals both equal the overall total.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Score the run against the planted errors: report found, missed and false alarms by kind. | The score report prints found, missed and false alarm counts per kind against the answer file, and found plus missed equals 800. |
| If the run takes more than a few seconds | Use all processor cores with the same results in the same order, and report timings. | The combined result file is byte for byte the same with 1 core and with all cores, and the printed timings show the all-core run is faster. |
| Once the run is quick | On a second run only recheck chapters that changed, and say what is new and what was fixed since the last run. | After 2 chapters are edited, the second run's log shows only those 2 were rechecked and the output lists which findings are new and which were fixed. |
| Once second runs work | Add checks across chapters: a character's name spelt differently, and a term's style drifting from early chapters to late ones. | The cross-chapter check reports the planted character name spelt two ways in different chapters and the planted term whose style changes after chapter 20. |
| Once cross-chapter checks work | Cope with bad input: a file that is not valid text, an empty file, a single line of five million characters; report it and carry on. | With a file that is not valid text, an empty file and a single line of five million characters added to the folder, the run reports each and still finishes the other 40 chapters. |
| Once bad input is handled | Add severity levels, filters by rule and chapter, a cap on repeated identical findings, and an exit code scripts can use. | Filters by rule and chapter cut the output to matching findings, the cap limits repeats of one finding to the set number with a count of the rest, and the exit code is non-zero only when findings at or above the chosen severity exist. |

### S10 — Correction reports and apply-with-undo (add)

**Turn-1 intent:** Write a report of findings I can go through, and let me apply chosen corrections to the files, with an undo that puts everything back exactly.

**Fixtures:** A generated folder of 5 chapter files of 3,000 words each with 150 findings, 20 of them on shared lines, and fingerprints of the original files.

**Hidden checks:** The report file lists all 150 findings with ids, after applying 40 chosen corrections the files hold the corrected words at those places, and after undo every file's fingerprint equals the original.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me accept or reject findings in a decisions file (all of a rule, all of a word, or one at a time) and apply only the accepted ones. | With a decisions file accepting all of one rule, all of one word and 5 single findings, only those corrections appear in the files and the rejected ones are unchanged. |
| If several fixes on one line garble the text | Apply overlapping and same-line corrections safely, refusing truly conflicting ones with a message. | Lines with 3 separate fixes come out with all 3 applied correctly, and two fixes that overlap on the same words are refused with a message naming both. |
| Once applying is safe | Before applying, confirm the file has not changed since it was checked, and refuse or re-match if it has. | After a file is edited since the check, applying to it is refused, or with the re-match option the fixes land at the moved positions and the output says which. |
| Once that guard works | Undo any single applied batch even after later batches when the text allows, and explain when it cannot be done. | After two batches, undoing the first alone restores its words while the second batch's changes stay, and when a later batch changed the same words the undo is refused with an explanation. |
| Once undo holds | Write a change list for the author: before and after for each change with a few words of context, grouped by chapter, plus summary counts. | The change list groups changes by chapter with before and after text and a few words of context, and its summary counts equal the number of applied corrections. |
| Once the change list prints | After applying, recheck and report any new findings that the corrections themselves caused. | The recheck after applying prints any new findings at the corrected places, and a planted correction that creates a doubled word is among them. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
