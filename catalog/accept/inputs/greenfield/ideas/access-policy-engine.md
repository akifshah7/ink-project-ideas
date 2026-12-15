# access-policy-engine — Access policy engine

## Persona

Security administrator who asks for each change to be tried on a realistic made-up company directory and judges it by what the commands are reported to have printed.

## Stack

- Language: Rust
- Build: cargo build --offline
- Test: cargo test --offline
- Marker: Cargo.toml
- Starter: The folder starts as a Cargo binary with src/main.rs that builds a command called `maydo`. Its first smoke check, `maydo status`, prints the name, a version number and the line `rules: 0, people: 0, answer when no rule applies: deny`. Use only the Rust standard library, with no outside crates and no network access at any point. The sample policy set and the policy tests written along the way are kept in `policies/`; generated directories, question files and decision logs go in `scratch/`, which is not kept in the repository.

## Product thinking

I am a security administrator and I need a tool that decides who may do what to which resource from policies I write as text. The difficulty is that rules interact: denies override allows, roles inherit from roles, groups nest, and conditions depend on attributes like department, time of day and resource owner, so a small edit can silently open or close access. I must be able to ask why a decision came out the way it did and test changes before they go live, against a directory of tens of thousands of people. The product needs a policy language, an evaluator, roles and groups, attribute conditions, explanations, policy tests, conflict detection, what-if comparison, large-directory speed, and audit and review reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Policy language and parser** (add) | This project is an access policy engine in Rust called maydo that decides who may do what to which resource from policies written as text. To begin, I want to write policies as text: each rule says allow or deny, who, which action and which resource. Read a policy file, check it and print it back tidily. Write a sample policy set for a made-up company with documents, projects and payroll records. | The file is read without errors, the count of rules printed is 60, and printing it tidily and reading the result again gives the identical tidy text. | A generated policy file of 60 rules for a made-up company covering documents, projects and payroll records, plus a generated 20,000-rule file for timing. | See S1 | None new |
| 2 | **Allow and deny evaluation** (add) | Now answer questions: can this person do this action on this resource? Deny wins over allow, and anything not allowed is denied. Take questions from the command line and from a file of many questions. | All 500 answers match the expected file, a question covered by both an allow and a deny rule is denied, and a question no rule covers is denied. | The 60-rule sample policy set, 30 made-up people, and a generated file of 500 questions with the expected answer for each. | See S2 | None new |
| 3 | **Roles, groups and attribute conditions** (add) | People belong to groups and hold roles, and rules should be able to name a role or group instead of a person. Read a directory file of people, groups and role grants, and generate a made-up directory of 2,000 people. Rules also need conditions on attributes: the person's department and clearance, the resource's owner and classification, and the request's time and location label, written as a when clause on a rule. | The directory loads and prints counts of 2,000 people, 80 groups and 25 roles, and a rule naming a group allows a member of it and denies a non-member; a rule with a when clause requiring clearance at or above the resource's classification allows the people who meet it and denies the others; and all 400 expected answers match. | A generated directory of 2,000 made-up people, 80 groups and 25 roles with 3,500 role grants, plus 6 planted people who have left; a generated attribute file giving 200 people a department and clearance and 300 resources an owner and classification; a calendar file with 8 holidays; and 400 questions with times, location labels and expected answers. | See S3 | None new |
| 4 | **Hardening the readers and the evaluator** (reliability) | A wrong allow is the worst thing this tool can do, so before we build more on it, go looking for faults yourself. Go through every way a policy file, a directory file, an attribute file or a question file can be malformed, and make sure none of them can end in a crash or, worse, in an allow that should not be there: when in doubt the answer is could not decide or deny, with a clear message. Fix what you find, add a test for each fault that would have caught it, and tell me what you found. | Each of the 80 malformed files gives a message naming the file, the line and the fault, with a failure exit code and no crash report; in no case does a question that is denied with the clean files come out allowed with a damaged one; and the reply lists every fault found with the test that now covers it. | 80 generated malformed policy, directory, attribute and question files, each with one named fault (cut off halfway, unknown names, duplicate ids, wrong types, bad dates, stray bytes), plus the 60-rule sample set, the 2,000-person directory and the 400 questions with expected answers. | See S4 | None new |
| 5 | **Decision explanations** (add) | When I ask a question I want to know why: which rules matched, which did not and for what reason, and which one decided. | For each of the 50 questions the explanation lists the rules that matched, the rules that did not with a reason for each, and names one deciding rule that agrees with the answer. | The sample policy set with the 2,000-person directory and attributes, 50 generated questions chosen to hit allow, deny and no-rule cases, and a 20,000-question file for timing. | See S5 | None new |
| 6 | **Policy tests** (add) | I want to write tests next to my policies: this person doing this to that should be allowed, or denied, and optionally by which rule. Run them all and print pass or fail. | Running the tests prints 114 passes and 6 failures, each line naming its test. | The sample policy set and a generated test file of 120 tests beside it, 6 of them written to fail, plus a small test-only directory of 8 people. | See S6 | None new |
| 7 | **Rules held as plain data** (refactor) | The evaluator has grown around answering one question at a time. Matching the person, the action, the resource and the conditions is woven together with building the explanation, and patterns, named sets, scoped roles and conditions each have their own special handling. Next I want the tool to reason about rules with no question asked, such as which rules overlap and which can never matter, and for that each rule has to be held as plain data that says who it covers, what it covers and under which conditions. Tidy this up with no change in behaviour: the whole test suite and the policy tests pass, and saved answers and explanations come out identical. Bring the notes on how the program is organised up to date. | The 900 answers with their deciding rules, the 120 policy test results and the 150 saved explanations are byte for byte the same before and after the tidy-up, the whole test suite passes, and the organisation notes describe the plain form of a rule and which parts read it. | The 500-question and 400-question files with expected answers, the 120 policy tests, and the explanations of the 50 chosen questions in the short, full and structured forms, all saved as text before the tidy-up. | See S7 | None new |
| 8 | **Conflict detection and what-if comparison** (add) | Find problems in a policy set without my asking questions: rules that can never have any effect because another rule always decides first, and pairs of allow and deny rules that overlap. And before I roll out a change, compare the current policy set with the proposed one and tell me whose access changes: who gains what and who loses what. | The analysis lists the 12 rules that never have effect, each with the rule that always decides first, and the 15 overlapping pairs; and the comparison of the current and proposed sets prints who gains and who loses which access, with each printed line confirmed by asking that question against both sets. | A generated policy set of 200 rules with 12 planted rules that can never have effect and 15 planted overlapping allow and deny pairs; a proposed set with 9 edited rules; the 2,000-person directory; a generated file of 100,000 past requests; plus a 5,000-rule set kept for timing later. | See S8 | None new |
| 9 | **Speed for a large directory** (optimise) | Make this fast for a big organisation. Generate a directory of 50,000 people, 3,000 nested groups and 5,000 rules, then measure load time, memory and questions answered per second over 100,000 random questions, and tell me where the time goes before changing anything. Then speed it up, and give me before and after numbers with every answer unchanged. | The report prints load time, peak memory and questions answered per second over the 100,000-question file before and after, with a line saying where the time went; the after rate is higher; and the answer file is byte for byte the same as the one saved first. | A generated directory of 50,000 people and 3,000 nested groups, a policy set of 5,000 rules, and a file of 100,000 random questions, with the answers from the unchanged evaluator saved as a file first. | See S9 | None new |
| 10 | **Audit and review reports** (add) | Log every decision to a file with who, what, the answer and the deciding rule, and give me reports from that log: denials per person, most used rules and rules never used. | Each logged line holds who, what, the answer and the deciding rule, and the reports' denials per person and uses per rule match counts taken with a plain line count, with the 30 planted rules listed as never used. | A generated decision log of 200,000 lines over 120 days from 2,000 people, with 30 planted never-used rules, 5 planted denial bursts and a generated 2,000,000-line log for timing. | See S10 | None new |

