# offline-issue-tracker — Offline issue tracker

## Persona

Team lead of a small software team who tests each change on a realistic made-up backlog and reports what the commands printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: Start with a Go module and a main package that prints the project name and a local smoke check. Use only the Go standard library.

## Product thinking

I lead a small team that often works with no connection at all, and I need an issue tracker that lives entirely in local files inside our project folder. The hard part is that each of us changes our own copy and the copies must later merge without losing comments, state changes or history, even when two people edited the same issue. It also has to stay quick with thousands of issues and never damage its files if it is stopped halfway through a save. The product needs issues with comments, workflows, labels and saved searches, plain-text boards and sprints, links between issues, full history with undo, merging of copies, time tracking, reports, and import, export and archive.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Issues and comments** (add) | I want to create issues with a title, description, assignee and priority from the command line, add comments to them, and list and show them. Make a sample backlog of about 300 issues so we have something real to try it on. | The list command prints 300 rows, and showing one issue prints its title, description, assignee, priority and its comments in the order they were added. | A generated backlog of 300 issues spread over 8 made-up assignees and 4 priorities, with 900 comments, plus a second generated backlog of 5,000 issues for timing. | See S1 | None new |
| 2 | **States and workflows** (add) | Issues need states like open, in progress, in review and done, with rules about which moves are allowed. Let me describe the workflow in a settings file and move issues through it. | Moving an issue along an allowed path changes the state shown by the show command, and a move that the settings file does not list is refused with a failure exit code and the state left as it was. | A generated workflow settings file with 4 states and 6 allowed moves, and the 300-issue backlog with every issue starting in the open state. | See S2 | None new |
| 3 | **Labels, filters and saved searches** (add) | I want labels on issues and a way to filter the list by label, state, assignee, priority, text and dates. Let me save a filter under a name and run it again later. | Filtering by a label, a state and an assignee together returns exactly the issues a plain count over the data gives, and a filter saved under a name returns the same ids when run by name. | The 300-issue backlog given 12 generated labels with one to three labels per issue, creation dates spread over 180 days, and 20 issues containing a planted phrase. | See S3 | None new |
| 4 | **Board and sprint views in the terminal** (add) | Print me a board as plain text, with a column per state and issues as cards. I also want sprints with start and end dates that I can put issues into. | The printed board has one column heading per state and every issue id appears exactly once under its own state, and the sprint listing shows each sprint's dates and its 20 issues. | The 300-issue backlog spread over 4 states, plus 3 generated two-week sprints with start and end dates and 20 issues placed in each. | See S4 | None new |
| 5 | **Links and dependencies** (add) | Let me link issues: blocks, is blocked by, duplicates, relates to, and parent and child. Show the links when I view an issue. | Showing an issue prints each of its links with kind and the other issue's id, and a blocks link on one issue appears as is blocked by on the other. | The 300-issue backlog with 400 generated links of five kinds, including 15 parent issues with two levels of children, plus a 5,000-issue backlog with 10,000 links for timing. | See S5 | None new |
| 6 | **Full history and undo** (add) | I want every change to every issue recorded: who, when, and the old and new values. Show me the history of an issue and let me undo the last change. | The history of one issue lists each of its changes with who, when, old value and new value in time order, and after undo the changed field shows its earlier value. | The 300-issue backlog with a generated script of 2,000 changes by 8 people over 90 days, and a larger generated script of 100,000 changes for timing. | See S6 | None new |
| 7 | **Merge two copies with conflicts** (add) | Two of us work on separate copies of the tracker folder. I need a command that merges another copy into mine, bringing in new issues, comments and changes from both sides. | After the merge my copy holds 380 issues and all comments from both sides, and the command prints counts of issues, comments and changes brought in. | Two generated copies of a 300-issue tracker that split from one base, each then given 40 new issues, 60 new comments and 80 field changes, with 10 planted same-field clashes. | See S7 | None new |
| 8 | **Time tracking and estimates** (add) | Let me put an estimate on an issue and log time spent against it with a date and a note. Show the remaining time per issue. | For an issue with an 8-hour estimate and logs of 3 and 2 hours, show prints 3 hours remaining and lists both logs with their dates and notes. | The 300-issue backlog with estimates on 200 issues and 1,500 generated time logs by 8 people over 6 weeks, each with a date and a note. | See S8 | None new |
| 9 | **Reports and burndown** (add) | I want a burndown for a sprint: remaining work per day against the ideal line, printed as a table and a plain text chart. | The burndown table has one row per sprint day with remaining work matching the scripted completions and an ideal line falling evenly to zero, and the text chart has one mark per day in the matching rows. | A generated two-week sprint of 40 issues with estimates and a scripted history of daily completions, plus 6 earlier generated sprints and a scripted history of 100,000 changes for timing. | See S9 | None new |
| 10 | **Import, export and archive** (add) | Let me export the whole tracker to a single file and import it into an empty folder, getting back exactly the same issues, comments, links and history. | After export and import into an empty folder, an export of the new folder is byte for byte the same as the first export file, and the counts of issues, comments, links and history entries match. | The 300-issue tracker with comments, links and history, a generated comma-separated file of 500 issues including 30 descriptions with quoted commas and line breaks and 12 bad rows, and a 5,000-issue tracker for timing. | See S10 | None new |

