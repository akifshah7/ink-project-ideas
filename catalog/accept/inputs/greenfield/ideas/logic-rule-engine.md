# logic-rule-engine — Logic rule engine

## Persona

Compliance analyst who tries rules on realistic made-up records of accounts, owners and transactions and reports what was concluded.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a compliance analyst and I want to write our policies as rules rather than ask a programmer every time one changes. The hard parts are rules that refer to themselves, such as ownership chains, rules with 'unless' conditions and totals that must be worked out in a safe order, and above all being able to show an auditor exactly why a conclusion was reached or why it was not. The product needs a rule language with facts and rules in plain text files, an evaluator that handles recursion, negation and totals, why and why-not explanations, quick updates when facts change, rule files with their own tests, speed on large fact sets, and a report of what a rule change would alter.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Facts and rule parser** (add) | I want to write facts like owns(alice, acme) and rules like 'a person controls a company if they own more than half of it' in a text file and have the tool read them and tell me what it understood. Make up a small set of companies, owners and accounts to try it on. | The tool prints a summary of 120 facts and 6 rules read, listing each fact name with its count and each rule in readable form. | A generated rule file with 120 facts about 15 companies, 25 owners and 40 accounts, plus 6 rules including the "controls" rule. | See S1 | None new |
| 2 | **Bottom-up evaluation** (add) | Now work out everything the rules imply. Start from the facts, apply the rules until nothing new appears, and let me ask questions such as 'who controls which company'. | Asking who controls which company prints exactly the 18 seeded pairs, and a second run prints the same result. | A generated set of 300 ownership facts with shares for 40 companies and 60 owners, built so exactly 18 owner and company pairs exceed half. | See S2 | None new |
| 3 | **Recursion** (add) | Ownership goes through chains: A owns B, B owns C, so A indirectly owns C. Support rules that refer to themselves so I can follow chains of any length. | The indirect-owns question for the head of the 12-link chain lists all 12 companies below it, and the total conclusion count equals the count from a plain graph walk. | A generated ownership graph of 200 companies with chains up to 12 links long and no loops. | See S3 | None new |
| 4 | **Negation and stratification** (add) | Many policies say 'unless'. Let me write 'an account is flagged if it has a large transfer and is not on the approved list', and make sure such rules are worked out in a safe order. | The flagged list holds exactly the accounts that have a large transfer and are not approved, matching the count from a plain script. | A generated set of 500 accounts and 3,000 transfers, 80 of them large, with 30 of the accounts on an approved list. | See S4 | None new |
| 5 | **Aggregates** (add) | I need totals: number of transfers per account per day, sum of amounts, largest single transfer, and rules that use them, like 'more than 10 transfers adding up to over 50,000 in a day'. | The rule flags exactly the 12 seeded account-days, and the per-day counts and sums for five sampled accounts match a plain script. | A generated month of 20,000 transfers over 300 accounts, with 12 seeded account-days having more than 10 transfers totalling over 50,000. | See S5 | None new |
| 6 | **Why and why-not explanations** (add) | An auditor will ask 'why was this account flagged?' Show me, for any conclusion, the rule and the facts it came from, step by step down to the original records. | Asking why one flagged account was flagged prints the rule chain down to the original transfer and approved-list records, and each record shown exists in the fact file. | A generated case of 50 accounts, 600 transfers and 8 rules in which 9 accounts end up flagged through two or three rule steps. | See S6 | None new |
| 7 | **Incremental updates** (add) | New transactions arrive all day. When I add or remove a few facts I do not want everything worked out from scratch; update only the conclusions that are affected. | After applying the change file the conclusions equal those of a full rework on the changed facts, and the log shows only a small share of rules re-run. | A generated base of 50,000 facts with full conclusions worked out, plus a change file adding 20 transfers and removing 5. | See S7 | None new |
| 8 | **Rule modules and tests** (add) | Our rules are getting long. Let me split them into named files that use one another, and write tests beside the rules: given these facts, expect these conclusions. | Running from the top file loads all 5 files, gives the same conclusions as the single-file version, and all 12 tests pass. | A generated rule set of 40 rules split over 5 named files that use one another, with 12 test cases written beside the rules. | See S8 | None new |
| 9 | **Large fact sets and indexing** (add) | Real data is millions of records. Generate a large made-up set and make the engine cope: I want times and memory figures, and the slow parts fixed. | The run finishes and prints load time, evaluation time, peak memory and conclusion count, with a before and after figure for the fixed slow part. | A generated set of two million facts (200,000 accounts, 1.5 million transfers, 300,000 ownership links) with 10 rules. | See S9 | None new |
| 10 | **Rule change impact reports** (add) | Before a new version of a policy goes live I need to know what it changes. Compare two versions of the rules over the same facts and report every conclusion gained or lost. | The comparison prints gained and lost conclusions whose counts equal the differences between the two full conclusion dumps. | A generated fact set of 30,000 records and two versions of a 25-rule policy that differ by 3 edits. | See S10 | None new |

