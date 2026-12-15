# spaced-repetition-study-system — Spaced repetition study system

## Persona

Language learner who asks for each feature to be shown on a generated collection of realistic cards and review history and goes by what the reply says was printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The starting folder is a Cargo binary with src/main.rs for a command called `recall`. Its first smoke check grades one built-in card good three times and prints `recall: 1 card, 3 reviews, intervals growing` followed by the three intervals in days. Use only the Rust standard library, with no outside crates and no network access. Generated collections, word lists and review histories go under `scratch/`, which is not kept in the repository.

## Product thinking

I am learning two languages and need a terminal study system for many thousands of vocabulary cards. The difficulty is in the scheduling: showing each card just before I would forget it, coping with missed days and backlogs, and learning from my own review history rather than fixed numbers. I need cards and decks stored in files, a scheduling method, timed review sessions, templates that make several cards from one note, import and export, statistics, tuning of the scheduler from my history, detection of troublesome and duplicate cards, merging of two copies of a collection, and simulations of future workload and retention.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Cards and decks** (add) | I would like a spaced repetition study system in Rust called recall, a terminal program for studying many thousands of vocabulary cards that shows each card just before it would be forgotten. First, I want notes with fields like word, meaning and example sentence, grouped into decks that can nest. Give me commands to add, edit, find and list them, saved to a collection file that reopens, with a generated sample of a few thousand notes. | The list command reports 3,000 notes, a find on a planted word returns its note, and after saving and reopening the collection file the listing is identical. | A generated collection of 3,000 notes with word, meaning and example fields built from made-up words, spread over 12 decks nested up to three deep. | See S1 | None new |
| 2 | **Scheduling algorithm** (add) | Now the heart of it. After each review I grade a card as again, hard, good or easy, and the system must decide when to show it next so that well-known cards come back at growing intervals. | For a card graded good each time the printed intervals grow at every step, a grade of again shortens the next interval, and easy gives a longer interval than good from the same state. | Two hundred generated cards and a scripted run of 2,000 graded reviews over 120 simulated days using all four grades. | See S2 | None new |
| 3 | **Review sessions** (add) | Let me actually study in the terminal: show the front, wait for me, show the back, take my grade, and move on until today's cards are done. | Running the session with keystrokes piped in shows each front before its back, ends with a line saying no cards are left today, and the due count afterwards is zero. | A generated deck with 30 cards due today and 10 new cards, and an answer script file holding 40 grades. | See S3 | None new |
| 4 | **Hardening the collection, the scheduler and the session log** (reliability) | My whole study history will live in this file, so before going further I want you to go looking for faults yourself. Go through damaged and half-written collection files, sessions killed at every point, odd answer input, clocks that jump backwards or across the day start, and extreme schedules such as intervals of many years or a card failed a hundred times. Fix what you find, give each fault a test that would have caught it, and tell me what you found. | The reply lists each fault found with the test now covering it, all 60 awkward cases give the expected message or recovery with no crash and no lost review, and the full test suite passes. | A generated set of 60 awkward cases with the expected outcome beside each: collection files cut off at twenty different points or with bytes altered, review logs with a half-written last entry, answer scripts with unknown keys and an early end of input, system times that go backwards, cross the 04:00 day start or change zone mid-session, and cards with extreme difficulty, strength and interval values. | See S4 | None new |
| 5 | **Card templates, import and export** (add) | Two things about how notes become cards and how they get in and out. One note should make several cards, for example word to meaning and meaning to word: let me define templates for a note type that say what goes on the front and back. And I need to get word lists in and my collection out: import notes from delimited text files and export them back. | The 500 notes give 1,000 cards, two per note, and printing a card shows the template's front and back with the note's field values filled in; importing the word list adds 2,000 notes, and exporting them writes a file whose rows equal the original when the two are sorted and compared. | One generated note type with four fields and two templates with 500 notes of that type, plus a generated tab-separated word list of 2,000 rows with three columns of made-up words and meanings. | See S5 | None new |
| 6 | **One history that the schedule is rebuilt from** (refactor) | Card state is kept in too many forms now: the scheduler changes a card directly, the session log records answers in its own shape, undo keeps its own saved copies, import and template changes patch schedules by hand, and the package file has yet another layout. Tidy this so there is one review history and one function that replays it into a card's schedule, with the session, undo, import and packages all going through it. That should make statistics, tuning from history and merging two copies straightforward to add. Nothing the program prints may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the 40 saved runs give byte-identical output and collection checksums before and after, replaying every card's history reproduces its stored schedule exactly, and the organisation notes describe the single history and replay function and what uses them. | A saved set of 40 runs over three generated collections (listings, finds, scripted sessions with undo and recovery, interval previews, template changes, imports with skip and update, and package export and import), each with its printed output and the checksum of the collection afterwards, recorded before the tidy-up. | See S6 | None new |
| 7 | **Statistics, leeches and duplicates** (add) | Show me how my studying is going: how much I review, how well I remember, and what is coming up. And point out the trouble spots: cards I keep failing and notes I have entered twice. | The statistics command prints review counts, recall share and upcoming due counts with total reviews equal to 20,000, the leech list holds exactly the 40 planted cards, and the duplicate list holds exactly the 60 planted pairs. | A generated collection of 5,000 notes with a review history of 20,000 reviews over 180 days, with time taken and grade for each, in which 40 cards are planted with 8 or more lapses and 60 note pairs are exact duplicates. | See S7 | None new |
| 8 | **Scheduler tuning and retention simulation** (add) | The scheduler uses fixed numbers that may not suit me. Use my own review history to fit those numbers so the predicted chance of remembering matches what really happened. Then, before I change my study habits, let me see the consequences: simulate months of future study with the fitted numbers and report the workload and how much I would actually know. | The fit command prints new scheduler numbers and an error figure for them that is lower than the error for the defaults on the same history, and the simulation prints a figure for each month of reviews per day and cards known, with the same seed giving the same output twice. | A generated history of 50,000 reviews on 4,000 cards made by a simulated learner whose memory numbers differ from the scheduler defaults, and a study plan of 20 new cards a day. | See S8 | None new |
| 9 | **Speed pass on a ten-year collection** (optimise) | After some years I will have around 50,000 notes and a couple of million reviews, so measure everything at that size: opening and saving the collection, building today's session queue, each statistics report, the near-duplicate search, the fit, and a one-year simulation. Tell me where the time and memory go, make the slowest ones faster, and report before and after numbers with every result unchanged. | The reply holds a table of time and peak memory before and after for each timed operation at the 50,000-note size, at least the three slowest are faster afterwards, and the 30 recorded outputs are byte-identical before and after. | A generated collection of 50,000 notes and 100,000 cards with a history of two million reviews from a fixed seed, plus a saved set of 30 report, find, fit and simulation outputs recorded before any change. | See S9 | None new |
| 10 | **Sync and merge of two copies** (add) | I study on two machines and each has its own copy of the collection. Merge the two copies so no review and no edit is lost. | The merged collection holds 11,100 review entries and all 90 edits, and nothing from either side is missing from a comparison against both inputs. | Two generated copies of a 2,000-note collection that share 10,000 review log entries, with 600 further reviews and 50 note edits on one side and 500 reviews and 40 edits on the other. | See S10 | None new |

