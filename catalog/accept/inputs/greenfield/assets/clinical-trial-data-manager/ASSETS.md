# clinical-trial-data-manager fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated study file for an invented two-arm trial with 14 forms, about 220 fields and 9 scheduled visits, and entry files from a fixed seed for 60 participants at 4 sites, about 30,000 field values, plus 5 participants whose printed record is written out by hand. |
| 2 | The 60 participants with a generated sequence of 45,000 entries and corrections by 12 users in 4 roles over a simulated 90 days, and one participant whose complete history of 40 changes is written out by hand. |
| 3 | 1,200 generated participants arriving in a seeded order at 20 sites with sex and age band as further strata, 120 strata in all, and a hand-worked stratum of 12 participants with blocks of 4 for which the tests derive the expected sequence from the seed by a separate short routine. |
| 4 | A generated folder in scratch/ of 180 broken study, entry and laboratory files from a fixed seed, each damaged in one named way with the message expected, under 3 MB, and 2,000 simulated studies of 300 participants generated in memory for the allocation checks. |
| 5 | 60 checks written for the invented study and 400 generated participants, about 180,000 values, into which the generator plants 1,500 errors of known kinds and knows which check each should trip. |
| 6 | The 400 participants with their 1,500 discrepancies, a generated script of 6,000 query actions by sites, monitors and data managers over 60 simulated days, and one participant taken by hand from first query to lock. |
| 7 | Saved in scratch/ before any change: 60 command outputs across participants, schedules, discrepancies, queries, locks and views as of past moments, plus 3 study folders in the old layout, one of them with its data file deliberately out of step with its history. |
| 8 | Saved in scratch/ before any change: 70 outputs covering entry refusals, printed records, discrepancy runs, query reports, the role sweep results and the messages for the 180 broken files. |
| 9 | The locked 400-participant study, an invented dictionary of 3,000 medical terms in a three-level hierarchy with 800 synonyms, 2,400 adverse event descriptions as sites would type them, and expected export rows written by hand for 3 participants. |
| 10 | A 3,000-participant study at 40 sites generated in memory from a fixed seed and not written to disk, with checksums of the discrepancy list and of each export table recorded before any change; history files written for the opening test are each under 8 MB and deleted after. |
