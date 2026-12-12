# election-tally-and-audit-system — Election tally and audit system

## Persona

Elections clerk who tries each feature on generated ballot files of realistic size and reports the counts that came back.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am an elections clerk and need a tool that counts ballots under the several voting methods my district uses and stands up to an audit. Counting is hard because every method has exact rules for transfers, quotas, exhausted ballots and ties, a single rounding choice can change a winner, and I must be able to show step by step how each result was reached. I need a ballot file format, plurality and runoff counts, ranked-choice counting, proportional seat allocation, tie-breaking, invalid ballot handling, precinct roll-ups, sample-based audits, recount comparison, and certified result reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Ballot file format** (add) | First I need a way to hold an election: the contests, the candidates, and the ballots as cast. Define text file formats for these, read and check them, and make a generator for sample elections with tens of thousands of ballots. | The reader loads the contest, candidate and ballot files with no errors, prints 20,000 ballots read, and the per-candidate counts equal the generator's saved totals. | A generated election of 3 contests with 4 to 6 made-up candidates each and 20,000 ballots, written by a seeded generator with the true vote totals saved alongside. | See S1 | None new |
| 2 | **Plurality and runoff** (add) | Count the simple contests: most votes wins, and where a majority is required, a second round between the top two. | The first contest prints its winner with vote counts that sum to the valid ballots, and the second names the top two candidates for a second round. | Two generated choose-one contests of 30,000 ballots each: one with a clear majority winner and one where the leader has 46 percent and a majority is required. | See S2 | None new |
| 3 | **Ranked-choice counting** (add) | Now the ranked contests. Count a single-winner ranked contest round by round, eliminating the last-placed candidate and moving those ballots to their next choice. | The count prints each round, the eliminated candidate and the final winner, all matching the reference count. | A generated ranked contest of 6 candidates and 10,000 ballots, with a slow reference count written by the generator to give the expected round totals. | See S3 | None new |
| 4 | **Proportional seats** (add) | Some of my councils are elected from party lists. Turn party vote totals into seats by the usual proportional methods. | The seats printed sum to 25, and the three hand-worked cases give their known seat counts. | Generated list-vote totals for 8 made-up parties in a 25-seat council with 120,000 valid votes, plus three small hand-worked cases with known seat results. | See S4 | None new |
| 5 | **Tie-breaking rules** (add) | Ties do happen and the law says exactly how to break them. Detect every tie that affects an outcome and apply a stated rule. | All 12 ties are reported with the contest, the tied candidates and their equal totals, and each is settled by the stated rule with the rule named in the output. | Twelve small generated contests of 200 to 500 ballots, each built to hold an exact tie at a point that decides the outcome. | See S5 | None new |
| 6 | **Invalid ballot handling** (add) | Not every ballot counts, and I must account for every one. Classify ballots as valid, partly valid or rejected for each contest, with a reason. | For each contest the counts of valid, partly valid and rejected ballots sum to 15,000, and every ballot that is not fully valid carries a reason. | A generated election of 4 contests and 15,000 ballots with 900 planted flawed ballots of known kinds. | See S6 | None new |
| 7 | **Precinct roll-ups** (add) | Results have to be reported precinct by precinct and rolled up to wards, districts and the whole area. | Results print for each precinct, ward and district and for the whole area, and at each level the totals equal the sum of the level below. | A generated election of 60 precincts grouped into 12 wards and 3 districts, with 40,000 ballots over 3 contests. | See S7 | None new |
| 8 | **Sample-based audit** (add) | After the count I must check it against the paper. Draw a random sample of ballots, compare what the auditors found with what was recorded, and tell me whether the outcome is confirmed. | The sample is drawn and printed, the 5 differences are found and listed, and the audit prints whether the outcome is confirmed. | A generated contest of 50,000 ballots in 100 batches with a 6-point margin, and an auditor-readings file for the sampled ballots holding 5 planted differences. | See S8 | None new |
| 9 | **Recount comparison** (add) | When a recount happens I need to compare the second count with the first and explain every difference. | The comparison prints both sets of totals and the change per candidate, and the changes equal the net effect of the planted differences. | Two generated counts of the same 30,000-ballot election, where the second has 120 ballots read differently, 15 missing and 10 added. | See S9 | None new |
| 10 | **Certified result reports** (add) | Last, the official paperwork. Produce a result report for certification with everything behind it, so anyone can check the result from the documents. | A result report is written as a text file naming the winner of every contest, and its totals match a fresh count of the ballot file. | A generated, fully counted election of 5 contests and 40,000 ballots over 30 precincts, including one ranked and one list contest. | See S10 | None new |