## Session plans

### S1 — Facts and rule parser (add)

**Turn-1 intent:** I want to write facts like owns(alice, acme) and rules like 'a person controls a company if they own more than half of it' in a text file and have the tool read them and tell me what it understood. Make up a small set of companies, owners and accounts to try it on.

**Fixtures:** A generated rule file with 120 facts about 15 companies, 25 owners and 40 accounts, plus 6 rules including the "controls" rule.

**Hidden checks:** The tool prints a summary of 120 facts and 6 rules read, listing each fact name with its count and each rule in readable form.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report mistakes with file, line and column and a plain hint, for things like a missing full stop, an unclosed bracket or a name used with different numbers of values. | Six broken copies of the file, one per mistake kind, each print the file name, the expected line and column and a hint that names the problem. |
| If mistakes are pinpointed | Support numbers, quoted text with spaces and escapes, dates, and comments, and print everything back in a tidy standard layout. | A file with numbers, quoted text with escapes, dates and comments prints in the standard layout, and printing that output again gives the identical text. |
| If the tidy print round-trips | Refuse rules that can never be worked out, such as a value in the conclusion that appears nowhere in the conditions, and say which value. | A rule whose conclusion uses a value absent from its conditions is refused with a message naming that value, and the rest of the file still loads. |
| Once unsafe rules are refused | Load facts from comma-separated files with a header, mapping columns to a fact name, and report rows that do not fit. | A generated 500-row comma-separated file with 7 bad rows loads 493 facts and lists the 7 rows with row number and reason. |
| If table files load | Let me declare what each fact means (names and kinds of its values) and warn when a fact or rule does not match the declaration. | With declarations in place, a fact with a wrong value kind and a rule with a wrong value count each print a warning naming the declaration line. |
| Once declarations are checked | Add a listing command that shows every fact name, how many values it takes, how many facts there are, and which rules use it. | The listing command prints every fact name with its value count, fact count and the rules that use it, and the fact counts sum to the loaded total. |

### S2 — Bottom-up evaluation (add)

**Turn-1 intent:** Now work out everything the rules imply. Start from the facts, apply the rules until nothing new appears, and let me ask questions such as 'who controls which company'.

**Fixtures:** A generated set of 300 ownership facts with shares for 40 companies and 60 owners, built so exactly 18 owner and company pairs exceed half.

**Hidden checks:** Asking who controls which company prints exactly the 18 seeded pairs, and a second run prints the same result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add comparisons and simple sums in rule conditions (greater than, not equal, plus, minus, times) and explain the error when a value is compared before it is known. | Rules using greater-than, not-equal and sums give the hand-worked answers on 10 cases, and a comparison on a not-yet-known value prints an error naming the value and rule. |
| If comparisons work | Let a question contain blanks and fixed values in any position and print the answers as a sorted table with a count. | Questions with blanks and fixed values in each position print sorted tables whose rows and trailing counts match a plain filter over the dumped conclusions. |
| If questions return tables | Reorder the conditions inside a rule so the most selective comes first, and show the time saved on 20,000 facts. | On 20,000 generated facts the run prints times with and without reordering, the reordered time lower and the conclusion sets identical. |
| Once reordering helps | Report for each rule how many facts it produced and how long it took, so a slow or silent rule stands out. | The per-rule report prints produced-fact counts and time for every rule, and the counts add up to the total new conclusions. |
| If per-rule figures are shown | Warn about rules that can never fire because they need a fact name nobody supplies or produces. | A rule needing a fact name that nothing supplies is listed in a "can never fire" warning with the missing name. |
| Once dead rules are flagged | Save all conclusions to a file and reload them in a new run without working them out again. | After saving conclusions and reloading in a new run, the same question prints the same table and the log shows zero rule rounds run. |

### S3 — Recursion (add)

**Turn-1 intent:** Ownership goes through chains: A owns B, B owns C, so A indirectly owns C. Support rules that refer to themselves so I can follow chains of any length.

