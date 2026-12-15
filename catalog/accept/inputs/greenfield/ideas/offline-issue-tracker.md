# offline-issue-tracker — Offline issue tracker

## Persona

Team lead of a small software team who asks for each change to be tried on a realistic made-up backlog and judges it by what the commands are reported to have printed.

## Stack

- Language: Go
- Build: GOPROXY=off go build ./...
- Test: GOPROXY=off go test ./...
- Marker: go.mod
- Starter: The folder starts as a Go module with a main package that builds a command called `trk`. Its first smoke check, `trk version`, prints the name `trk`, a version number and the line `tracker folder: none found` when it is run outside a tracker folder. Use only the Go standard library, with no network access at any point. Generated backlogs and timing data go in `scratch/`, which is not kept in the repository; the tracker keeps its own files in a `.trk/` folder inside whatever project it is started in.

## Product thinking

I lead a small team that often works with no connection at all, and I need an issue tracker that lives entirely in local files inside our project folder. The hard part is that each of us changes our own copy and the copies must later merge without losing comments, state changes or history, even when two people edited the same issue. It also has to stay quick with thousands of issues and never damage its files if it is stopped halfway through a save. The product needs issues with comments, workflows, labels and saved searches, plain-text boards and sprints, links between issues, full history with undo, merging of copies, time tracking, reports, and import, export and archive.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Issues, comments and workflows** (add) | Please help me build an offline issue tracker in Go called trk that lives entirely in local files inside a project folder and works with no connection at all. To begin, I want to create issues with a title, description, assignee and priority from the command line, add comments to them, and list and show them. Issues also need states like open, in progress, in review and done, with the allowed moves written in a settings file, and a command to move an issue from one state to the next. Make a sample backlog of about 300 issues so we have something real to try it on. | The list command prints 300 rows, showing one issue prints its title, description, assignee, priority, state and its comments in the order they were added, and a move that the settings file does not list is refused with a failure exit code and the state left as it was. | A generated backlog of 300 issues spread over 8 made-up assignees and 4 priorities, with 900 comments and every issue starting in the open state; a generated workflow settings file with 4 states and 6 allowed moves; plus a second generated backlog of 5,000 issues for timing later. | See S1 | None new |
| 2 | **Labels, filters and saved searches** (add) | I want labels on issues and a way to filter the list by label, state, assignee, priority, text and dates. Let me save a filter under a name and run it again later. | Filtering by a label, a state and an assignee together returns exactly the issues a plain count over the data gives, and a filter saved under a name returns the same ids when run by name. | The 300-issue backlog given 12 generated labels with one to three labels per issue, creation dates spread over 180 days, and 20 issues containing a planted phrase. | See S2 | None new |
| 3 | **Boards, sprints and links between issues** (add) | Print me a board as plain text, with a column per state and issues as cards, and give me sprints with start and end dates that I can put issues into. I also want to link issues: blocks, is blocked by, duplicates, relates to, and parent and child, with the links shown when I view an issue. | The printed board has one column heading per state and every issue id appears exactly once under its own state, the sprint listing shows each sprint's dates and its 20 issues, and a blocks link added on one issue is printed as is blocked by when the other issue is shown. | The 300-issue backlog spread over 4 states, 3 generated two-week sprints with start and end dates and 20 issues placed in each, and 400 generated links of five kinds including 15 parent issues with two levels of children; plus the 5,000-issue backlog with 10,000 links for timing later. | See S3 | None new |
| 4 | **Speed on a backlog of thousands** (optimise) | Our real backlog will run into the thousands, so before we add more I want a speed pass. Time listing, showing one issue, filtering, text search, the board and the parent and child tree on the 5,000-issue backlog with 10,000 links, tell me where the time goes in each, then make the slow ones quick. Give me the times before and after and prove that what the commands print has not changed. | A printed table gives the time of each of the six commands on the 5,000-issue backlog before and after with a line saying where the time went, every after time is lower or already under the stated limit, and the 30 saved outputs are byte for byte the same after the change. | The generated 5,000-issue backlog with 15,000 comments, 12 labels and 10,000 links, and a saved copy of the output of 30 list, show, filter, search, board and tree commands taken before any change. | See S4 | None new |
| 5 | **One path for every change to the files** (refactor) | By now issues, comments, labels, sprints, ranks and links each write their files in their own way, and that will make recording history painful. Tidy this up so that every change, whatever command made it, goes through one place that knows what was changed, by whom and when. Nothing a command prints may change: the whole test suite must pass and a saved run of commands must give the same output as before. Bring the notes on how the program is organised up to date. | The same 60-command script gives byte-identical output and the same final folder fingerprint before and after the tidy-up, the whole test suite passes, and the organisation notes name the single place every change now goes through and list the commands that use it. | A script of 60 commands (create, edit, comment, move, label, rank, link, filter, board, sprint) run on a fresh copy of the 300-issue backlog, with every command's output and the final folder fingerprint saved before the tidy-up. | See S5 | None new |
| 6 | **Full history and undo** (add) | I want every change to every issue recorded: who, when, and the old and new values. Show me the history of an issue and let me undo the last change. | The history of one issue lists each of its changes with who, when, old value and new value in time order, and after undo the changed field shows its earlier value. | The 300-issue backlog with a generated script of 2,000 changes by 8 people over 90 days, and a larger generated script of 100,000 changes for timing. | See S6 | None new |
| 7 | **Merge two copies with conflicts** (add) | Two of us work on separate copies of the tracker folder. I need a command that merges another copy into mine, bringing in new issues, comments and changes from both sides. | After the merge my copy holds 380 issues and all comments from both sides, and the command prints counts of issues, comments and changes brought in. | Two generated copies of a 300-issue tracker that split from one base, each then given 40 new issues, 60 new comments and 80 field changes, with 10 planted same-field clashes. | See S7 | None new |
| 8 | **Hardening the files and the merge** (reliability) | Before we lean on this for real work, go looking for faults yourself. Go through every way the tracker's files can be damaged or wrongly edited by hand, such as a file cut off halfway, a missing file, text in the wrong encoding, the same id twice, a link to an issue that does not exist, or a state the workflow does not know, and make sure each one gives a clear message naming the file, never a crash and never silent loss. Fix what you find, add a test for each fault that would have caught it, and tell me what you found. | Each of the 40 damaged folders ends with a failure exit code and a message naming the file and the fault, with no file changed and no crash report printed; the clean folder still passes; and the reply lists every fault found in the program with the test that now covers it. | A generated set of 40 damaged tracker folders, each a copy of the 300-issue folder with one planted fault of a named kind (cut-off file, missing file, bad encoding, repeated id, dangling link, unknown state, unreadable settings), plus the clean folder. | See S8 | None new |
| 9 | **Time tracking, reports and burndown** (add) | Let me put an estimate on an issue and log time spent against it with a date and a note, and show the remaining time per issue. From that I want a burndown for a sprint: remaining work per day against the ideal line, printed as a table and a plain text chart. | For an issue with an 8-hour estimate and logs of 3 and 2 hours, show prints 3 hours remaining and lists both logs with their dates and notes; and the burndown table has one row per sprint day with remaining work matching the scripted completions and an ideal line falling evenly to zero, with one mark per day in the matching rows of the text chart. | The 300-issue backlog with estimates on 200 issues and 1,500 generated time logs by 8 people over 6 weeks, each with a date and a note; a generated two-week sprint of 40 issues with estimates and a scripted history of daily completions; plus 6 earlier generated sprints. | See S9 | None new |
| 10 | **Import, export and archive** (add) | Let me export the whole tracker to a single file and import it into an empty folder, getting back exactly the same issues, comments, links and history. | After export and import into an empty folder, an export of the new folder is byte for byte the same as the first export file, and the counts of issues, comments, links and history entries match. | The 300-issue tracker with comments, links and history, a generated comma-separated file of 500 issues including 30 descriptions with quoted commas and line breaks and 12 bad rows, and a 5,000-issue tracker for timing. | See S10 | None new |

