# linked-notes-knowledge-base — Linked notes knowledge base

## Persona

Researcher who asks for each feature to be shown on a generated collection of realistic notes and goes by exactly what the reply says the command printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The starting folder is a Go module with a main package for a command called `notes`. Its first smoke check makes a three-note collection in a temporary folder and prints `notes: 3 notes, 2 links, index ok`. Use only the Go standard library, with no network access. Generated sample collections go under `scratch/`, which is not kept in the repository, and tests sit beside the code in `_test.go` files.

## Product thinking

I am a researcher with several thousand notes kept as plain text files, and I need a terminal tool that treats them as one connected body of knowledge. The hard parts are that notes link to each other by title, titles change, the same title can exist in two folders, and files get edited by hand so the tool can never assume its own index is up to date. I need a note store with a header block and body, links and backlinks, fast full-text search, a small query language over tags and fields, safe renames that repair links, templates, graph analysis, attachments, merging of two collections, and export with health reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Note format and store** (add) | This project is a linked notes knowledge base in Go called notes, a terminal tool that treats several thousand plain text notes as one connected body of knowledge. To start, I want to keep each note as a plain text file with a small header block (title, created date, tags, free fields) and a body. Give me commands to create, show, edit and list notes in a folder tree, and make a sample collection of a few hundred notes to try it on. | The list command prints 300 notes with title, date and tags, and a note made with the create command, changed with edit and printed with show comes back with the same header and body that were entered. | A generated folder tree of 300 note files in 12 folders, each with a header block of title, created date, 1 to 4 tags and two free fields, plus a body of 5 to 40 lines. | See S1 | None new |
| 2 | **Links and backlinks** (add) | Notes should link to each other by writing the target title in double square brackets. Show me the outgoing links and the backlinks for any note. | For 20 chosen notes the printed outgoing links and backlinks match the side file exactly, in both count and titles. | A generated collection of 400 notes holding 1,500 double-bracket links, with a side file listing the expected source and target of every link. | See S2 | None new |
| 3 | **Search and metadata queries** (add) | I need two ways of finding notes. First, search the text of all notes for words and phrases and get the best matches first with a line of context. Second, give me a small query language so I can ask things like: notes tagged method and not tagged draft, created after a date, where the field status is open, sorted by date. | Searching each planted word or phrase returns every host note from the answer file, each with one context line that contains the match, a search for an unused word returns nothing, and each of the 10 sample queries returns exactly the ids in the answer file, in the sort order asked for. | A generated collection of 600 notes built from a 2,000-word made-up vocabulary, with 15 tags, a status field with three values and created dates spread over two years. 25 planted words and phrases have their host notes recorded in an answer file, which also gives the expected note ids for 10 sample queries. | See S3 | None new |
| 4 | **Speed pass on a 20,000-note collection** (optimise) | Before I add more, I want to know how this holds up at several times the size of my real collection. Make a 20,000-note generated collection, time building the index from nothing, listing, backlinks for a busy note, a text search and a combined query, and tell me where the time goes. Then speed up the worst ones, report before and after numbers, and show that the results did not change. | The reply holds a timing table with before and after figures for each of the five operations on the 20,000-note collection, at least the two slowest are faster afterwards, and the 50 recorded command outputs are byte-identical before and after. | A generated collection of 20,000 notes with 80,000 links and 40 tags, made from a fixed seed, plus a saved set of 50 commands (lists, backlink lookups, searches and queries) whose output was recorded before any change. | See S4 | None new |
| 5 | **Rename with link repair** (add) | When I rename or move a note, every link to it in the other notes must be rewritten so nothing breaks. Show me what will change before doing it. | The preview lists 35 line changes across the recorded files, and after the rename a link scan finds 35 links to the new title, none to the old one and no broken links. | A generated collection of 500 notes where one target note is linked from 35 other notes at recorded files and lines. | See S5 | None new |
| 6 | **Hardening the store, index and renames** (reliability) | My notes get edited by hand, copied between machines and sometimes cut off mid-save, so before I trust this with the real collection I want you to go looking for faults yourself. Go through every way a note file, the index and an interrupted rename can be wrong or damaged, make each one give a clear message or a clean recovery instead of a crash or a wrong answer, and add a test for every fault you find. Tell me what you found and what you fixed. | The reply lists each fault found with the test that now covers it, all 60 damaged inputs give the expected message or recovery with no crash, and the full test suite passes. | A generated set of 60 damaged inputs: notes with broken or half-written header blocks, empty files, files holding bytes that are not valid text, very long lines, links with unclosed brackets, index files cut short or with a lowered version number, and a rename stopped at each of its steps. Each has the expected message or outcome written beside it. | See S6 | None new |
| 7 | **Templates, daily notes and attachments** (add) | Two things for putting content into notes. I want templates with fill-in fields so new notes start with the right structure, and a daily note command that makes or opens the note for a given date. I also need attached files such as data tables and figures: commands to attach a file to a note, list a note's attachments, and find files nobody refers to. | A note made from each template has every field replaced and no leftover field markers, the daily command for a given date creates the file once and reports the existing path on a second run, and the unreferenced command lists exactly the 15 planted files. | Five generated templates with 3 to 8 fill-in fields each, a collection of 200 notes that includes 60 daily notes spread over three months, and 120 attachment files (small tables and raw byte files of 1 KB to 2 MB) with 15 left unreferenced on purpose. | See S7 | None new |
| 8 | **Tidying how commands change the collection** (refactor) | The code that changes many notes at once has grown up in several places: rename, folder move, turning mentions into links, tag rename and attachment moves each walk the files and rewrite them in their own way, each with its own preview and its own recovery after an interruption. Pull that into one shared way of planning a set of file changes, previewing it, applying it all-or-nothing and undoing it, so the merge of two collections I want next can sit on top of it. Nothing the program prints may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the 40 saved sample runs give byte-identical output and the same collection checksums before and after, and the notes on how the program is organised describe the one shared change planner and name the commands that use it. | A saved set of 40 sample runs over three generated collections (lists, searches, queries, rename previews, renames, folder moves, tag renames, template and attachment commands), each with its printed output and a checksum of the collection afterwards, recorded before the tidy-up. | See S8 | None new |
| 9 | **Merge two note collections** (add) | I have a second copy of my notes that went its own way on another machine. Merge two collections into one and tell me about every conflict. | The merged collection holds 520 notes, the one-sided changes and additions are all present, and the report lists exactly the 20 notes changed on both sides as conflicts. | Two generated collections of 500 notes each made from a common start, with 40 notes changed only on one side, 40 only on the other, 20 changed on both and 10 added on each side. | See S9 | None new |
| 10 | **Graph analysis, export and health reports** (add) | Three ways of standing back from the whole collection. Treat the notes and links as a network and tell me which notes are orphans, which are hubs, and how two notes are connected. Let me hand a subset of notes to a colleague as a folder. And show me the overall health of the collection in one report. | The orphan list holds exactly the 30 planted notes, the top five hubs match the answer file, the connection command prints a chain of links between two chosen notes, exporting by tag writes a folder holding exactly the matching notes, and the health command prints one report with a count line for each kind of problem. | A generated collection of 1,000 notes with 4,000 links, 60 attachments and three saved queries, built with 30 orphans and 5 hub notes of 80 or more incoming links each, and with planted faults: 25 broken links, 6 duplicate titles, 4 missing attachments and 9 empty notes, all named in an answer file. | See S10 | None new |