**Fixtures:** A generated ownership graph of 200 companies with chains up to 12 links long and no loops.

**Hidden checks:** The indirect-owns question for the head of the 12-link chain lists all 12 companies below it, and the total conclusion count equals the count from a plain graph walk.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Make it stop on loops, where A owns B and B owns A, and report the loop instead of running for ever. | With 5 seeded loops added, the run ends, prints each loop's members, and the conclusion count again matches a plain graph walk. |
| If loops finish | Only use the newly found facts in each round rather than starting over, and show the round count and time on a 5,000-company chain compared with the simple way. | On a 5,000-company chain both methods print the same conclusion count, with round counts and times shown and the new-facts-only time lower. |
| If the faster rounds give the same answers | Handle two rules that depend on each other, such as 'related party' and 'shared director'. | The "related party" and "shared director" rules on 50 generated companies give the pairs a hand-written script finds. |
| Once paired rules work | Carry a running value along the chain, such as multiplying ownership shares, and stop the numbers growing without end on loops by a limit I set. | Along a three-link chain of 50%, 40% and 50% the carried share prints as 10%, and on a loop the values stop at the set limit with a printed note. |
| If shares multiply along chains | Answer a question about one company without working out the chains for every other company, and show how much less work was done. | A question about one company prints the same answer as the full run while the printed count of facts worked out is far lower. |
| Once targeted questions are faster | Report the longest chain found and a count of conclusions by chain length. | The report prints the longest chain as 12 and a table of conclusions by chain length whose rows sum to the total. |

### S4 — Negation and stratification (add)

**Turn-1 intent:** Many policies say 'unless'. Let me write 'an account is flagged if it has a large transfer and is not on the approved list', and make sure such rules are worked out in a safe order.

**Fixtures:** A generated set of 500 accounts and 3,000 transfers, 80 of them large, with 30 of the accounts on an approved list.

**Hidden checks:** The flagged list holds exactly the accounts that have a large transfer and are not approved, matching the count from a plain script.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Refuse a rule set where a conclusion depends on its own absence, and show the circle of rules that causes it. | A rule set where "flagged" depends on "not flagged" is refused, and the message lists the rules forming the circle in order. |
| If the circular case is refused with the circle shown | Print the order in which groups of rules are worked out and why each group comes where it does. | The printed order places each group using "not" after the group that produces the negated fact, with a one-line reason per group. |
| If the order is explained | Refuse a 'not' condition that uses a value not pinned down elsewhere in the rule, naming the value. | A rule with a value appearing only under "not" is refused with that value's name and the rule's line. |
| Once unpinned 'not' is refused | Add 'for all' style checks, such as 'every director of the company has passed screening', built on the 'not' support. | The "every director has passed screening" rule gives the 14 seeded companies that pass, and a company with one unscreened director is absent. |
| If 'for all' works | Let me mark some fact names as complete lists and others as possibly incomplete, and warn when 'not' is used on an incomplete one. | Using "not" on a fact name marked as possibly incomplete prints a warning naming it, and none appears for names marked complete. |
| Once the warning appears | Add an exceptions form: a general rule plus named exceptions that override it, with the report showing which exception applied. | The report for each account under the general rule and its exceptions shows the name of the exception that applied, for the 9 seeded exception cases. |

### S5 — Aggregates (add)

**Turn-1 intent:** I need totals: number of transfers per account per day, sum of amounts, largest single transfer, and rules that use them, like 'more than 10 transfers adding up to over 50,000 in a day'.

**Fixtures:** A generated month of 20,000 transfers over 300 accounts, with 12 seeded account-days having more than 10 transfers totalling over 50,000.

**Hidden checks:** The rule flags exactly the 12 seeded account-days, and the per-day counts and sums for five sampled accounts match a plain script.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Support count, sum, lowest, highest, average and count-of-different-values, grouped by any of the other values in the rule. | All six totals grouped by account, by day and by both match the same values computed with a plain loop. |
| If all totals work | Refuse a total that depends on itself in a way that has no stable answer, and explain which rules form the circle. | A rule set where a sum feeds its own input is refused, with the message naming the rules in the circle. |
| If circular totals are refused | Allow the safe self-referring cases, such as shortest chain length or largest share along any path, and say why these are allowed. | Shortest chain length and largest share along any path on a generated 100-company graph match a plain graph search, and the tool prints why these cases are safe. |
| Once safe cases work | Add sliding-window totals over dates, such as sum of transfers in any 7-day stretch. | The 7-day window sum finds the 5 seeded accounts whose transfers exceed the limit only across a week boundary. |
| If window totals are right | Keep amounts exact as decimal money rather than rounded floating numbers, and show a case where it matters. | Summing 10,000 transfers of 0.10 prints exactly 1000.00, next to a printed floating result that differs in the last digits. |
| Once money is exact | Add ranking within a group, such as the three largest transfers per account. | The top-three transfers per account match the first three of each account's sorted list, with ties handled as the printed rule says. |

