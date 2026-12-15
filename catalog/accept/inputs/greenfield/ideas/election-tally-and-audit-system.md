# election-tally-and-audit-system — Election tally and audit system

## Persona

Elections clerk who asks for each feature to be shown on generated ballot files of realistic size and on the real cast vote records, and goes by the counts the reply reports.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests folder of unittest cases for a command called `tally`. Its first smoke check counts a built-in five-ballot contest and prints `tally: 5 ballots, 3 candidates, winner by 3 votes to 2`. Use only the Python standard library, with no network access. `samples/` already holds the real data: published ranked-choice cast vote records from a San Francisco city election with the published results report. Generated elections go under `scratch/`, which is not kept in the repository.

## Product thinking

I am an elections clerk and need a tool that counts ballots under the several voting methods my district uses and stands up to an audit. Counting is hard because every method has exact rules for transfers, quotas, exhausted ballots and ties, a single rounding choice can change a winner, and I must be able to show step by step how each result was reached. I need a ballot file format, plurality and runoff counts, ranked-choice counting, proportional seat allocation, tie-breaking, invalid ballot handling, precinct roll-ups, sample-based audits, recount comparison, and certified result reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Ballot file format** (add) | I need a Python program called tally that counts ballots under several voting methods and shows step by step how each result was reached, so the count stands up to an audit. First I need a way to hold an election: the contests, the candidates, and the ballots as cast. Define text file formats for these, read and check them, and make a generator for sample elections with tens of thousands of ballots. The real cast vote records from a city ranked-choice contest are in samples/, so also write a converter that brings them into the same format. | The reader loads the generated contest, candidate and ballot files with no errors, prints 20,000 ballots read, and the per-candidate counts equal the generator's saved totals; the converter turns the real records into the same format, and the ballot count and first-choice totals it prints equal the figures in the published results report. | samples/sf-cvr/: the published cast vote records for one ranked-choice contest from a San Francisco city election, a few tens of thousands of ballots, with the city's published results report for that contest saved beside them as text. Plus a generated election of 3 contests with 4 to 6 made-up candidates each and 20,000 ballots, written by a seeded generator with the true vote totals saved alongside. | See S1 | None new |
| 2 | **Plurality and runoff** (add) | Count the simple contests: most votes wins, and where a majority is required, a second round between the top two. | The first contest prints its winner with vote counts that sum to the valid ballots, and the second names the top two candidates for a second round. | Two generated choose-one contests of 30,000 ballots each: one with a clear majority winner and one where the leader has 46 percent and a majority is required. | See S2 | None new |
| 3 | **Ranked-choice counting** (add) | Now the ranked contests. Count a single-winner ranked contest round by round, eliminating the last-placed candidate and moving those ballots to their next choice. Then run it on the real contest in samples/ and compare it with the published rounds. | The count prints each round, the eliminated candidate and the final winner, all matching the reference count on the generated contest; on the real contest the winner and the order of elimination equal those in the published report, and any round total that differs from it is listed with the number of ballots behind the difference. | samples/sf-cvr/: the real ranked-choice contest converted in the first session, with the round-by-round totals from the city's published results report. Plus a generated ranked contest of 6 candidates and 10,000 ballots, with a slow reference count written by the generator to give the expected round totals. | See S3 | None new |
| 4 | **Speed pass on large ballot files** (optimise) | A county-wide election here is several hundred thousand ballots, so measure how reading and counting hold up: reading a 500,000-ballot file, a choose-one count, and a 300,000-ballot, 20-candidate ranked count with fractional transfers. Tell me where the time and memory go, make the slow parts faster, and report before and after numbers with every total and every round table unchanged. | The reply holds a table of time and peak memory before and after for reading and for each count, the slowest two are faster afterwards, and the recorded totals and round tables are byte-identical before and after. | Generated files from fixed seeds: a 500,000-ballot election of 3 contests, and a 300,000-ballot ranked contest with 20 candidates and 4 seats, plus the totals and round tables for each recorded before any change. | See S4 | None new |
| 5 | **Invalid ballot handling** (add) | Not every ballot counts, and I must account for every one. Classify ballots as valid, partly valid or rejected for each contest, with a reason. Check the classes against the real ballots in samples/ as well, since those hold the genuine mess. | For each generated contest the counts of valid, partly valid and rejected ballots sum to 15,000 and every ballot that is not fully valid carries a reason; on the real contest the counts of blank, overvoted and exhausted ballots equal those in the published report. | samples/sf-cvr/: the real contest again, whose ballots include genuine blanks, overvotes and skipped rankings, with the counts of blank, overvoted and exhausted ballots from the city's published results report. Plus a generated election of 4 contests and 15,000 ballots with 900 planted flawed ballots of known kinds. | See S5 | None new |
| 6 | **One count record for every method** (refactor) | Each counting method has grown its own way of doing the same things: the choose-one count, the two-round count, the single-winner ranked count and the multi-seat ranked count each read the ballots, apply the invalid-ballot rules, compare totals and print their steps separately. Before proportional seats, tie-breaking and audits go in, pull this into one shape: one place that turns ballots into what each contest sees, one way of comparing exact totals, and one count record that every method writes its steps into, so a tie rule or an audit can work with any method. No printed result may change, and the notes on how the program is organised need bringing up to date. | The whole test suite passes, the 40 saved counts give byte-identical output before and after, and the organisation notes describe the single count record and name the methods that write to it. | A saved set of 40 counts over five generated elections and the converted real contest (choose-one, multi-seat, two-round, ranked with each rankings setting, multi-seat ranked with both surplus rules, with adjudication files and held ballots), each with its full printed output recorded before the tidy-up. | See S6 | None new |
| 7 | **Proportional seats and tie-breaking rules** (add) | Two parts of the law that need exact handling. Some of my councils are elected from party lists: turn party vote totals into seats by the usual proportional methods. And ties do happen: detect every tie that affects an outcome, in any method, and apply a stated rule. | The seats printed sum to 25 and the three hand-worked cases give their known seat counts; all 12 ties are reported with the contest, the tied candidates and their equal totals, and each is settled by the stated rule with the rule named in the output. | Generated list-vote totals for 8 made-up parties in a 25-seat council with 120,000 valid votes, three small hand-worked cases with known seat results, and twelve small generated contests of 200 to 500 ballots, each built to hold an exact tie at a point that decides the outcome. | See S7 | None new |
| 8 | **Sample-based audit and recount comparison** (add) | Two ways of checking a count after the fact. First the audit against the paper: draw a random sample of ballots, compare what the auditors found with what was recorded, and tell me whether the outcome is confirmed. Second, when a recount happens, compare the second count with the first and explain every difference. | The sample is drawn and printed, the 5 differences are found and listed, and the audit prints whether the outcome is confirmed; the recount comparison prints both sets of totals and the change per candidate, and the changes equal the net effect of the planted differences. | A generated contest of 50,000 ballots in 100 batches with a 6-point margin and an auditor-readings file for the sampled ballots holding 5 planted differences, plus two generated counts of the same 30,000-ballot election, where the second has 120 ballots read differently, 15 missing and 10 added. | See S8 | None new |
| 9 | **Hardening the count from end to end** (reliability) | A count has to be right the first time, so before the official paperwork I want you to go looking for faults across everything built so far and fix what you find. Run the whole chain on the real records in samples/ as well as on generated elections: malformed and oddly encoded files, contests with one candidate or none, every ballot blank, ties at every stage, totals at exactly a threshold, files cut off mid-line, and every count compared with an independent second way of working it out. Each fault gets a fix and a test that would have caught it. Tell me what you found. | The reply lists each fault found with the test now covering it, all 80 awkward cases give the expected message or result with no crash, the real contest still reproduces the published round-by-round totals, and the full test suite passes. | samples/sf-cvr/: the real cast vote records with the city's published results report, used as an end-to-end case with genuine irregular ballots. Plus a generated set of 80 awkward elections and files with the expected outcome beside each: broken lines, wrong encodings, duplicate identifiers, empty contests, all-blank ballots, exact ties and exact-threshold totals under every method, and files cut off at twenty different points. | See S9 | None new |
| 10 | **Precinct roll-ups and certified result reports** (add) | Last, the official results. They have to be reported precinct by precinct and rolled up to wards, districts and the whole area, and then put into a result report for certification with everything behind it, so anyone can check the result from the documents. | Results print for each precinct, ward and district and for the whole area with the totals at each level equal to the sum of the level below, and a result report is written as a text file naming the winner of every contest with totals that match a fresh count of the ballot file. | A generated, fully counted election of 5 contests and 40,000 ballots over 60 precincts grouped into 12 wards and 3 districts, including one ranked and one list contest. | See S10 | None new |

