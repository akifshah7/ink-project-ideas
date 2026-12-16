# transaction-monitoring-and-case-engine fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A seeded generator that writes 30 daily files totalling 300,000 transactions across 20,000 accounts and 12,000 customers in 6 currencies (each file under 1.5 MB, about 25 MB in all with reference files, older days removed once stored), a rates file, and an answer file with per-account, per-day and per-currency totals. |
| 2 | The 30-day data set with 400 planted schemes of 8 types (structuring, large cash, dormant wake-up, round amounts, in-and-out, many small inbound then one large outbound, high-risk country, velocity), a rule file of 25 rules, and the generator's list of which accounts and days each rule must fire on. |
| 3 | A generated 180 days for 5,000 accounts produced in memory and fed day by day (about 900,000 transactions, never stored whole; the profile store stays under 6 MB), with 300 planted behaviour changes of 6 kinds and 300 planted innocent seasonal patterns such as salary days and month-end supplier runs. |
| 4 | An invented watch list of 40,000 entries with aliases, birth dates and countries (under 4 MB); 100,000 party names from the transaction data, into which the generator plants 2,000 true matches disguised by 10 kinds of variation and 2,000 near-miss names of different people, with a truth file. |
| 5 | Saved outputs of the earlier sessions: the alerts of the 25 rules over 30 days, the profile alerts over 180 days, the name matches for 100,000 parties, with checksums of each alert listing after sorting, taken before the tidy-up. |
| 6 | A disorder generator that takes 60 days of 200,000 transactions in memory and delivers them late (up to 5 days), duplicated, reordered and with 3 corrected days; a mangler producing 20,000 damaged input files in memory; and a from-scratch recomputer of about 200 lines that derives every window figure and alert directly from the full sorted history. |
| 7 | A 90-day generated set of 250,000 transactions over 20,000 accounts fed from memory, containing 60 planted rings of 3 to 8 accounts, 80 collector accounts with fan-in of 15 to 200, 70 pass-through chains of 3 to 6 hops and 100 groups sharing attributes, with a truth file of members. |
| 8 | The alerts from the 90-day run (about 6,000) with the networks found; a scripted month of analyst actions (assign, note, request information, escalate, decide, reopen) of 4,000 steps by 12 named analysts with roles; and the generator's expected final state of every case. |
| 9 | One generated day of 500,000 transactions over 100,000 accounts with 60 days of prior state built in memory (store files written during the run stay under 20 MB and are deleted straight after); the saved alert sets of the earlier sessions for the unchanged-results proof. |
| 10 | Six months of stored history summarised to under 18 MB (alerts, case decisions and compact per-account daily figures, raw transactions kept for the last 30 days only), with 1,200 decided cases; five candidate rule changes whose effects the generator computes separately from its own truth data. |