## Session plans

### S1 — Issues and comments (add)

**Turn-1 intent:** I want to create issues with a title, description, assignee and priority from the command line, add comments to them, and list and show them. Make a sample backlog of about 300 issues so we have something real to try it on.

**Fixtures:** A generated backlog of 300 issues spread over 8 made-up assignees and 4 priorities, with 900 comments, plus a second generated backlog of 5,000 issues for timing.

**Hidden checks:** The list command prints 300 rows, and showing one issue prints its title, description, assignee, priority and its comments in the order they were added.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me edit an issue's title, description, assignee and priority after it is created, and show clearly what changed. | After editing each of the four fields of one issue, the command output lists every field with its old and new value and a later show prints the new values. |
| If issue numbers are a plain counter | Give issues ids that cannot clash when two people create issues in separate copies of the folder, with a short form I can type. | A test creates 200 issues in each of two separate copies of the folder and finds no id shared between them, and an issue can be shown by typing only the short form of its id. |
| Once editing works | Support long descriptions and comments of many lines, read from a text file or from typed input, keeping blank lines and indentation exactly. | A 60-line description with blank lines and indented lines, given once from a file and once from typed input, is saved and printed back byte for byte the same. |
| If bad input is accepted quietly | Reject an empty title, an unknown issue id and an unknown priority with a message that says what was wrong and what is allowed. | An empty title, an unknown issue id and an unknown priority each end with a failure exit code and a message naming the bad value and the allowed values, and no file is changed. |
| Once comments can be added | Let me edit and delete comments, keeping a note that the comment was changed, by whom and when. | After editing one comment and deleting another, show prints the new text with a note giving who changed it and when, and the deleted comment's place shows a removal note. |
| If listing 5,000 issues is slow | Make listing and showing quick on a 5,000-issue backlog and report the timings before and after. | The printed table gives list and show times on the 5,000-issue backlog before and after the change, with the after times lower and the listed rows unchanged. |

### S2 — States and workflows (add)

**Turn-1 intent:** Issues need states like open, in progress, in review and done, with rules about which moves are allowed. Let me describe the workflow in a settings file and move issues through it.

**Fixtures:** A generated workflow settings file with 4 states and 6 allowed moves, and the 300-issue backlog with every issue starting in the open state.