## Session plans

### S1 — Ballot file format (add)

**Turn-1 intent:** I need a Python program called tally that counts ballots under several voting methods and shows step by step how each result was reached, so the count stands up to an audit. First I need a way to hold an election: the contests, the candidates, and the ballots as cast. Define text file formats for these, read and check them, and make a generator for sample elections with tens of thousands of ballots. The real cast vote records from a city ranked-choice contest are in samples/, so also write a converter that brings them into the same format.

**Fixtures:** samples/sf-cvr/: the published cast vote records for one ranked-choice contest from a San Francisco city election, a few tens of thousands of ballots, with the city's published results report for that contest saved beside them as text. Plus a generated election of 3 contests with 4 to 6 made-up candidates each and 20,000 ballots, written by a seeded generator with the true vote totals saved alongside.

**Hidden checks:** The reader loads the generated contest, candidate and ballot files with no errors, prints 20,000 ballots read, and the per-candidate counts equal the generator's saved totals; the converter turns the real records into the same format, and the ballot count and first-choice totals it prints equal the figures in the published results report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Support contests of different kinds in one election: choose one, choose up to several, and rank the candidates, with each ballot carrying a precinct and a batch. | An election with one choose-one, one choose-up-to-three and one ranked contest loads, and every ballot prints with a precinct and a batch. |
| Whenever a malformed line stops the whole read | Collect every problem with file and line number, carry on, and print a summary of problems by kind. | A file with 50 planted bad lines of five kinds still loads the other ballots and prints 50 problems with file and line and a summary of 10 per kind. |
| With problems collected | Add a compact form that stores identical ballots once with a count, and convert both ways without changing any tally. | Converting the generated election and the converted real records to the compact form and back gives the same tallies for every contest and the same bytes as before, and the compact file has fewer lines than the full one. |
| Now that the compact form works | Give each ballot a stable identifier and write a fingerprint of the whole file, so I can prove later that a file is the one that was counted. | Every ballot has an identifier that is the same on two reads, the file fingerprint is the same on two runs, and changing one character changes it. |
| Should a 500,000-ballot file be slow or memory-hungry to read | Read ballots as a stream and report time and peak memory before and after. | A 500,000-ballot file is read with time and peak memory printed before and after, and the after memory figure does not grow with file size. |
| As soon as large files read well | Make the generator produce realistic patterns: precincts with different leanings, ranked ballots that stop early, and a set share of flawed ballots, all repeatable from a seed. | Two runs with the same seed give identical files, precinct vote shares differ as set, the share of ranked ballots that stop early is near the setting, and the flawed share is within one point of it. |