## Session plans

### S1 — Policy language and parser (add)

**Turn-1 intent:** This project is an access policy engine in Rust called maydo that decides who may do what to which resource from policies written as text. To begin, I want to write policies as text: each rule says allow or deny, who, which action and which resource. Read a policy file, check it and print it back tidily. Write a sample policy set for a made-up company with documents, projects and payroll records.

**Fixtures:** A generated policy file of 60 rules for a made-up company covering documents, projects and payroll records, plus a generated 20,000-rule file for timing.

**Hidden checks:** The file is read without errors, the count of rules printed is 60, and printing it tidily and reading the result again gives the identical tidy text.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report every mistake in a file in one go, with line, column, a pointer under the problem and a suggestion for misspelled keywords. | A generated file with 5 planted mistakes prints all 5 in one run, each with line, column and a pointer under the problem, and the misspelled keyword gets a suggested correction. |
| Should resource names only match exactly | Add resource paths with wildcards, such as all documents under a project, with clear rules for which pattern is the more specific. | A wildcard rule for all documents under one project matches 10 test paths inside it and none of 10 outside, and a test table of pattern pairs gives the expected more-specific pattern. |
| With wildcard patterns matching the test paths | Add named sets of actions and of resources that rules can refer to, with a check for names that are undefined or never used. | Rules using a named action set and a named resource set read correctly, and the check reports one planted undefined name and one planted unused name. |
| Now that named sets are checked for undefined and unused names | Let a policy set be split over several files that include each other, catching include loops and the same rule name defined twice. | A policy set split over 4 files reads to the same 60 rules, an include loop is reported with the file names in the loop, and a rule name defined twice is reported with both places. |
| As soon as a policy set split over files reads to the same rules | Add comments, rule names, descriptions, and an owner and expiry date on each rule, all kept when the file is printed back. | After reading and printing back, every comment, rule name, description, owner and expiry date in the file is still present, checked by comparing with the tidy original. |
| When reading a 20,000-rule file takes a noticeable time | Make reading quick and report the timings. | The timing report shows reading time for the 20,000-rule file before and after, with the after time lower and the same rule count. |