## Session plans

### S1 — Note format and store (add)

**Turn-1 intent:** This project is a linked notes knowledge base in Go called notes, a terminal tool that treats several thousand plain text notes as one connected body of knowledge. To start, I want to keep each note as a plain text file with a small header block (title, created date, tags, free fields) and a body. Give me commands to create, show, edit and list notes in a folder tree, and make a sample collection of a few hundred notes to try it on.

**Fixtures:** A generated folder tree of 300 note files in 12 folders, each with a header block of title, created date, 1 to 4 tags and two free fields, plus a body of 5 to 40 lines.

**Hidden checks:** The list command prints 300 notes with title, date and tags, and a note made with the create command, changed with edit and printed with show comes back with the same header and body that were entered.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a sample generator that makes 3,000 notes across nested folders with varied headers, and show that listing them by folder and by date still works. | The generator writes 3,000 files in folders nested at least three deep, and the per-folder counts and the date-sorted list both add up to 3,000 with dates in order. |
| Whenever a note with a broken header is skipped silently | Report the file and line where the header went wrong, and keep the rest of the note readable instead of dropping it. | A test feeds five notes with planted header faults and the output names each file and the faulty line number, while show still prints the body of each. |
| With listing working on the big sample | Keep an index file so the list does not reread every note, and detect notes changed, added or deleted by hand since the index was written. | After one note is edited, one added and one deleted by hand, the list reports exactly those three as changed, added and deleted, and a counter shows a second list read zero note files. |
| Provided the index catches hand edits | Handle two notes with the same title in different folders: show both, and let me refer to one by its path or a short unique id. | Two generated notes with the same title in different folders both appear in show output with their paths and short ids, and asking by path or by id prints exactly one of them. |
| Now that duplicate titles are handled | Support header values that are lists, dates and numbers as well as plain text, and reject a date that is not a real calendar date with a clear message. | A note with a list, a date and a number in its header round-trips with the same types, and a header date of 30 February is refused with a message naming the field and value. |
| As soon as typed header values round-trip | Make saving safe: if the write is cut off halfway the old note must still be intact, and add a test that proves it. | A test stops the write after half the bytes and then reads the note back, and its content equals the old version byte for byte. |