### S2 — Plurality and runoff (add)

**Turn-1 intent:** Count the simple contests: most votes wins, and where a majority is required, a second round between the top two.

**Fixtures:** Two generated choose-one contests of 30,000 ballots each: one with a clear majority winner and one where the leader has 46 percent and a majority is required.

**Hidden checks:** The first contest prints its winner with vote counts that sum to the valid ballots, and the second names the top two candidates for a second round.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Count choose-up-to-several contests for multiple seats, and report votes, shares, undervotes and overvotes for every contest. | A three-seat contest elects the three highest totals, and every contest prints votes, shares, undervotes and overvotes that add up to the ballots cast. |
| Where shares are rounded before the majority test | Do every comparison with exact whole numbers and fractions and round only for display. | A planted contest where the leader has exactly half the votes is reported as no majority, and one with half plus one vote as a majority. |
| With comparisons exact | Run a separate second-round election from its own ballot file and link its result to the first round. | A second-round ballot file is counted on its own, and the report shows both rounds linked with the final winner. |
| Following the two-round contests | Add majority thresholds I can set per contest, such as a higher share to pass a measure, counted against votes cast or against valid votes as the rule says. | A measure needing 60 percent passes when counted against valid votes and fails when counted against votes cast, on a planted case with many blank ballots. |
| In case a withdrawn candidate still receives votes | Handle a withdrawal after ballots were printed according to a rule I can set, and show the effect. | With a withdrawn candidate the result is printed under each rule setting, and the number of votes affected is shown. |
| Once withdrawals work | Add write-in votes: collect spellings, group likely variants of the same name for my review, and count only those I accept. | Twelve planted spellings of three write-in names are grouped into three groups for review, and only the groups accepted in the decisions file are counted. |

