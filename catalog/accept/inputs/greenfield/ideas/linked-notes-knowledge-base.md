# linked-notes-knowledge-base — Linked notes knowledge base

## Persona

Researcher who tries each feature on a generated collection of realistic notes and reports exactly what the command printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I am a researcher with several thousand notes kept as plain text files, and I need a terminal tool that treats them as one connected body of knowledge. The hard parts are that notes link to each other by title, titles change, the same title can exist in two folders, and files get edited by hand so the tool can never assume its own index is up to date. I need a note store with a header block and body, links and backlinks, fast full-text search, a small query language over tags and fields, safe renames that repair links, templates, graph analysis, attachments, merging of two collections, and export with health reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Note format and store** (add) | I want to keep each note as a plain text file with a small header block (title, created date, tags, free fields) and a body. Give me commands to create, show, edit and list notes in a folder tree, and make a sample collection of a few hundred notes to try it on. | The list command prints 300 notes with title, date and tags, and a note made with the create command, changed with edit and printed with show comes back with the same header and body that were entered. | A generated folder tree of 300 note files in 12 folders, each with a header block of title, created date, 1 to 4 tags and two free fields, plus a body of 5 to 40 lines. | See S1 | None new |
| 2 | **Links and backlinks** (add) | Notes should link to each other by writing the target title in double square brackets. Show me the outgoing links and the backlinks for any note. | For 20 chosen notes the printed outgoing links and backlinks match the side file exactly, in both count and titles. | A generated collection of 400 notes holding 1,500 double-bracket links, with a side file listing the expected source and target of every link. | See S2 | None new |
| 3 | **Full-text search** (add) | I need to search the text of all notes for words and phrases and get the best matches first with a line of context. | Searching each planted word or phrase returns every host note from the answer file, each with one context line that contains the match, and a search for an unused word returns nothing. | A generated collection of 500 notes built from a 2,000-word made-up vocabulary, with 25 planted words and phrases whose host notes are recorded in an answer file. | See S3 | None new |
| 4 | **Tags and metadata queries** (add) | Give me a small query language so I can ask things like: notes tagged method and not tagged draft, created after a date, where the field status is open, sorted by date. | Each of the 10 sample queries returns exactly the ids in the answer file, in the sort order asked for. | A generated collection of 600 notes with 15 tags, a status field with three values, and created dates spread over two years, plus an answer file giving the expected note ids for 10 sample queries. | See S4 | None new |
| 5 | **Rename with link repair** (add) | When I rename or move a note, every link to it in the other notes must be rewritten so nothing breaks. Show me what will change before doing it. | The preview lists 35 line changes across the recorded files, and after the rename a link scan finds 35 links to the new title, none to the old one and no broken links. | A generated collection of 500 notes where one target note is linked from 35 other notes at recorded files and lines. | See S5 | None new |
| 6 | **Templates and daily notes** (add) | I want templates with fill-in fields so new notes start with the right structure, and a daily note command that makes or opens the note for a given date. | A note made from each template has every field replaced and no leftover field markers, and the daily command for a given date creates the file once and reports the existing path on a second run. | Five generated templates with 3 to 8 fill-in fields each and a collection with 60 existing daily notes spread over three months. | See S6 | None new |
| 7 | **Graph analysis** (add) | Treat the notes and links as a network and tell me things about it: which notes are orphans, which are hubs, and how two notes are connected. | The orphan list holds exactly the 30 planted notes, the top five hubs match the answer file, and the connection command prints a chain of links between two chosen notes. | A generated collection of 1,000 notes with 4,000 links, built with 30 orphans, 5 hub notes of 80 or more incoming links each, and an answer file naming them. | See S7 | None new |
| 8 | **Attachments** (add) | Notes need attached files such as data tables and figures. Give me commands to attach a file to a note, list attachments, and find files nobody refers to. | After attaching a file its name appears in that note's attachment list, and the unreferenced command lists exactly the 15 planted files. | A generated collection of 200 notes and 120 attachment files (small tables and raw byte files of 1 KB to 2 MB), with 15 files left unreferenced on purpose. | See S8 | None new |
| 9 | **Merge two note collections** (add) | I have a second copy of my notes that went its own way on another machine. Merge two collections into one and tell me about every conflict. | The merged collection holds 520 notes, the one-sided changes and additions are all present, and the report lists exactly the 20 notes changed on both sides as conflicts. | Two generated collections of 500 notes each made from a common start, with 40 notes changed only on one side, 40 only on the other, 20 changed on both and 10 added on each side. | See S9 | None new |
| 10 | **Export and health reports** (add) | I need to hand a subset of notes to a colleague and to see the overall health of the collection in one report. | Exporting by tag writes a folder holding exactly the matching notes, and the health command prints one report with a count line for each kind of problem. | A generated collection of 800 notes with 60 attachments, three saved queries, and planted faults: 25 broken links, 12 orphans, 6 duplicate titles, 4 missing attachments and 9 empty notes. | See S10 | None new |