## Session plans

### S1 — Ballot file format (add)

**Turn-1 intent:** First I need a way to hold an election: the contests, the candidates, and the ballots as cast. Define text file formats for these, read and check them, and make a generator for sample elections with tens of thousands of ballots.

**Fixtures:** A generated election of 3 contests with 4 to 6 made-up candidates each and 20,000 ballots, written by a seeded generator with the true vote totals saved alongside.

**Hidden checks:** The reader loads the contest, candidate and ballot files with no errors, prints 20,000 ballots read, and the per-candidate counts equal the generator's saved totals.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support contests of different kinds in one election: choose one, choose up to several, and rank the candidates, with each ballot carrying a precinct and a batch. | An election with one choose-one, one choose-up-to-three and one ranked contest loads, and every ballot prints with a precinct and a batch. |
| If a malformed line stops the whole read | Collect every problem with file and line number, carry on, and print a summary of problems by kind. | A file with 50 planted bad lines of five kinds still loads the other ballots and prints 50 problems with file and line and a summary of 10 per kind. |
| Once problems are collected | Add a compact form that stores identical ballots once with a count, and convert both ways without changing any tally. | Converting to the compact form and back gives the same tallies for every contest, and the compact file has fewer lines than the full one. |
| Once the compact form works | Give each ballot a stable identifier and write a fingerprint of the whole file, so I can prove later that a file is the one that was counted. | Every ballot has an identifier that is the same on two reads, the file fingerprint is the same on two runs, and changing one character changes it. |
| If a 500,000-ballot file is slow or memory-hungry to read | Read ballots as a stream and report time and peak memory before and after. | A 500,000-ballot file is read with time and peak memory printed before and after, and the after memory figure does not grow with file size. |
| Once large files read well | Make the generator produce realistic patterns: precincts with different leanings, ranked ballots that stop early, and a set share of flawed ballots, all repeatable from a seed. | Two runs with the same seed give identical files, precinct vote shares differ as set, the share of ranked ballots that stop early is near the setting, and the flawed share is within one point of it. |

### S2 — Plurality and runoff (add)

**Turn-1 intent:** Count the simple contests: most votes wins, and where a majority is required, a second round between the top two.

**Fixtures:** Two generated choose-one contests of 30,000 ballots each: one with a clear majority winner and one where the leader has 46 percent and a majority is required.

**Hidden checks:** The first contest prints its winner with vote counts that sum to the valid ballots, and the second names the top two candidates for a second round.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Count choose-up-to-several contests for multiple seats, and report votes, shares, undervotes and overvotes for every contest. | A three-seat contest elects the three highest totals, and every contest prints votes, shares, undervotes and overvotes that add up to the ballots cast. |
| If shares are rounded before the majority test | Do every comparison with exact whole numbers and fractions and round only for display. | A planted contest where the leader has exactly half the votes is reported as no majority, and one with half plus one vote as a majority. |
| Once comparisons are exact | Run a separate second-round election from its own ballot file and link its result to the first round. | A second-round ballot file is counted on its own, and the report shows both rounds linked with the final winner. |
| Once two-round contests work | Add majority thresholds I can set per contest, such as a higher share to pass a measure, counted against votes cast or against valid votes as the rule says. | A measure needing 60 percent passes when counted against valid votes and fails when counted against votes cast, on a planted case with many blank ballots. |
| If a withdrawn candidate still receives votes | Handle a withdrawal after ballots were printed according to a rule I can set, and show the effect. | With a withdrawn candidate the result is printed under each rule setting, and the number of votes affected is shown. |
| Once withdrawals work | Add write-in votes: collect spellings, group likely variants of the same name for my review, and count only those I accept. | Twelve planted spellings of three write-in names are grouped into three groups for review, and only the groups accepted in the decisions file are counted. |