### S3 — Ranked-choice counting (add)

**Turn-1 intent:** Now the ranked contests. Count a single-winner ranked contest round by round, eliminating the last-placed candidate and moving those ballots to their next choice. Then run it on the real contest in samples/ and compare it with the published rounds.

**Fixtures:** samples/sf-cvr/: the real ranked-choice contest converted in the first session, with the round-by-round totals from the city's published results report. Plus a generated ranked contest of 6 candidates and 10,000 ballots, with a slow reference count written by the generator to give the expected round totals.

**Hidden checks:** The count prints each round, the eliminated candidate and the final winner, all matching the reference count on the generated contest; on the real contest the winner and the order of elimination equal those in the published report, and any round total that differs from it is listed with the number of ballots behind the difference.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Assuming the opening check passes | Print a round-by-round table with votes moved from and to each candidate and the ballots that ran out of choices. | In every round of the table, votes moved out of the eliminated candidate equal votes moved into others plus the ballots that ran out. |
| When a ballot that skips a ranking or ranks someone twice is counted inconsistently | Add settings for skipped rankings, repeated candidates and two candidates at one ranking, and state which setting was applied. | Ballots planted with a skipped ranking, a repeated candidate and two candidates at one ranking are counted differently under each setting, the report states the setting used, and with the settings that follow the city's stated rules every round total for the real contest equals the published report. |
| With the rankings settings in place | Eliminate several candidates at once when they cannot possibly catch up, as an option, and show that the winner is the same either way on the samples. | With batch elimination on, the samples finish in fewer rounds and the winner is the same as without it. |
| Having seen batch elimination give the same winner | Count multi-seat ranked contests with a quota and transfer of surplus votes at a fractional value, with the quota formula and the number of decimal places both settable. | A four-seat contest prints the quota from the chosen formula, elects four candidates, and shows surplus transfers at a fractional value with the set number of decimal places. |
| Should surplus transfers give totals that drift from the number of ballots | Keep exact arithmetic to the stated precision and account for every lost fraction in a separate line so each round adds up. | Each round's candidate totals plus run-out ballots plus the lost-fraction line equal the number of valid ballots exactly. |
| Now that every round adds up | Add a second surplus rule that transfers only the last parcel of ballots received, and time a 300,000-ballot, 20-candidate count. | The last-parcel rule gives round tables that differ from the first rule on a planted case, and the time for a 300,000-ballot, 20-candidate count is printed. |

### S4 — Speed pass on large ballot files (optimise)

**Turn-1 intent:** A county-wide election here is several hundred thousand ballots, so measure how reading and counting hold up: reading a 500,000-ballot file, a choose-one count, and a 300,000-ballot, 20-candidate ranked count with fractional transfers. Tell me where the time and memory go, make the slow parts faster, and report before and after numbers with every total and every round table unchanged.

**Fixtures:** Generated files from fixed seeds: a 500,000-ballot election of 3 contests, and a 300,000-ballot ranked contest with 20 candidates and 4 seats, plus the totals and round tables for each recorded before any change.

