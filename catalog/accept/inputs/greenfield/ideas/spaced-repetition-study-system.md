# spaced-repetition-study-system — Spaced repetition study system

## Persona

Language learner who tries each feature on a generated collection of realistic cards and review history and reports what was printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am learning two languages and need a terminal study system for many thousands of vocabulary cards. The difficulty is in the scheduling: showing each card just before I would forget it, coping with missed days and backlogs, and learning from my own review history rather than fixed numbers. I need cards and decks stored in files, a scheduling method, timed review sessions, templates that make several cards from one note, import and export, statistics, tuning of the scheduler from my history, detection of troublesome and duplicate cards, merging of two copies of a collection, and simulations of future workload and retention.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Cards and decks** (add) | I want notes with fields like word, meaning and example sentence, grouped into decks that can nest. Give me commands to add, edit, find and list them, saved to a collection file that reopens, with a generated sample of a few thousand notes. | The list command reports 3,000 notes, a find on a planted word returns its note, and after saving and reopening the collection file the listing is identical. | A generated collection of 3,000 notes with word, meaning and example fields built from made-up words, spread over 12 decks nested up to three deep. | See S1 | None new |
| 2 | **Scheduling algorithm** (add) | Now the heart of it. After each review I grade a card as again, hard, good or easy, and the system must decide when to show it next so that well-known cards come back at growing intervals. | For a card graded good each time the printed intervals grow at every step, a grade of again shortens the next interval, and easy gives a longer interval than good from the same state. | Two hundred generated cards and a scripted run of 2,000 graded reviews over 120 simulated days using all four grades. | See S2 | None new |
| 3 | **Review sessions** (add) | Let me actually study in the terminal: show the front, wait for me, show the back, take my grade, and move on until today's cards are done. | Running the session with keystrokes piped in shows each front before its back, ends with a line saying no cards are left today, and the due count afterwards is zero. | A generated deck with 30 cards due today and 10 new cards, and an answer script file holding 40 grades. | See S3 | None new |
| 4 | **Card templates** (add) | One note should make several cards, for example word to meaning and meaning to word. Let me define templates for a note type that say what goes on the front and back. | The collection holds 1,000 cards, two per note, and printing a card shows the template's front and back with the note's field values filled in. | One generated note type with four fields and two templates, and 500 notes of that type. | See S4 | None new |
| 5 | **Import and export** (add) | I need to get word lists in and my collection out. Import notes from delimited text files and export them back. | Import adds 2,000 notes, and exporting them writes a file whose rows equal the original when the two are sorted and compared. | A generated tab-separated word list of 2,000 rows with three columns, with made-up words and meanings. | See S5 | None new |
| 6 | **Statistics** (add) | Show me how my studying is going: how much I review, how well I remember, and what is coming up. | The statistics command prints review counts, recall share and upcoming due counts, and the total reviews shown equals 20,000. | A generated review history of 20,000 reviews over 180 days on 3,000 cards, with time taken and grade for each. | See S6 | None new |
| 7 | **Scheduler tuning from history** (add) | The scheduler uses fixed numbers that may not suit me. Use my own review history to fit those numbers so the predicted chance of remembering matches what really happened. | The fit command prints new scheduler numbers and an error figure for them that is lower than the error for the defaults on the same history. | A generated history of 50,000 reviews on 4,000 cards made by a simulated learner whose memory numbers differ from the scheduler defaults. | See S7 | None new |
| 8 | **Leech and duplicate detection** (add) | Some cards I keep failing and some notes I have entered twice. Find both for me. | The leech list holds exactly the 40 planted cards and the duplicate list holds exactly the 60 planted pairs. | A generated collection of 5,000 notes with 40 cards planted with 8 or more lapses and 60 exact duplicate note pairs. | See S8 | None new |
| 9 | **Sync and merge of two copies** (add) | I study on two machines and each has its own copy of the collection. Merge the two copies so no review and no edit is lost. | The merged collection holds 11,100 review entries and all 90 edits, and nothing from either side is missing from a comparison against both inputs. | Two generated copies of a 2,000-note collection that share 10,000 review log entries, with 600 further reviews and 50 note edits on one side and 500 reviews and 40 edits on the other. | See S9 | None new |
| 10 | **Retention simulation reports** (add) | Before I change my study habits I want to see the consequences. Simulate months of future study and report workload and how much I would actually know. | The simulation prints a figure for each month of reviews per day and cards known, and the same seed gives the same output twice. | A generated collection of 3,000 cards with their schedules, a set of fitted memory numbers, and a study plan of 20 new cards a day. | See S10 | None new |

