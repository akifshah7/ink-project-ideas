# logic-rule-engine — Logic rule engine

## Persona

Compliance analyst who wants rules proven on realistic made-up records of accounts, owners and transactions and asks to be told what was concluded and why.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The starting folder holds a pyproject.toml, src/main.py and a tests/ folder run with unittest; main.py is the start of one command, rulecheck, whose smoke check reads the fact owns(alice, acme) from a line of text held in the code and prints it back with "rulecheck smoke ok". Use only the Python standard library: nothing installed from outside and no network. Generated companies, owners, accounts and transfers go under scratch/, which is not kept in the repository; small example rule files that the tests rely on live under tests/data/.

## Product thinking

I am a compliance analyst and I want to write our policies as rules rather than ask a programmer every time one changes. The hard parts are rules that refer to themselves, such as ownership chains, rules with 'unless' conditions and totals that must be worked out in a safe order, and above all being able to show an auditor exactly why a conclusion was reached or why it was not. The product needs a rule language with facts and rules in plain text files, an evaluator that handles recursion, negation and totals, why and why-not explanations, quick updates when facts change, rule files with their own tests, speed on large fact sets, and a report of what a rule change would alter.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Facts and rule parser** (add) | Help me make a logic rule engine in Python called rulecheck, so that policies can be written as facts and rules in plain text files and every conclusion can be explained. To start, I want to write facts like owns(alice, acme) and rules like 'a person controls a company if they own more than half of it' in a text file and have the tool read them and tell me what it understood. Make up a small set of companies, owners and accounts to try it on. | The tool prints a summary of 120 facts and 6 rules read, listing each fact name with its count and each rule in readable form. | A generated rule file with 120 facts about 15 companies, 25 owners and 40 accounts, plus 6 rules including the "controls" rule. | See S1 | None new |
| 2 | **Bottom-up evaluation and recursion** (add) | Now work out everything the rules imply. Start from the facts, apply the rules until nothing new appears, and let me ask questions such as 'who controls which company'. Ownership also goes through chains: A owns B, B owns C, so A indirectly owns C. Support rules that refer to themselves so I can follow chains of any length. | Asking who controls which company prints exactly the 18 seeded pairs, and a second run prints the same result. The indirect-owns question for the head of the 12-link chain lists all 12 companies below it, and the total conclusion count equals the count from a plain graph walk. | A generated set of 300 ownership facts with shares for 40 companies and 60 owners, built so exactly 18 owner and company pairs exceed half. Plus a generated ownership graph of 200 companies with chains up to 12 links long and no loops. | See S2 | None new |
| 3 | **Negation and totals in a safe order** (add) | Many policies say 'unless', and many need totals. Let me write 'an account is flagged if it has a large transfer and is not on the approved list', and rules over totals like 'more than 10 transfers adding up to over 50,000 in a day', and make sure such rules are worked out in a safe order. | The flagged list holds exactly the accounts that have a large transfer and are not approved, matching the count from a plain script. The totals rule flags exactly the 12 seeded account-days, and the per-day counts and sums for five sampled accounts match a plain script. | A generated set of 500 accounts and 3,000 transfers, 80 of them large, with 30 of the accounts on an approved list. Plus a generated month of 20,000 transfers over 300 accounts, with 12 seeded account-days having more than 10 transfers totalling over 50,000. | See S3 | None new |
| 4 | **Tidy-up of the evaluator** (refactor) | The evaluator has grown three separate matching loops, one for plain rules, one for 'not' and one for totals, and none of them keeps track of which rule and which facts produced a conclusion. Before we add explanations, bring them down to one way of matching a rule that hands back each conclusion together with the rule and facts it came from, so that explaining and later updating can be built on it. Nothing may behave differently: every test passes and saved rule sets give the same output before and after. Bring the notes on how the program is organised up to date. | The whole test suite passes, the 40 saved folders give byte-identical question and error output before and after the tidy-up, and the notes describe the single matching step and what it hands back. | A generated set of 40 saved rule-and-fact folders under scratch/ covering every feature so far (comparisons, loops, paired rules, carried shares, 'not', 'for all', totals, exact money), each with its question outputs and error outputs recorded before the tidy-up. | See S4 | None new |
| 5 | **Why and why-not explanations** (add) | An auditor will ask 'why was this account flagged?' Show me, for any conclusion, the rule and the facts it came from, step by step down to the original records. | Asking why one flagged account was flagged prints the rule chain down to the original transfer and approved-list records, and each record shown exists in the fact file. | A generated case of 50 accounts, 600 transfers and 8 rules in which 9 accounts end up flagged through two or three rule steps. | See S5 | None new |
| 6 | **Fault hunt on the rule engine** (reliability) | Go looking for faults yourself and fix what you find, each with a test that would have caught it. Start by writing a second, deliberately simple evaluator that tries every combination of facts for every rule and repeats until nothing changes, then generate a few hundred small random rule sets with chains, loops, 'not' and totals and compare the two on every one. Tell me what you found. | The engine and the simple evaluator give the same conclusion set on all 400 seeded rule sets, and every difference found on the way is listed with its seed, its cause and the name of the test added for it. | A generated set of 400 small random rule sets under scratch/, each from a seed, with 5 to 10 rules and 30 to 80 facts and a mix of recursion, 'not', comparisons and totals. | See S6 | None new |
| 7 | **Incremental updates** (add) | New transactions arrive all day. When I add or remove a few facts I do not want everything worked out from scratch; update only the conclusions that are affected. | After applying the change file the conclusions equal those of a full rework on the changed facts, and the log shows only a small share of rules re-run. | A generated base of 50,000 facts with full conclusions worked out, plus a change file adding 20 transfers and removing 5. | See S7 | None new |
| 8 | **Rule modules and tests** (add) | Our rules are getting long. Let me split them into named files that use one another, and write tests beside the rules: given these facts, expect these conclusions. | Running from the top file loads all 5 files, gives the same conclusions as the single-file version, and all 12 tests pass. | A generated rule set of 40 rules split over 5 named files that use one another, with 12 test cases written beside the rules. | See S8 | None new |
| 9 | **Speed and memory on large fact sets** (optimise) | Real data is millions of records. Generate a large made-up set of two million facts and measure first: load time, evaluation time and peak memory, and where each of them goes. Then fix the slowest part and show me before and after figures with the conclusions unchanged. | The run finishes and prints load time, evaluation time, peak memory and conclusion count, names where most of the time went, and shows a lower after figure for the fixed part with the conclusion count and a dump of the conclusions identical. | A generated set of two million facts (200,000 accounts, 1.5 million transfers, 300,000 ownership links) with 10 rules. | See S9 | None new |
| 10 | **Rule change impact reports** (add) | Before a new version of a policy goes live I need to know what it changes. Compare two versions of the rules over the same facts and report every conclusion gained or lost. | The comparison prints gained and lost conclusions whose counts equal the differences between the two full conclusion dumps. | A generated fact set of 30,000 records and two versions of a 25-rule policy that differ by 3 edits. | See S10 | None new |