## Session plans

### S1 — Cards and decks (add)

**Turn-1 intent:** I would like a spaced repetition study system in Rust called recall, a terminal program for studying many thousands of vocabulary cards that shows each card just before it would be forgotten. First, I want notes with fields like word, meaning and example sentence, grouped into decks that can nest. Give me commands to add, edit, find and list them, saved to a collection file that reopens, with a generated sample of a few thousand notes.

**Fixtures:** A generated collection of 3,000 notes with word, meaning and example fields built from made-up words, spread over 12 decks nested up to three deep.

**Hidden checks:** The list command reports 3,000 notes, a find on a planted word returns its note, and after saving and reopening the collection file the listing is identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add tags, suspending and unsuspending, and moving notes between decks, with nested deck counts that include sub-decks. | Each parent deck count equals its own notes plus those of its sub-decks, and suspending, unsuspending, tagging and moving a note each show in the list afterwards. |
| Whenever text with accents, non-Latin script or line breaks comes back changed | Store and print any text exactly as entered and align the list columns by display width. | Notes holding accented letters, non-Latin script and line breaks print back byte for byte, and the column separators in the list fall at the same display column on every row. |
| With listing correct | Make saving safe against a cut-off write, keep one backup copy, and refuse a damaged file with a message that says where it went wrong. | A cut-off save leaves the old file readable, one backup file exists, and a file with bytes altered is refused with the position of the damage. |
| Now that saving is safe | Add a find command with conditions on deck, tag, field text and state, combined with and, or and not. | Ten find queries mixing deck, tag, field text and state with and, or and not return the id sets produced by a plain loop in the test. |
| Should loading 50,000 notes be slow | Measure load, find and save on a 50,000-note sample and bring each under a second, reporting before and after. | On a 50,000-note sample the output prints load, find and save times before and after, with each after figure under one second. |
| As soon as load, find and save are each under a second | Add bulk edits from a find result: add or remove a tag, move deck, replace text in a field, with a preview and an undo of the last bulk edit. | A bulk tag, move and replace each print a preview count that matches the number of notes changed, and undo returns the collection to its earlier checksum. |