## Session plans

### S1 — Cards and decks (add)

**Turn-1 intent:** I want notes with fields like word, meaning and example sentence, grouped into decks that can nest. Give me commands to add, edit, find and list them, saved to a collection file that reopens, with a generated sample of a few thousand notes.

**Fixtures:** A generated collection of 3,000 notes with word, meaning and example fields built from made-up words, spread over 12 decks nested up to three deep.

**Hidden checks:** The list command reports 3,000 notes, a find on a planted word returns its note, and after saving and reopening the collection file the listing is identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add tags, suspending and unsuspending, and moving notes between decks, with nested deck counts that include sub-decks. | Each parent deck count equals its own notes plus those of its sub-decks, and suspending, unsuspending, tagging and moving a note each show in the list afterwards. |
| If text with accents, non-Latin script or line breaks comes back changed | Store and print any text exactly as entered and align the list columns by display width. | Notes holding accented letters, non-Latin script and line breaks print back byte for byte, and the column separators in the list fall at the same display column on every row. |
| Once listing is correct | Make saving safe against a cut-off write, keep one backup copy, and refuse a damaged file with a message that says where it went wrong. | A cut-off save leaves the old file readable, one backup file exists, and a file with bytes altered is refused with the position of the damage. |
| Once saving is safe | Add a find command with conditions on deck, tag, field text and state, combined with and, or and not. | Ten find queries mixing deck, tag, field text and state with and, or and not return the id sets produced by a plain loop in the test. |
| If loading 50,000 notes is slow | Measure load, find and save on a 50,000-note sample and bring each under a second, reporting before and after. | On a 50,000-note sample the output prints load, find and save times before and after, with each after figure under one second. |
| Once it is fast | Add bulk edits from a find result: add or remove a tag, move deck, replace text in a field, with a preview and an undo of the last bulk edit. | A bulk tag, move and replace each print a preview count that matches the number of notes changed, and undo returns the collection to its earlier checksum. |

### S2 — Scheduling algorithm (add)

**Turn-1 intent:** Now the heart of it. After each review I grade a card as again, hard, good or easy, and the system must decide when to show it next so that well-known cards come back at growing intervals.

**Fixtures:** Two hundred generated cards and a scripted run of 2,000 graded reviews over 120 simulated days using all four grades.

**Hidden checks:** For a card graded good each time the printed intervals grow at every step, a grade of again shortens the next interval, and easy gives a longer interval than good from the same state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give new cards short learning steps within the day before they graduate to day intervals, and send a forgotten card back through relearning steps. | A new card passes through same-day steps measured in minutes before its first day interval, and a forgotten review card shows relearning steps before returning to days. |
| If intervals grow the same way for every card | Keep a per-card difficulty and a memory strength that change with each grade, and base the next interval on a target chance of remembering. | Two cards with different grade histories hold different difficulty and strength values, and the predicted recall at each card's due date is within a small margin of the target. |
| Once strength and difficulty are tracked | Handle late reviews properly: a card remembered long after it was due should gain more than one reviewed on time. | A card remembered 20 days late gets a longer next interval and higher strength than the same card remembered on its due date. |
| Once late reviews are handled | Spread due dates slightly so cards learned together do not all return on the same day, repeatable from a seed. | A hundred cards learned on one day come due across several days, and the spread is identical for the same seed. |
| If a day boundary at midnight cuts an evening session in two | Let me set the hour at which a study day starts and handle a change of time zone without losing or doubling a day. | With the day start at 04:00 a review at 01:30 counts for the previous study day, and a test that shifts the time zone by eight hours shows each day counted once. |
| Once day boundaries work | Add daily limits for new cards and reviews per deck with a clear rule for which cards wait, and a command that previews the next intervals for each possible grade. | With limits of 10 new and 50 reviews the session queue holds no more than that per deck and the waiting cards are listed, and the preview prints four intervals for one card in rising order from again to easy. |

### S3 — Review sessions (add)

**Turn-1 intent:** Let me actually study in the terminal: show the front, wait for me, show the back, take my grade, and move on until today's cards are done.

**Fixtures:** A generated deck with 30 cards due today and 10 new cards, and an answer script file holding 40 grades.

