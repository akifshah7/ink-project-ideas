# plain-text-accounting-ledger fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated journal of 800 dated entries over one year for a freelancer, across 30 accounts, each entry with two to four lines that sum to zero. |
| 2 | A generated journal of 400 entries across 35 accounts in three levels under five top-level names. |
| 3 | samples/ecb-rates/: the real daily euro reference rate table from 1999 on, one row per working day and one column per currency, with its gaps left in. Plus a generated journal of 300 entries in euros and two other currencies from that table, with 40 conversion entries each stating a rate, for the exact checks. |
| 4 | samples/ecb-rates/: the whole real daily rate table from 1999 on, turned into a price file. Plus a generated journal of 100,000 entries over ten years in four currencies, with the balance tree, one register and the valued balance report from the code as it stands kept in scratch/ for comparison. |
| 5 | A generated budget file with monthly amounts for 15 expense accounts over 12 months and a matching journal of 500 entries with three accounts overspent, plus a generated rules file with 6 recurring rules (rent, three subscriptions, a retainer invoice, a quarterly payment) and a one-year date range. |
| 6 | A generated bank statement table of 120 rows (date, description, amount) and a journal that already holds entries for 70 of those rows. |
| 7 | samples/ecb-rates/: the real daily rate table from 1999 on with its weekends, holidays and empty cells, used to check every lookup. Plus a generated folder scratch/broken/ of at least 80 damaged files, about a dozen for each of the seven kinds of file, each made from a good file by one named kind of damage. |
| 8 | A generated journal of 600 entries covering January to June, all balanced, with income and expense activity in every month and 6 month-end balance assertions on the bank account, one of them deliberately wrong by 45.00. |
| 9 | A generated folder scratch/before/ holding 40 saved sample jobs made with the code as it stands: for each, the starting journal files, the command run (format, rename, recurring, import, close, reopen, and every report so far) and the resulting files and printed output. |
| 10 | samples/ecb-rates/: the real daily rate table, used as the price file for valuing in euros. Plus a generated two-year journal of 1,500 entries with income, expenses, assets and liabilities in three currencies from that table, its first year closed and ready for archiving. |