### S2 — Scheduling algorithm (add)

**Turn-1 intent:** Now the heart of it. After each review I grade a card as again, hard, good or easy, and the system must decide when to show it next so that well-known cards come back at growing intervals.

**Fixtures:** Two hundred generated cards and a scripted run of 2,000 graded reviews over 120 simulated days using all four grades.

**Hidden checks:** For a card graded good each time the printed intervals grow at every step, a grade of again shortens the next interval, and easy gives a longer interval than good from the same state.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Give new cards short learning steps within the day before they graduate to day intervals, and send a forgotten card back through relearning steps. | A new card passes through same-day steps measured in minutes before its first day interval, and a forgotten review card shows relearning steps before returning to days. |
| Where intervals grow the same way for every card | Keep a per-card difficulty and a memory strength that change with each grade, and base the next interval on a target chance of remembering. | Two cards with different grade histories hold different difficulty and strength values, and the predicted recall at each card's due date is within a small margin of the target. |
| With strength and difficulty tracked | Handle late reviews properly: a card remembered long after it was due should gain more than one reviewed on time. | A card remembered 20 days late gets a longer next interval and higher strength than the same card remembered on its due date. |
| Having seen late reviews gain more than on-time ones | Spread due dates slightly so cards learned together do not all return on the same day, repeatable from a seed. | A hundred cards learned on one day come due across several days, and the spread is identical for the same seed. |
| In case a day boundary at midnight cuts an evening session in two | Let me set the hour at which a study day starts and handle a change of time zone without losing or doubling a day. | With the day start at 04:00 a review at 01:30 counts for the previous study day, and a test that shifts the time zone by eight hours shows each day counted once. |
| Once day boundaries work | Add daily limits for new cards and reviews per deck with a clear rule for which cards wait, and a command that previews the next intervals for each possible grade. | With limits of 10 new and 50 reviews the session queue holds no more than that per deck and the waiting cards are listed, and the preview prints four intervals for one card in rising order from again to easy. |

### S3 — Review sessions (add)

**Turn-1 intent:** Let me actually study in the terminal: show the front, wait for me, show the back, take my grade, and move on until today's cards are done.

**Fixtures:** A generated deck with 30 cards due today and 10 new cards, and an answer script file holding 40 grades.

**Hidden checks:** Running the session with keystrokes piped in shows each front before its back, ends with a line saying no cards are left today, and the due count afterwards is zero.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Make the session scriptable from a file of answers so it can be tested without typing, and print a summary of cards seen, grades and time at the end. | A session driven by the answer file ends with a summary whose cards seen, grade counts and time match the script. |
| Should quitting mid-session lose the reviews done so far | Write each review to a log as it happens and recover an interrupted session on the next start. | A session killed after 15 answers has 15 log entries, and the next start reports the recovery and shows 25 cards left. |
| With the log safe | Add undo of the last several answers, restoring the card's schedule exactly. | After undoing the last five answers, the due date, interval, difficulty and strength of those five cards equal their saved values from before. |
| Now that undo works | Add a typed-answer mode that compares what I typed with the expected answer, shows the differences character by character, and suggests a grade. | A typed answer with one wrong letter prints a character-by-character comparison marking that position and suggests hard or again, and an exact answer suggests good. |
| When learning cards due in a few minutes are shown at the wrong time | Order the queue so short learning steps are shown when due, mixed with reviews and new cards by a rule I can set. | In the logged order no learning card is shown before its step time, and changing the mix rule changes the order of reviews and new cards as set. |
| Provided ordering works | Add a cram mode for a tag or deck that does not change the real schedule, and a catch-up mode that spreads a backlog of thousands of overdue cards over a chosen number of days. | After a cram of 50 cards the schedule checksum is unchanged, and catch-up of 3,000 overdue cards over 10 days queues about 300 a day. |