**Hidden checks:** The reply holds a table of time and peak memory before and after for reading and for each count, the slowest two are faster afterwards, and the recorded totals and round tables are byte-identical before and after.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the before and after table is printed | The ranked count walks every ballot again in every round. Group identical rankings once at the start and move whole groups between candidates, and show the round tables do not change. | The 300,000-ballot ranked count prints the number of distinct rankings beside the number of ballots, its time before and after with the later lower, and identical round tables. |
| Should exact fractions be where the multi-seat count spends its time | Measure the cost of the exact arithmetic in surplus transfers and make it cheaper, for instance with scaled whole numbers at the stated precision, without changing one digit of any round. | The four-seat count's time is printed before and after and is lower, and every round total and lost-fraction line is identical to the last decimal place. |
| With the counts faster | Bring peak memory down for the 500,000-ballot file so it does not grow with the number of ballots for choose-one contests, and say what still has to be held for ranked ones. | Peak memory for a choose-one count is printed for 100,000 and 500,000 ballots and is about the same, the ranked figure is printed with what it holds, and all totals match the recorded ones. |
| When reading, checking and fingerprinting each pass over the file separately | Reading, checking and fingerprinting a file go over it more than once. Do them in one pass and report the saving. | A counter shows the 500,000-ballot file is read once from start to end, the time before and after is printed with the later lower, and the fingerprint and problem list are unchanged. |
| Given one pass over the file | Use several processor cores for the parts that can be split, such as reading batches and tallying precincts, with the result the same whatever the number of workers. | Counts run with 1, 2 and 8 workers give byte-identical output, and the printed times fall as workers are added on the 500,000-ballot file. |
| Before moving on, provided every total still matches | Keep the timing run as a command with its figures saved to a dated file, and add a test that fails if a count on a 20,000-ballot sample becomes more than twice as slow as its saved figure. | The timing command writes one line per operation to a dated file, and a test with a deliberately slowed tally fails naming that operation while the normal run passes. |

### S5 — Invalid ballot handling (add)

**Turn-1 intent:** Not every ballot counts, and I must account for every one. Classify ballots as valid, partly valid or rejected for each contest, with a reason. Check the classes against the real ballots in samples/ as well, since those hold the genuine mess.

**Fixtures:** samples/sf-cvr/: the real contest again, whose ballots include genuine blanks, overvotes and skipped rankings, with the counts of blank, overvoted and exhausted ballots from the city's published results report. Plus a generated election of 4 contests and 15,000 ballots with 900 planted flawed ballots of known kinds.

**Hidden checks:** For each generated contest the counts of valid, partly valid and rejected ballots sum to 15,000 and every ballot that is not fully valid carries a reason; on the real contest the counts of blank, overvoted and exhausted ballots equal those in the published report.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given a passing opening check | Use reason codes for blank, overvoted, unknown candidate, wrong ballot style for the precinct, and duplicate identifier, and print a count of each per contest. | The per-contest counts for blank, overvoted, unknown candidate, wrong style and duplicate identifier match the planted numbers. |
| Where one bad contest rejects the whole ballot | Judge each contest on a ballot separately, so an overvote in one does not lose the others. | A ballot overvoted in one contest is rejected only there and still counts in the other three. |
| With contests judged separately | Add an adjudication file where I record decisions on doubtful ballots with my reason, applied on top of the automatic rules and listed in the record. | Forty decisions in an adjudication file change exactly those ballots, and each is listed in the record with its reason. |
| Following adjudication | Reconcile the numbers: ballots issued, returned, spoiled and counted per precinct from a separate figures file, flagging any precinct that does not balance. | Of 50 precincts in the figures file, the three planted with mismatched numbers are flagged and the other 47 balance. |
| In case provisional or challenged ballots cannot be held aside | Hold marked ballots out of the count, and add them in or reject them later with a new count that shows the change. | Two hundred held ballots are left out of the first count, and the later count prints the change per candidate after 150 are added and 50 rejected. |
| Once held ballots work | Report rejection rates by precinct and reason and flag precincts that stand out from the rest by a simple statistical test. | The rejection-rate table by precinct and reason flags the two precincts planted with rates five times the rest, with the test figure shown. |

### S6 — One count record for every method (refactor)