**Hidden checks:** Moving an issue along an allowed path changes the state shown by the show command, and a move that the settings file does not list is refused with a failure exit code and the state left as it was.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me define a second workflow for bugs with extra states such as needs-info and cannot-reproduce, and pick the workflow by issue type. | An issue of type bug can be moved to needs-info and cannot-reproduce while an issue of another type is refused those states, as shown by command output and tests. |
| If a forbidden move is only refused | When a move is not allowed, list the moves that are allowed from the current state. | A refused move prints the current state and the full list of moves allowed from it, matching the settings file. |
| Once two workflows exist | Add conditions on moves, such as needing an assignee before in progress and a closing reason before done. | Moving to in progress without an assignee and to done without a closing reason are both refused with the missing item named, and both succeed once the item is supplied. |
| Once move conditions work | Check a workflow file when it is loaded and report states nobody can reach, states with no way out and misspelled state names, with line numbers. | Loading a generated workflow file with one unreachable state, one state with no way out and one misspelled state name prints three findings, each with the right line number. |
| If issues can be left in a state that was removed from the workflow | Find issues sitting in a state that no longer exists and let me map them to a new state in one command. | After removing a state from the workflow, a command lists the 25 issues still sitting in it, and one mapping command moves all 25 to the chosen state. |
| Once state changes are recorded | Show for any issue how long it spent in each state, and list the issues that have sat longest in review. | For an issue with a scripted series of dated moves the printed time per state equals the hand-worked durations, and the longest-in-review list is in descending order of time. |

### S3 — Labels, filters and saved searches (add)

**Turn-1 intent:** I want labels on issues and a way to filter the list by label, state, assignee, priority, text and dates. Let me save a filter under a name and run it again later.

**Fixtures:** The 300-issue backlog given 12 generated labels with one to three labels per issue, creation dates spread over 180 days, and 20 issues containing a planted phrase.

**Hidden checks:** Filtering by a label, a state and an assignee together returns exactly the issues a plain count over the data gives, and a filter saved under a name returns the same ids when run by name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me combine conditions with and, or, not and brackets in a single search line. | A search line mixing and, or, not and brackets returns the same set of ids as a slow reference check written in the tests, for 30 generated search lines. |
| If a mistyped search gives an empty result with no warning | Report mistakes in a search line with the position of the problem and a suggestion for misspelled field names. | A search line with a misspelled field name and one with an unclosed bracket each print an error with the character position, and the misspelled field gets a suggested correct name. |
| Once combined searches work | Add text search over titles, descriptions and comments, with whole-phrase matching and results ordered by how well each issue matches. | A whole-phrase search returns exactly the 20 issues with the planted phrase, and issues where the phrase is in the title are printed above those where it appears only in a comment. |
| Once saved searches reopen after a restart | Add sorting by several fields and grouping with counts per group, for example open issues per assignee per label. | Grouped output of open issues per assignee per label prints counts that add up to the total number of open issues with labels, and a two-field sort prints rows in the stated order. |
| If text search over 5,000 issues is slow | Keep a search index on disk that is updated as issues change, and show timings before and after. | The timing table shows text search on 5,000 issues before and after the index, and after editing one issue a search for its new text finds it without rebuilding the index. |
| Once labels are in use | Let me rename, merge and delete labels across all issues, with a preview of how many issues are affected before anything changes. | The preview for a label merge prints the number of issues affected without changing any file, and after the real run that same number of issues carries the merged label and the old label is gone. |

### S4 — Board and sprint views in the terminal (add)

**Turn-1 intent:** Print me a board as plain text, with a column per state and issues as cards. I also want sprints with start and end dates that I can put issues into.

**Fixtures:** The 300-issue backlog spread over 4 states, plus 3 generated two-week sprints with start and end dates and 20 issues placed in each.

**Hidden checks:** The printed board has one column heading per state and every issue id appears exactly once under its own state, and the sprint listing shows each sprint's dates and its 20 issues.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make the board fit a given width such as 80 or 120 characters, shortening long titles sensibly and keeping columns lined up, including titles with accented and double-width characters. | At widths 80 and 120 no printed line is wider than the limit and all column separators sit at the same character positions on every line, including for 10 generated titles with accented and double-width characters. |
| If a column with many cards makes the board very long | Add a limit on work in progress per column, flag columns over the limit, and fold long columns with a count of hidden cards. | With a limit of 5 on a column holding 40 cards, the column heading is marked as over the limit and the folded column prints a count of 35 hidden cards. |
| Once sprints exist | Let me order issues within a sprint by rank and move an issue up, down or to a given position, keeping the order when saved and reopened. | After moving one issue up, one down and one to position 3, the printed sprint order matches the expected order, and it is the same after the tool is closed and started again. |
| Once ranking works | Add a backlog view and a command that plans a sprint by filling it from the top of the backlog until a capacity is reached. | Planning a sprint with a capacity of 40 points fills it from the top of the backlog in rank order and stops with a total at or under 40, as shown in the printed plan. |
| If closing a sprint leaves unfinished issues behind | Close a sprint with a summary and carry unfinished issues to the next sprint or back to the backlog, whichever I choose. | Closing a sprint with 6 unfinished issues prints a summary with done and unfinished counts, and the 6 issues are then listed in the next sprint or the backlog according to the option given. |
| Once the board prints well | Add rows by assignee or by label across the board, and write the board to a text file. | The board with rows by assignee prints one row per assignee with the same total card count as the plain board, and the saved text file is identical to the printed output. |