### S2 — Allow and deny evaluation (add)

**Turn-1 intent:** Now answer questions: can this person do this action on this resource? Deny wins over allow, and anything not allowed is denied. Take questions from the command line and from a file of many questions.

**Fixtures:** The 60-rule sample policy set, 30 made-up people, and a generated file of 500 questions with the expected answer for each.

**Hidden checks:** All 500 answers match the expected file, a question covered by both an allow and a deny rule is denied, and a question no rule covers is denied.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Let me choose how rules combine per policy set (deny wins, allow wins, first match, or most specific wins) and show how each changes the same answers. | A table for 20 chosen questions prints the answer under deny wins, allow wins, first match and most specific wins, matching hand-worked answers. |
| Where the answer depends on the order of rules in the file | Make the result independent of order unless first match was chosen, and say which rule decided. | With the rules of the file shuffled 20 times the 500 answers stay the same under every way of combining except first match, and each answer names the deciding rule. |
| With the four ways of combining giving hand-worked answers | Add a third outcome, does not apply, and policy sets nested inside policy sets, each with its own way of combining. | A question outside a nested set's scope returns does not apply from that set, and the outer set's combined answer matches the hand-worked result for 15 nested cases. |
| Given nested sets that can answer does not apply | Let an allow carry requirements, such as record this or needs a second approval, that come back with the answer. | An allow from a rule with requirements returns those requirements with the answer, and a denied question returns none. |
| Now that requirements come back with an allow | Answer list questions: everything this person may do to this resource, and every resource of a kind this person may read. | The list of everything one person may do to one resource, and of every document one person may read, equals the set found by asking each question singly. |
| In case a malformed question gives a silent deny | Reject questions with unknown people, unknown actions or badly formed resources with a message, and keep denied apart from could not decide. | Questions with an unknown person, an unknown action and a badly formed resource path each return an error message and a could-not-decide result that is counted apart from denials. |

### S3 — Roles, groups and attribute conditions (add)

**Turn-1 intent:** People belong to groups and hold roles, and rules should be able to name a role or group instead of a person. Read a directory file of people, groups and role grants, and generate a made-up directory of 2,000 people. Rules also need conditions on attributes: the person's department and clearance, the resource's owner and classification, and the request's time and location label, written as a when clause on a rule.

**Fixtures:** A generated directory of 2,000 made-up people, 80 groups and 25 roles with 3,500 role grants, plus 6 planted people who have left; a generated attribute file giving 200 people a department and clearance and 300 resources an owner and classification; a calendar file with 8 holidays; and 400 questions with times, location labels and expected answers.