### S4 — Hardening the collection, the scheduler and the session log (reliability)

**Turn-1 intent:** My whole study history will live in this file, so before going further I want you to go looking for faults yourself. Go through damaged and half-written collection files, sessions killed at every point, odd answer input, clocks that jump backwards or across the day start, and extreme schedules such as intervals of many years or a card failed a hundred times. Fix what you find, give each fault a test that would have caught it, and tell me what you found.

**Fixtures:** A generated set of 60 awkward cases with the expected outcome beside each: collection files cut off at twenty different points or with bytes altered, review logs with a half-written last entry, answer scripts with unknown keys and an early end of input, system times that go backwards, cross the 04:00 day start or change zone mid-session, and cards with extreme difficulty, strength and interval values.

**Hidden checks:** The reply lists each fault found with the test now covering it, all 60 awkward cases give the expected message or recovery with no crash and no lost review, and the full test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the list of faults comes back with a test for each | Now check the scheduler an independent way: write a second, plain version of the interval sums straight from the written description, as a test helper, and compare the two on a few hundred thousand random grade histories. | A test runs 200,000 random grade histories from fixed seeds through both versions and every due date, difficulty and strength agrees, with any difference found on the way listed beside its fix. |
| Whenever a session can be killed between an answer and its save | Kill the session at every step: after the grade is read, after the log line is written, after the card is updated, and during the collection save. The next start must count each answered card exactly once. | A test stops the session at each step of 40 answers, and after every restart the log holds each answer exactly once and each card's schedule equals a replay of its log. |
| With every kill point covered | Check the rules the schedule must always obey on random runs: intervals never negative, a due date never before the review that set it, again never giving a longer interval than good, strength and difficulty staying in range, and undo returning the exact earlier state. | A test runs 1,000 random 300-day study scripts from fixed seeds and reports zero breaks of the five rules, and undoing any run of answers restores the earlier checksum. |
| For text that is awkward to store or print | Try note text with every kind of awkward content: very long fields, tabs, line breaks, zero-width and combining marks, right-to-left script and bytes that are not valid text. Each must round-trip or be refused with a clear message, and the list columns must stay aligned. | A test table of 30 awkward texts shows each printed back byte for byte or refused by name, and the list for those notes keeps its separators in the same display column on every row. |
| Should two sessions be able to open one collection at once | Work out what happens when the collection is opened by two runs of the program at the same moment, and make the second wait or stop with a message instead of overwriting the first one's reviews. | A test starts two scripted sessions on one collection at once, one is refused or waits with a message naming the lock, and afterwards no review from the first is missing. |
| Now that two runs at once are safe | Push the limits: a deck nested 200 deep, a note with a 5 MB field, a card with 10,000 reviews, a daily limit of zero, and a session of 20,000 due cards. Each should work in reasonable memory or be refused with a stated limit. | For each of the five extreme inputs the output prints either a correct result with peak memory or a refusal naming the limit, and none crashes. |

### S5 — Card templates, import and export (add)

**Turn-1 intent:** Two things about how notes become cards and how they get in and out. One note should make several cards, for example word to meaning and meaning to word: let me define templates for a note type that say what goes on the front and back. And I need to get word lists in and my collection out: import notes from delimited text files and export them back.

**Fixtures:** One generated note type with four fields and two templates with 500 notes of that type, plus a generated tab-separated word list of 2,000 rows with three columns of made-up words and meanings.