## Session plans

### S1 — Issues, comments and workflows (add)

**Turn-1 intent:** Please help me build an offline issue tracker in Go called trk that lives entirely in local files inside a project folder and works with no connection at all. To begin, I want to create issues with a title, description, assignee and priority from the command line, add comments to them, and list and show them. Issues also need states like open, in progress, in review and done, with the allowed moves written in a settings file, and a command to move an issue from one state to the next. Make a sample backlog of about 300 issues so we have something real to try it on.

**Fixtures:** A generated backlog of 300 issues spread over 8 made-up assignees and 4 priorities, with 900 comments and every issue starting in the open state; a generated workflow settings file with 4 states and 6 allowed moves; plus a second generated backlog of 5,000 issues for timing later.

**Hidden checks:** The list command prints 300 rows, showing one issue prints its title, description, assignee, priority, state and its comments in the order they were added, and a move that the settings file does not list is refused with a failure exit code and the state left as it was.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Let me edit an issue's title, description, assignee and priority after it is created, and show clearly what changed. | After editing each of the four fields of one issue, the command output lists every field with its old and new value and a later show prints the new values. |
| Should issue numbers turn out to be a plain counter | Give issues ids that cannot clash when two people create issues in separate copies of the folder, with a short form I can type. | A test creates 200 issues in each of two separate copies of the folder and finds no id shared between them, and an issue can be shown by typing only the short form of its id. |
| With editing in place for issues and comments can be added | Let me edit and delete comments, keeping a note that the comment was changed, by whom and when. | After editing one comment and deleting another, show prints the new text with a note giving who changed it and when, and the deleted comment's place shows a removal note. |
| Now that moves follow the settings file | Let me define a second workflow for bugs with extra states such as needs-info and cannot-reproduce, and pick the workflow by issue type. | An issue of type bug can be moved to needs-info and cannot-reproduce while an issue of another type is refused those states, as shown by command output and tests. |
| Given two workflows chosen by issue type | Add conditions on moves, such as needing an assignee before in progress and a closing reason before done. | Moving to in progress without an assignee and to done without a closing reason are both refused with the missing item named, and both succeed once the item is supplied. |
| Before moving on, provided move conditions hold | Check a workflow file when it is loaded and report states nobody can reach, states with no way out and misspelled state names, with line numbers. | Loading a generated workflow file with one unreachable state, one state with no way out and one misspelled state name prints three findings, each with the right line number. |