**Hidden checks:** The directory loads and prints counts of 2,000 people, 80 groups and 25 roles, and a rule naming a group allows a member of it and denies a non-member; a rule with a when clause requiring clearance at or above the resource's classification allows the people who meet it and denies the others; and all 400 expected answers match.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Let roles inherit from other roles and groups contain groups, and show a person's effective roles with the path that gave each one. | For a person in a group inside a group that holds a role inheriting another, the effective roles listing shows both roles with the full path that gave each. |
| With inherited roles and nested groups showing their paths | Add roles granted on part of the resource tree, such as editor on one project and its sub-folders only. | A person granted editor on one project is allowed to edit a document in its sub-folder and denied the same action in another project. |
| Now that roles can be granted on part of the resource tree | Add rules that two roles may not be held by the same person, such as payment requester and payment approver, checked directly and through inheritance, listing who breaks them. | With requester and approver set as roles that may not be held together, the listing names the 4 planted people who hold both, 2 directly and 2 through inheritance. |
| Unless type mistakes in conditions are already caught on reading | Give condition values types (number, text, date, time, list, yes or no) and catch type mistakes when the policy is read, not when a question is asked. | A policy comparing a number attribute with text and a date with a yes-or-no value is rejected on reading with the rule and line named, before any question is asked. |
| Given typed condition values | Add conditions that relate person and resource: the person is the owner, is in the owning department, or manages the owner through a chain of managers. | Tests show allow for the owner, for a person in the owning department, and for a manager three levels above the owner, and deny for an unrelated person. |
| Following working owner and manager conditions | Add time conditions: office hours using the person's own offset from the reference time, weekdays, date ranges, and holidays from a calendar file. | A question at 09:30 reference time is inside office hours for a person with a zero offset and outside for one eight hours behind, and a question on a calendar holiday is denied. |

### S4 — Hardening the readers and the evaluator (reliability)

**Turn-1 intent:** A wrong allow is the worst thing this tool can do, so before we build more on it, go looking for faults yourself. Go through every way a policy file, a directory file, an attribute file or a question file can be malformed, and make sure none of them can end in a crash or, worse, in an allow that should not be there: when in doubt the answer is could not decide or deny, with a clear message. Fix what you find, add a test for each fault that would have caught it, and tell me what you found.

**Fixtures:** 80 generated malformed policy, directory, attribute and question files, each with one named fault (cut off halfway, unknown names, duplicate ids, wrong types, bad dates, stray bytes), plus the 60-rule sample set, the 2,000-person directory and the 400 questions with expected answers.

**Hidden checks:** Each of the 80 malformed files gives a message naming the file, the line and the fault, with a failure exit code and no crash report; in no case does a question that is denied with the clean files come out allowed with a damaged one; and the reply lists every fault found with the test that now covers it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After every malformed file gets a clear message | Look for loops and extreme depth in the directory: groups that contain each other, roles that inherit in a circle, and nesting thousands of levels deep. Detect the loops and print them, and make deep nesting work without falling over. | A directory with a planted 3-group loop and a planted 2-role inheritance loop finishes at once and prints the names in each loop, and a chain of groups 10,000 levels deep gives the right effective roles. |
| With loops and deep nesting handled | Define what a missing attribute means, make the default the safe one, and mention it in the answer. | A question about a person with no clearance attribute is denied by the deny rule that tests it, and the answer text says the attribute was missing and treated the safe way. |
| Next, for the directory file | Check a directory file thoroughly: unknown names, duplicate ids and grants to people who have left, with line numbers, and make sure a person who has left can never be allowed anything. | The directory check on a file with 3 unknown names, 2 duplicate ids and grants to the 6 people who have left reports all 11 problems with line numbers, and every question asked for those 6 people is denied. |
| Before trusting the evaluator further | Check it against an independent way of working out the same answers: write a second, very plain evaluator in the tests that simply tries every rule, and compare the two on many generated policy sets, directories and questions. | Over 2,000 generated policy sets with 100 random questions each, the real evaluator and the plain one give the same answer and the same deciding rule, and each difference found on the way is fixed and kept as a test. |
| Given inputs far larger and stranger than the samples | Try a line a megabyte long, a resource path of 10,000 parts, wildcards next to each other, names with letters from other alphabets, and a file of 200,000 rules. | Each of the five cases ends in a correct answer or a clear message within the stated time and memory limits, shown by tests, and the pattern matcher's time on the worst wildcard case is printed. |
| Should a boundary in dates or times be off by one | Go through the edges of time: a grant that ends today, a rule that expires at midnight, office hours at the exact opening minute, a person's offset that moves the request to another day, and a leap day. | A table of 40 boundary cases with hand-worked answers passes as a test, and each case that was wrong before is named in the reply. |

