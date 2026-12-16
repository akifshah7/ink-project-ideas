# tax-return-calculation-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated rule file for an invented main form of 30 lines (wages, interest, deductions, taxable income, a flat 20 percent tax, withholding, balance due or refund) and 50 input files from a fixed seed, with the expected value of every line worked out by a second, straight-line script written by hand in the tests for this one form. |
| 2 | A generated rule set of 6 forms and 180 lines (main form, wages schedule, interest and dividends schedule, business schedule, deductions schedule, credits form) and 200 seeded households; the generator builds each household backwards from chosen line totals, so the expected value of every line is known. |
| 3 | The rule set grown to 9 forms and 3 worksheets with a 5-band table for each of 3 filing statuses, and 500 seeded households, some with 1 to 12 employers. The tests work the tax a second way, band by band in a plain loop, and a third way from a table of base amount plus rate over the threshold. |
| 4 | A generated folder in scratch/ of 150 broken rule and parameter files and 150 broken input files from a fixed seed, each damaged in one named way with the message expected, plus a generator of random well-formed rule sets of up to 400 lines; the whole folder is under 3 MB. |
| 5 | The 9-form rule set and the 500 households, plus 5 explanations written out by hand for chosen lines of one household: the tax line, the phased-out allowance, the least-of-three deduction, the minimum tax comparison and the balance due. |
| 6 | Saved in scratch/ before any change: 60 outputs covering computed returns, explanations, what-if runs and check reports, plus the messages for the 300 broken files from the hardening session. |
| 7 | 300 seeded taxpayers with 6 years of inputs each, with business losses and credits arranged by the generator so the expected use and expiry of every year's amount is known, and one taxpayer worked by hand over all 6 years. |
| 8 | Rule sets for 4 tax years generated as a base year plus three sets of changes (new thresholds, a new credit, a removed line, a renumbered form), and 200 returns in the first save format, written by a frozen copy of the old writer kept inside the tests. |
| 9 | 100,000 seeded households generated in memory and never written to disk, with a checksum over every line of every return from the run before any change; for file runs, a 20,000-household input file under 8 MB in scratch/ that is deleted after the run. |
| 10 | 200 seeded filed returns each with 1 to 3 amendments whose line differences the generator knows, 60 returns with one planted filing problem each, and one amendment with interest worked by hand. |
