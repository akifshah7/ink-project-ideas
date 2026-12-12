# access-policy-engine — Access policy engine

## Persona

Security administrator who tests each change on a realistic made-up company directory and reports what the commands printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: Start with a Cargo binary with src/main.rs that prints the project name and a local smoke check. Use only the Rust standard library, no outside crates.

## Product thinking

I am a security administrator and I need a tool that decides who may do what to which resource from policies I write as text. The difficulty is that rules interact: denies override allows, roles inherit from roles, groups nest, and conditions depend on attributes like department, time of day and resource owner, so a small edit can silently open or close access. I must be able to ask why a decision came out the way it did and test changes before they go live, against a directory of tens of thousands of people. The product needs a policy language, an evaluator, roles and groups, attribute conditions, explanations, policy tests, conflict detection, what-if comparison, large-directory speed, and audit and review reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Policy language and parser** (add) | I want to write policies as text: each rule says allow or deny, who, which action and which resource. Read a policy file, check it and print it back tidily. Write a sample policy set for a made-up company with documents, projects and payroll records. | The file is read without errors, the count of rules printed is 60, and printing it tidily and reading the result again gives the identical tidy text. | A generated policy file of 60 rules for a made-up company covering documents, projects and payroll records, plus a generated 20,000-rule file for timing. | See S1 | None new |
| 2 | **Allow and deny evaluation** (add) | Now answer questions: can this person do this action on this resource? Deny wins over allow, and anything not allowed is denied. Take questions from the command line and from a file of many questions. | All 500 answers match the expected file, a question covered by both an allow and a deny rule is denied, and a question no rule covers is denied. | The 60-rule sample policy set, 30 made-up people, and a generated file of 500 questions with the expected answer for each. | See S2 | None new |
| 3 | **Roles and groups** (add) | People belong to groups and hold roles, and rules should be able to name a role or group instead of a person. Read a directory file of people, groups and role grants. Generate a made-up directory of 2,000 people. | The directory loads and prints counts of 2,000 people, 80 groups and 25 roles, and a rule naming a group allows a member of it and denies a non-member. | A generated directory of 2,000 made-up people, 80 groups and 25 roles with 3,500 role grants, plus 6 planted people who have left. | See S3 | None new |
| 4 | **Attribute conditions** (add) | Rules need conditions on attributes: the person's department and clearance, the resource's owner and classification, and the request's time and location label. Add a when clause to rules. | A rule with a when clause requiring clearance at or above the resource's classification allows the people who meet it and denies the others, and all 400 expected answers match. | A generated attribute file giving 200 people a department and clearance and 300 resources an owner and classification, a calendar file with 8 holidays, and 400 questions with times, location labels and expected answers. | See S4 | None new |
| 5 | **Decision explanations** (add) | When I ask a question I want to know why: which rules matched, which did not and for what reason, and which one decided. | For each of the 50 questions the explanation lists the rules that matched, the rules that did not with a reason for each, and names one deciding rule that agrees with the answer. | The sample policy set with the 2,000-person directory and attributes, 50 generated questions chosen to hit allow, deny and no-rule cases, and a 20,000-question file for timing. | See S5 | None new |
| 6 | **Policy tests** (add) | I want to write tests next to my policies: this person doing this to that should be allowed, or denied, and optionally by which rule. Run them all and print pass or fail. | Running the tests prints 114 passes and 6 failures, each line naming its test. | The sample policy set and a generated test file of 120 tests beside it, 6 of them written to fail, plus a small test-only directory of 8 people. | See S6 | None new |
| 7 | **Conflict and shadowed-rule detection** (add) | Find problems in a policy set without my asking questions: rules that can never have any effect because another rule always decides first, and pairs of allow and deny rules that overlap. | The analysis lists the 12 rules that never have effect, each with the rule that always decides first, and the 15 overlapping pairs. | A generated policy set of 200 rules with 12 planted rules that can never have effect and 15 planted overlapping allow and deny pairs, plus a 5,000-rule set for timing. | See S7 | None new |
| 8 | **What-if comparison of two policy sets** (add) | Before I roll out a change, compare the current policy set with the proposed one and tell me whose access changes: who gains what and who loses what. | The comparison prints who gains and who loses which access, and each printed line is confirmed by asking that question against both sets. | The current 200-rule policy set, a proposed set with 9 edited rules, the 2,000-person directory, and a generated file of 100,000 past requests. | See S8 | None new |
| 9 | **Large directory performance** (add) | Make this fast for a big organisation: generate a directory of 50,000 people, 3,000 nested groups and 5,000 rules, and measure questions answered per second. | The run prints the load time and the number of questions answered per second over the 100,000-question file. | A generated directory of 50,000 people and 3,000 nested groups, a policy set of 5,000 rules, and a file of 100,000 random questions. | See S9 | None new |
| 10 | **Audit and review reports** (add) | Log every decision to a file with who, what, the answer and the deciding rule, and give me reports from that log: denials per person, most used rules and rules never used. | Each logged line holds who, what, the answer and the deciding rule, and the reports' denials per person and uses per rule match counts taken with a plain line count, with the 30 planted rules listed as never used. | A generated decision log of 200,000 lines over 120 days from 2,000 people, with 30 planted never-used rules, 5 planted denial bursts and a generated 2,000,000-line log for timing. | See S10 | None new |

