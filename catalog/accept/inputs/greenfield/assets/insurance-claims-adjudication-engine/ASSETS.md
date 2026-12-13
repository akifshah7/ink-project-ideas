# insurance-claims-adjudication-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated book of 20,000 policies over three years across two products and four plan levels, with 6,000 mid-term endorsements, 1,500 cancellations and 900 lapses with later reinstatement; and ten hand-worked policies with the cover in force on each of five dates written out. |
| 2 | A generated month of 8,000 claims against the 20,000-policy book, with seeded problems: 300 missing required facts, 150 for unknown or wrong policy numbers, 200 with a loss date outside any cover, and 120 duplicates of earlier claims with small differences; plus twelve hand-worked claims with the expected intake result. |
| 3 | A rule file of about 60 rules for the two products covering exclusions such as wear and tear, unattended vehicle and unoccupied home beyond 30 days, conditions such as forced entry for theft, and waiting periods; the month of 8,000 claims; and 30 hand-worked claim lines with expected decision and reason codes. |
| 4 | A generated set of 500,000 claim lines built to reach every rule and every combination of present and absent facts; an independent evaluator written separately that walks the rules in the plainest possible way; 40 generated rule sets with seeded contradictions, unreachable rules and gaps; and 80 awkward policy histories with backdated and reversed changes. |
| 5 | The book and rule file with money terms added; a generated year of 60,000 claims in which 4,000 policies have several claims in one policy year and 900 reach a yearly limit; and 25 hand-worked claims including a single-item limit, an exhausted yearly limit and an underinsured contents claim. |
| 6 | The year of 60,000 decided claims with stored decision records, explain outputs and letters, the stored running totals for every policy year, the 500,000-line comparison set, and the 25 hand-worked money claims. |
| 7 | A generated two years of 90,000 claims with 310,000 reserve changes, part payments, recoveries, closures and 2,500 reopenings; a table of initial reserves by cause and product; and ten hand-worked claims with paid, outstanding and incurred written out at four dates. |
| 8 | The two-year claim history, a corrected rule set with one exclusion narrowed from a past date, 400 backdated endorsements and 1,200 claims with late-arriving facts; and eight hand-worked claims with their original and revised outcomes. |
| 9 | A generated book of 2,000,000 policies with 5,000,000 claims over three years, a 200-rule file, and the stored checksum of every decision record, the totals ledger and the month-end movement report from a run made before any change; the 60,000-claim year for comparison; timings come from an optimised build. |
| 10 | The two-year history with 22,000 referred claims, a team file of 18 adjusters with skills, authority levels and working days, service targets by claim kind, and a generated set of 300 seeded suspicious patterns: repeated claimants, shared repairers and addresses, and losses just after cover increases. |