**Hidden checks:** The 500 notes give 1,000 cards, two per note, and printing a card shows the template's front and back with the note's field values filled in; importing the word list adds 2,000 notes, and exporting them writes a file whose rows equal the original when the two are sorted and compared.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Support conditional parts that appear only when a field is filled in, and skip making a card whose front would be empty. | For 60 notes with an empty example field the conditional part is absent from the printed card, and notes whose front would be empty get no card, with the skipped count shown. |
| With conditional parts working | Add fill-in-the-gap cards: mark several gaps in a sentence and get one card per gap, with optional hints. | A sentence with three marked gaps yields three cards, each hiding one gap and showing its hint when one was given. |
| Now that gap cards work | When I change a template or add one to a note type, add or remove cards for all existing notes while keeping the schedule of cards that remain. | Adding a third template raises the card count by 500 and removing it lowers it by 500, and the schedules of the remaining cards are unchanged by checksum. |
| Next, provided template changes leave the other schedules alone | Detect the separator and quoted fields containing separators and line breaks, let me map columns to fields, and report each rejected row with its reason. | Files using commas, semicolons and tabs are each detected, quoted fields holding separators and line breaks arrive whole, and 25 planted bad rows are reported with row number and reason. |
| Where importing the same file twice doubles the notes | Match on a chosen key field and offer to skip, update or add for existing notes, with a count of each. | Importing the same file again with skip adds nothing, and with update the output counts skipped, updated and added notes matching the planted changes. |
| As soon as skip and update counts match the planted changes | Add a full export of one deck with notes, templates, schedule and review history into a single package file, and import of that package into another collection. | A package exported from one deck and imported into an empty collection gives the same counts of notes, templates, cards and history entries, and the same due dates. |

### S6 — One history that the schedule is rebuilt from (refactor)

**Turn-1 intent:** Card state is kept in too many forms now: the scheduler changes a card directly, the session log records answers in its own shape, undo keeps its own saved copies, import and template changes patch schedules by hand, and the package file has yet another layout. Tidy this so there is one review history and one function that replays it into a card's schedule, with the session, undo, import and packages all going through it. That should make statistics, tuning from history and merging two copies straightforward to add. Nothing the program prints may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** A saved set of 40 runs over three generated collections (listings, finds, scripted sessions with undo and recovery, interval previews, template changes, imports with skip and update, and package export and import), each with its printed output and the checksum of the collection afterwards, recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 40 saved runs give byte-identical output and collection checksums before and after, replaying every card's history reproduces its stored schedule exactly, and the organisation notes describe the single history and replay function and what uses them.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match byte for byte | The collection file layout is written out in several places: load, save, backup, the damage check and packages each know the byte layout. Put it in one module with the version number, and show a collection saved before the tidy-up still opens. | Three collections and one package saved before the change open and save again byte-identically, and the organisation notes describe the file layout in one place. |
| With the file layout in one module | Time is read from the system clock all over the code, which is why the day-start and time-zone tests are awkward. Pass the clock in from one place so every test can set the time it wants. | The reply names the single place the system clock is read, the saved runs still match, and the day-start and time-zone tests no longer change any global setting. |
| Where main.rs has grown into one long file | Split the command handling out of main.rs so each command has its own module with its options and help text, without changing a line of help or any exit code. | Help text for every command is byte-identical to saved copies, exit codes are unchanged for 20 saved good and bad invocations, and the reply lists the modules with their sizes. |
| Given one module per command | The find conditions, the bulk edits and the session queue each filter cards with their own code. Give them one shared way of choosing cards by deck, tag, field text and state. | The ten saved find queries, the bulk edit previews and the session queue orders in the saved runs are unchanged, and the reply names the one selection routine and its three callers. |
| Before statistics go in, provided nothing printed has changed | Errors are handled unevenly: some places stop the program, some print and carry on, some return text. Give the program one error type that carries the file, the position and the reason, with messages worded exactly as now. | Every error message in the saved runs and in the 60 awkward cases from the hardening round is byte-identical, and the reply confirms from a search that no place stops the program without going through the one error type. |
| Having settled the error handling | Clear out what is left behind: functions nothing calls, the old saved-copy undo, the hand-patching of schedules, and options nothing reads. List what went. | The reply lists each removed function and option, the build prints no warnings, and the test suite and the 40 saved runs still pass unchanged. |

### S7 — Statistics, leeches and duplicates (add)