### S2 — Links and backlinks (add)

**Turn-1 intent:** Notes should link to each other by writing the target title in double square brackets. Show me the outgoing links and the backlinks for any note.

**Fixtures:** A generated collection of 400 notes holding 1,500 double-bracket links, with a side file listing the expected source and target of every link.

**Hidden checks:** For 20 chosen notes the printed outgoing links and backlinks match the side file exactly, in both count and titles.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Support a link with a display label and a link to a heading inside the target note, and show each backlink with the line of text around it. | Generated notes with 50 labelled links and 50 heading links print the right target, label and heading for each, and every backlink line carries the source line text. |
| Where a link points at a title that exists twice | Explain the clash, list the candidates, and let the link carry a folder path to pick one. | A link to a title that exists in two folders prints both candidate paths with a clash message, and the same link with a folder path resolves to one note. |
| With labelled links working | List every broken link in the collection with file and line, and suggest the closest existing title for each. | With 40 planted broken links, the report lists 40 rows with file and line, and each planted near-miss title gets the intended existing title as its suggestion. |
| Should square brackets inside a code block be counted as links | Ignore links inside fenced or indented code and inside escaped brackets, with tests for each case. | Tests with brackets inside fenced code, indented code and escaped brackets report zero links for those lines and still count the ordinary links beside them. |
| Following the broken-link list | Add notes that are mentioned by title in plain text but not linked, and offer a command that turns chosen mentions into links. | With 30 planted plain-text mentions the mentions command lists all 30 with file and line, and after converting five chosen ones those five lines contain bracket links and the other 25 are unchanged. |
| In case backlinks on the 3,000-note sample are slow | Store the link table in the index and update only the notes that changed, then report the timing before and after. | On the 3,000-note sample the output prints backlink time before and after, the later one is smaller, and after editing one note the update log shows only that note was re-read. |

### S3 — Search and metadata queries (add)

**Turn-1 intent:** I need two ways of finding notes. First, search the text of all notes for words and phrases and get the best matches first with a line of context. Second, give me a small query language so I can ask things like: notes tagged method and not tagged draft, created after a date, where the field status is open, sorted by date.

**Fixtures:** A generated collection of 600 notes built from a 2,000-word made-up vocabulary, with 15 tags, a status field with three values and created dates spread over two years. 25 planted words and phrases have their host notes recorded in an answer file, which also gives the expected note ids for 10 sample queries.

