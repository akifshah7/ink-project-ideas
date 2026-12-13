# loan-servicing-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated book of 2,000 loans with amounts from 500.00 to 250,000.00, rates from 0 to 29.9 percent, terms from 3 to 360 months, monthly, fortnightly and weekly frequencies; and twelve hand-worked schedules including a zero-rate loan, a 3-month loan and a 30-year loan. |
| 2 | The 2,000-loan book run for 18 months with a generated file of 34,000 payments: 80 percent on the due date for the due amount, the rest early, late, short, double or extra; and ten hand-worked loans with their position, principal, interest accrued, interest due and amounts overdue, written out on six dates. |
| 3 | The 18-month book with all 34,000 payments, backdated postings and reversals applied; stored positions for all 2,000 loans on 18 month ends; the stored schedules, allocation listings and histories; and the ten hand-worked loans with their six dates. |
| 4 | The 2,000-loan book with 1,200 loans set to variable, a reference rate table with seven changes over three years, margins, floors and ceilings; and ten hand-worked variable loans with interest per period and the rebuilt schedule after each change. |
| 5 | A generated set of 20,000 loans with random histories of drawdowns, payments, backdated payments, reversals, overpayments and backdated rate changes, about 1,500,000 transactions; an independent slow calculator written separately that walks each loan day by day with exact fractions and rounds only where the rules say; 60 damaged data folders; and 80 malformed input files. |
| 6 | The 2,000-loan book with 260 loans falling behind in generated patterns, missed, short and late payments, some curing and some worsening over 12 months; a fee table with a late fee after 7 days, a cap on late fees per year, and default interest on overdue amounts; and ten hand-worked arrears cases. |
| 7 | The 2,000-loan book with 180 loans to be restructured in generated ways across the six kinds, 40 write-offs and 15 later recoveries; and twelve hand-worked restructures with the position before, the new schedule and the position after. |
| 8 | A generated book of 2,000,000 loans with five years of history, about 140,000,000 transactions, a day's file of 90,000 payments, a pending reference rate change, and stored checksums of every loan's position after one end-of-day, the day's transaction listing and the arrears ageing from a run made before any change; the 2,000-loan book for comparison; timings come from an optimised build. |
| 9 | The 2,000-loan book over three years including variable rates, arrears, restructures and write-offs; and six hand-worked loans with a statement for one year, the interest certificate for that year and a payoff letter written out line by line. |
| 10 | The 2,000-loan book over three years with a ledger mapping of transaction kinds to account codes, provision rates by arrears band, and a hand-built month of 30 loans for which every report figure, provision and ledger posting has been worked out. |