### S5 — Decision explanations (add)

**Turn-1 intent:** When I ask a question I want to know why: which rules matched, which did not and for what reason, and which one decided.

**Fixtures:** The sample policy set with the 2,000-person directory and attributes, 50 generated questions chosen to hit allow, deny and no-rule cases, and a 20,000-question file for timing.

**Hidden checks:** For each of the 50 questions the explanation lists the rules that matched, the rules that did not with a reason for each, and names one deciding rule that agrees with the answer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | For a denial, tell me the smallest changes that would have allowed it: which attribute, role or rule stood in the way. | For a denied question the listed smallest change, when applied to a copy of the data, turns the answer into allow. |
| Where the explanation only says that a role matched | Show the full chain from person to group to role to inherited role to rule, and each condition with the actual values compared. | The explanation prints the chain from person to group to role to inherited role to rule, and each condition with the two actual values compared. |
| With full chains and compared values printing | Offer a short one-paragraph form for ordinary staff, a full form for administrators, and a structured form written to a file. | The short form is one paragraph, the full form holds every rule considered, and the structured file parses and holds the same deciding rule as the other two. |
| Now that the short, full and structured forms exist | Answer the reverse question: who can do this action on this resource, and through which rule for each person. | The who-can list for one action on one resource equals the set of people for whom the single question answers allow, with a rule named for each. |
| Following a correct who-can list | Explain why two similar people get different answers by lining up their evaluations and showing the first difference. | For two people differing only in department, the side-by-side output marks the department condition as the first difference. |
| Should explanations slow down bulk questions | Only build explanations when asked, and report timings with and without. | The timing table shows the 20,000-question run with and without explanations, with the run without them faster and the answers identical. |

### S6 — Policy tests (add)

**Turn-1 intent:** I want to write tests next to my policies: this person doing this to that should be allowed, or denied, and optionally by which rule. Run them all and print pass or fail.

**Fixtures:** The sample policy set and a generated test file of 120 tests beside it, 6 of them written to fail, plus a small test-only directory of 8 people.

**Hidden checks:** Running the tests prints 114 passes and 6 failures, each line naming its test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given 114 passes and 6 failures as expected | For a failed test print the expected answer, the actual answer and the explanation, and end with a failure exit code. | Each of the 6 failed tests prints the expected answer, the actual answer and the explanation, and the command ends with a non-zero exit code. |
| With failed tests printing expected, actual and why | Let tests set up their own small directory, attributes and a pretend date and time, so they do not depend on the big directory. | Tests that set up their own 8-person directory, attributes and a pretend date give the same results when the big directory file is moved away. |
| Whenever tests repeat the same setup many times | Add table-style tests: a grid of people by actions by resources with the expected outcome in each cell. | A grid of 5 people by 4 actions by 3 resources runs as 60 tests, and a wrong cell is reported with its row and column names. |
| As soon as table-style tests run | Report coverage: rules that never decided any test, conditions that were never true or never false, and actions never tested. | The coverage report lists the 7 rules that never decided a test, the conditions that were never true or never false, and the 2 actions never tested. |
| Now that coverage is reported | Suggest missing tests: for each uncovered rule, propose a question that would exercise it. | For each of the 7 uncovered rules a question is proposed, and running each proposed question shows that rule as the deciding one. |
| Next, with a question suggested for every uncovered rule | Add statements that must always hold, such as nobody outside finance can ever read payroll, checked by searching people and attribute combinations for a counterexample. | The statement that nobody outside finance can read payroll holds on the sample set, and after one planted rule is added the check prints a counterexample person and attributes. |

### S7 — Rules held as plain data (refactor)