### S2 — Labels, filters and saved searches (add)

**Turn-1 intent:** I want labels on issues and a way to filter the list by label, state, assignee, priority, text and dates. Let me save a filter under a name and run it again later.

**Fixtures:** The 300-issue backlog given 12 generated labels with one to three labels per issue, creation dates spread over 180 days, and 20 issues containing a planted phrase.

**Hidden checks:** Filtering by a label, a state and an assignee together returns exactly the issues a plain count over the data gives, and a filter saved under a name returns the same ids when run by name.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Let me combine conditions with and, or, not and brackets in a single search line. | A search line mixing and, or, not and brackets returns the same set of ids as a slow reference check written in the tests, for 30 generated search lines. |
| Where a mistyped search gives an empty result with no warning | Report mistakes in a search line with the position of the problem and a suggestion for misspelled field names. | A search line with a misspelled field name and one with an unclosed bracket each print an error with the character position, and the misspelled field gets a suggested correct name. |
| With combined searches returning the right ids | Add text search over titles, descriptions and comments, with whole-phrase matching and results ordered by how well each issue matches. | A whole-phrase search returns exactly the 20 issues with the planted phrase, and issues where the phrase is in the title are printed above those where it appears only in a comment. |
| As soon as saved searches reopen after a restart | Add sorting by several fields and grouping with counts per group, for example open issues per assignee per label. | Grouped output of open issues per assignee per label prints counts that add up to the total number of open issues with labels, and a two-field sort prints rows in the stated order. |
| Should text search over 5,000 issues take more than a moment | Keep a search index on disk that is updated as issues change, and show timings before and after. | The timing table shows text search on 5,000 issues before and after the index, and after editing one issue a search for its new text finds it without rebuilding the index. |
| Now that labels are in everyday use | Let me rename, merge and delete labels across all issues, with a preview of how many issues are affected before anything changes. | The preview for a label merge prints the number of issues affected without changing any file, and after the real run that same number of issues carries the merged label and the old label is gone. |