**Hidden checks:** Searching each planted word or phrase returns every host note from the answer file, each with one context line that contains the match, a search for an unused word returns nothing, and each of the 10 sample queries returns exactly the ids in the answer file, in the sort order asked for.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add exact phrases in quotes, words that must not appear, and prefix matching, and show the matched words marked in the context line. | Queries with a quoted phrase, an excluded word and a prefix return the note sets listed in the answer file, and each context line shows the matched words wrapped in markers. |
| Where results still come back in file order | Rank by how often and how rarely the words occur, with a boost for matches in the title, and print the score beside each result. | Each result line prints a score, scores fall from top to bottom, and a note with the word in its title outranks a planted note with the same word only in the body. |
| With ranking in place | Build a saved word index so a search over 3,000 notes does not read every file, and keep it correct after a note is edited or deleted. | A file-read counter shows a search on 3,000 notes opens no note files, and after one note is edited and one deleted the results match a fresh full scan. |
| Next, provided the saved word index agrees with a full scan | Allow brackets with and, or and not, comparisons on numbers and dates, and a test for a missing field. | Queries using brackets, and, or, not, number and date comparisons and a missing-field test return the id sets worked out by a plain loop over the same notes. |
| Now that brackets and comparisons work | Let a query combine fields with text search and with links, for example notes that link to a given note and contain a phrase. | A query for notes that link to a named note and contain a planted phrase returns exactly the notes the generator recorded as having both. |
| As soon as combined queries return the recorded notes | Let me save a query under a name, list saved queries, and run one by name; a saved query that no longer parses must be reported, not ignored. | A saved query appears in the saved list and returns the same ids when run by name, and a saved query whose text was broken by hand is reported with its name and error. |

### S4 — Speed pass on a 20,000-note collection (optimise)

**Turn-1 intent:** Before I add more, I want to know how this holds up at several times the size of my real collection. Make a 20,000-note generated collection, time building the index from nothing, listing, backlinks for a busy note, a text search and a combined query, and tell me where the time goes. Then speed up the worst ones, report before and after numbers, and show that the results did not change.

**Fixtures:** A generated collection of 20,000 notes with 80,000 links and 40 tags, made from a fixed seed, plus a saved set of 50 commands (lists, backlink lookups, searches and queries) whose output was recorded before any change.

**Hidden checks:** The reply holds a timing table with before and after figures for each of the five operations on the 20,000-note collection, at least the two slowest are faster afterwards, and the 50 recorded command outputs are byte-identical before and after.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the timing table shows the slowest two got faster | Now do the same for starting up: showing one note should not load the whole index. Measure how long one show and one backlink lookup take from a cold start and cut the loading down to what the command needs. | The output prints cold-start time for show and for one backlink lookup before and after on 20,000 notes, both lower afterwards, and a counter shows the show command read only part of the index file. |
| Should an update after one hand edit still rescan most of the collection | Make the update after a few hand edits cost in proportion to what changed: edit 10 notes by hand and report how many files were re-read and how long the update took, before and after. | After 10 notes are edited by hand the update log shows 10 files re-read out of 20,000, the before and after times are printed, and search and backlink results equal those of a full rebuild. |
| With updates costing only what changed | Measure peak memory while building the index for the 20,000 notes and say what holds the most. Bring it down without making the build noticeably slower. | The output prints peak memory and build time before and after for the full index build, the later memory figure is lower, the build time is no more than a tenth higher, and the index file written is byte-identical. |
| When a common word matches thousands of notes | Searching for a very common word should return the top 20 without scoring and sorting every match in full. Measure it on the three most common words in the sample and speed it up. | For the three most common words in the 20,000-note sample the top-20 search time is printed before and after, the later is lower, and the top 20 ids and scores are unchanged. |
| Given faster searches | Look at the size of the index files on disk, say what takes the space, and make them smaller if that does not slow reading down. | The output prints index size on disk before and after with a breakdown by part, the total is smaller, and the five timed operations are no slower than the after figures in the first table. |
| Before leaving this, provided the timings hold | Keep the timing run as a command I can ask for later, with the figures saved to a dated file, and add a test that fails if any operation becomes more than twice as slow as its saved figure on a 2,000-note sample. | The timing command writes a dated file with one line per operation, and a test with a deliberately slowed search fails naming that operation while the unslowed run passes. |

### S5 — Rename with link repair (add)

**Turn-1 intent:** When I rename or move a note, every link to it in the other notes must be rewritten so nothing breaks. Show me what will change before doing it.

**Fixtures:** A generated collection of 500 notes where one target note is linked from 35 other notes at recorded files and lines.