## Session plans

### S1 — Policy language and parser (add)

**Turn-1 intent:** I want to write policies as text: each rule says allow or deny, who, which action and which resource. Read a policy file, check it and print it back tidily. Write a sample policy set for a made-up company with documents, projects and payroll records.

**Fixtures:** A generated policy file of 60 rules for a made-up company covering documents, projects and payroll records, plus a generated 20,000-rule file for timing.

**Hidden checks:** The file is read without errors, the count of rules printed is 60, and printing it tidily and reading the result again gives the identical tidy text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report every mistake in a file in one go, with line, column, a pointer under the problem and a suggestion for misspelled keywords. | A generated file with 5 planted mistakes prints all 5 in one run, each with line, column and a pointer under the problem, and the misspelled keyword gets a suggested correction. |
| If resource names only match exactly | Add resource paths with wildcards, such as all documents under a project, with clear rules for which pattern is the more specific. | A wildcard rule for all documents under one project matches 10 test paths inside it and none of 10 outside, and a test table of pattern pairs gives the expected more-specific pattern. |
| Once patterns work | Add named sets of actions and of resources that rules can refer to, with a check for names that are undefined or never used. | Rules using a named action set and a named resource set read correctly, and the check reports one planted undefined name and one planted unused name. |
| Once sets work | Let a policy set be split over several files that include each other, catching include loops and the same rule name defined twice. | A policy set split over 4 files reads to the same 60 rules, an include loop is reported with the file names in the loop, and a rule name defined twice is reported with both places. |
| Once includes work | Add comments, rule names, descriptions, and an owner and expiry date on each rule, all kept when the file is printed back. | After reading and printing back, every comment, rule name, description, owner and expiry date in the file is still present, checked by comparing with the tidy original. |
| If reading a 20,000-rule file is slow | Make reading quick and report the timings. | The timing report shows reading time for the 20,000-rule file before and after, with the after time lower and the same rule count. |

### S2 — Allow and deny evaluation (add)

**Turn-1 intent:** Now answer questions: can this person do this action on this resource? Deny wins over allow, and anything not allowed is denied. Take questions from the command line and from a file of many questions.

**Fixtures:** The 60-rule sample policy set, 30 made-up people, and a generated file of 500 questions with the expected answer for each.