### S3 — Boards, sprints and links between issues (add)

**Turn-1 intent:** Print me a board as plain text, with a column per state and issues as cards, and give me sprints with start and end dates that I can put issues into. I also want to link issues: blocks, is blocked by, duplicates, relates to, and parent and child, with the links shown when I view an issue.

**Fixtures:** The 300-issue backlog spread over 4 states, 3 generated two-week sprints with start and end dates and 20 issues placed in each, and 400 generated links of five kinds including 15 parent issues with two levels of children; plus the 5,000-issue backlog with 10,000 links for timing later.

**Hidden checks:** The printed board has one column heading per state and every issue id appears exactly once under its own state, the sprint listing shows each sprint's dates and its 20 issues, and a blocks link added on one issue is printed as is blocked by when the other issue is shown.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Make the board fit a given width such as 80 or 120 characters, shortening long titles sensibly and keeping columns lined up, including titles with accented and double-width characters. | At widths 80 and 120 no printed line is wider than the limit and all column separators sit at the same character positions on every line, including for 10 generated titles with accented and double-width characters. |
| With sprints listing their issues | Let me order issues within a sprint by rank and move an issue up, down or to a given position, keeping the order when saved and reopened. | After moving one issue up, one down and one to position 3, the printed sprint order matches the expected order, and it is the same after the tool is closed and started again. |
| In case closing a sprint would leave unfinished issues behind | Close a sprint with a summary and carry unfinished issues to the next sprint or back to the backlog, whichever I choose. | Closing a sprint with 6 unfinished issues prints a summary with done and unfinished counts, and the 6 issues are then listed in the next sprint or the backlog according to the option given. |
| Now that links show from both sides | Stop me from moving an issue to done while something that blocks it is still open, and say which issues are in the way. | Moving an issue to done while two open issues block it is refused with both ids named, and succeeds after those two are done. |
| Whenever a circular chain of blocking links is accepted | Refuse a link that would create a loop and print the loop. | Adding a link that would close a chain of four blocking links into a loop is refused and the four ids of the loop are printed in order. |
| Given blocking is enforced on the move to done | Print the tree of a large piece of work with its children and grandchildren, with progress added up at each level. | The printed tree for a parent with 3 children and 9 grandchildren shows done and total counts at each level that match a hand count. |

### S4 — Speed on a backlog of thousands (optimise)

**Turn-1 intent:** Our real backlog will run into the thousands, so before we add more I want a speed pass. Time listing, showing one issue, filtering, text search, the board and the parent and child tree on the 5,000-issue backlog with 10,000 links, tell me where the time goes in each, then make the slow ones quick. Give me the times before and after and prove that what the commands print has not changed.

**Fixtures:** The generated 5,000-issue backlog with 15,000 comments, 12 labels and 10,000 links, and a saved copy of the output of 30 list, show, filter, search, board and tree commands taken before any change.