## Session plans

### S1 — Note format and store (add)

**Turn-1 intent:** I want to keep each note as a plain text file with a small header block (title, created date, tags, free fields) and a body. Give me commands to create, show, edit and list notes in a folder tree, and make a sample collection of a few hundred notes to try it on.

**Fixtures:** A generated folder tree of 300 note files in 12 folders, each with a header block of title, created date, 1 to 4 tags and two free fields, plus a body of 5 to 40 lines.

**Hidden checks:** The list command prints 300 notes with title, date and tags, and a note made with the create command, changed with edit and printed with show comes back with the same header and body that were entered.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a sample generator that makes 3,000 notes across nested folders with varied headers, and show that listing them by folder and by date still works. | The generator writes 3,000 files in folders nested at least three deep, and the per-folder counts and the date-sorted list both add up to 3,000 with dates in order. |
| If a note with a broken header is skipped silently | Report the file and line where the header went wrong, and keep the rest of the note readable instead of dropping it. | A test feeds five notes with planted header faults and the output names each file and the faulty line number, while show still prints the body of each. |
| Once listing works on the big sample | Keep an index file so the list does not reread every note, and detect notes changed, added or deleted by hand since the index was written. | After one note is edited, one added and one deleted by hand, the list reports exactly those three as changed, added and deleted, and a counter shows a second list read zero note files. |
| If the index catches hand edits | Handle two notes with the same title in different folders: show both, and let me refer to one by its path or a short unique id. | Two generated notes with the same title in different folders both appear in show output with their paths and short ids, and asking by path or by id prints exactly one of them. |
| If duplicate titles are handled | Support header values that are lists, dates and numbers as well as plain text, and reject a date that is not a real calendar date with a clear message. | A note with a list, a date and a number in its header round-trips with the same types, and a header date of 30 February is refused with a message naming the field and value. |
| Once typed header values work | Make saving safe: if the write is cut off halfway the old note must still be intact, and add a test that proves it. | A test stops the write after half the bytes and then reads the note back, and its content equals the old version byte for byte. |

### S2 — Links and backlinks (add)

**Turn-1 intent:** Notes should link to each other by writing the target title in double square brackets. Show me the outgoing links and the backlinks for any note.

**Fixtures:** A generated collection of 400 notes holding 1,500 double-bracket links, with a side file listing the expected source and target of every link.