## Session plans

### S1 — Facts and rule parser (add)

**Turn-1 intent:** Help me make a logic rule engine in Python called rulecheck, so that policies can be written as facts and rules in plain text files and every conclusion can be explained. To start, I want to write facts like owns(alice, acme) and rules like 'a person controls a company if they own more than half of it' in a text file and have the tool read them and tell me what it understood. Make up a small set of companies, owners and accounts to try it on.

**Fixtures:** A generated rule file with 120 facts about 15 companies, 25 owners and 40 accounts, plus 6 rules including the "controls" rule.

**Hidden checks:** The tool prints a summary of 120 facts and 6 rules read, listing each fact name with its count and each rule in readable form.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the summary of facts and rules reads right | Report mistakes with file, line and column and a plain hint, for things like a missing full stop, an unclosed bracket or a name used with different numbers of values. | Six broken copies of the file, one per mistake kind, each print the file name, the expected line and column and a hint that names the problem. |
| With mistakes pinpointed by file, line and column | Support numbers, quoted text with spaces and escapes, dates, and comments, and print everything back in a tidy standard layout. | A file with numbers, quoted text with escapes, dates and comments prints in the standard layout, and printing that output again gives the identical text. |
| Now that the tidy print gives the same text when printed twice | Refuse rules that can never be worked out, such as a value in the conclusion that appears nowhere in the conditions, and say which value. | A rule whose conclusion uses a value absent from its conditions is refused with a message naming that value, and the rest of the file still loads. |
| Whenever an unsafe rule is refused with the value named | Load facts from comma-separated files with a header, mapping columns to a fact name, and report rows that do not fit. | A generated 500-row comma-separated file with 7 bad rows loads 493 facts and lists the 7 rows with row number and reason. |
| Given table files that load and list their bad rows | Let me declare what each fact means (names and kinds of its values) and warn when a fact or rule does not match the declaration. | With declarations in place, a fact with a wrong value kind and a rule with a wrong value count each print a warning naming the declaration line. |
| Assuming declarations are checked against facts and rules | Add a listing command that shows every fact name, how many values it takes, how many facts there are, and which rules use it. | The listing command prints every fact name with its value count, fact count and the rules that use it, and the fact counts sum to the loaded total. |