**Hidden checks:** A printed table gives the time of each of the six commands on the 5,000-issue backlog before and after with a line saying where the time went, every after time is lower or already under the stated limit, and the 30 saved outputs are byte for byte the same after the change.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the timing table shows where the time goes | Showing a single issue should not mean reading every issue file first. Count how many files each command opens, and cut that down for show, comment and move. | The printed counts of files opened by show, comment and move on the 5,000-issue backlog drop from thousands to a handful, with the before and after counts and times in one table and the output unchanged. |
| Should text search still read every issue on each run | Keep a search index on disk that is updated as issues change, and show timings before and after. | The timing table shows text search on 5,000 issues before and after the index, and after editing one issue a search for its new text finds it without rebuilding the index. |
| With single-issue commands quick | Look at the board and the tree next: time them with 10,000 links and stop them working out the same blockers and children again and again. | The table gives board and tree times on 5,000 issues with 10,000 links before and after, with the after times lower and both outputs byte for byte the same as the saved ones. |
| Next, for commands that change many issues at once | Time a label rename that touches 2,000 issues and say how many files it writes. Make it write each file once and report the new time. | The report gives the time and the number of file writes for a 2,000-issue label rename before and after, the after figures are lower, and the folder fingerprint after the rename equals the one from the slow way. |
| Given times that now look good at 5,000 issues | Measure memory as well as time on a generated 50,000-issue backlog, and make list and filter work through the issues without holding them all at once. | The printed peak memory for list and filter on 50,000 issues is given before and after with the after figure lower, and the listed rows match a plain count over the generated data. |
| Before leaving speed behind | Keep the timing runs as a command I can ask you to run again later, with a stated limit per command, so a slowdown shows up as a failed check instead of going unnoticed. | The timing command prints one line per measured command with its time and its limit on the 5,000-issue backlog, ends with a success exit code when all are under, and a test with a deliberately tiny limit makes it end with a failure code. |

### S5 — One path for every change to the files (refactor)

**Turn-1 intent:** By now issues, comments, labels, sprints, ranks and links each write their files in their own way, and that will make recording history painful. Tidy this up so that every change, whatever command made it, goes through one place that knows what was changed, by whom and when. Nothing a command prints may change: the whole test suite must pass and a saved run of commands must give the same output as before. Bring the notes on how the program is organised up to date.

**Fixtures:** A script of 60 commands (create, edit, comment, move, label, rank, link, filter, board, sprint) run on a fresh copy of the 300-issue backlog, with every command's output and the final folder fingerprint saved before the tidy-up.

**Hidden checks:** The same 60-command script gives byte-identical output and the same final folder fingerprint before and after the tidy-up, the whole test suite passes, and the organisation notes name the single place every change now goes through and list the commands that use it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 60-command script gives identical output | The commands each read their own options in their own way. Move them onto one shared description of commands and options, so that adding a new command is a few lines and the help text is produced from the same description. | The 60-command script still gives byte-identical output, every command's help text lists the same options it accepted before, and the notes show how a new command is added. |
| With one shared way of reading options | List, board, sprint and tree each line their columns up with their own code. Put the lining-up, width limits and title shortening in one place that all four use. | Saved board, list, sprint and tree output at widths 80 and 120 is byte for byte the same before and after, and the notes name the one place that lays out columns. |
| Where the same filter rules are written out more than once | Filtering is done separately by list, saved searches and the board. Make them share one piece that decides whether an issue matches. | The 30 generated search lines return the same ids as before through list, through a saved search and through the board, and the test suite passes with the duplicate code gone. |
| Next, for messages and exit codes | Error messages and exit codes are scattered through the commands. Gather them so each kind of failure has one wording and one exit code, without changing what is printed today. | A saved run of 25 failing commands prints the same messages and exit codes before and after, and the notes hold a table of every failure kind with its exit code. |
| Given the main package has grown into a few very long files | Split the code into parts with clear jobs, such as reading and writing files, the rules about issues, and printing, with printing never reaching into the files directly. | The build and the whole test suite pass, the 60-command script gives identical output, and the notes have a short paragraph per part saying what it owns and which parts it may use. |
| Before history is started | The tests build their sample backlogs in many slightly different ways. Give them one shared builder and say how long the suite takes before and after. | The same number of tests pass before and after, the reply gives the suite's run time both times, and every test that needs a backlog gets it from the one builder. |