### S5 — Links and dependencies (add)

**Turn-1 intent:** Let me link issues: blocks, is blocked by, duplicates, relates to, and parent and child. Show the links when I view an issue.

**Fixtures:** The 300-issue backlog with 400 generated links of five kinds, including 15 parent issues with two levels of children, plus a 5,000-issue backlog with 10,000 links for timing.

**Hidden checks:** Showing an issue prints each of its links with kind and the other issue's id, and a blocks link on one issue appears as is blocked by on the other.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Stop me from moving an issue to done while something that blocks it is still open, and say which issues are in the way. | Moving an issue to done while two open issues block it is refused with both ids named, and succeeds after those two are done. |
| If a circular chain of blocking links is accepted | Refuse a link that would create a loop and print the loop. | Adding a link that would close a chain of four blocking links into a loop is refused and the four ids of the loop are printed in order. |
| Once blocking is enforced | Print the tree of a large piece of work with its children and grandchildren, with progress added up at each level. | The printed tree for a parent with 3 children and 9 grandchildren shows done and total counts at each level that match a hand count. |
| Once trees print | List what is ready to start now and the longest chain of blocked work across the whole backlog. | The ready-to-start list contains only issues with no open blocker, and the printed longest blocked chain has the planted length of 7 issues. |
| Once an issue can be marked as a duplicate | Closing an issue as a duplicate should carry its comments and labels over to the original and leave a pointer behind. | After closing an issue as a duplicate, the original shows the 3 carried comments and 2 carried labels, and the closed issue shows a pointer to the original. |
| If dependency listings on 5,000 issues with 10,000 links are slow | Make them quick and report the timings. | The timing table gives ready-list and tree times on 5,000 issues with 10,000 links before and after, with the after times lower and the output unchanged. |

### S6 — Full history and undo (add)

**Turn-1 intent:** I want every change to every issue recorded: who, when, and the old and new values. Show me the history of an issue and let me undo the last change.

**Fixtures:** The 300-issue backlog with a generated script of 2,000 changes by 8 people over 90 days, and a larger generated script of 100,000 changes for timing.

**Hidden checks:** The history of one issue lists each of its changes with who, when, old value and new value in time order, and after undo the changed field shows its earlier value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me undo several steps and redo them, including changes that touched many issues at once such as a label merge. | Three undos followed by three redos, with a label merge touching 40 issues among the steps, leave the data files identical by fingerprint to the state before the undos. |
| If undoing a bulk change restores only some of the issues | Treat a bulk command as one step, so undo restores everything it touched or nothing. | A single undo after a bulk change that touched 40 issues restores all 40, checked by comparing every one with its saved earlier copy. |
| Once undo and redo work | Show an issue as it was on any past date, and list everything that changed across the tracker between two dates. | Showing an issue as of a past date prints the values recorded in the change script for that date, and the between-dates listing has exactly as many entries as the script holds for those dates. |
| Once past views work | Let me put a single field of an issue back to an older value without undoing later changes to other fields. | After putting the priority back to an older value, the priority shows the old value while a later title change is still in place, and the history has one new entry. |
| If stopping the tool in the middle of a save can leave damaged files | Make saving safe against being interrupted, so a half-written change is either finished or rolled back on the next start, and add a test that proves it. | A test that stops the tool at 50 different points during a save finds on each restart either the full old state or the full new state, with no file that fails to load. |
| If history gets slow after many changes | Keep history reading quick after 100,000 recorded changes and report the size on disk. | The report prints history read times for one issue and the size on disk after 100,000 recorded changes, with the read time under the stated limit. |