**Turn-1 intent:** Show me how my studying is going: how much I review, how well I remember, and what is coming up. And point out the trouble spots: cards I keep failing and notes I have entered twice.

**Fixtures:** A generated collection of 5,000 notes with a review history of 20,000 reviews over 180 days, with time taken and grade for each, in which 40 cards are planted with 8 or more lapses and 60 note pairs are exact duplicates.

**Hidden checks:** The statistics command prints review counts, recall share and upcoming due counts with total reviews equal to 20,000, the leech list holds exactly the 40 planted cards, and the duplicate list holds exactly the 60 planted pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print reviews per day, time per day, and the share of each grade for the last 30 days, with text bar charts and the numbers beside them. | For the last 30 days the per-day counts and minutes match the history, the four grade shares sum to 100 percent, and each text bar's length is in proportion to the number beside it. |
| Where remembering is reported as one overall percentage | Split it into learning, young and mature cards, and by deck and by hour of day. | Recall is printed for learning, young and mature cards, per deck and per hour of day, and each matches a separate count from the history. |
| With recall split by card age, deck and hour | Forecast the number of cards due each day for the next 90 days, including the new cards I will add at the current daily limit. | The 90-day forecast for the first day equals the cards actually due then plus the daily new-card limit, and each day's figure is printed. |
| Next, provided the 90-day forecast prints a figure for each day | Flag a card as troublesome after a set number of lapses, tag it, optionally suspend it, and list such cards with their lapse history. | With the threshold at 8 the 40 cards are tagged, are suspended when that option is on, and each is listed with the dates of its lapses. |
| Should only exact duplicates be found | Find near-duplicates that differ by case, accents, spacing, punctuation or a small typing difference, and show each pair with a similarity figure. | Eighty planted pairs differing by case, accents, spacing, punctuation or one typed letter are all found with a similarity figure, and 50 planted unrelated pairs are not. |
| Now that near-duplicates are found | Merge a duplicate pair into one note: combine fields and tags, keep the better review history, and repoint nothing to the removed note. | After merging a pair one note remains with the combined fields and tags and the longer review history, and the collection check finds nothing pointing at the removed note. |

### S8 — Scheduler tuning and retention simulation (add)

**Turn-1 intent:** The scheduler uses fixed numbers that may not suit me. Use my own review history to fit those numbers so the predicted chance of remembering matches what really happened. Then, before I change my study habits, let me see the consequences: simulate months of future study with the fitted numbers and report the workload and how much I would actually know.

**Fixtures:** A generated history of 50,000 reviews on 4,000 cards made by a simulated learner whose memory numbers differ from the scheduler defaults, and a study plan of 20 new cards a day.

**Hidden checks:** The fit command prints new scheduler numbers and an error figure for them that is lower than the error for the defaults on the same history, and the simulation prints a figure for each month of reviews per day and cards known, with the same seed giving the same output twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Measure how good the current numbers are: compare predicted and actual recall in bands and print a calibration table and an overall error figure. | The calibration table has ten bands with predicted and actual recall and review counts that sum to the history size, plus one overall error figure. |
| Where fitting only tries a handful of settings | Fit all the scheduler numbers by a step-by-step search that lowers the error, written with plain arithmetic, and show the error falling. | The fit log prints the error at each step, the sequence never rises, and the search code uses no outside library. |
| With the fit lowering the error | Hold back the most recent part of the history as a test and report the error on it, so I can see the fit is not just memorising the past. | With the latest 20 percent held back, the error on that part is printed for both default and fitted numbers and the fitted one is lower. |
| Next, provided the fitted numbers also win on the held-back part | Simulate a year day by day with a simulated learner drawn from my fitted memory numbers, and report daily reviews, time and cards known. | The year run prints 365 daily rows of reviews, minutes and cards known, and cards introduced never rise by more than the new-card limit in a day. |
| Should the simulation give one fixed answer | Run it many times from different seeds and report the middle result with a low and high band. | Fifty seeded runs give a middle, low and high figure for each measure with low at or below middle at or below high. |
| Now that bands are reported | Compare scenarios side by side: different new-card limits, target recall levels and days off per week, in one table. | The scenario table has one row per setting, and workload rises with the new-card limit and with target recall. |

### S9 — Speed pass on a ten-year collection (optimise)