### S6 — Full history and undo (add)

**Turn-1 intent:** I want every change to every issue recorded: who, when, and the old and new values. Show me the history of an issue and let me undo the last change.

**Fixtures:** The 300-issue backlog with a generated script of 2,000 changes by 8 people over 90 days, and a larger generated script of 100,000 changes for timing.

**Hidden checks:** The history of one issue lists each of its changes with who, when, old value and new value in time order, and after undo the changed field shows its earlier value.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Let me undo several steps and redo them, including changes that touched many issues at once such as a label merge. | Three undos followed by three redos, with a label merge touching 40 issues among the steps, leave the data files identical by fingerprint to the state before the undos. |
| Should undoing a bulk change restore only some of the issues | Treat a bulk command as one step, so undo restores everything it touched or nothing. | A single undo after a bulk change that touched 40 issues restores all 40, checked by comparing every one with its saved earlier copy. |
| With undo and redo both proven | Show an issue as it was on any past date, and list everything that changed across the tracker between two dates. | Showing an issue as of a past date prints the values recorded in the change script for that date, and the between-dates listing has exactly as many entries as the script holds for those dates. |
| Now that past views print the recorded values | Let me put a single field of an issue back to an older value without undoing later changes to other fields. | After putting the priority back to an older value, the priority shows the old value while a later title change is still in place, and the history has one new entry. |
| Unless saves are already proven safe against being stopped halfway | Make saving safe against being interrupted, so a half-written change is either finished or rolled back on the next start, and add a test that proves it. | A test that stops the tool at 50 different points during a save finds on each restart either the full old state or the full new state, with no file that fails to load. |
| When history reads slow down after many changes | Keep history reading quick after 100,000 recorded changes and report the size on disk. | The report prints history read times for one issue and the size on disk after 100,000 recorded changes, with the read time under the stated limit. |

### S7 — Merge two copies with conflicts (add)

**Turn-1 intent:** Two of us work on separate copies of the tracker folder. I need a command that merges another copy into mine, bringing in new issues, comments and changes from both sides.

**Fixtures:** Two generated copies of a 300-issue tracker that split from one base, each then given 40 new issues, 60 new comments and 80 field changes, with 10 planted same-field clashes.

**Hidden checks:** After the merge my copy holds 380 issues and all comments from both sides, and the command prints counts of issues, comments and changes brought in.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | When both sides changed different fields of the same issue, keep both changes without asking. | For 20 issues where one side changed the title and the other the priority, the merged issue holds both new values and no conflict is reported. |
| Where both sides changed the same field and one value silently wins | Report it as a conflict showing both values and the value they started from, and let me choose mine, theirs or type a new one. | The 10 planted clashes are each reported with my value, their value and the starting value, and choosing mine, theirs or a typed value leaves that value in the issue. |
| As soon as conflicts can be settled | Handle the harder cases: one side deleted an issue the other edited, both sides commented, both renamed the same label differently, and a state the workflow forbids after merging. | Tests for an issue deleted on one side and edited on the other, comments on both sides, a label renamed two ways and a state the workflow forbids each pass with the outcome stated in the test. |
| With those harder cases passing | Merging the same copy twice must change nothing, and merging A into B then B into A must leave both identical; prove it with tests on a made-up pair of 1,000-issue copies. | On a generated pair of 1,000-issue copies, a second merge of the same copy changes no file, and after merging each way both folders have the same fingerprint. |
| Assuming a merge cannot yet be stopped halfway | Let me preview a merge without changing anything, and stop and resume a merge with the unsettled conflicts kept in a file. | The preview prints the planned changes while the folder fingerprint stays the same, and a merge stopped with 4 unsettled conflicts leaves a file listing those 4 that a resume picks up. |
| Now that two copies merge cleanly | Merge three or more copies that split off at different times, and keep the combined history in true time order. | Merging three copies that split at different times gives the same final fingerprint in any merge order, and the combined history prints in non-decreasing time order. |