**Hidden checks:** For 20 chosen notes the printed outgoing links and backlinks match the side file exactly, in both count and titles.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support a link with a display label and a link to a heading inside the target note, and show each backlink with the line of text around it. | Generated notes with 50 labelled links and 50 heading links print the right target, label and heading for each, and every backlink line carries the source line text. |
| If a link points at a title that exists twice | Explain the clash, list the candidates, and let the link carry a folder path to pick one. | A link to a title that exists in two folders prints both candidate paths with a clash message, and the same link with a folder path resolves to one note. |
| Once labelled links work | List every broken link in the collection with file and line, and suggest the closest existing title for each. | With 40 planted broken links, the report lists 40 rows with file and line, and each planted near-miss title gets the intended existing title as its suggestion. |
| If square brackets inside a code block are counted as links | Ignore links inside fenced or indented code and inside escaped brackets, with tests for each case. | Tests with brackets inside fenced code, indented code and escaped brackets report zero links for those lines and still count the ordinary links beside them. |
| Once broken links are listed | Add notes that are mentioned by title in plain text but not linked, and offer a command that turns chosen mentions into links. | With 30 planted plain-text mentions the mentions command lists all 30 with file and line, and after converting five chosen ones those five lines contain bracket links and the other 25 are unchanged. |
| If backlinks on the 3,000-note sample are slow | Store the link table in the index and update only the notes that changed, then report the timing before and after. | On the 3,000-note sample the output prints backlink time before and after, the later one is smaller, and after editing one note the update log shows only that note was re-read. |

### S3 — Full-text search (add)

**Turn-1 intent:** I need to search the text of all notes for words and phrases and get the best matches first with a line of context.

**Fixtures:** A generated collection of 500 notes built from a 2,000-word made-up vocabulary, with 25 planted words and phrases whose host notes are recorded in an answer file.

**Hidden checks:** Searching each planted word or phrase returns every host note from the answer file, each with one context line that contains the match, and a search for an unused word returns nothing.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add exact phrases in quotes, words that must not appear, and prefix matching, and show the matched words marked in the context line. | Queries with a quoted phrase, an excluded word and a prefix return the note sets listed in the answer file, and each context line shows the matched words wrapped in markers. |
| If results come back in file order | Rank by how often and how rarely the words occur, with a boost for matches in the title, and print the score beside each result. | Each result line prints a score, scores fall from top to bottom, and a note with the word in its title outranks a planted note with the same word only in the body. |
| Once ranking works | Build a saved word index so a search over 3,000 notes does not read every file, and keep it correct after a note is edited or deleted. | A file-read counter shows a search on 3,000 notes opens no note files, and after one note is edited and one deleted the results match a fresh full scan. |
| If accented or mixed-case words fail to match | Fold case and accents for matching while showing the original text in results. | A search typed in lower case without accents finds planted notes holding the accented, mixed-case form, and the context line prints the original spelling. |
| Once the saved index works | Add tolerant matching that finds a word with one or two typing mistakes, and say in the result which word was actually matched. | Searching 20 planted words with one or two letters changed finds the right notes and each result line names the word that was actually matched. |
| If the index file is damaged or from an older version | Detect it, say what is wrong, and rebuild it instead of returning wrong results. | After the index file is cut short, and again after its version number is lowered, search prints what is wrong, rebuilds, and returns the same results as before the damage. |

### S4 — Tags and metadata queries (add)

**Turn-1 intent:** Give me a small query language so I can ask things like: notes tagged method and not tagged draft, created after a date, where the field status is open, sorted by date.

**Fixtures:** A generated collection of 600 notes with 15 tags, a status field with three values, and created dates spread over two years, plus an answer file giving the expected note ids for 10 sample queries.