**Hidden checks:** Running the session with keystrokes piped in shows each front before its back, ends with a line saying no cards are left today, and the due count afterwards is zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make the session scriptable from a file of answers so it can be tested without typing, and print a summary of cards seen, grades and time at the end. | A session driven by the answer file ends with a summary whose cards seen, grade counts and time match the script. |
| If quitting mid-session loses the reviews done so far | Write each review to a log as it happens and recover an interrupted session on the next start. | A session killed after 15 answers has 15 log entries, and the next start reports the recovery and shows 25 cards left. |
| Once the log is safe | Add undo of the last several answers, restoring the card's schedule exactly. | After undoing the last five answers, the due date, interval, difficulty and strength of those five cards equal their saved values from before. |
| Once undo works | Add a typed-answer mode that compares what I typed with the expected answer, shows the differences character by character, and suggests a grade. | A typed answer with one wrong letter prints a character-by-character comparison marking that position and suggests hard or again, and an exact answer suggests good. |
| If learning cards due in a few minutes are shown at the wrong time | Order the queue so short learning steps are shown when due, mixed with reviews and new cards by a rule I can set. | In the logged order no learning card is shown before its step time, and changing the mix rule changes the order of reviews and new cards as set. |
| Once ordering works | Add a cram mode for a tag or deck that does not change the real schedule, and a catch-up mode that spreads a backlog of thousands of overdue cards over a chosen number of days. | After a cram of 50 cards the schedule checksum is unchanged, and catch-up of 3,000 overdue cards over 10 days queues about 300 a day. |

### S4 — Card templates (add)

**Turn-1 intent:** One note should make several cards, for example word to meaning and meaning to word. Let me define templates for a note type that say what goes on the front and back.

**Fixtures:** One generated note type with four fields and two templates, and 500 notes of that type.

**Hidden checks:** The collection holds 1,000 cards, two per note, and printing a card shows the template's front and back with the note's field values filled in.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support conditional parts that appear only when a field is filled in, and skip making a card whose front would be empty. | For 60 notes with an empty example field the conditional part is absent from the printed card, and notes whose front would be empty get no card, with the skipped count shown. |
| If a template with an unknown field name is accepted | Reject it with the template name, the position and the unknown field, and list the valid fields. | A template naming an unknown field is rejected with the template name, the character position, the bad field and the list of valid fields. |
| Once conditions work | Add fill-in-the-gap cards: mark several gaps in a sentence and get one card per gap, with optional hints. | A sentence with three marked gaps yields three cards, each hiding one gap and showing its hint when one was given. |
| Once gap cards work | When I change a template or add one to a note type, add or remove cards for all existing notes while keeping the schedule of cards that remain. | Adding a third template raises the card count by 500 and removing it lowers it by 500, and the schedules of the remaining cards are unchanged by checksum. |
| If sibling cards from one note appear in the same session | Hold back a card when a sibling was reviewed today, and say how many were held back. | In a scripted session no two cards from one note appear, and the summary says how many were held back. |
| Once siblings are held back | Add simple text filters in templates such as show only the first letter as a hint, hide text in brackets, and lower-case, with tests on 5,000 notes for speed. | Tests show the first-letter hint, bracket hiding and lower-case filters give the expected text, and rendering 5,000 notes prints a time under the stated limit. |

### S5 — Import and export (add)

**Turn-1 intent:** I need to get word lists in and my collection out. Import notes from delimited text files and export them back.

**Fixtures:** A generated tab-separated word list of 2,000 rows with three columns, with made-up words and meanings.

**Hidden checks:** Import adds 2,000 notes, and exporting them writes a file whose rows equal the original when the two are sorted and compared.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect the separator and quoted fields containing separators and line breaks, let me map columns to fields, and report each rejected row with its reason. | Files using commas, semicolons and tabs are each detected, quoted fields holding separators and line breaks arrive whole, and 25 planted bad rows are reported with row number and reason. |
| If importing the same file twice doubles the notes | Match on a chosen key field and offer to skip, update or add for existing notes, with a count of each. | Importing the same file again with skip adds nothing, and with update the output counts skipped, updated and added notes matching the planted changes. |
| Once updates work | Keep the schedule of existing cards when their note is updated by an import, and show a preview before anything is written. | The preview lists the notes that would change while the collection checksum stays the same, and after the real import the due dates of updated cards are unchanged. |
| Once previews work | Add a full export of one deck with notes, templates, schedule and review history into a single package file, and import of that package into another collection. | A package exported from one deck and imported into an empty collection gives the same counts of notes, templates, cards and history entries, and the same due dates. |
| If a package made by a newer version is opened | Refuse it with a clear version message instead of half-importing it. | A package whose version number is set one higher is refused with a message naming both versions, and the collection is untouched. |
| Once packages work | Import a 100,000-row file without holding it all in memory, with a progress count and timing in the output. | Importing a generated 100,000-row file prints progress counts and a time, and reported peak memory stays well under the file size. |

### S6 — Statistics (add)