### S7 — Merge two copies with conflicts (add)

**Turn-1 intent:** Two of us work on separate copies of the tracker folder. I need a command that merges another copy into mine, bringing in new issues, comments and changes from both sides.

**Fixtures:** Two generated copies of a 300-issue tracker that split from one base, each then given 40 new issues, 60 new comments and 80 field changes, with 10 planted same-field clashes.

**Hidden checks:** After the merge my copy holds 380 issues and all comments from both sides, and the command prints counts of issues, comments and changes brought in.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | When both sides changed different fields of the same issue, keep both changes without asking. | For 20 issues where one side changed the title and the other the priority, the merged issue holds both new values and no conflict is reported. |
| If both sides changed the same field and one value silently wins | Report it as a conflict showing both values and the value they started from, and let me choose mine, theirs or type a new one. | The 10 planted clashes are each reported with my value, their value and the starting value, and choosing mine, theirs or a typed value leaves that value in the issue. |
| Once conflicts can be settled | Handle the harder cases: one side deleted an issue the other edited, both sides commented, both renamed the same label differently, and a state the workflow forbids after merging. | Tests for an issue deleted on one side and edited on the other, comments on both sides, a label renamed two ways and a state the workflow forbids each pass with the outcome stated in the test. |
| Once those cases work | Merging the same copy twice must change nothing, and merging A into B then B into A must leave both identical; prove it with tests on a made-up pair of 1,000-issue copies. | On a generated pair of 1,000-issue copies, a second merge of the same copy changes no file, and after merging each way both folders have the same fingerprint. |
| If a merge cannot be stopped halfway | Let me preview a merge without changing anything, and stop and resume a merge with the unsettled conflicts kept in a file. | The preview prints the planned changes while the folder fingerprint stays the same, and a merge stopped with 4 unsettled conflicts leaves a file listing those 4 that a resume picks up. |
| Once two copies merge cleanly | Merge three or more copies that split off at different times, and keep the combined history in true time order. | Merging three copies that split at different times gives the same final fingerprint in any merge order, and the combined history prints in non-decreasing time order. |

### S8 — Time tracking and estimates (add)

**Turn-1 intent:** Let me put an estimate on an issue and log time spent against it with a date and a note. Show the remaining time per issue.

**Fixtures:** The 300-issue backlog with estimates on 200 issues and 1,500 generated time logs by 8 people over 6 weeks, each with a date and a note.

**Hidden checks:** For an issue with an 8-hour estimate and logs of 3 and 2 hours, show prints 3 hours remaining and lists both logs with their dates and notes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a start and stop timer so I do not have to type durations, and handle a timer I forgot to stop overnight. | With the clock set by a test, a start and stop 90 minutes apart logs 90 minutes, and a timer left running overnight is reported and capped or asked about rather than logged as 14 hours. |
| If durations must be typed as minutes only | Accept forms such as 1h30m, 1.5h, 2d and 45m, with a setting for hours per working day, and reject unclear ones with a helpful message. | The forms 1h30m, 1.5h, 2d and 45m are stored as 90, 90, 960 and 45 minutes with an 8-hour day setting, and unclear forms such as 1.5.h are refused with a message showing accepted forms. |
| Once time logs exist | Print a weekly timesheet per person with totals per day and per issue, and write it to a comma-separated file. | The weekly timesheet for one person prints day totals and issue totals that both add up to the same week total, and the comma-separated file holds the same numbers. |
| Once timesheets work | Add estimates and time spent up from child issues to parents and sprints, and flag issues that have gone over their estimate. | A parent's estimate and time spent equal the sums of its children, a sprint's totals equal the sums of its issues, and the 12 planted over-estimate issues are all flagged. |
| Once totals add up | Add working calendars with weekends, holidays and days off per person, and use them to say whether a sprint's remaining work fits the remaining working days. | With a calendar holding weekends, 2 holidays and 3 days off, the printed remaining working days match a hand count and the fits or does not fit answer follows from the printed hours. |
| If merged copies can hold overlapping time logs | Detect time logs by the same person that overlap in time after a merge and list them for correction. | After a merge, the 5 planted pairs of overlapping logs by the same person are listed with both time ranges and no other pair is listed. |