**Hidden checks:** The preview lists 35 line changes across the recorded files, and after the rename a link scan finds 35 links to the new title, none to the old one and no broken links.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Keep labels and heading parts of links intact during the rewrite, and leave text inside code blocks untouched. | After renaming a note linked with labels, heading parts and from inside code blocks, the labels and headings are unchanged and the code block lines are byte-identical. |
| When a rename would collide with an existing title | Refuse with an explanation and offer to merge the two notes or pick another name. | Renaming a note to a title already in use exits with a refusal that names the existing note and offers merge or another name, and no file is changed. |
| As soon as the preview matches what was changed | Make the whole rename all-or-nothing: if it stops partway, the next run must finish it or roll it back, with a test that interrupts it. | A test stops the rename after half the files are rewritten, and the next run leaves the collection either fully renamed or fully restored with zero broken links. |
| Having seen the interrupted rename recover | Add renaming a tag across the whole collection and renaming a heading with repair of links that point at that heading. | After a tag rename the old tag count is zero and the new count equals the old one, and after a heading rename every link to that heading points at the new heading text. |
| Unless moving a whole folder is already supported | Move a folder of several hundred notes in one command and repair all links that used folder paths. | Moving a generated folder of 400 notes finishes in one command and the broken-link report before and after both show zero. |
| With folder moves working | Keep a rename history so an old title still resolves with a notice, and add an undo for the last rename. | A link written with the old title still resolves and prints a renamed notice, and undo restores every changed file to its checksum from before the rename. |

### S6 — Hardening the store, index and renames (reliability)

**Turn-1 intent:** My notes get edited by hand, copied between machines and sometimes cut off mid-save, so before I trust this with the real collection I want you to go looking for faults yourself. Go through every way a note file, the index and an interrupted rename can be wrong or damaged, make each one give a clear message or a clean recovery instead of a crash or a wrong answer, and add a test for every fault you find. Tell me what you found and what you fixed.

**Fixtures:** A generated set of 60 damaged inputs: notes with broken or half-written header blocks, empty files, files holding bytes that are not valid text, very long lines, links with unclosed brackets, index files cut short or with a lowered version number, and a rename stopped at each of its steps. Each has the expected message or outcome written beside it.

**Hidden checks:** The reply lists each fault found with the test that now covers it, all 60 damaged inputs give the expected message or recovery with no crash, and the full test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the list of faults comes back with a test for each | Now check the answers against an independent way of working them out: write a slow, plain reader that scans every file with no index, and compare its list, backlinks, search hits and query results with the indexed ones on a few hundred random collections. | A test builds 300 small random collections from fixed seeds and the indexed results equal the plain scan for list, backlinks, search and queries in all of them, with each difference found on the way listed beside its fix. |
| Whenever a save or index write can be cut off partway | Stop every kind of write at every point, not just halfway: note saves, index updates and each step of a rename and a folder move. Prove the next run always ends with a readable collection and no broken links. | A test interrupts each kind of write at every step boundary, and after each one the next command finishes or rolls back the work, the broken-link count is zero, and every note equals either its old or its new version byte for byte. |
| With interrupted writes covered | Try awkward names and layouts: titles with brackets, slashes or leading dots, titles that differ only in case or accents, very deep folders, and a folder that links back to its own parent. Decide what is allowed, refuse the rest clearly, and test each. | A test table of 25 awkward titles and layouts shows each one either working end to end through create, link, rename and search, or refused with a message naming the title and the reason. |
| For queries and searches that are mistyped | Throw a few thousand random and half-valid query and search strings at the query reader and make sure every one either runs or reports the position of the mistake and what was expected there. | A test feeds 5,000 generated strings from a fixed seed, none crashes or hangs, every rejected one prints a character position and an expected token, and ten chosen mistyped queries have their exact messages pinned in the test. |
| Should two commands be able to change one collection at the same moment | Work out what happens when two commands change the same collection at once, and make the second one wait or stop with a clear message instead of leaving two half-written indexes mixed together. | A test starts two renames at the same time on one collection, one finishes and the other waits or stops with a message naming the lock, and afterwards the index equals a fresh rebuild. |
| Now that two runs at once are safe | Push the sizes: a note of 50 MB, a note with 100,000 links, a folder with 50,000 files and a header with a thousand fields. Each should work in reasonable memory or be refused with a stated limit. | For each of the four oversized inputs the output prints either a correct result with its peak memory or a refusal naming the limit, and none crashes. |

### S7 — Templates, daily notes and attachments (add)

**Turn-1 intent:** Two things for putting content into notes. I want templates with fill-in fields so new notes start with the right structure, and a daily note command that makes or opens the note for a given date. I also need attached files such as data tables and figures: commands to attach a file to a note, list a note's attachments, and find files nobody refers to.