### S6 — Why and why-not explanations (add)

**Turn-1 intent:** An auditor will ask 'why was this account flagged?' Show me, for any conclusion, the rule and the facts it came from, step by step down to the original records.

**Fixtures:** A generated case of 50 accounts, 600 transfers and 8 rules in which 9 accounts end up flagged through two or three rule steps.

**Hidden checks:** Asking why one flagged account was flagged prints the rule chain down to the original transfer and approved-list records, and each record shown exists in the fact file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Print the explanation as an indented tree with file and line for each rule and source fact, shortening repeated branches. | The tree output is indented by level, each rule and source fact carries a file and line that point at the right text, and a repeated branch is printed once with a back-reference. |
| If the tree reads well | When a conclusion has several separate justifications, list them all, or just the shortest if I ask. | An account seeded with three separate justifications lists all three, and the shortest-only option prints the one with the fewest steps. |
| If several justifications are shown | Answer 'why not': for a conclusion that was not reached, show each rule that could have produced it and the first condition that failed. | For an unflagged account, why-not lists each rule that could flag it together with the first condition that failed, matching the seeded reason. |
| Once why-not works | For why-not, suggest the smallest set of missing facts that would make the conclusion true. | The suggested missing facts, once added to the fact file, make the conclusion appear, and removing any one of them makes it disappear again. |
| If missing facts are suggested | Explain totals too: show the rows that were counted or summed, with a cap on how many are printed. | Explaining a count of 14 lists the transfer rows with a cap of 10 printed and a line saying 4 more were left out. |
| Once totals are explained | Write explanations for every flagged account to a text file an auditor can read, one section per account. | The explanation file has one section per flagged account, 9 in all, each naming the account and holding at least one rule and one source fact. |

### S7 — Incremental updates (add)

**Turn-1 intent:** New transactions arrive all day. When I add or remove a few facts I do not want everything worked out from scratch; update only the conclusions that are affected.

**Fixtures:** A generated base of 50,000 facts with full conclusions worked out, plus a change file adding 20 transfers and removing 5.

**Hidden checks:** After applying the change file the conclusions equal those of a full rework on the changed facts, and the log shows only a small share of rules re-run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle removal properly: a conclusion that still has another justification must stay, and one that has none must go. | Removing one of two supports keeps a conclusion and removing the second drops it, on 10 seeded cases. |
| If removals are right | Handle removal through self-referring rules, where conclusions can prop each other up in a circle with no real support left. | Removing the only outside link into a seeded ownership loop drops every conclusion that rested only on the loop. |
| If circular support is cleared | Update rules with 'not' and with totals after a change, and compare against a full rework on a few hundred random changes. | After 300 random adds and removes on rules with "not" and totals, the updated conclusions equal a full rework at every step. |
| Once random changes match a full rework | After each update print what changed: conclusions gained and lost, with a one-line reason for each. | Each update prints gained and lost conclusions with a one-line reason, and the lists equal the difference between before and after dumps. |
| If changes are listed | Apply a batch of changes as one step, all or nothing, and let me undo the last batch. | A batch with one bad fact changes nothing at all, and undoing a good batch brings the conclusion dump back to the earlier one byte for byte. |
| Once batches can be undone | Report update time against full rework time for 1, 100 and 10,000 changed facts on a 200,000-fact set. | A table prints update and full-rework times for 1, 100 and 10,000 changed facts on a 200,000-fact set, with update faster for the two smaller sizes. |

### S8 — Rule modules and tests (add)

**Turn-1 intent:** Our rules are getting long. Let me split them into named files that use one another, and write tests beside the rules: given these facts, expect these conclusions.

**Fixtures:** A generated rule set of 40 rules split over 5 named files that use one another, with 12 test cases written beside the rules.