**Hidden checks:** Each of the 10 sample queries returns exactly the ids in the answer file, in the sort order asked for.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add nested tags, so a query for a parent tag also finds its children, and a command that lists all tags with counts as a tree. | A query for a parent tag returns the notes of its child tags as well, and the tag tree prints counts where each parent equals its own notes plus its children. |
| If a mistyped query gives no results and no message | Report the exact position of the mistake in the query and what was expected there. | Ten mistyped queries each print an error with the character position of the fault and the expected token, and none returns an empty result quietly. |
| Once nested tags work | Allow brackets with and, or and not, comparisons on numbers and dates, and a test for a missing field. | Queries using brackets, and, or, not, number and date comparisons and a missing-field test return the id sets worked out by a plain loop over the same notes. |
| Once comparisons work | Let a query combine fields with text search and with links, for example notes that link to a given note and contain a phrase. | A query for notes that link to a named note and contain a planted phrase returns exactly the notes the generator recorded as having both. |
| If combined queries work | Add grouping and counting, such as notes per tag per month, printed as an aligned table and as comma-separated values. | The notes-per-tag-per-month table has columns that line up, its cells sum to the total number of tag uses, and the comma-separated output holds the same numbers. |
| Once grouping works | Let me save a query under a name, list saved queries, and run one by name; a saved query that no longer parses must be reported, not ignored. | A saved query appears in the saved list and returns the same ids when run by name, and a saved query whose text was broken by hand is reported with its name and error. |

### S5 — Rename with link repair (add)

**Turn-1 intent:** When I rename or move a note, every link to it in the other notes must be rewritten so nothing breaks. Show me what will change before doing it.

**Fixtures:** A generated collection of 500 notes where one target note is linked from 35 other notes at recorded files and lines.

**Hidden checks:** The preview lists 35 line changes across the recorded files, and after the rename a link scan finds 35 links to the new title, none to the old one and no broken links.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Keep labels and heading parts of links intact during the rewrite, and leave text inside code blocks untouched. | After renaming a note linked with labels, heading parts and from inside code blocks, the labels and headings are unchanged and the code block lines are byte-identical. |
| If a rename would collide with an existing title | Refuse with an explanation and offer to merge the two notes or pick another name. | Renaming a note to a title already in use exits with a refusal that names the existing note and offers merge or another name, and no file is changed. |
| Once the preview matches what was changed | Make the whole rename all-or-nothing: if it stops partway, the next run must finish it or roll it back, with a test that interrupts it. | A test stops the rename after half the files are rewritten, and the next run leaves the collection either fully renamed or fully restored with zero broken links. |
| Once the interrupted rename recovers | Add renaming a tag across the whole collection and renaming a heading with repair of links that point at that heading. | After a tag rename the old tag count is zero and the new count equals the old one, and after a heading rename every link to that heading points at the new heading text. |
| If moving a whole folder is not supported | Move a folder of several hundred notes in one command and repair all links that used folder paths. | Moving a generated folder of 400 notes finishes in one command and the broken-link report before and after both show zero. |
| Once folder moves work | Keep a rename history so an old title still resolves with a notice, and add an undo for the last rename. | A link written with the old title still resolves and prints a renamed notice, and undo restores every changed file to its checksum from before the rename. |

### S6 — Templates and daily notes (add)

**Turn-1 intent:** I want templates with fill-in fields so new notes start with the right structure, and a daily note command that makes or opens the note for a given date.

**Fixtures:** Five generated templates with 3 to 8 fill-in fields each and a collection with 60 existing daily notes spread over three months.

**Hidden checks:** A note made from each template has every field replaced and no leftover field markers, and the daily command for a given date creates the file once and reports the existing path on a second run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support fields for date with a chosen format, title, a prompt answered on the command line, and a default value when no answer is given. | A scripted run with answers piped in produces a note whose date is in the chosen format, whose title matches, and whose unanswered prompt shows the default value. |
| If an unknown field in a template is left in the note as raw text | Stop with a message naming the template, the line and the unknown field. | A template with a misspelt field stops with a message naming the template, the line number and the field, and writes no note. |
| Once fields work | Let a template include another template and repeat a block for each item of a list, and detect templates that include each other in a loop. | A template that includes another and repeats a block over a five-item list produces five blocks, and two templates that include each other are refused with the loop printed. |
| Once daily notes are created | Link each daily note to the previous and next existing one, and add weekly and monthly notes that list the daily notes they cover. | Each daily note names the previous and next existing daily note correctly across gaps, and each weekly and monthly note lists exactly the daily notes whose dates fall inside it. |
| If week numbers are wrong around the new year | Fix week numbering at year boundaries and add tests for the first and last days of several years. | Tests for the first and last three days of ten different years print week numbers that match a table of expected values in the test file. |
| Once weekly notes work | Add a roll-forward command that copies unfinished task lines from the last daily note into today's and marks the originals as moved. | After roll-forward today's note holds the 12 planted unfinished task lines, the earlier note marks those 12 as moved, and finished tasks are not copied. |