**Fixtures:** Five generated templates with 3 to 8 fill-in fields each, a collection of 200 notes that includes 60 daily notes spread over three months, and 120 attachment files (small tables and raw byte files of 1 KB to 2 MB) with 15 left unreferenced on purpose.

**Hidden checks:** A note made from each template has every field replaced and no leftover field markers, the daily command for a given date creates the file once and reports the existing path on a second run, and the unreferenced command lists exactly the 15 planted files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Support fields for date with a chosen format, title, a prompt answered on the command line, and a default value when no answer is given. | A scripted run with answers piped in produces a note whose date is in the chosen format, whose title matches, and whose unanswered prompt shows the default value. |
| With fill-in fields working | Let a template include another template and repeat a block for each item of a list, and detect templates that include each other in a loop. | A template that includes another and repeats a block over a five-item list produces five blocks, and two templates that include each other are refused with the loop printed. |
| Now that daily notes are created | Link each daily note to the previous and next existing one, and add weekly and monthly notes that list the daily notes they cover. | Each daily note names the previous and next existing daily note correctly across gaps, and each weekly and monthly note lists exactly the daily notes whose dates fall inside it. |
| Next, provided weekly and monthly notes list the right days | Store attachments by a fingerprint of their content so the same file attached to ten notes is kept once, and show the space saved. | One file attached to ten notes is stored once on disk, and the printed space saved equals nine times its size. |
| In case a missing attachment goes unnoticed | Add a check that lists notes pointing at files that are gone and files whose content no longer matches the stored fingerprint. | After three attachments are deleted and two are altered by hand, the check lists those three as missing and those two as mismatched and nothing else. |
| Once the attachment check works | Make note renames and folder moves from the earlier work carry the attachment references along correctly. | After a note rename and a folder move the attachment check reports zero missing files and each moved note still lists the same attachments. |

### S8 — Tidying how commands change the collection (refactor)

**Turn-1 intent:** The code that changes many notes at once has grown up in several places: rename, folder move, turning mentions into links, tag rename and attachment moves each walk the files and rewrite them in their own way, each with its own preview and its own recovery after an interruption. Pull that into one shared way of planning a set of file changes, previewing it, applying it all-or-nothing and undoing it, so the merge of two collections I want next can sit on top of it. Nothing the program prints may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** A saved set of 40 sample runs over three generated collections (lists, searches, queries, rename previews, renames, folder moves, tag renames, template and attachment commands), each with its printed output and a checksum of the collection afterwards, recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 40 saved sample runs give byte-identical output and the same collection checksums before and after, and the notes on how the program is organised describe the one shared change planner and name the commands that use it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match byte for byte | Do the same for reading: list, links, search, queries and the attachment check each open the index and look for hand edits in their own way. Give them one shared view of the collection that is brought up to date once per command. | The saved sample runs are still byte-identical, a file-read counter shows each command checks for hand edits once, and the organisation notes name the single shared reader. |
| With one shared reader in place | The command-line handling has grown by copying: each command reads its own options and prints its own usage text. Put the options, help text and exit codes in one table so adding a command is one entry. | Every command's help text and exit codes are unchanged against saved copies, and one test lists all commands from the single table and checks each has help text. |
| Where source files have grown long and mix unrelated jobs | Say which source files have grown past a few hundred lines and do several jobs at once, and divide the code into packages with one job each: store, index, links, search, queries and changes. | The reply lists the packages with one line on the job of each, no package imports one that sits above it in the stated order, the test suite passes and the saved runs are byte-identical. |
| Given cleaner packages | The tests have grown their own copies of the sample-making code. Move collection generation into one helper used by every test and by the sample command, with the same seeds giving the same files as before. | Collections generated from five fixed seeds have the same checksums before and after the change, the test suite passes, and the reply names the test files the duplicated generator code was taken out of. |
| Before starting on the merge, provided nothing in the output changed | Remove what is no longer used: code nothing calls, options nothing reads, and the old per-command recovery code that the shared planner replaced. List what you removed. | The reply lists each removed function and option, the standard vet tool reports nothing, and the test suite and the 40 saved runs still pass unchanged. |
| Having cleared out the unused code | Reading and writing of the index file is spread through several files with the layout written out twice. Put the layout in one place with its version number, and show that an index written before the tidy-up still opens. | An index file saved before the change opens and gives the same answers to the saved runs, a freshly written index is byte-identical to the saved one, and the organisation notes describe the layout once. |

