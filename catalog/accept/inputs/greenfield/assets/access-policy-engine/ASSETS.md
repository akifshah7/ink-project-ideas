# access-policy-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated policy file of 60 rules for a made-up company covering documents, projects and payroll records, plus a generated 20,000-rule file for timing. |
| 2 | The 60-rule sample policy set, 30 made-up people, and a generated file of 500 questions with the expected answer for each. |
| 3 | A generated directory of 2,000 made-up people, 80 groups and 25 roles with 3,500 role grants, plus 6 planted people who have left; a generated attribute file giving 200 people a department and clearance and 300 resources an owner and classification; a calendar file with 8 holidays; and 400 questions with times, location labels and expected answers. |
| 4 | 80 generated malformed policy, directory, attribute and question files, each with one named fault (cut off halfway, unknown names, duplicate ids, wrong types, bad dates, stray bytes), plus the 60-rule sample set, the 2,000-person directory and the 400 questions with expected answers. |
| 5 | The sample policy set with the 2,000-person directory and attributes, 50 generated questions chosen to hit allow, deny and no-rule cases, and a 20,000-question file for timing. |
| 6 | The sample policy set and a generated test file of 120 tests beside it, 6 of them written to fail, plus a small test-only directory of 8 people. |
| 7 | The 500-question and 400-question files with expected answers, the 120 policy tests, and the explanations of the 50 chosen questions in the short, full and structured forms, all saved as text before the tidy-up. |
| 8 | A generated policy set of 200 rules with 12 planted rules that can never have effect and 15 planted overlapping allow and deny pairs; a proposed set with 9 edited rules; the 2,000-person directory; a generated file of 100,000 past requests; plus a 5,000-rule set kept for timing later. |
| 9 | A generated directory of 50,000 people and 3,000 nested groups, a policy set of 5,000 rules, and a file of 100,000 random questions, with the answers from the unchanged evaluator saved as a file first. |
| 10 | A generated decision log of 200,000 lines over 120 days from 2,000 people, with 30 planted never-used rules, 5 planted denial bursts and a generated 2,000,000-line log for timing. |