**Turn-1 intent:** Each counting method has grown its own way of doing the same things: the choose-one count, the two-round count, the single-winner ranked count and the multi-seat ranked count each read the ballots, apply the invalid-ballot rules, compare totals and print their steps separately. Before proportional seats, tie-breaking and audits go in, pull this into one shape: one place that turns ballots into what each contest sees, one way of comparing exact totals, and one count record that every method writes its steps into, so a tie rule or an audit can work with any method. No printed result may change, and the notes on how the program is organised need bringing up to date.

**Fixtures:** A saved set of 40 counts over five generated elections and the converted real contest (choose-one, multi-seat, two-round, ranked with each rankings setting, multi-seat ranked with both surplus rules, with adjudication files and held ballots), each with its full printed output recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 40 saved counts give byte-identical output before and after, and the organisation notes describe the single count record and name the methods that write to it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved counts match byte for byte | The settings are scattered: thresholds, rankings settings, quota formula, decimal places and withdrawal rules are each read and checked where they are used. Gather them into one settings structure that is filled and checked in one place, with the command-line options and their messages exactly as now. | Every saved count gives the same output, the messages for 10 saved bad option values are unchanged, and the reply names the one place where settings are checked. |
| With settings checked in one place | The file readers for contests, candidates, ballots, the compact form, adjudication and figures files each have their own line parsing and problem reporting. Give them one shared reader that collects problems with file and line. | The problem lists for the saved faulty files are byte-identical, and the reply names the one reader and the six file kinds that use it. |
| Where table printing is repeated method by method | Round tables, vote tables and count summaries are each laid out by their own code. Move the layout into one table printer fed by the count record, with not a space changed. | Every table in the 40 saved outputs is byte-identical, and the reply lists the printing code removed from each method. |
| Given one table printer | Prove the count record is enough: write a small test helper that works out the winner of each saved count from the record alone, without the ballots. | For all 40 saved counts the helper reads only the count record and names the same winners, and the organisation notes say which fields of the record it relies on. |
| Before the seat methods go in, provided nothing printed has changed | The tests build their elections by hand in many places. Move them onto the seeded generator with one helper for planting particular ballots. | The test suite passes with the same number of tests, and the reply names the test files that lost duplicated set-up code. |
| Having moved the tests over | Clear out what is left: functions nothing calls, the per-method copies of the invalid-ballot rules, and options nothing reads. List what went. | The reply lists each removed function and option, and the test suite and the 40 saved counts still pass unchanged. |

### S7 — Proportional seats and tie-breaking rules (add)

**Turn-1 intent:** Two parts of the law that need exact handling. Some of my councils are elected from party lists: turn party vote totals into seats by the usual proportional methods. And ties do happen: detect every tie that affects an outcome, in any method, and apply a stated rule.

**Fixtures:** Generated list-vote totals for 8 made-up parties in a 25-seat council with 120,000 valid votes, three small hand-worked cases with known seat results, and twelve small generated contests of 200 to 500 ballots, each built to hold an exact tie at a point that decides the outcome.

**Hidden checks:** The seats printed sum to 25 and the three hand-worked cases give their known seat counts; all 12 ties are reported with the contest, the tied candidates and their equal totals, and each is settled by the stated rule with the rule named in the output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Offer the highest-averages family with divisor series 1, 2, 3 and 1, 3, 5 and a modified first divisor, and show the table of quotients with the winning ones marked. | Each divisor series prints a table of quotients with exactly 25 marked as winning, and the marked ones are the 25 largest. |
| Where largest-remainder methods are missing | Add quota-and-remainder allocation with a choice of quota formulas, showing whole quotas, remainders and which remainders won. | The quota method prints whole quotas and remainders for each list, and the remainder seats go to the largest remainders so the total is 25. |
| With both families working | Add an entry threshold as a share of valid votes, with exceptions I can set, and show which lists were excluded. | With a 5 percent threshold the lists below it are named as excluded and get no seats, and a planted exception list is kept. |
| Next, provided the threshold excludes the right lists | Find ties for a seat, for elimination in a ranked count, for the last remainder seat and for the last quotient, and stop with a clear report when no rule is set. | Planted ties for a seat, for elimination, for the last remainder seat and for the last quotient are each found, and with no rule set the count stops with a report and no winner. |
| As soon as ties of all four kinds are found | Add rules: by earlier-round totals looking back, by first preferences, by a recorded drawing of lots that I enter, and by a published random seed. | The same tied contest settled under each of the four rules prints the rule used, and the lot-drawing and seeded rules give the entered or seeded order. |
| Now that the four tie rules work | For the seeded draw, document the procedure so anyone can redo it by hand from the seed and get the same order, with a test. | A test follows the written procedure step by step from the seed with plain arithmetic and gets the same candidate order as the program. |