**Hidden checks:** Running from the top file loads all 5 files, gives the same conclusions as the single-file version, and all 12 tests pass.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let a file say which fact names it offers to others and keep the rest private, with an error when two files define the same name by accident. | Using a private name from another file prints an error naming both files, and two files defining the same offered name print a clash error. |
| If private names are enforced | Report files that include each other in a circle and names that are offered but never used. | Two files that include each other print the circle of file names, and an offered name used nowhere is listed as unused. |
| If circles and unused names are reported | Run test cases written in the rule files: given facts, expected conclusions and expected absences, with a clear difference on failure. | A test with a wrong expected conclusion and one with a wrong expected absence each fail with a printed line of expected against found. |
| Once tests run | Report which rules no test ever fired, as a coverage list. | The coverage list names exactly the 4 rules that no test fires, matching the seeded ones. |
| If coverage is listed | Let rule files take settings, such as the large-transfer threshold, that a test or a run can override. | Overriding the large-transfer threshold from 10,000 to 5,000 raises the flagged count to the seeded figure, and the default run is unchanged. |
| Once settings work | Add a check command that runs every test in a folder and exits with a failure code and a summary when any fail. | The check command on a folder with one failing test prints a summary of passed and failed counts and exits non-zero, and exits zero once the test is fixed. |

### S9 — Large fact sets and indexing (add)

**Turn-1 intent:** Real data is millions of records. Generate a large made-up set and make the engine cope: I want times and memory figures, and the slow parts fixed.

**Fixtures:** A generated set of two million facts (200,000 accounts, 1.5 million transfers, 300,000 ownership links) with 10 rules.

**Hidden checks:** The run finishes and prints load time, evaluation time, peak memory and conclusion count, with a before and after figure for the fixed slow part.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Build lookups on the value positions that rules actually match on, chosen automatically, and report which lookups were built. | The report lists each lookup built with its fact name and value position, and each one matches a position some rule matches on. |
| If lookups are built automatically | Store names as short numbers internally to cut memory, and report memory before and after on two million facts. | The printed memory after storing names as numbers is lower than before on two million facts, with identical conclusions. |
| If memory drops | Choose the order of conditions using counts of how many facts each would match, and show a rule where this changes the time greatly. | For a seeded rule with one tiny and one huge condition the printed time with count-guided order is many times lower, and the answers match. |
| Once counts guide the order | Keep facts on disk in a compact file that opens quickly, so a rerun does not parse the text again. | A rerun opening the compact file prints an open time far below the text parse time and the same fact count. |
| If the compact file opens quickly | Add a time limit and a conclusion-count limit that stop a runaway rule and name it. | A seeded runaway rule is stopped by the time limit and by the conclusion-count limit, each time with a message naming the rule. |
| Once runaway rules are stopped | Print a timing report per rule and per group for the two-million-fact run and fix the worst offender. | The timing report lists every rule and group with time and counts, and the worst rule's time is lower in the after column. |

### S10 — Rule change impact reports (add)

**Turn-1 intent:** Before a new version of a policy goes live I need to know what it changes. Compare two versions of the rules over the same facts and report every conclusion gained or lost.

**Fixtures:** A generated fact set of 30,000 records and two versions of a 25-rule policy that differ by 3 edits.

**Hidden checks:** The comparison prints gained and lost conclusions whose counts equal the differences between the two full conclusion dumps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Group the differences by which rule edit caused them, and show for each a sample explanation from the old and the new version. | The differences are grouped under the 3 edits with counts that sum to the total, each with an old and a new sample explanation. |
| If differences are tied to edits | Detect edits that change nothing, such as renaming a value or reordering conditions, and say so. | A version that only renames a value and reorders conditions is reported as changing nothing, with zero gained and lost. |
| If no-effect edits are recognised | Summarise impact by a field I choose, such as flagged accounts per branch before and after. | The summary by branch prints flagged accounts before and after for each of 12 branches, summing to the overall totals. |
| Once the summary is grouped | Work out the impact by updating only the affected rules rather than running both versions in full, and prove the report is the same. | The faster comparison's report is byte-identical to the full two-run report, and its printed time is lower. |
| If the faster comparison matches | Flag when a change makes a rule unreachable, breaks the safe ordering, or leaves a test without the rule it covered. | Seeded changes that make a rule unreachable, break the safe order and orphan a test each produce a named flag. |
| Once side effects are flagged | Write the whole impact report to a text file with a short summary at the top and a machine-readable copy beside it. | The text report opens with a summary of totals, and the machine-readable copy parses and holds the same gained and lost counts. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
