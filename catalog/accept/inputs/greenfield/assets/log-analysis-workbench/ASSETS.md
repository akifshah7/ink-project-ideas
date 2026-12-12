# log-analysis-workbench fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated folder of 10 log files from five made-up services in four formats, 20,000 lines in total, with a side file giving the true time, level, service and message of each line. |
| 2 | A generated set of 50,000 records across five services and four levels, with 300 error records from the payments service whose message contains the word timeout. |
| 3 | A generated log file of 500,000 lines covering 24 hours in time order. |
| 4 | A generated log of 10,000 lines whose messages carry a duration, a user id and a status code in three different wordings, with the true values in a side file, plus a rule file of three rules. |
| 5 | A generated set of 200,000 request records with service, status code and duration fields, plus a small file of the exact totals per service worked out by the generator. |
| 6 | A generated folder of logs from five services holding 20,000 requests, each request id appearing in two to five files, with a side file listing every record per request. |
| 7 | A generated log of 200,000 lines made from 150 known message templates with random numbers, ids and paths filled in, with each line's template number in a side file. |
| 8 | A generated log covering 48 hours at a steady rate, with one 20-minute stretch where the error rate jumps tenfold. |
| 9 | A generated log folder of 100,000 lines with one rule file, plus a list of five queries with titles and notes. |
| 10 | A generated log set of five gigabytes across 20 files from five services, covering seven days. |