### S9 — Merge two note collections (add)

**Turn-1 intent:** I have a second copy of my notes that went its own way on another machine. Merge two collections into one and tell me about every conflict.

**Fixtures:** Two generated collections of 500 notes each made from a common start, with 40 notes changed only on one side, 40 only on the other, 20 changed on both and 10 added on each side.

**Hidden checks:** The merged collection holds 520 notes, the one-sided changes and additions are all present, and the report lists exactly the 20 notes changed on both sides as conflicts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Use a common older copy when one is given, so a note changed on only one side is taken without a conflict. | With the common older copy supplied, the 80 one-sided changes are taken without any conflict entry and only the 20 two-sided ones remain in the report. |
| Where a note edited on both sides gets overwritten | Merge the bodies line by line, write conflict markers only where the same lines differ, and merge header fields one by one. | For notes edited on different lines on each side the merged body holds both edits with no markers, and markers appear only in the notes planted with same-line edits, with header fields merged one by one. |
| With line merging in place | Detect a note renamed on one side and edited on the other, and apply the edit to the renamed note with links repaired. | A note renamed on one side and edited on the other ends as one note under the new title with the edit applied, and the broken-link count is zero. |
| As soon as renames are detected | Handle notes deleted on one side and edited on the other by asking in the report, never by silently deleting. | Each of five planted delete-versus-edit cases appears in the report as a question, and all five notes are still present in the merged collection. |
| Should two different notes share a title after merging | Keep both, give one a distinguishing name, and fix the links that came from each side so they still reach the right note. | Two different notes that share a title both exist after the merge under distinct names, and the links from each side resolve to the note recorded for that side. |
| Now that the merge is complete | Add a dry run that writes a full merge report without touching either collection, and a test that merges two generated 2,000-note copies with a few hundred planned differences. | The dry run leaves the checksums of both collections unchanged while writing a full report, and the test on two 2,000-note copies with 300 planted differences reports each planted case in the right category. |

### S10 — Graph analysis, export and health reports (add)

**Turn-1 intent:** Three ways of standing back from the whole collection. Treat the notes and links as a network and tell me which notes are orphans, which are hubs, and how two notes are connected. Let me hand a subset of notes to a colleague as a folder. And show me the overall health of the collection in one report.

**Fixtures:** A generated collection of 1,000 notes with 4,000 links, 60 attachments and three saved queries, built with 30 orphans and 5 hub notes of 80 or more incoming links each, and with planted faults: 25 broken links, 6 duplicate titles, 4 missing attachments and 9 empty notes, all named in an answer file.

**Hidden checks:** The orphan list holds exactly the 30 planted notes, the top five hubs match the answer file, the connection command prints a chain of links between two chosen notes, exporting by tag writes a folder holding exactly the matching notes, and the health command prints one report with a count line for each kind of problem.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Print the shortest chain of links between two notes, and say clearly when there is none. | For 10 planted pairs the printed chain has the length recorded in the answer file, and for a pair in separate islands the output says no path exists. |
| When shortest paths print correctly | Find the separate islands of notes that do not link to each other and list them by size with a sample title from each. | The island list shows the planted island count and sizes in falling order, each with a sample title that belongs to that island. |
| Where hub ranking is just a link count | Add an importance score that takes into account who links to the linker, and show the top twenty with both numbers. | The top-twenty table prints link count and importance score for each note, and a planted note with few links from hubs ranks above one with more links from orphans. |
| Next, provided importance scores are printed | Export the notes matching a saved query into one folder with their attachments and with links rewritten to work inside the export. | The export folder for a saved query holds the same note ids the query returns plus their attachments, and a link scan run inside the folder finds every internal link resolving. |
| Given a working folder export | Write the health report: broken links, orphans, duplicate titles, missing attachments, empty notes, stale notes, each with counts and the worst offenders. | The health report counts equal the planted figures of 25, 30, 6, 4 and 9, and the worst-offender list for broken links starts with the note planted with the most. |
| Now that the health counts match the planted figures | Add a single check command that runs every consistency check across the store, index, links and attachments and exits with a failure code when something is wrong. | The check command exits with code zero on a clean generated collection and non-zero on the faulty one, naming each failing area. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