### S7 — Graph analysis (add)

**Turn-1 intent:** Treat the notes and links as a network and tell me things about it: which notes are orphans, which are hubs, and how two notes are connected.

**Fixtures:** A generated collection of 1,000 notes with 4,000 links, built with 30 orphans, 5 hub notes of 80 or more incoming links each, and an answer file naming them.

**Hidden checks:** The orphan list holds exactly the 30 planted notes, the top five hubs match the answer file, and the connection command prints a chain of links between two chosen notes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the shortest chain of links between two notes, and say clearly when there is none. | For 10 planted pairs the printed chain has the length recorded in the answer file, and for a pair in separate islands the output says no path exists. |
| Once paths work | Find the separate islands of notes that do not link to each other and list them by size with a sample title from each. | The island list shows the planted island count and sizes in falling order, each with a sample title that belongs to that island. |
| If hub ranking is just a link count | Add an importance score that takes into account who links to the linker, and show the top twenty with both numbers. | The top-twenty table prints link count and importance score for each note, and a planted note with few links from hubs ranks above one with more links from orphans. |
| Once importance scores work | Find groups of closely linked notes and name each group by its most common tags. | On a sample built from eight tight clusters with distinct tags, the groups found match the planted clusters for at least 95 percent of notes and each group is named by its planted tag. |
| Once groups are found | Find notes that are the only bridge between two parts of the collection, since those are the ones I must not delete. | The bridge list equals the planted bridge notes, and a test removes each one and confirms the island count rises. |
| If analysis of the 3,000-note sample is slow | Measure each analysis on a 20,000-note generated sample and speed up the slowest one, reporting timings before and after. | The output shows a timing table for every analysis on a 20,000-note sample, and the slowest one has a lower after figure with unchanged results. |

### S8 — Attachments (add)

**Turn-1 intent:** Notes need attached files such as data tables and figures. Give me commands to attach a file to a note, list attachments, and find files nobody refers to.

**Fixtures:** A generated collection of 200 notes and 120 attachment files (small tables and raw byte files of 1 KB to 2 MB), with 15 files left unreferenced on purpose.

**Hidden checks:** After attaching a file its name appears in that note's attachment list, and the unreferenced command lists exactly the 15 planted files.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Store attachments by a fingerprint of their content so the same file attached to ten notes is kept once, and show the space saved. | One file attached to ten notes is stored once on disk, and the printed space saved equals nine times its size. |
| If a missing attachment goes unnoticed | Add a check that lists notes pointing at files that are gone and files whose content no longer matches the stored fingerprint. | After three attachments are deleted and two are altered by hand, the check lists those three as missing and those two as mismatched and nothing else. |
| Once the check works | Make note renames and folder moves from the earlier work carry the attachment references along correctly. | After a note rename and a folder move the attachment check reports zero missing files and each moved note still lists the same attachments. |
| Once moves keep attachments | Pull searchable text out of plain text and comma-separated attachments so search finds a note by the content of its attachment. | A word planted only inside a text attachment and one inside a comma-separated attachment each return the owning note in search. |
| If a very large attachment makes the command use too much memory | Copy and fingerprint in pieces and prove it on a generated file of several hundred megabytes without holding it all in memory. | Attaching a generated 400 MB file succeeds with a reported peak memory under 50 MB and a stored fingerprint equal to one computed separately. |
| Once large files work | Add a cleanup command that moves unreferenced files to a holding folder with a list, and a restore command that puts them back. | Cleanup moves the 15 unreferenced files to the holding folder and writes a list of 15 lines, and restore returns all of them with matching checksums. |