**Hidden checks:** All 500 answers match the expected file, a question covered by both an allow and a deny rule is denied, and a question no rule covers is denied.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me choose how rules combine per policy set (deny wins, allow wins, first match, or most specific wins) and show how each changes the same answers. | A table for 20 chosen questions prints the answer under deny wins, allow wins, first match and most specific wins, matching hand-worked answers. |
| If the answer depends on the order of rules in the file | Make the result independent of order unless first match was chosen, and say which rule decided. | With the rules of the file shuffled 20 times the 500 answers stay the same under every way of combining except first match, and each answer names the deciding rule. |
| Once combining choices work | Add a third outcome, does not apply, and policy sets nested inside policy sets, each with its own way of combining. | A question outside a nested set's scope returns does not apply from that set, and the outer set's combined answer matches the hand-worked result for 15 nested cases. |
| Once nesting works | Let an allow carry requirements, such as record this or needs a second approval, that come back with the answer. | An allow from a rule with requirements returns those requirements with the answer, and a denied question returns none. |
| Once requirements come back | Answer list questions: everything this person may do to this resource, and every resource of a kind this person may read. | The list of everything one person may do to one resource, and of every document one person may read, equals the set found by asking each question singly. |
| If a malformed question gives a silent deny | Reject questions with unknown people, unknown actions or badly formed resources with a message, and keep denied apart from could not decide. | Questions with an unknown person, an unknown action and a badly formed resource path each return an error message and a could-not-decide result that is counted apart from denials. |

### S3 — Roles and groups (add)

**Turn-1 intent:** People belong to groups and hold roles, and rules should be able to name a role or group instead of a person. Read a directory file of people, groups and role grants. Generate a made-up directory of 2,000 people.

**Fixtures:** A generated directory of 2,000 made-up people, 80 groups and 25 roles with 3,500 role grants, plus 6 planted people who have left.

**Hidden checks:** The directory loads and prints counts of 2,000 people, 80 groups and 25 roles, and a rule naming a group allows a member of it and denies a non-member.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let roles inherit from other roles and groups contain groups, and show a person's effective roles with the path that gave each one. | For a person in a group inside a group that holds a role inheriting another, the effective roles listing shows both roles with the full path that gave each. |
| If a loop in group membership hangs the tool | Detect loops in groups and in role inheritance and print the loop. | A directory with a planted 3-group loop and a planted 2-role inheritance loop finishes at once and prints the names in each loop. |
| Once inheritance works | Add roles granted on part of the resource tree, such as editor on one project and its sub-folders only. | A person granted editor on one project is allowed to edit a document in its sub-folder and denied the same action in another project. |
| Once scoped roles work | Add rules that two roles may not be held by the same person, such as payment requester and payment approver, checked directly and through inheritance, listing who breaks them. | With requester and approver set as roles that may not be held together, the listing names the 4 planted people who hold both, 2 directly and 2 through inheritance. |
| Once those rules are checked | Add grants with start and end dates and temporary hand-over of a role from one person to another, evaluated as of a given date. | A grant running from the 1st to the 15th answers allow as of the 10th and deny as of the 20th, and a hand-over gives the role to the stand-in and removes it from the giver for its dates only. |
| Once dated grants work | Check a directory file thoroughly: unknown names, duplicate ids and grants to people who have left, with line numbers. | The directory check on a file with 3 unknown names, 2 duplicate ids and grants to the 6 people who have left reports all 11 problems with line numbers. |

### S4 — Attribute conditions (add)

**Turn-1 intent:** Rules need conditions on attributes: the person's department and clearance, the resource's owner and classification, and the request's time and location label. Add a when clause to rules.

**Fixtures:** A generated attribute file giving 200 people a department and clearance and 300 resources an owner and classification, a calendar file with 8 holidays, and 400 questions with times, location labels and expected answers.