**Turn-1 intent:** Show me how my studying is going: how much I review, how well I remember, and what is coming up.

**Fixtures:** A generated review history of 20,000 reviews over 180 days on 3,000 cards, with time taken and grade for each.

**Hidden checks:** The statistics command prints review counts, recall share and upcoming due counts, and the total reviews shown equals 20,000.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print reviews per day, time per day, and the share of each grade for the last 30 days, with text bar charts and the numbers beside them. | For the last 30 days the per-day counts and minutes match the history, the four grade shares sum to 100 percent, and each text bar's length is in proportion to the number beside it. |
| If remembering is reported as one overall percentage | Split it into learning, young and mature cards, and by deck and by hour of day. | Recall is printed for learning, young and mature cards, per deck and per hour of day, and each matches a separate count from the history. |
| Once splits work | Forecast the number of cards due each day for the next 90 days, including the new cards I will add at the current daily limit. | The 90-day forecast for the first day equals the cards actually due then plus the daily new-card limit, and each day's figure is printed. |
| Once the forecast works | Show the spread of intervals, difficulty and memory strength across the collection as text histograms with medians and quartiles. | The histograms for interval, difficulty and strength each have bin counts that sum to the card count, and the medians and quartiles match values worked out by sorting. |
| If statistics over a long history are slow | Generate a history of two million reviews and keep per-day summaries so every report returns quickly, proving the summaries match a full recount. | On a generated two-million-review history each report's time is printed, and every figure from the per-day summaries equals a full recount. |
| Once summaries are fast | Add streaks, a year grid of activity printed in text, and export of every statistic as comma-separated values. | The current and longest streaks match planted runs of days, the year grid has one cell per day, and the comma-separated export holds the same numbers as the text reports. |

### S7 — Scheduler tuning from history (add)

**Turn-1 intent:** The scheduler uses fixed numbers that may not suit me. Use my own review history to fit those numbers so the predicted chance of remembering matches what really happened.

**Fixtures:** A generated history of 50,000 reviews on 4,000 cards made by a simulated learner whose memory numbers differ from the scheduler defaults.

**Hidden checks:** The fit command prints new scheduler numbers and an error figure for them that is lower than the error for the defaults on the same history.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Measure how good the current numbers are: compare predicted and actual recall in bands and print a calibration table and an overall error figure. | The calibration table has ten bands with predicted and actual recall and review counts that sum to the history size, plus one overall error figure. |
| If fitting only tries a handful of settings | Fit all the scheduler numbers by a step-by-step search that lowers the error, written with plain arithmetic, and show the error falling. | The fit log prints the error at each step, the sequence never rises, and the search code uses no outside library. |
| Once the fit improves the error | Hold back the most recent part of the history as a test and report the error on it, so I can see the fit is not just memorising the past. | With the latest 20 percent held back, the error on that part is printed for both default and fitted numbers and the fitted one is lower. |
| Once the held-back check works | Fit separate numbers for decks with enough history and fall back to the overall numbers for small decks, saying which was used. | Decks above the set history size get their own numbers and smaller decks are marked as using the overall numbers. |
| If generated history gives a suspiciously perfect fit | Make the sample history from a hidden true memory model with noise, and show how close the fitted numbers come to the hidden ones. | On history made from a hidden model with noise, each fitted number is printed beside the hidden one and falls within the stated margin. |
| Once the fit recovers the hidden numbers | Let me choose a target recall, show the daily workload each target would cause, apply new numbers to future reviews only, and keep the old ones so I can switch back. | A table shows daily workload for three target recall levels rising with the target, already-logged reviews are unchanged after applying new numbers, and switching back restores the old ones. |

### S8 — Leech and duplicate detection (add)

**Turn-1 intent:** Some cards I keep failing and some notes I have entered twice. Find both for me.

**Fixtures:** A generated collection of 5,000 notes with 40 cards planted with 8 or more lapses and 60 exact duplicate note pairs.