### S8 — Hardening the files and the merge (reliability)

**Turn-1 intent:** Before we lean on this for real work, go looking for faults yourself. Go through every way the tracker's files can be damaged or wrongly edited by hand, such as a file cut off halfway, a missing file, text in the wrong encoding, the same id twice, a link to an issue that does not exist, or a state the workflow does not know, and make sure each one gives a clear message naming the file, never a crash and never silent loss. Fix what you find, add a test for each fault that would have caught it, and tell me what you found.

**Fixtures:** A generated set of 40 damaged tracker folders, each a copy of the 300-issue folder with one planted fault of a named kind (cut-off file, missing file, bad encoding, repeated id, dangling link, unknown state, unreadable settings), plus the clean folder.

**Hidden checks:** Each of the 40 damaged folders ends with a failure exit code and a message naming the file and the fault, with no file changed and no crash report printed; the clean folder still passes; and the reply lists every fault found in the program with the test that now covers it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every damaged folder gets a clear message | Do the same for merging: stop a merge at every point where it writes, and make sure the next start finds either my copy as it was or the finished merge, never something in between. | A test that stops a merge of the two generated copies at 50 different points finds on each restart either the old fingerprint or the fully merged fingerprint, and the reply lists any point that failed before the fix. |
| With interrupted merges safe | Check the merge against an independent way of working out the answer: write a slow, simple merge in the tests and compare the two on many generated pairs of copies with random edits, deletions and clashes. | On 200 generated pairs of copies the real merge and the slow reference merge give the same issues, comments, field values and conflict lists, and each difference found on the way is fixed and kept as a test. |
| Next, for awkward text | Try titles, descriptions, comments and label names with tabs, line breaks, very long lines, text that looks like an option, and a description of several megabytes, and make sure they are stored, printed, searched and merged correctly. | Tests with 30 awkward texts, including a 5-megabyte description and a title starting with two dashes, show each one printed back byte for byte the same, found by search, and unchanged after a merge. |
| Should two commands be able to run on one folder at the same moment | Find out what happens when two commands change the same folder at once, and make the second one wait or refuse clearly instead of both writing over each other. | A test starting 20 create commands at the same moment on one folder ends with exactly 20 new issues and an intact history, and a command that cannot get its turn within the stated wait ends with a clear message. |
| Given copies whose clocks may be wrong | Look at what a wrong clock does: a copy with dates in the future, or a clock that went backwards between two changes. History order, undo and merge must stay well defined, with a warning. | Tests with a copy dated a year ahead and a copy whose clock steps back an hour show history in a stated stable order, merges giving the same fingerprint in either direction, and a printed warning naming the odd dates. |
| Before going back to features | Run long random series of commands with undo and redo mixed in against a simple model held in memory by the tests, and fix whatever disagrees. | 500 generated series of 100 commands each, with undo and redo mixed in, end with the tracker's issues equal to the simple model's, and the reply lists each disagreement found with the test added for it. |

### S9 — Time tracking, reports and burndown (add)

**Turn-1 intent:** Let me put an estimate on an issue and log time spent against it with a date and a note, and show the remaining time per issue. From that I want a burndown for a sprint: remaining work per day against the ideal line, printed as a table and a plain text chart.

**Fixtures:** The 300-issue backlog with estimates on 200 issues and 1,500 generated time logs by 8 people over 6 weeks, each with a date and a note; a generated two-week sprint of 40 issues with estimates and a scripted history of daily completions; plus 6 earlier generated sprints.