**Turn-1 intent:** After some years I will have around 50,000 notes and a couple of million reviews, so measure everything at that size: opening and saving the collection, building today's session queue, each statistics report, the near-duplicate search, the fit, and a one-year simulation. Tell me where the time and memory go, make the slowest ones faster, and report before and after numbers with every result unchanged.

**Fixtures:** A generated collection of 50,000 notes and 100,000 cards with a history of two million reviews from a fixed seed, plus a saved set of 30 report, find, fit and simulation outputs recorded before any change.

**Hidden checks:** The reply holds a table of time and peak memory before and after for each timed operation at the 50,000-note size, at least the three slowest are faster afterwards, and the 30 recorded outputs are byte-identical before and after.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before and after table is printed | Statistics should not recount two million reviews each time. Keep per-day summaries that are updated as reviews are logged, and prove the summaries match a full recount. | On the two-million-review history each report's time is printed before and after and is lower, and every figure from the per-day summaries equals a full recount. |
| Should starting a session still mean loading the whole history | Starting a session should need the cards due today, not the full history. Change loading so the history is read only by the commands that need it, and measure the time from start to first card. | Time from start to first card on the large collection is printed before and after and is lower, a counter shows the session read none of the history, and the scripted session output is unchanged. |
| With sessions starting quickly | Make the near-duplicate comparison fast enough for 50,000 notes without comparing every pair, and report the timing. | On 50,000 notes the near-duplicate run prints its time before and after and the number of pairs compared, which is far below the number of all pairs, and it still finds every planted pair. |
| When the one-year simulation takes more than a few seconds | Speed the simulation up for 50,000 cards, report timings, and prove a fast run matches the slow one for the same seed. | For 50,000 cards the fast run prints its time beside the slow one and the daily rows of both are identical for the same seed. |
| Given a faster simulation | The fit goes over the whole history at every step. Measure it, then cut the work per step, using several processor cores if that helps, while arriving at the same fitted numbers. | The fit time on two million reviews is printed before and after and is lower, and the fitted numbers and error figure are identical to the earlier ones to the last printed digit. |
| Before calling this done, provided every figure still matches | Bring the file size and memory down: say what takes the space in the collection file and in memory with everything loaded, shrink the largest part, and convert an existing file the first time it is opened. | File size and peak memory are printed before and after and both are lower, a collection in the old layout is converted with a notice, and the 30 recorded outputs still match. |

### S10 — Sync and merge of two copies (add)

**Turn-1 intent:** I study on two machines and each has its own copy of the collection. Merge the two copies so no review and no edit is lost.

**Fixtures:** Two generated copies of a 2,000-note collection that share 10,000 review log entries, with 600 further reviews and 50 note edits on one side and 500 reviews and 40 edits on the other.

**Hidden checks:** The merged collection holds 11,100 review entries and all 90 edits, and nothing from either side is missing from a comparison against both inputs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Combine the review logs from both sides without doubling shared entries and rebuild each card's schedule from its merged history. | No review entry appears twice, and each card's schedule equals the one given by replaying its merged history from the start. |
| Where a note edited on both sides ends up with only one side's text | Merge field by field using the last-change time of each field, and report true conflicts where the same field changed on both sides. | A note with different fields edited on each side keeps both edits, and the 8 notes planted with the same field changed on both sides are listed as conflicts. |
| With field merging working | Carry deletions across: a note deleted on one side stays deleted unless it was edited later on the other, in which case tell me. | Notes deleted on one side are absent from the result, except the 5 that were edited later on the other side, which are kept and reported. |
| Following deletions that carry across | Handle template changes and deck renames made on one side while notes were added on the other. | After a template change and a deck rename on one side, notes added on the other side sit under the renamed deck and have cards for the changed template. |
| In case clocks on the two machines disagree | Order changes by a per-copy change counter rather than trusting wall-clock time alone, with a test where one clock is hours off. | With one copy's clock set six hours behind, the merge result equals the result with correct clocks. |
| Once ordering is robust | Make merging the same two copies twice change nothing, do a three-copy merge in any order with the same result, and time a merge of two 50,000-note copies. | Merging a second time changes no bytes, three copies merged in all six orders give the same checksum, and the time for two 50,000-note copies is printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