### S3 — Ranked-choice counting (add)

**Turn-1 intent:** Now the ranked contests. Count a single-winner ranked contest round by round, eliminating the last-placed candidate and moving those ballots to their next choice.

**Fixtures:** A generated ranked contest of 6 candidates and 10,000 ballots, with a slow reference count written by the generator to give the expected round totals.

**Hidden checks:** The count prints each round, the eliminated candidate and the final winner, all matching the reference count.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print a round-by-round table with votes moved from and to each candidate and the ballots that ran out of choices. | In every round of the table, votes moved out of the eliminated candidate equal votes moved into others plus the ballots that ran out. |
| If a ballot that skips a ranking or ranks someone twice is counted inconsistently | Add settings for skipped rankings, repeated candidates and two candidates at one ranking, and state which setting was applied. | Ballots planted with a skipped ranking, a repeated candidate and two candidates at one ranking are counted differently under each setting, and the report states the setting used. |
| Once the settings work | Eliminate several candidates at once when they cannot possibly catch up, as an option, and show that the winner is the same either way on the samples. | With batch elimination on, the samples finish in fewer rounds and the winner is the same as without it. |
| Once batch elimination works | Count multi-seat ranked contests with a quota and transfer of surplus votes at a fractional value, with the quota formula and the number of decimal places both settable. | A four-seat contest prints the quota from the chosen formula, elects four candidates, and shows surplus transfers at a fractional value with the set number of decimal places. |
| If surplus transfers give totals that drift from the number of ballots | Keep exact arithmetic to the stated precision and account for every lost fraction in a separate line so each round adds up. | Each round's candidate totals plus run-out ballots plus the lost-fraction line equal the number of valid ballots exactly. |
| Once every round adds up | Add a second surplus rule that transfers only the last parcel of ballots received, and time a 300,000-ballot, 20-candidate count. | The last-parcel rule gives round tables that differ from the first rule on a planted case, and the time for a 300,000-ballot, 20-candidate count is printed. |

### S4 — Proportional seats (add)

**Turn-1 intent:** Some of my councils are elected from party lists. Turn party vote totals into seats by the usual proportional methods.

**Fixtures:** Generated list-vote totals for 8 made-up parties in a 25-seat council with 120,000 valid votes, plus three small hand-worked cases with known seat results.

**Hidden checks:** The seats printed sum to 25, and the three hand-worked cases give their known seat counts.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Offer the highest-averages family with divisor series 1, 2, 3 and 1, 3, 5 and a modified first divisor, and show the table of quotients with the winning ones marked. | Each divisor series prints a table of quotients with exactly 25 marked as winning, and the marked ones are the 25 largest. |
| If largest-remainder methods are missing | Add quota-and-remainder allocation with a choice of quota formulas, showing whole quotas, remainders and which remainders won. | The quota method prints whole quotas and remainders for each list, and the remainder seats go to the largest remainders so the total is 25. |
| Once both families work | Add an entry threshold as a share of valid votes, with exceptions I can set, and show which lists were excluded. | With a 5 percent threshold the lists below it are named as excluded and get no seats, and a planted exception list is kept. |
| Once thresholds work | Fill the seats from each list: in list order, or reordered by personal votes above a set share. | The seats of each list are filled by named candidates in list order, and a candidate planted with personal votes above the set share moves ahead. |
| If seats are allocated only in one district | Allocate in several districts, then add levelling seats so the overall result is proportional, and show each step. | With four districts and levelling seats, the step-by-step output ends with overall seat shares closer to vote shares than the district-only result. |
| Once levelling seats work | Report how proportional each result is with a disproportionality figure, and compare all methods side by side on the same votes. | The comparison table has one row per method with seats per party and a disproportionality figure that matches a hand-worked value on the small case. |