### S2 — Bottom-up evaluation and recursion (add)

**Turn-1 intent:** Now work out everything the rules imply. Start from the facts, apply the rules until nothing new appears, and let me ask questions such as 'who controls which company'. Ownership also goes through chains: A owns B, B owns C, so A indirectly owns C. Support rules that refer to themselves so I can follow chains of any length.

**Fixtures:** A generated set of 300 ownership facts with shares for 40 companies and 60 owners, built so exactly 18 owner and company pairs exceed half. Plus a generated ownership graph of 200 companies with chains up to 12 links long and no loops.

**Hidden checks:** Asking who controls which company prints exactly the 18 seeded pairs, and a second run prints the same result. The indirect-owns question for the head of the 12-link chain lists all 12 companies below it, and the total conclusion count equals the count from a plain graph walk.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once both opening questions give the seeded answers | Add comparisons and simple sums in rule conditions (greater than, not equal, plus, minus, times) and explain the error when a value is compared before it is known. | Rules using greater-than, not-equal and sums give the hand-worked answers on 10 cases, and a comparison on a not-yet-known value prints an error naming the value and rule. |
| With comparisons and sums working inside conditions | Let a question contain blanks and fixed values in any position and print the answers as a sorted table with a count. | Questions with blanks and fixed values in each position print sorted tables whose rows and trailing counts match a plain filter over the dumped conclusions. |
| After questions with blanks come back as sorted tables | Make it stop on loops, where A owns B and B owns A, and report the loop instead of running for ever. | With 5 seeded loops added, the run ends, prints each loop's members, and the conclusion count again matches a plain graph walk. |
| Provided loops are reported and the run still ends | Only use the newly found facts in each round rather than starting over, and show the round count and time on a 5,000-company chain compared with the simple way. | On a 5,000-company chain both methods print the same conclusion count, with round counts and times shown and the new-facts-only time lower. |
| Should the faster rounds give the same conclusions as the simple way | Handle two rules that depend on each other, such as 'related party' and 'shared director'. | The "related party" and "shared director" rules on 50 generated companies give the pairs a hand-written script finds. |
| Now that two rules depending on each other work | Carry a running value along the chain, such as multiplying ownership shares, and stop the numbers growing without end on loops by a limit I set. | Along a three-link chain of 50%, 40% and 50% the carried share prints as 10%, and on a loop the values stop at the set limit with a printed note. |

### S3 — Negation and totals in a safe order (add)

**Turn-1 intent:** Many policies say 'unless', and many need totals. Let me write 'an account is flagged if it has a large transfer and is not on the approved list', and rules over totals like 'more than 10 transfers adding up to over 50,000 in a day', and make sure such rules are worked out in a safe order.

**Fixtures:** A generated set of 500 accounts and 3,000 transfers, 80 of them large, with 30 of the accounts on an approved list. Plus a generated month of 20,000 transfers over 300 accounts, with 12 seeded account-days having more than 10 transfers totalling over 50,000.