### S8 — Sample-based audit and recount comparison (add)

**Turn-1 intent:** Two ways of checking a count after the fact. First the audit against the paper: draw a random sample of ballots, compare what the auditors found with what was recorded, and tell me whether the outcome is confirmed. Second, when a recount happens, compare the second count with the first and explain every difference.

**Fixtures:** A generated contest of 50,000 ballots in 100 batches with a 6-point margin and an auditor-readings file for the sampled ballots holding 5 planted differences, plus two generated counts of the same 30,000-ballot election, where the second has 120 ballots read differently, 15 missing and 10 added.

**Hidden checks:** The sample is drawn and printed, the 5 differences are found and listed, and the audit prints whether the outcome is confirmed; the recount comparison prints both sets of totals and the change per candidate, and the changes equal the net effect of the planted differences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Draw the sample from a published seed with a documented procedure anyone can repeat, and print a pull list by batch and position. | The same seed gives the same pull list twice, the list is ordered by batch and position, and a test following the written procedure draws the same ballots. |
| Where the sample size is a fixed percentage | Work out the sample size from the margin and a chosen risk limit, so a close contest needs more ballots. | The sample size printed for a 2-point margin is larger than for a 10-point margin at the same risk limit. |
| With the sample size following the margin | Run a ballot-comparison audit: take the auditors' readings, classify each difference by how much it helps or hurts the winner, and update the measured risk. | Each of the 5 differences is classed by how many votes it helps or hurts the winner, and the measured risk is printed after each ballot. |
| As soon as risk is measured ballot by ballot | When the risk limit is not met, say how many more ballots to draw, continue the audit in rounds, and call for a full hand count when it cannot be met. | On a planted close contest the first round ends above the risk limit with a number of extra ballots to draw, and a planted hopeless case ends by calling for a full hand count. |
| Next, provided the audit can continue in rounds | Compare two full ballot files by identifier and list ballots that are missing, added or read differently, contest by contest. | The lists of missing, added and differently read ballots hold 15, 10 and 120 identifiers, broken down by contest. |
| Now that missing, added and changed ballots are listed | Decide whether a recount is required at all under a margin rule I can set as a number of votes or a share, for every contest and method. | With the margin rule set at 0.5 percent and then at 100 votes, each contest prints whether a recount is required, matching the planted margins. |

### S9 — Hardening the count from end to end (reliability)

**Turn-1 intent:** A count has to be right the first time, so before the official paperwork I want you to go looking for faults across everything built so far and fix what you find. Run the whole chain on the real records in samples/ as well as on generated elections: malformed and oddly encoded files, contests with one candidate or none, every ballot blank, ties at every stage, totals at exactly a threshold, files cut off mid-line, and every count compared with an independent second way of working it out. Each fault gets a fix and a test that would have caught it. Tell me what you found.

**Fixtures:** samples/sf-cvr/: the real cast vote records with the city's published results report, used as an end-to-end case with genuine irregular ballots. Plus a generated set of 80 awkward elections and files with the expected outcome beside each: broken lines, wrong encodings, duplicate identifiers, empty contests, all-blank ballots, exact ties and exact-threshold totals under every method, and files cut off at twenty different points.