**Hidden checks:** A rule with a when clause requiring clearance at or above the resource's classification allows the people who meet it and denies the others, and all 400 expected answers match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Give condition values types (number, text, date, time, list, yes or no) and catch type mistakes when the policy is read, not when a question is asked. | A policy comparing a number attribute with text and a date with a yes-or-no value is rejected on reading with the rule and line named, before any question is asked. |
| If a missing attribute makes a deny rule quietly not apply | Define what a missing attribute means, make the default the safe one, and mention it in the answer. | A question about a person with no clearance attribute is denied by the deny rule that tests it, and the answer text says the attribute was missing and treated the safe way. |
| Once types work | Add conditions that relate person and resource: the person is the owner, is in the owning department, or manages the owner through a chain of managers. | Tests show allow for the owner, for a person in the owning department, and for a manager three levels above the owner, and deny for an unrelated person. |
| Once relations work | Add time conditions: office hours using the person's own offset from the reference time, weekdays, date ranges, and holidays from a calendar file. | A question at 09:30 reference time is inside office hours for a person with a zero offset and outside for one eight hours behind, and a question on a calendar holiday is denied. |
| Once time conditions work | Add list and text operations: any of, all of, contains, starts with, simple pattern match and counting. | A table of 30 conditions using any of, all of, contains, starts with, pattern match and counting gives the expected true or false for each. |
| Once those operations work | Let me define a named condition once and reuse it in many rules, with detection of conditions that refer to each other in a loop. | Ten rules using one named condition give the same answers as the same rules with the condition written out, and two named conditions referring to each other are rejected with both names. |

### S5 — Decision explanations (add)

**Turn-1 intent:** When I ask a question I want to know why: which rules matched, which did not and for what reason, and which one decided.

**Fixtures:** The sample policy set with the 2,000-person directory and attributes, 50 generated questions chosen to hit allow, deny and no-rule cases, and a 20,000-question file for timing.

**Hidden checks:** For each of the 50 questions the explanation lists the rules that matched, the rules that did not with a reason for each, and names one deciding rule that agrees with the answer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For a denial, tell me the smallest changes that would have allowed it: which attribute, role or rule stood in the way. | For a denied question the listed smallest change, when applied to a copy of the data, turns the answer into allow. |
| If the explanation only says that a role matched | Show the full chain from person to group to role to inherited role to rule, and each condition with the actual values compared. | The explanation prints the chain from person to group to role to inherited role to rule, and each condition with the two actual values compared. |
| Once chains print | Offer a short one-paragraph form for ordinary staff, a full form for administrators, and a structured form written to a file. | The short form is one paragraph, the full form holds every rule considered, and the structured file parses and holds the same deciding rule as the other two. |
| Once the three forms exist | Answer the reverse question: who can do this action on this resource, and through which rule for each person. | The who-can list for one action on one resource equals the set of people for whom the single question answers allow, with a rule named for each. |
| Once the reverse question works | Explain why two similar people get different answers by lining up their evaluations and showing the first difference. | For two people differing only in department, the side-by-side output marks the department condition as the first difference. |
| If explanations slow down bulk questions | Only build explanations when asked, and report timings with and without. | The timing table shows the 20,000-question run with and without explanations, with the run without them faster and the answers identical. |

### S6 — Policy tests (add)

**Turn-1 intent:** I want to write tests next to my policies: this person doing this to that should be allowed, or denied, and optionally by which rule. Run them all and print pass or fail.

**Fixtures:** The sample policy set and a generated test file of 120 tests beside it, 6 of them written to fail, plus a small test-only directory of 8 people.

**Hidden checks:** Running the tests prints 114 passes and 6 failures, each line naming its test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For a failed test print the expected answer, the actual answer and the explanation, and end with a failure exit code. | Each of the 6 failed tests prints the expected answer, the actual answer and the explanation, and the command ends with a non-zero exit code. |
| Once failures print well | Let tests set up their own small directory, attributes and a pretend date and time, so they do not depend on the big directory. | Tests that set up their own 8-person directory, attributes and a pretend date give the same results when the big directory file is moved away. |
| If tests repeat the same setup many times | Add table-style tests: a grid of people by actions by resources with the expected outcome in each cell. | A grid of 5 people by 4 actions by 3 resources runs as 60 tests, and a wrong cell is reported with its row and column names. |
| Once tables work | Report coverage: rules that never decided any test, conditions that were never true or never false, and actions never tested. | The coverage report lists the 7 rules that never decided a test, the conditions that were never true or never false, and the 2 actions never tested. |
| Once coverage prints | Suggest missing tests: for each uncovered rule, propose a question that would exercise it. | For each of the 7 uncovered rules a question is proposed, and running each proposed question shows that rule as the deciding one. |
| Once suggestions work | Add statements that must always hold, such as nobody outside finance can ever read payroll, checked by searching people and attribute combinations for a counterexample. | The statement that nobody outside finance can read payroll holds on the sample set, and after one planted rule is added the check prints a counterexample person and attributes. |