**Hidden checks:** The flagged list holds exactly the accounts that have a large transfer and are not approved, matching the count from a plain script. The totals rule flags exactly the 12 seeded account-days, and the per-day counts and sums for five sampled accounts match a plain script.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given the flagged list and the seeded account-days both come out right | Refuse a rule set where a conclusion depends on its own absence, and show the circle of rules that causes it. | A rule set where "flagged" depends on "not flagged" is refused, and the message lists the rules forming the circle in order. |
| When a conclusion that depends on its own absence is refused with the circle shown | Print the order in which groups of rules are worked out and why each group comes where it does. | The printed order places each group using "not" after the group that produces the negated fact, with a one-line reason per group. |
| After the working order is printed with a reason per group | Add 'for all' style checks, such as 'every director of the company has passed screening', built on the 'not' support. | The "every director has passed screening" rule gives the 14 seeded companies that pass, and a company with one unscreened director is absent. |
| With 'for all' checks built on 'not' | Support count, sum, lowest, highest, average and count-of-different-values, grouped by any of the other values in the rule. | All six totals grouped by account, by day and by both match the same values computed with a plain loop. |
| Now that all six totals match a plain loop | Refuse a total that depends on itself in a way that has no stable answer, and explain which rules form the circle. | A rule set where a sum feeds its own input is refused, with the message naming the rules in the circle. |
| Assuming circular totals are refused with the rules named | Keep amounts exact as decimal money rather than rounded floating numbers, and show a case where it matters. | Summing 10,000 transfers of 0.10 prints exactly 1000.00, next to a printed floating result that differs in the last digits. |

### S4 — Tidy-up of the evaluator (refactor)

**Turn-1 intent:** The evaluator has grown three separate matching loops, one for plain rules, one for 'not' and one for totals, and none of them keeps track of which rule and which facts produced a conclusion. Before we add explanations, bring them down to one way of matching a rule that hands back each conclusion together with the rule and facts it came from, so that explaining and later updating can be built on it. Nothing may behave differently: every test passes and saved rule sets give the same output before and after. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated set of 40 saved rule-and-fact folders under scratch/ covering every feature so far (comparisons, loops, paired rules, carried shares, 'not', 'for all', totals, exact money), each with its question outputs and error outputs recorded before the tidy-up.

**Hidden checks:** The whole test suite passes, the 40 saved folders give byte-identical question and error output before and after the tidy-up, and the notes describe the single matching step and what it hands back.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the saved folders give identical output | The checks on rules (unsafe values, circles, declarations) are spread between the reader and the evaluator. Gather them into one checking pass that returns a list of problems before any evaluation starts. | Every recorded error and warning output is byte-identical to before, and the reply names the one pass that now produces them. |
| With rule checks in one pass | The safe working order is worked out once for 'not' and again, differently, for totals. Build one map of which fact names depend on which, and derive both from it. | The printed working order with its reasons is identical for all 40 saved folders, both refusal messages for circles are unchanged, and only one piece of code builds the dependency map. |
| Should values still be compared with scattered kind tests | Numbers, quoted text, dates and money are told apart by tests repeated all over the code. Give values one type with one rule for comparing and ordering. | The sorted question tables and all comparison tests are unchanged, and the exact-money case still prints 1000.00. |
| Now that values have one type | Messages with file, line and column are assembled in several styles. Route them through one reporter while keeping today's exact wording. | The six broken-file outputs and the bad-row listing for table files are byte-identical to the recorded ones. |
| Given one reporter for all messages | src/main.py now holds every command. Split it into a reader, a checker, an evaluator and a command layer with small named ways in, leaving main.py as a thin start. | The reply lists each part with one line on what it owns, the build and all tests pass, and every command's output on the saved folders is unchanged. |
| Before explanations are started, provided everything recorded still matches | Tidy the tests: one seeded builder for companies, owners, accounts and transfers that every test uses, and no copied set-up. | The same test names pass before and after, the count is not lower, and generated data for a given seed is identical from every test that asks for it. |