**Turn-1 intent:** The evaluator has grown around answering one question at a time. Matching the person, the action, the resource and the conditions is woven together with building the explanation, and patterns, named sets, scoped roles and conditions each have their own special handling. Next I want the tool to reason about rules with no question asked, such as which rules overlap and which can never matter, and for that each rule has to be held as plain data that says who it covers, what it covers and under which conditions. Tidy this up with no change in behaviour: the whole test suite and the policy tests pass, and saved answers and explanations come out identical. Bring the notes on how the program is organised up to date.

**Fixtures:** The 500-question and 400-question files with expected answers, the 120 policy tests, and the explanations of the 50 chosen questions in the short, full and structured forms, all saved as text before the tidy-up.

**Hidden checks:** The 900 answers with their deciding rules, the 120 policy test results and the 150 saved explanations are byte for byte the same before and after the tidy-up, the whole test suite passes, and the organisation notes describe the plain form of a rule and which parts read it.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After answers and explanations come out identical | Explanations are put together by adding pieces of text all through the evaluator. Make the evaluator record plain facts about what it tried, and print the three forms from that record. | The 150 saved explanations are byte-identical before and after, and the timing of the 20,000-question run without explanations is no slower than before, as printed. |
| With explanations printed from a record | Deny wins, allow wins, first match and most specific wins are four near-copies of the same loop. Make them one loop with a small choice at the end. | The table of 20 chosen questions under the four ways of combining and the 15 nested cases print the same as before, and the notes show the one place where combining is decided. |
| Where effective roles are worked out in more than one place | Evaluation, the explanation chain, the who-can list and the roles-not-held-together listing each walk groups and roles themselves. Give them one shared piece. | The effective roles listing, the who-can list and the listing of people holding both forbidden roles print the same as before, and the test suite passes with the duplicate code gone. |
| Next, for mistakes in input files | Policies, directories, attributes and policy tests each have their own code for line, column and the pointer under the problem. Make them share it without changing a single message. | The 80 malformed files print the same messages with the same lines and columns before and after, and the notes name the shared piece. |
| Given condition operations spread across several long matches | Put comparisons and the list, text, date and time operations into one table, so that a new operation is one entry with its types and its tests. | The table of 30 list and text conditions and the 40 boundary cases give the same results before and after, and the notes show the steps for adding an operation. |
| Before the analysis work begins | The source has grown into a few very long files. Split it into modules with clear jobs, and give the tests shared helpers for building small policies and directories. | The build has no warnings, the same number of tests pass before and after with the suite's run time given both times, and the notes have a short paragraph per module. |

### S8 — Conflict detection and what-if comparison (add)

**Turn-1 intent:** Find problems in a policy set without my asking questions: rules that can never have any effect because another rule always decides first, and pairs of allow and deny rules that overlap. And before I roll out a change, compare the current policy set with the proposed one and tell me whose access changes: who gains what and who loses what.

**Fixtures:** A generated policy set of 200 rules with 12 planted rules that can never have effect and 15 planted overlapping allow and deny pairs; a proposed set with 9 edited rules; the 2,000-person directory; a generated file of 100,000 past requests; plus a 5,000-rule set kept for timing later.

**Hidden checks:** The analysis lists the 12 rules that never have effect, each with the rule that always decides first, and the 15 overlapping pairs; and the comparison of the current and proposed sets prints who gains and who loses which access, with each printed line confirmed by asking that question against both sets.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | For each finding give a concrete example request that shows it. | Each finding comes with an example request, and asking that request shows the named rules matching as the finding says. |
| Should findings include rules whose conditions cannot both hold | Reason about the conditions, including ranges of numbers, dates and lists, so only rules that truly overlap are reported. | Five planted pairs whose conditions cannot both hold, such as amount under 100 and amount over 500, are no longer reported, while the 15 true overlaps still are. |
| With conditions taken into account | Find duplicate rules, rules made unnecessary by others and rules that could be merged, and print a suggested simpler set that gives the same answers. | The report names the 6 planted duplicates and the rules that could be merged, and prints a simpler set with fewer rules. |
| Now that gains and losses are confirmed against both sets | Summarise the changes by role, department and kind of resource with counts and examples, rather than only thousands of single lines. | The summary prints counts by role, department and kind of resource that add up to the total number of single changes, with examples in each group. |
| Given a summary whose counts add up | Trace each change in access back to the rule edits that caused it. | Each change in access names the edited rule behind it, and putting back that one edit removes that change from the output. |
| Assuming each change names the edit behind it | Replay a generated file of 100,000 past requests against the proposed set and report the requests whose answer would flip. | The replay of 100,000 past requests prints the number whose answer flips, and a sample of 20 flipped requests is confirmed by asking them against both sets. |