**Hidden checks:** For an issue with an 8-hour estimate and logs of 3 and 2 hours, show prints 3 hours remaining and lists both logs with their dates and notes; and the burndown table has one row per sprint day with remaining work matching the scripted completions and an ideal line falling evenly to zero, with one mark per day in the matching rows of the text chart.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Should durations have to be typed as minutes only | Accept forms such as 1h30m, 1.5h, 2d and 45m, with a setting for hours per working day, and reject unclear ones with a helpful message. | The forms 1h30m, 1.5h, 2d and 45m are stored as 90, 90, 960 and 45 minutes with an 8-hour day setting, and unclear forms such as 1.5.h are refused with a message showing accepted forms. |
| With time logs stored against issues | Print a weekly timesheet per person with totals per day and per issue, and write it to a comma-separated file. | The weekly timesheet for one person prints day totals and issue totals that both add up to the same week total, and the comma-separated file holds the same numbers. |
| After timesheets add up | Add estimates and time spent up from child issues to parents and sprints, and flag issues that have gone over their estimate. | A parent's estimate and time spent equal the sums of its children, a sprint's totals equal the sums of its issues, and the 12 planted over-estimate issues are all flagged. |
| Now that the burndown matches the scripted completions | Add velocity over the last several sprints and a forecast of when the backlog will be done, as a range rather than a single date. | Velocity over the 6 earlier sprints equals the hand-worked average, and the forecast prints an earlier and a later date with the earlier one first. |
| Where work added in the middle of a sprint is hidden in the burndown | Show scope changes separately, so added and removed work is visible per day. | For a sprint with 5 issues added on day 4 and 2 removed on day 7, the table shows added and removed work on exactly those days. |
| Given velocity over earlier sprints | Report how long issues take from start to done and from creation to done, using the state history, with the middle value and the 85th percentile per issue type. | The printed middle value and 85th percentile of start-to-done and creation-to-done times per issue type match values worked out separately in a test from the same state history. |

### S10 — Import, export and archive (add)

**Turn-1 intent:** Let me export the whole tracker to a single file and import it into an empty folder, getting back exactly the same issues, comments, links and history.

**Fixtures:** The 300-issue tracker with comments, links and history, a generated comma-separated file of 500 issues including 30 descriptions with quoted commas and line breaks and 12 bad rows, and a 5,000-issue tracker for timing.

**Hidden checks:** After export and import into an empty folder, an export of the new folder is byte for byte the same as the first export file, and the counts of issues, comments, links and history entries match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Import issues from a comma-separated file with a mapping of columns to fields, coping with quoted commas and line breaks inside descriptions. | With a column mapping file, the import creates the expected number of issues and the 30 descriptions with quoted commas and line breaks are stored exactly as written. |
| Whenever one bad row stops the whole import | Import the good rows, write the bad ones to a reject file with reasons, and print a summary. | The import brings in the 488 good rows, writes the 12 bad rows to a reject file with a reason on each, and prints a summary with both counts. |
| With comma-separated imports working | Importing the same file twice should update rather than duplicate, matching on an outside id column. | Importing the same file a second time leaves the issue count unchanged, and a changed row with the same outside id updates the existing issue. |
| As soon as the exported file reopens identically | Move closed issues older than a date into a separate archive file that search can still reach on request, and let me restore from it. | Archiving closed issues older than a date removes the expected number from the normal list, search finds them only with the archive option, and restore brings them back unchanged. |
| Following a clean archive and restore | Add a check command that inspects the whole folder for damage, such as broken links, missing files and history that does not add up, and repairs what it safely can. | On a folder with one planted broken link, one missing file and one history that does not add up, the check command reports all three, repairs what it marks as safe and reports clean on a second run. |
| Should exporting the large backlog be slow or the file very big | Make export of 5,000 issues with full history quick, offer a compact packed form, and report size and time. | The report prints export time and file size for 5,000 issues in plain and packed form, the packed file is smaller, and importing it gives the same folder fingerprint. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