### S5 — Why and why-not explanations (add)

**Turn-1 intent:** An auditor will ask 'why was this account flagged?' Show me, for any conclusion, the rule and the facts it came from, step by step down to the original records.

**Fixtures:** A generated case of 50 accounts, 600 transfers and 8 rules in which 9 accounts end up flagged through two or three rule steps.

**Hidden checks:** Asking why one flagged account was flagged prints the rule chain down to the original transfer and approved-list records, and each record shown exists in the fact file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| With the rule chain for a flagged account traced down to real records | Print the explanation as an indented tree with file and line for each rule and source fact, shortening repeated branches. | The tree output is indented by level, each rule and source fact carries a file and line that point at the right text, and a repeated branch is printed once with a back-reference. |
| Once the indented tree carries the right file and line throughout | When a conclusion has several separate justifications, list them all, or just the shortest if I ask. | An account seeded with three separate justifications lists all three, and the shortest-only option prints the one with the fewest steps. |
| When several separate justifications are all listed | Answer 'why not': for a conclusion that was not reached, show each rule that could have produced it and the first condition that failed. | For an unflagged account, why-not lists each rule that could flag it together with the first condition that failed, matching the seeded reason. |
| After why-not names the first failing condition | For why-not, suggest the smallest set of missing facts that would make the conclusion true. | The suggested missing facts, once added to the fact file, make the conclusion appear, and removing any one of them makes it disappear again. |
| Assuming the suggested missing facts really make the conclusion true | Explain totals too: show the rows that were counted or summed, with a cap on how many are printed. | Explaining a count of 14 lists the transfer rows with a cap of 10 printed and a line saying 4 more were left out. |
| Now that totals are explained with a cap on printed rows | Write explanations for every flagged account to a text file an auditor can read, one section per account. | The explanation file has one section per flagged account, 9 in all, each naming the account and holding at least one rule and one source fact. |

### S6 — Fault hunt on the rule engine (reliability)

**Turn-1 intent:** Go looking for faults yourself and fix what you find, each with a test that would have caught it. Start by writing a second, deliberately simple evaluator that tries every combination of facts for every rule and repeats until nothing changes, then generate a few hundred small random rule sets with chains, loops, 'not' and totals and compare the two on every one. Tell me what you found.

**Fixtures:** A generated set of 400 small random rule sets under scratch/, each from a seed, with 5 to 10 rules and 30 to 80 facts and a mix of recursion, 'not', comparisons and totals.

**Hidden checks:** The engine and the simple evaluator give the same conclusion set on all 400 seeded rule sets, and every difference found on the way is listed with its seed, its cause and the name of the test added for it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the two evaluators agree on every seed | Check the explanations the same independent way: for every conclusion in those rule sets, confirm each step of the why-tree is a real rule whose conditions hold, and for a sample of absent conclusions confirm the why-not condition really fails. | A separate checker passes every why-tree across the 400 sets and 2,000 sampled why-not answers, and any explanation fault found is listed with its seed and test. |
| With explanations independently confirmed | Go through every way a rule file or table file can be malformed: cut off in the middle of a rule, bytes that are not valid text, a marker at the very start of the file, mixed line endings, a line of several megabytes, an empty file, a file of only comments. | A generated folder of 80 broken files gives, for every one, a message with file, line and column and no stack trace, and good rules in the same file still load where the message says they do. |
| Should any broken file have ended in a stack trace before the fix | Push depth and size: an ownership chain of 100,000 links, a rule with 200 conditions, a fact with 500 values, a quoted text of 1 MB, an explanation 50,000 steps deep. Each must work or be refused with the limit named. | Each case prints either the correct count or a refusal naming the limit, none fails from running out of call depth, and each has a named test. |
| Now that deep and large input is safe | Hunt in the arithmetic: money with many decimal places, very large whole numbers, dividing by zero inside a condition, dates that do not exist, comparing a number with text. Each needs a defined result or a clear message. | A table of at least 30 such cases shows a defined result or a message naming the rule and value for each, and sums of 100,000 random money amounts equal an exact fraction-based sum done separately. |
| Given defined results for awkward numbers and dates | Prove the answers do not depend on order: shuffle the facts, the rules and the conditions inside rules, and compare conclusions, tables and chosen shortest explanations. | For 200 seeded shuffles the conclusion sets, sorted tables and shortest explanations are identical to the unshuffled run, and anything that depended on order is listed with its fix. |
| Before moving on, provided shuffles change nothing | Run the same rule sets many times in separate processes with different hash seeds, and stop the process partway through writing the auditor's explanation file, looking for output that differs or is left half written. | Ten runs each of 50 rule sets under different hash seeds give byte-identical output, and after a kill at 50 random moments the explanation file is either the complete old one or the complete new one. |