### S5 — Tie-breaking rules (add)

**Turn-1 intent:** Ties do happen and the law says exactly how to break them. Detect every tie that affects an outcome and apply a stated rule.

**Fixtures:** Twelve small generated contests of 200 to 500 ballots, each built to hold an exact tie at a point that decides the outcome.

**Hidden checks:** All 12 ties are reported with the contest, the tied candidates and their equal totals, and each is settled by the stated rule with the rule named in the output.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Find ties for a seat, for elimination in a ranked count, for the last remainder seat and for the last quotient, and stop with a clear report when no rule is set. | Planted ties for a seat, for elimination, for the last remainder seat and for the last quotient are each found, and with no rule set the count stops with a report and no winner. |
| If a tie is broken by whatever order the candidates were listed in | Never break a tie silently: require a rule and record which rule decided it in the count record. | Reordering the candidate file does not change any result, and each count record names the rule that decided each tie. |
| Once rules are required | Add rules: by earlier-round totals looking back, by first preferences, by a recorded drawing of lots that I enter, and by a published random seed. | The same tied contest settled under each of the four rules prints the rule used, and the lot-drawing and seeded rules give the entered or seeded order. |
| Once the rules work | For the seeded draw, document the procedure so anyone can redo it by hand from the seed and get the same order, with a test. | A test follows the written procedure step by step from the seed with plain arithmetic and gets the same candidate order as the program. |
| If a three-way tie is handled as two two-way ties | Handle ties among any number of candidates correctly, including ties that need the rule applied more than once. | A planted three-way tie is settled as one tie with a full order of the three, and a case needing the rule twice shows two entries in the record. |
| Once multi-way ties work | Report near-ties too: for each contest the smallest number of ballots that would have changed the outcome. | Each contest prints the smallest number of ballots that would change the outcome, and it matches the known margin of the planted cases. |

### S6 — Invalid ballot handling (add)

**Turn-1 intent:** Not every ballot counts, and I must account for every one. Classify ballots as valid, partly valid or rejected for each contest, with a reason.

**Fixtures:** A generated election of 4 contests and 15,000 ballots with 900 planted flawed ballots of known kinds.

**Hidden checks:** For each contest the counts of valid, partly valid and rejected ballots sum to 15,000, and every ballot that is not fully valid carries a reason.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Use reason codes for blank, overvoted, unknown candidate, wrong ballot style for the precinct, and duplicate identifier, and print a count of each per contest. | The per-contest counts for blank, overvoted, unknown candidate, wrong style and duplicate identifier match the planted numbers. |
| If one bad contest rejects the whole ballot | Judge each contest on a ballot separately, so an overvote in one does not lose the others. | A ballot overvoted in one contest is rejected only there and still counts in the other three. |
| Once contests are judged separately | Add an adjudication file where I record decisions on doubtful ballots with my reason, applied on top of the automatic rules and listed in the record. | Forty decisions in an adjudication file change exactly those ballots, and each is listed in the record with its reason. |
| Once adjudication works | Reconcile the numbers: ballots issued, returned, spoiled and counted per precinct from a separate figures file, flagging any precinct that does not balance. | Of 50 precincts in the figures file, the three planted with mismatched numbers are flagged and the other 47 balance. |
| If provisional or challenged ballots cannot be held aside | Hold marked ballots out of the count, and add them in or reject them later with a new count that shows the change. | Two hundred held ballots are left out of the first count, and the later count prints the change per candidate after 150 are added and 50 rejected. |
| Once held ballots work | Report rejection rates by precinct and reason and flag precincts that stand out from the rest by a simple statistical test. | The rejection-rate table by precinct and reason flags the two precincts planted with rates five times the rest, with the test figure shown. |