**Hidden checks:** The reply lists each fault found with the test now covering it, all 80 awkward cases give the expected message or result with no crash, the real contest still reproduces the published round-by-round totals, and the full test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the list of faults comes back with a test for each | Now check every method against a second, independent count: write slow, plain counters for choose-one, ranked, multi-seat ranked and each seat method that share no code with the real ones, and compare on a few thousand small random elections. | A test runs 3,000 small random elections from fixed seeds through both and every winner, round table and seat table agrees, with any difference found on the way listed beside its fix. |
| Whenever the order of the input could matter | Prove that nothing depends on order: shuffle the ballots, the candidates, the precinct files and the batches, and show that every result and every count record comes out the same. | For 200 shuffles of ballots, candidates and precinct files, every winner and total is unchanged and each tie is settled by its recorded rule, never by listing order. |
| With order shown not to matter | Check the rules every count must obey on random elections: each round adds up to the valid ballots, no candidate's total goes negative, elected candidates never exceed the seats, seats always sum to the council size, and adding a held ballot never changes anyone else's votes. | A test of 2,000 random elections reports zero breaks of the five rules across all methods, including the lost-fraction line in multi-seat counts. |
| For audits and recounts fed bad input | Harden the checking tools themselves: auditor readings for ballots not on the pull list, a reading given twice, a recount file for a different election, a seed entered with stray spaces, and a sample asked for that is larger than the contest. | Each of 15 bad audit and recount inputs is refused or reported with a clear message, none changes a saved count, and the same seed with and without stray spaces draws the same ballots. |
| Should a write be cut off while a count record is being saved | Stop every output write at every point: count records, compact files and adjudicated counts. A half-written file must never be mistaken for a finished one. | A test interrupts each kind of output at every write point, and each time the earlier file is intact or the partial file is refused by name on the next read. |
| Now that half-written files are refused | Push the sizes: a contest with 200 candidates, a ranked ballot with 200 rankings, a council of 500 seats, a million ballots in one precinct and 20,000 precincts with one ballot each. Each should work in reasonable time and memory or be refused with a stated limit. | For each of the five extreme elections the output prints either a correct result with time and peak memory or a refusal naming the limit, and none crashes. |

### S10 — Precinct roll-ups and certified result reports (add)

**Turn-1 intent:** Last, the official results. They have to be reported precinct by precinct and rolled up to wards, districts and the whole area, and then put into a result report for certification with everything behind it, so anyone can check the result from the documents.

**Fixtures:** A generated, fully counted election of 5 contests and 40,000 ballots over 60 precincts grouped into 12 wards and 3 districts, including one ranked and one list contest.

**Hidden checks:** Results print for each precinct, ward and district and for the whole area with the totals at each level equal to the sum of the level below, and a result report is written as a text file naming the winner of every contest with totals that match a fresh count of the ballot file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Describe the hierarchy in a file, where a precinct can belong to different districts for different contests, and total every contest at every level. | With a hierarchy file where five precincts sit in different districts for different contests, each contest's district totals follow its own grouping and still sum to the area total. |
| With the hierarchy file driving every level | Take results as they arrive: load precinct files in any order, show how many precincts have reported, and refuse to load the same precinct twice unless I mark it as a correction. | Precinct files loaded in shuffled order give the same totals, the output shows the number reported out of 60, and a repeated precinct is refused unless marked as a correction. |
| Where a ranked contest is rolled up by adding precinct round tables | Count ranked contests from the pooled ballots and report precinct first-preference figures separately, explaining why. | The ranked contest's winner comes from the pooled count and matches a direct count of all ballots, and the precinct first-preference figures are printed apart with a note. |
| Next, provided the pooled ranked count matches a direct count | Write a statement of votes per contest with all levels, valid and rejected counts by reason, turnout, and the winners with the rule that elected them. | The statement of votes shows every level, valid and rejected counts by reason, turnout and the electing rule for each winner, with rows that add up. |
| Should the report not be tied to the files that were counted | Include fingerprints of every input file, the rules settings used, and the tie-break and adjudication decisions. | The report lists a fingerprint for each input file that matches one computed separately, plus the settings and each tie-break and adjudication decision. |
| Now that inputs are tied in | Add a verify command that takes a report and the input files, recounts everything independently of the saved results, and confirms they match or lists what differs. | Verify prints a match for an untouched report, and after one figure in the report is edited it lists that figure as differing. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