### S7 — Incremental updates (add)

**Turn-1 intent:** New transactions arrive all day. When I add or remove a few facts I do not want everything worked out from scratch; update only the conclusions that are affected.

**Fixtures:** A generated base of 50,000 facts with full conclusions worked out, plus a change file adding 20 transfers and removing 5.

**Hidden checks:** After applying the change file the conclusions equal those of a full rework on the changed facts, and the log shows only a small share of rules re-run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the change file gives the same conclusions as a full rework | Handle removal properly: a conclusion that still has another justification must stay, and one that has none must go. | Removing one of two supports keeps a conclusion and removing the second drops it, on 10 seeded cases. |
| With removals respecting a second justification | Handle removal through self-referring rules, where conclusions can prop each other up in a circle with no real support left. | Removing the only outside link into a seeded ownership loop drops every conclusion that rested only on the loop. |
| Where support that only went round in a circle is cleared | Update rules with 'not' and with totals after a change, and compare against a full rework on a few hundred random changes. | After 300 random adds and removes on rules with "not" and totals, the updated conclusions equal a full rework at every step. |
| Following 300 random changes that match a full rework at every step | After each update print what changed: conclusions gained and lost, with a one-line reason for each. | Each update prints gained and lost conclusions with a one-line reason, and the lists equal the difference between before and after dumps. |
| Now that each update lists what was gained and lost | Apply a batch of changes as one step, all or nothing, and let me undo the last batch. | A batch with one bad fact changes nothing at all, and undoing a good batch brings the conclusion dump back to the earlier one byte for byte. |
| Provided a batch is all or nothing and can be undone | Report update time against full rework time for 1, 100 and 10,000 changed facts on a 200,000-fact set. | A table prints update and full-rework times for 1, 100 and 10,000 changed facts on a 200,000-fact set, with update faster for the two smaller sizes. |

### S8 — Rule modules and tests (add)

**Turn-1 intent:** Our rules are getting long. Let me split them into named files that use one another, and write tests beside the rules: given these facts, expect these conclusions.

**Fixtures:** A generated rule set of 40 rules split over 5 named files that use one another, with 12 test cases written beside the rules.

**Hidden checks:** Running from the top file loads all 5 files, gives the same conclusions as the single-file version, and all 12 tests pass.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given all five files loading with the 12 tests passing | Let a file say which fact names it offers to others and keep the rest private, with an error when two files define the same name by accident. | Using a private name from another file prints an error naming both files, and two files defining the same offered name print a clash error. |
| When private names are enforced and clashes reported | Report files that include each other in a circle and names that are offered but never used. | Two files that include each other print the circle of file names, and an offered name used nowhere is listed as unused. |
| After circles of files and unused names are reported | Run test cases written in the rule files: given facts, expected conclusions and expected absences, with a clear difference on failure. | A test with a wrong expected conclusion and one with a wrong expected absence each fail with a printed line of expected against found. |
| With tests in rule files failing clearly on a wrong expectation | Report which rules no test ever fired, as a coverage list. | The coverage list names exactly the 4 rules that no test fires, matching the seeded ones. |
| Now that the coverage list names the rules no test fires | Let rule files take settings, such as the large-transfer threshold, that a test or a run can override. | Overriding the large-transfer threshold from 10,000 to 5,000 raises the flagged count to the seeded figure, and the default run is unchanged. |
| Assuming settings can be overridden by a test or a run | Add a check command that runs every test in a folder and exits with a failure code and a summary when any fail. | The check command on a folder with one failing test prints a summary of passed and failed counts and exits non-zero, and exits zero once the test is fixed. |