### S7 — Precinct roll-ups (add)

**Turn-1 intent:** Results have to be reported precinct by precinct and rolled up to wards, districts and the whole area.

**Fixtures:** A generated election of 60 precincts grouped into 12 wards and 3 districts, with 40,000 ballots over 3 contests.

**Hidden checks:** Results print for each precinct, ward and district and for the whole area, and at each level the totals equal the sum of the level below.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Describe the hierarchy in a file, where a precinct can belong to different districts for different contests, and total every contest at every level. | With a hierarchy file where five precincts sit in different districts for different contests, each contest's district totals follow its own grouping and still sum to the area total. |
| If a precinct missing from the hierarchy is silently dropped | Report precincts with ballots but no place in the hierarchy, and places with no ballots. | Two precincts with ballots but no place in the hierarchy and one place with no ballots are each reported by name. |
| Once the hierarchy is checked | Take results as they arrive: load precinct files in any order, show how many precincts have reported, and refuse to load the same precinct twice unless I mark it as a correction. | Precinct files loaded in shuffled order give the same totals, the output shows the number reported out of 60, and a repeated precinct is refused unless marked as a correction. |
| Once partial reporting works | Compute turnout per precinct from registered voter numbers and flag turnout above 100 percent or far from neighbours. | Turnout per precinct equals ballots over registered voters, and the precinct planted above 100 percent and the one far from its neighbours are flagged. |
| If a ranked contest is rolled up by adding precinct round tables | Count ranked contests from the pooled ballots and report precinct first-preference figures separately, explaining why. | The ranked contest's winner comes from the pooled count and matches a direct count of all ballots, and the precinct first-preference figures are printed apart with a note. |
| Once pooled counting is right | Hide results for very small precincts by merging them with a neighbour under a privacy threshold, and time the roll-up of 2,000 precincts. | Precincts under the privacy threshold do not appear alone in the output, area totals are unchanged, and the time for 2,000 precincts is printed. |

### S8 — Sample-based audit (add)

**Turn-1 intent:** After the count I must check it against the paper. Draw a random sample of ballots, compare what the auditors found with what was recorded, and tell me whether the outcome is confirmed.

**Fixtures:** A generated contest of 50,000 ballots in 100 batches with a 6-point margin, and an auditor-readings file for the sampled ballots holding 5 planted differences.

**Hidden checks:** The sample is drawn and printed, the 5 differences are found and listed, and the audit prints whether the outcome is confirmed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Draw the sample from a published seed with a documented procedure anyone can repeat, and print a pull list by batch and position. | The same seed gives the same pull list twice, the list is ordered by batch and position, and a test following the written procedure draws the same ballots. |
| If the sample size is a fixed percentage | Work out the sample size from the margin and a chosen risk limit, so a close contest needs more ballots. | The sample size printed for a 2-point margin is larger than for a 10-point margin at the same risk limit. |
| Once the sample size follows the margin | Run a ballot-comparison audit: take the auditors' readings, classify each difference by how much it helps or hurts the winner, and update the measured risk. | Each of the 5 differences is classed by how many votes it helps or hurts the winner, and the measured risk is printed after each ballot. |
| Once risk is measured | When the risk limit is not met, say how many more ballots to draw, continue the audit in rounds, and call for a full hand count when it cannot be met. | On a planted close contest the first round ends above the risk limit with a number of extra ballots to draw, and a planted hopeless case ends by calling for a full hand count. |
| If only ballot-level comparison is supported | Add batch-level comparison and a ballot-polling audit that needs no recorded interpretation, and compare the workload of the three on the same election. | All three methods run on the same election and a table prints the ballots each needed, with ballot comparison needing the fewest. |
| Once the three methods work | Test the audit: plant known errors in a generated election, some harmless and some that flip the winner, and report how often the audit catches each over many seeded runs. | Over 200 seeded runs the output gives the share where the audit stopped short of confirming, which is high for winner-flipping errors and low for harmless ones. |