### S7 — Conflict and shadowed-rule detection (add)

**Turn-1 intent:** Find problems in a policy set without my asking questions: rules that can never have any effect because another rule always decides first, and pairs of allow and deny rules that overlap.

**Fixtures:** A generated policy set of 200 rules with 12 planted rules that can never have effect and 15 planted overlapping allow and deny pairs, plus a 5,000-rule set for timing.

**Hidden checks:** The analysis lists the 12 rules that never have effect, each with the rule that always decides first, and the 15 overlapping pairs.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | For each finding give a concrete example request that shows it. | Each finding comes with an example request, and asking that request shows the named rules matching as the finding says. |
| If findings include rules whose conditions cannot both hold | Reason about the conditions, including ranges of numbers, dates and lists, so only rules that truly overlap are reported. | Five planted pairs whose conditions cannot both hold, such as amount under 100 and amount over 500, are no longer reported, while the 15 true overlaps still are. |
| Once conditions are taken into account | Find duplicate rules, rules made unnecessary by others and rules that could be merged, and print a suggested simpler set that gives the same answers. | The report names the 6 planted duplicates and the rules that could be merged, and prints a simpler set with fewer rules. |
| Once a simpler set is suggested | Prove the simpler set gives the same answers by comparing over a systematic set of requests, and report any difference. | The comparison over a systematic set of requests prints the number of requests tried and zero differences, and prints the differing request when one rule of the simpler set is changed by hand. |
| Once the comparison passes | Report expired rules, rules naming roles, groups or attributes that do not exist in the directory, and roles nobody holds. | The report lists the 4 expired rules, the 3 rules naming roles or groups missing from the directory and the 2 roles nobody holds. |
| If analysing 5,000 rules is slow | Make the analysis quick and report the timings. | The timing report shows analysis time for 5,000 rules before and after, with the after time lower and the same findings. |

### S8 — What-if comparison of two policy sets (add)

**Turn-1 intent:** Before I roll out a change, compare the current policy set with the proposed one and tell me whose access changes: who gains what and who loses what.

**Fixtures:** The current 200-rule policy set, a proposed set with 9 edited rules, the 2,000-person directory, and a generated file of 100,000 past requests.

**Hidden checks:** The comparison prints who gains and who loses which access, and each printed line is confirmed by asking that question against both sets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Summarise the changes by role, department and kind of resource with counts and examples, rather than only thousands of single lines. | The summary prints counts by role, department and kind of resource that add up to the total number of single changes, with examples in each group. |
| If the comparison only covers people in the directory today | Also find differences for combinations of attributes that nobody has yet, with a made-up example for each. | The comparison also prints differences for attribute combinations nobody holds today, each with a made-up example that gives different answers under the two sets. |
| Once summaries work | Trace each change in access back to the rule edits that caused it. | Each change in access names the edited rule behind it, and putting back that one edit removes that change from the output. |
| Once causes are shown | Compare directory changes too: what happens to access if this person moves department or this group is deleted. | Moving one person to another department and deleting one group each print the access gained and lost, matching answers taken before and after on a changed copy of the directory. |
| Once directory changes compare | Replay a generated file of 100,000 past requests against the proposed set and report the requests whose answer would flip. | The replay of 100,000 past requests prints the number whose answer flips, and a sample of 20 flipped requests is confirmed by asking them against both sets. |
| Once replay works | Let me state the intended change, such as contractors lose write access to finance and nothing else, and check the difference matches exactly, flagging surprises. | With the stated intent that contractors lose write access to finance and nothing else, the check reports a match for a proposed set that does only that and flags the 2 planted extra changes in another. |

