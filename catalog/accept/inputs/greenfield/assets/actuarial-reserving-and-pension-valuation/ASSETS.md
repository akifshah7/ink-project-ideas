# actuarial-reserving-and-pension-valuation fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated life table for ages 0 to 120 and two sexes built from a stated mortality law with fixed constants, a second table with the same death rate at every age, and a table of 12 hand-worked values at ages 30, 50 and 70 at 4 percent interest. |
| 2 | A generated file of 2,000 policies of the 5 kinds from a fixed seed, with ages 20 to 75, terms up to 40 years and sums assured of 10,000 to 500,000, and 3 policies worked by hand. |
| 3 | 200,000 seeded policies of the 5 kinds generated in memory and never written out, with the per-product totals and a checksum of per-policy reserves recorded before any change; for file runs, a 60,000-policy file under 8 MB in scratch/ deleted straight after. |
| 4 | A generated scheme of 5,000 active members with dates of birth, joining dates and salaries, rate tables for the four ways of leaving from ages 20 to 65, a salary scale, and 2 members worked by hand. |
| 5 | 3,000 generated pensioners and 1,500 deferred members, about two thirds with a recorded partner, each pension in up to 3 slices with different increase rules, and 4 cases worked by hand. |
| 6 | A generated folder in scratch/ of 200 broken table, policy and member files from a fixed seed, each damaged in one named way with the message expected, and for the figures 200,000 simulated lifetimes per benefit drawn in memory from the tables. |
| 7 | Yields at 12 maturities from 1 to 50 years generated from a known curve, so the curve to be recovered is known, plus the pension scheme and policy book from before. |
| 8 | Saved in scratch/ before any change: 80 outputs covering policy valuations, pension valuations by status, cash-flow tables, sensitivities and scenario tables. |
| 9 | Two generated data sets a year apart for the 5,000-member scheme, where the generator applies known numbers of deaths, retirements, leavers, joiners and pay rises, and the second basis differs in 3 assumptions. |
| 10 | The 5,000-active, 3,000-pensioner and 1,500-deferred scheme with two years of data, the policy book of 2,000, three named bases, and an expected report text for a small 40-member scheme. |