**Hidden checks:** The leech list holds exactly the 40 planted cards and the duplicate list holds exactly the 60 planted pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Flag a card as troublesome after a set number of lapses, tag it, optionally suspend it, and list such cards with their lapse history. | With the threshold at 8 the 40 cards are tagged, are suspended when that option is on, and each is listed with the dates of its lapses. |
| If only exact duplicates are found | Find near-duplicates that differ by case, accents, spacing, punctuation or a small typing difference, and show each pair with a similarity figure. | Eighty planted pairs differing by case, accents, spacing, punctuation or one typed letter are all found with a similarity figure, and 50 planted unrelated pairs are not. |
| Once near-duplicates are found | Make the comparison fast enough for 50,000 notes without comparing every pair, and report timing. | On 50,000 notes the near-duplicate run prints its time and the number of pairs compared, which is far below the number of all pairs, and it still finds every planted pair. |
| Once it is fast | Merge a duplicate pair into one note: combine fields and tags, keep the better review history, and repoint nothing to the removed note. | After merging a pair one note remains with the combined fields and tags and the longer review history, and the collection check finds nothing pointing at the removed note. |
| If troublesome cards share a cause | Find pairs of cards I confuse with each other, such as similar words whose failures happen close together, and list them as interference groups. | Ten planted pairs of similar words whose failures fall within a minute of each other are listed as interference groups, and no group holds an unrelated card. |
| Once interference groups are listed | Add a collection check that also finds notes with empty required fields, cards without a note, impossible due dates and history entries pointing at nothing, with a repair option. | The collection check reports the planted counts of empty required fields, cards without notes, impossible due dates and dangling history entries, and reports zero after repair. |

### S9 — Sync and merge of two copies (add)

**Turn-1 intent:** I study on two machines and each has its own copy of the collection. Merge the two copies so no review and no edit is lost.

**Fixtures:** Two generated copies of a 2,000-note collection that share 10,000 review log entries, with 600 further reviews and 50 note edits on one side and 500 reviews and 40 edits on the other.

**Hidden checks:** The merged collection holds 11,100 review entries and all 90 edits, and nothing from either side is missing from a comparison against both inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Combine the review logs from both sides without doubling shared entries and rebuild each card's schedule from its merged history. | No review entry appears twice, and each card's schedule equals the one given by replaying its merged history from the start. |
| If a note edited on both sides ends up with only one side's text | Merge field by field using the last-change time of each field, and report true conflicts where the same field changed on both sides. | A note with different fields edited on each side keeps both edits, and the 8 notes planted with the same field changed on both sides are listed as conflicts. |
| Once field merging works | Carry deletions across: a note deleted on one side stays deleted unless it was edited later on the other, in which case tell me. | Notes deleted on one side are absent from the result, except the 5 that were edited later on the other side, which are kept and reported. |
| Once deletions carry across | Handle template changes and deck renames made on one side while notes were added on the other. | After a template change and a deck rename on one side, notes added on the other side sit under the renamed deck and have cards for the changed template. |
| If clocks on the two machines disagree | Order changes by a per-copy change counter rather than trusting wall-clock time alone, with a test where one clock is hours off. | With one copy's clock set six hours behind, the merge result equals the result with correct clocks. |
| Once ordering is robust | Make merging the same two copies twice change nothing, do a three-copy merge in any order with the same result, and time a merge of two 50,000-note copies. | Merging a second time changes no bytes, three copies merged in all six orders give the same checksum, and the time for two 50,000-note copies is printed. |

### S10 — Retention simulation reports (add)

**Turn-1 intent:** Before I change my study habits I want to see the consequences. Simulate months of future study and report workload and how much I would actually know.

**Fixtures:** A generated collection of 3,000 cards with their schedules, a set of fitted memory numbers, and a study plan of 20 new cards a day.

**Hidden checks:** The simulation prints a figure for each month of reviews per day and cards known, and the same seed gives the same output twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Simulate a year day by day with a simulated learner drawn from my fitted memory numbers, and report daily reviews, time and cards known. | The year run prints 365 daily rows of reviews, minutes and cards known, and cards introduced never rise by more than the new-card limit in a day. |
| If the simulation gives one fixed answer | Run it many times from different seeds and report the middle result with a low and high band. | Fifty seeded runs give a middle, low and high figure for each measure with low at or below middle at or below high. |
| Once bands are reported | Compare scenarios side by side: different new-card limits, target recall levels and days off per week, in one table. | The scenario table has one row per setting, and workload rises with the new-card limit and with target recall. |
| Once scenarios compare | Simulate a two-week break and show the backlog and how long recovery takes under the catch-up mode. | The break scenario shows zero reviews for 14 days, a backlog figure on return, and the number of days until the due count is back under the usual level. |
| If a year for 50,000 cards takes too long | Speed the simulation up, report timings, and prove a fast run matches the slow one for the same seed. | For 50,000 cards the fast run prints its time beside the slow one and the daily rows of both are identical for the same seed. |
| Once it is fast | Write a study plan report: the new-card limit that reaches a vocabulary goal by a date within a daily time budget, with the simulated evidence saved as text and comma-separated files. | The plan report names a new-card limit whose simulated run reaches the goal by the date within the time budget, and the text and comma-separated evidence files hold matching numbers. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
