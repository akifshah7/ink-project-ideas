# payroll-calculation-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated company of 500 employees with a mix of salaried and hourly contracts, 30 joiners and 20 leavers inside the month, plus eight hand-worked employees whose gross for the month is written out, including a mid-month joiner and a part-timer on 60 percent. |
| 2 | Generated Tavrenian rule tables for two tax years, with four tax bands, a personal allowance, contribution limits and rates, and a mid-year rate change; the 500-employee company; and twelve hand-worked gross-to-net payslips spanning every band, both limits and both sides of the rate change. |
| 3 | A generated set of 200,000 payslip cases covering pay from zero to 99,999,999.99 crowns, every band edge and contribution limit and the cents either side, all pay frequencies and both tax years; an independent slow calculator written separately that uses exact fractions; and 80 generated malformed employee, contract and rule files. |
| 4 | Generated timesheets for 300 hourly employees over three months with day and night shifts, weekend work and four public holidays; a Tavrenian labour rule table with overtime above 40 hours a week at 1.5 times and above 50 at 2 times, a night premium and a holiday premium; and ten hand-worked weeks. |
| 5 | The 500-employee company with 300 in a pension scheme, 40 with staff loans and 25 with one to three court orders each; a Tavrenian priority table and protected minimum; and ten hand-worked payslips including one where three orders exceed what can be taken. |
| 6 | Twelve months of saved runs for the 500-employee company covering every element so far, with all 6,000 payslips, registers, schedules and explain outputs stored, plus the 200,000-case comparison set from the fault hunt. |
| 7 | The 500-employee company with six closed months, then a generated batch of 120 late changes: 60 backdated rises, 30 late timesheets, 20 tax code corrections and 10 backdated leavers; and eight hand-worked back pay cases with the difference per period and per element. |
| 8 | A full generated tax year for the 500-employee company including joiners, leavers, back pay, benefits in kind and a mid-year rule change; and five hand-worked employees with their year-end figures written out, including a leaver and a mid-year joiner with earlier pay from another employer. |
| 9 | A generated company of 200,000 employees with timesheets for 120,000 of them, six closed months, 10,000 late changes needing back pay, and the stored checksums of every payslip, the register and the period return from a run made before any change; timings come from an optimised build. |
| 10 | The 500-employee company with one open period ready to close, including 12 employees paid to two bank accounts in a split, 5 with no bank details, and a ledger mapping of pay elements to account codes by department. |