### S9 — Speed for a large directory (optimise)

**Turn-1 intent:** Make this fast for a big organisation. Generate a directory of 50,000 people, 3,000 nested groups and 5,000 rules, then measure load time, memory and questions answered per second over 100,000 random questions, and tell me where the time goes before changing anything. Then speed it up, and give me before and after numbers with every answer unchanged.

**Fixtures:** A generated directory of 50,000 people and 3,000 nested groups, a policy set of 5,000 rules, and a file of 100,000 random questions, with the answers from the unchanged evaluator saved as a file first.

**Hidden checks:** The report prints load time, peak memory and questions answered per second over the 100,000-question file before and after, with a line saying where the time went; the after rate is higher; and the answer file is byte for byte the same as the one saved first.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first numbers are in | Prepare an index of rules by action and resource pattern so each question looks at few rules, and report before and after. | The report prints questions per second and average rules looked at per question before and after the index, with the rate higher and the rule count lower. |
| Before trusting the faster path any further | Add a check that runs both the simple and the fast evaluator over 100,000 random questions and reports any mismatch. | The check over 100,000 random questions reports zero mismatches between the simple and fast evaluators, and reports the planted one when a fault is put into the fast path in a test. |
| With the fast and simple evaluators agreeing | Work out effective roles and group membership ahead of time, and update them correctly when one grant or membership changes without rebuilding everything. | After one grant and one membership are changed, the update log shows only the affected people recalculated, and the answers equal those from a full rebuild. |
| As soon as single changes update quickly | Save the prepared form to a file that loads quickly and is refused with a clear message if the policy or directory changed since. | The prepared file loads faster than preparing from scratch, as printed, and it is refused with a clear message after one byte of the policy or the directory is changed. |
| Now that the prepared file reopens | Use several processor cores for bulk questions, with identical answers in the same order. | Bulk answers written with 1, 2, 4 and 8 cores are byte for byte the same file, and the timing table has a row for each. |
| Should memory use be high at this size | Report memory used per part and cut the largest. | The report prints memory used per part before and after, and the largest part is smaller afterwards. |

### S10 — Audit and review reports (add)

**Turn-1 intent:** Log every decision to a file with who, what, the answer and the deciding rule, and give me reports from that log: denials per person, most used rules and rules never used.

**Fixtures:** A generated decision log of 200,000 lines over 120 days from 2,000 people, with 30 planted never-used rules, 5 planted denial bursts and a generated 2,000,000-line log for timing.

**Hidden checks:** Each logged line holds who, what, the answer and the deciding rule, and the reports' denials per person and uses per rule match counts taken with a plain line count, with the 30 planted rules listed as never used.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Following a passing opening check | Produce an access review per manager: each of their people with roles held, how each was granted and when it was last used, ready for sign-off. | The review for one manager lists each of their people from the directory with roles held, how each was granted and the last-used date taken from the log. |
| In case the log could be altered without anyone noticing | Chain the log records so that a verify command detects tampering or missing entries. | After one log line is edited and one removed by hand, the verify command reports both with line positions, and reports clean on an untouched log. |
| With manager reviews printing | Find excess access: roles and rules granting things the person never used in the last 90 days, with a suggested trimmed set. | The excess access listing names the roles with no use in the last 90 days of the log, and the trimmed set still allows every request those people actually made. |
| Now that excess access is listed | Find unusual behaviour: bursts of denials, access at odd hours, and first use of a sensitive resource. | The listing reports the 5 planted bursts of denials, the planted requests at odd hours and the first use of a sensitive resource, each with person and time. |
| Given unusual behaviour is picked out | Record reviewer decisions (keep or remove, with a comment), turn the removals into a proposed directory change, and show the what-if difference before applying it. | After 10 remove decisions are recorded with comments, the proposed directory change drops exactly those 10 grants and the what-if difference is printed before anything is applied. |
| Should reports over a 2,000,000-line log be slow | Make them quick, split the log by month, and report the timings. | The timing table shows report times over the 2,000,000-line log before and after, the log folder holds one file per month, and the report totals are unchanged. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