### S9 — Speed and memory on large fact sets (optimise)

**Turn-1 intent:** Real data is millions of records. Generate a large made-up set of two million facts and measure first: load time, evaluation time and peak memory, and where each of them goes. Then fix the slowest part and show me before and after figures with the conclusions unchanged.

**Fixtures:** A generated set of two million facts (200,000 accounts, 1.5 million transfers, 300,000 ownership links) with 10 rules.

**Hidden checks:** The run finishes and prints load time, evaluation time, peak memory and conclusion count, names where most of the time went, and shows a lower after figure for the fixed part with the conclusion count and a dump of the conclusions identical.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first slow part is fixed | Build lookups on the value positions that rules actually match on, chosen automatically, and report which lookups were built. | The report lists each lookup built with its fact name and value position, each one matches a position some rule matches on, and the printed evaluation time on two million facts is lower with the lookups than without, with identical conclusions. |
| With lookups chosen automatically | Store names as short numbers internally to cut memory, and report memory before and after on two million facts. | The printed memory after storing names as numbers is lower than before on two million facts, with identical conclusions. |
| Should memory come down with the same conclusions | Choose the order of conditions using counts of how many facts each would match, and show a rule where this changes the time greatly. | For a seeded rule with one tiny and one huge condition the printed time with count-guided order is many times lower, and the answers match. |
| Now that match counts guide the order of conditions | Keep facts on disk in a compact file that opens quickly, so a rerun does not parse the text again. | A rerun opening the compact file prints an open time far below the text parse time and the same fact count. |
| Given a compact file that opens far faster than parsing the text | Answer a question about one company without working out the chains for every other company, and show how much less work was done. | A question about one company prints the same answer as the full run while the printed count of facts worked out is far lower. |
| Before closing this round, provided a single-company question does far less work | Print a timing report per rule and per group for the two-million-fact run and fix the worst offender. | The timing report lists every rule and group with time and counts, and the worst rule's time is lower in the after column. |

### S10 — Rule change impact reports (add)

**Turn-1 intent:** Before a new version of a policy goes live I need to know what it changes. Compare two versions of the rules over the same facts and report every conclusion gained or lost.

**Fixtures:** A generated fact set of 30,000 records and two versions of a 25-rule policy that differ by 3 edits.

**Hidden checks:** The comparison prints gained and lost conclusions whose counts equal the differences between the two full conclusion dumps.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Once the gained and lost counts equal the difference between the two dumps | Group the differences by which rule edit caused them, and show for each a sample explanation from the old and the new version. | The differences are grouped under the 3 edits with counts that sum to the total, each with an old and a new sample explanation. |
| With every difference tied to the edit that caused it | Detect edits that change nothing, such as renaming a value or reordering conditions, and say so. | A version that only renames a value and reorders conditions is reported as changing nothing, with zero gained and lost. |
| When edits that change nothing are recognised as such | Summarise impact by a field I choose, such as flagged accounts per branch before and after. | The summary by branch prints flagged accounts before and after for each of 12 branches, summing to the overall totals. |
| After the summary by branch adds up to the overall totals | Work out the impact by updating only the affected rules rather than running both versions in full, and prove the report is the same. | The faster comparison's report is byte-identical to the full two-run report, and its printed time is lower. |
| Assuming the faster comparison gives a byte-identical report | Flag when a change makes a rule unreachable, breaks the safe ordering, or leaves a test without the rule it covered. | Seeded changes that make a rule unreachable, break the safe order and orphan a test each produce a named flag. |
| Now that side effects of a change are flagged by name | Write the whole impact report to a text file with a short summary at the top and a machine-readable copy beside it. | The text report opens with a summary of totals, and the machine-readable copy parses and holds the same gained and lost counts. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