### S9 — Reports and burndown (add)

**Turn-1 intent:** I want a burndown for a sprint: remaining work per day against the ideal line, printed as a table and a plain text chart.

**Fixtures:** A generated two-week sprint of 40 issues with estimates and a scripted history of daily completions, plus 6 earlier generated sprints and a scripted history of 100,000 changes for timing.

**Hidden checks:** The burndown table has one row per sprint day with remaining work matching the scripted completions and an ideal line falling evenly to zero, and the text chart has one mark per day in the matching rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add velocity over the last several sprints and a forecast of when the backlog will be done, as a range rather than a single date. | Velocity over the 6 earlier sprints equals the hand-worked average, and the forecast prints an earlier and a later date with the earlier one first. |
| If work added in the middle of a sprint is hidden in the burndown | Show scope changes separately, so added and removed work is visible per day. | For a sprint with 5 issues added on day 4 and 2 removed on day 7, the table shows added and removed work on exactly those days. |
| Once velocity works | Report how long issues take from start to done and from creation to done, using the state history, with the middle value and the 85th percentile per issue type. | The printed middle value and 85th percentile of start-to-done and creation-to-done times per issue type match values worked out separately in a test from the same state history. |
| Once those times print | Add a table of how many issues were in each state on each day, and a report of issues stuck longest in their current state. | Each day's row in the state count table adds up to the number of issues existing that day, and the stuck list is in descending order of days in the current state. |
| If reports over a long history are slow | Make every report quick on 5,000 issues with 100,000 recorded changes and report the timings. | The timing table gives the time of every report on 5,000 issues with 100,000 recorded changes before and after, with each after time under the stated limit. |
| Once reports print | Write any report to a text file and a comma-separated file, and add a one-page status summary for a date range. | The text file matches the printed report, the comma-separated file parses to the same numbers, and the status summary for a date range fits within 60 lines. |

### S10 — Import, export and archive (add)

**Turn-1 intent:** Let me export the whole tracker to a single file and import it into an empty folder, getting back exactly the same issues, comments, links and history.

**Fixtures:** The 300-issue tracker with comments, links and history, a generated comma-separated file of 500 issues including 30 descriptions with quoted commas and line breaks and 12 bad rows, and a 5,000-issue tracker for timing.

**Hidden checks:** After export and import into an empty folder, an export of the new folder is byte for byte the same as the first export file, and the counts of issues, comments, links and history entries match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Import issues from a comma-separated file with a mapping of columns to fields, coping with quoted commas and line breaks inside descriptions. | With a column mapping file, the import creates the expected number of issues and the 30 descriptions with quoted commas and line breaks are stored exactly as written. |
| If one bad row stops the whole import | Import the good rows, write the bad ones to a reject file with reasons, and print a summary. | The import brings in the 488 good rows, writes the 12 bad rows to a reject file with a reason on each, and prints a summary with both counts. |
| Once imports work | Importing the same file twice should update rather than duplicate, matching on an outside id column. | Importing the same file a second time leaves the issue count unchanged, and a changed row with the same outside id updates the existing issue. |
| Once the exported file reopens identically | Move closed issues older than a date into a separate archive file that search can still reach on request, and let me restore from it. | Archiving closed issues older than a date removes the expected number from the normal list, search finds them only with the archive option, and restore brings them back unchanged. |
| Once archiving works | Add a check command that inspects the whole folder for damage, such as broken links, missing files and history that does not add up, and repairs what it safely can. | On a folder with one planted broken link, one missing file and one history that does not add up, the check command reports all three, repairs what it marks as safe and reports clean on a second run. |
| If exporting the large backlog is slow or the file is very big | Make export of 5,000 issues with full history quick, offer a compact packed form, and report size and time. | The report prints export time and file size for 5,000 issues in plain and packed form, the packed file is smaller, and importing it gives the same folder fingerprint. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