### S9 — Large directory performance (add)

**Turn-1 intent:** Make this fast for a big organisation: generate a directory of 50,000 people, 3,000 nested groups and 5,000 rules, and measure questions answered per second.

**Fixtures:** A generated directory of 50,000 people and 3,000 nested groups, a policy set of 5,000 rules, and a file of 100,000 random questions.

**Hidden checks:** The run prints the load time and the number of questions answered per second over the 100,000-question file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Prepare an index of rules by action and resource pattern so each question looks at few rules, and report before and after. | The report prints questions per second and average rules looked at per question before and after the index, with the rate higher and the rule count lower. |
| If any answer changed after the speed-up | Add a check that runs both the simple and the fast evaluator over 100,000 random questions and reports any mismatch. | The check over 100,000 random questions reports zero mismatches between the simple and fast evaluators, and reports the planted one when a fault is put into the fast path in a test. |
| Once fast and simple agree | Work out effective roles and group membership ahead of time, and update them correctly when one grant or membership changes without rebuilding everything. | After one grant and one membership are changed, the update log shows only the affected people recalculated, and the answers equal those from a full rebuild. |
| Once single changes update quickly | Save the prepared form to a file that loads quickly and is refused with a clear message if the policy or directory changed since. | The prepared file loads faster than preparing from scratch, as printed, and it is refused with a clear message after one byte of the policy or the directory is changed. |
| Once the prepared file reopens | Use several processor cores for bulk questions, with identical answers in the same order. | Bulk answers written with 1, 2, 4 and 8 cores are byte for byte the same file, and the timing table has a row for each. |
| If memory use is high at this size | Report memory used per part and cut the largest. | The report prints memory used per part before and after, and the largest part is smaller afterwards. |

### S10 — Audit and review reports (add)

**Turn-1 intent:** Log every decision to a file with who, what, the answer and the deciding rule, and give me reports from that log: denials per person, most used rules and rules never used.

**Fixtures:** A generated decision log of 200,000 lines over 120 days from 2,000 people, with 30 planted never-used rules, 5 planted denial bursts and a generated 2,000,000-line log for timing.

**Hidden checks:** Each logged line holds who, what, the answer and the deciding rule, and the reports' denials per person and uses per rule match counts taken with a plain line count, with the 30 planted rules listed as never used.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Produce an access review per manager: each of their people with roles held, how each was granted and when it was last used, ready for sign-off. | The review for one manager lists each of their people from the directory with roles held, how each was granted and the last-used date taken from the log. |
| If the log can be altered without anyone noticing | Chain the log records so that a verify command detects tampering or missing entries. | After one log line is edited and one removed by hand, the verify command reports both with line positions, and reports clean on an untouched log. |
| Once reviews print | Find excess access: roles and rules granting things the person never used in the last 90 days, with a suggested trimmed set. | The excess access listing names the roles with no use in the last 90 days of the log, and the trimmed set still allows every request those people actually made. |
| Once excess access is listed | Find unusual behaviour: bursts of denials, access at odd hours, and first use of a sensitive resource. | The listing reports the 5 planted bursts of denials, the planted requests at odd hours and the first use of a sensitive resource, each with person and time. |
| Once unusual behaviour is listed | Record reviewer decisions (keep or remove, with a comment), turn the removals into a proposed directory change, and show the what-if difference before applying it. | After 10 remove decisions are recorded with comments, the proposed directory change drops exactly those 10 grants and the what-if difference is printed before anything is applied. |
| If reports over a 2,000,000-line log are slow | Make them quick, split the log by month, and report the timings. | The timing table shows report times over the 2,000,000-line log before and after, the log folder holds one file per month, and the report totals are unchanged. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