### S9 — Merge two note collections (add)

**Turn-1 intent:** I have a second copy of my notes that went its own way on another machine. Merge two collections into one and tell me about every conflict.

**Fixtures:** Two generated collections of 500 notes each made from a common start, with 40 notes changed only on one side, 40 only on the other, 20 changed on both and 10 added on each side.

**Hidden checks:** The merged collection holds 520 notes, the one-sided changes and additions are all present, and the report lists exactly the 20 notes changed on both sides as conflicts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Use a common older copy when one is given, so a note changed on only one side is taken without a conflict. | With the common older copy supplied, the 80 one-sided changes are taken without any conflict entry and only the 20 two-sided ones remain in the report. |
| If a note edited on both sides is overwritten | Merge the bodies line by line, write conflict markers only where the same lines differ, and merge header fields one by one. | For notes edited on different lines on each side the merged body holds both edits with no markers, and markers appear only in the notes planted with same-line edits, with header fields merged one by one. |
| Once line merging works | Detect a note renamed on one side and edited on the other, and apply the edit to the renamed note with links repaired. | A note renamed on one side and edited on the other ends as one note under the new title with the edit applied, and the broken-link count is zero. |
| Once renames are detected | Handle notes deleted on one side and edited on the other by asking in the report, never by silently deleting. | Each of five planted delete-versus-edit cases appears in the report as a question, and all five notes are still present in the merged collection. |
| If two different notes share a title after merging | Keep both, give one a distinguishing name, and fix the links that came from each side so they still reach the right note. | Two different notes that share a title both exist after the merge under distinct names, and the links from each side resolve to the note recorded for that side. |
| Once the merge is complete | Add a dry run that writes a full merge report without touching either collection, and a test that merges two generated 2,000-note copies with a few hundred planned differences. | The dry run leaves the checksums of both collections unchanged while writing a full report, and the test on two 2,000-note copies with 300 planted differences reports each planted case in the right category. |

### S10 — Export and health reports (add)

**Turn-1 intent:** I need to hand a subset of notes to a colleague and to see the overall health of the collection in one report.

**Fixtures:** A generated collection of 800 notes with 60 attachments, three saved queries, and planted faults: 25 broken links, 12 orphans, 6 duplicate titles, 4 missing attachments and 9 empty notes.

**Hidden checks:** Exporting by tag writes a folder holding exactly the matching notes, and the health command prints one report with a count line for each kind of problem.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Export the notes matching a saved query into one folder with their attachments and with links rewritten to work inside the export. | The export folder for a saved query holds the same note ids the query returns plus their attachments, and a link scan run inside the folder finds every internal link resolving. |
| If links to notes outside the export are left dangling | Turn them into plain text with a footnote list of what was left out. | Exported notes hold no bracket links to notes outside the export, and each has a footnote list whose entries equal the left-out titles. |
| Once folder export works | Add export to a single long text document with a table of contents, notes ordered by link structure, and numbered cross references. | The single document has a contents entry for every exported note, every numbered cross reference points at a section number that exists, and no note appears before a note it is listed under. |
| Once the single document works | Write the health report: broken links, orphans, duplicate titles, missing attachments, empty notes, stale notes, each with counts and the worst offenders. | The health report counts equal the planted figures of 25, 12, 6, 4 and 9, and the worst-offender list for broken links starts with the note planted with the most. |
| If the health report has no way to compare over time | Save each report as a dated record and print what improved and what got worse since the previous one. | After five broken links are fixed and three new orphans are made, the comparison prints broken links down by five and orphans up by three against the dated earlier record. |
| Once comparisons work | Add a single check command that runs every consistency check across the store, index, links and attachments and exits with a failure code when something is wrong. | The check command exits with code zero on a clean generated collection and non-zero on the faulty one, naming each failing area. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