### S9 — Recount comparison (add)

**Turn-1 intent:** When a recount happens I need to compare the second count with the first and explain every difference.

**Fixtures:** Two generated counts of the same 30,000-ballot election, where the second has 120 ballots read differently, 15 missing and 10 added.

**Hidden checks:** The comparison prints both sets of totals and the change per candidate, and the changes equal the net effect of the planted differences.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compare two full ballot files by identifier and list ballots that are missing, added or read differently, contest by contest. | The lists of missing, added and differently read ballots hold 15, 10 and 120 identifiers, broken down by contest. |
| If only final totals are compared | Show the change per candidate per precinct, and trace how changed ballots altered each round of a ranked count. | The per-candidate, per-precinct change table sums to the total change, and for the ranked contest each round shows how its totals moved. |
| Once changes are traced | Say whether the outcome changed, and if not, how close the differences came to changing it. | The output states the outcome is unchanged and gives the number of further changed ballots that would have been needed to change it. |
| Once closeness is reported | Compare when identifiers are not available, by matching batches and reporting unexplained differences in batch totals. | With identifiers removed, batches are matched by name and the eight batches planted with different totals are listed as unexplained. |
| If differences are listed without any pattern | Group differences by precinct, batch and kind of change and flag batches with unusually many. | Differences are grouped by precinct, batch and kind, and the batch planted with 40 of the 120 changes is flagged. |
| Once patterns are flagged | Decide whether a recount is required at all under a margin rule I can set as a number of votes or a share, for every contest and method. | With the margin rule set at 0.5 percent and then at 100 votes, each contest prints whether a recount is required, matching the planted margins. |

### S10 — Certified result reports (add)

**Turn-1 intent:** Last, the official paperwork. Produce a result report for certification with everything behind it, so anyone can check the result from the documents.

**Fixtures:** A generated, fully counted election of 5 contests and 40,000 ballots over 30 precincts, including one ranked and one list contest.

**Hidden checks:** A result report is written as a text file naming the winner of every contest, and its totals match a fresh count of the ballot file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write a statement of votes per contest with all levels, valid and rejected counts by reason, turnout, and the winners with the rule that elected them. | The statement of votes shows every level, valid and rejected counts by reason, turnout and the electing rule for each winner, with rows that add up. |
| If the report cannot be tied to the files that were counted | Include fingerprints of every input file, the rules settings used, and the tie-break and adjudication decisions. | The report lists a fingerprint for each input file that matches one computed separately, plus the settings and each tie-break and adjudication decision. |
| Once inputs are tied in | Write the full count record for ranked and proportional contests so each round or quotient table can be followed by hand. | The count record for the ranked contest has every round and the list contest every quotient, and a test re-derives the winners from the record alone. |
| Once count records work | Add a verify command that takes a report and the input files, recounts everything independently of the saved results, and confirms they match or lists what differs. | Verify prints a match for an untouched report, and after one figure in the report is edited it lists that figure as differing. |
| If long candidate names or many candidates break the text layout | Wrap and page the tables cleanly at a fixed width with repeated headers and page totals. | With 40-letter names and 25 candidates no report line is longer than the fixed width, and each page has the header row and a page total. |
| Once the layout holds | Produce the certification pack for a generated general election of 30 contests and 400,000 ballots: reports as text and comma-separated files, a contents list, the audit summary and the recount decision for each contest, with total run time. | The pack for 30 contests and 400,000 ballots holds text and comma-separated reports, a contents list naming every file, an audit summary and a recount decision per contest, with the total run time printed. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
