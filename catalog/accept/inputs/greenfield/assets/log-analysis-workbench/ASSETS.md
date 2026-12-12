# log-analysis-workbench fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | samples/nasa-http/: about 200,000 real request lines from the July 1995 file and about 200,000 from the August 1995 file, in access-log style. Plus a generated folder of 10 log files from five made-up services in four formats, 20,000 lines in total, with a side file giving the true time, level, service and message of each line, for the exact checks. |
| 2 | A generated set of 50,000 records across five services and four levels, with 300 error records from the payments service whose message contains the word timeout. |
| 3 | A generated log file of 500,000 lines covering 24 hours in time order. |
| 4 | samples/nasa-http/: the real July and August 1995 request lines, used whole. Plus a generated folder of broken inputs: empty files, a file cut off mid-line, one line of 100 megabytes, stray non-text bytes, a compressed file cut short, a rotated set missing its second member; and a harness that can stop the index command after any chosen write. |
| 5 | samples/nasa-http/: the real July and August 1995 request lines, for rules that extract method, path, status code and reply size. Plus a generated log of 10,000 lines whose messages carry a duration, a user id and a status code in three different wordings with the true values in a side file and a rule file of three rules, and a generated set of 200,000 request records with service, status code and duration fields and the exact totals per service worked out by the generator. |
| 6 | A generated folder of logs from five services holding 20,000 requests, each request id appearing in two to five files, with a side file listing every record per request. |
| 7 | samples/nasa-http/: the real request lines, plus the generated five-service folder, the 200,000-record totals set and the 20,000-request join folder; 60 saved command runs across them (filters, time windows, context output, extraction, totals, histograms, two-way tables, request lookups and timelines) with full output stored before the tidy-up. |
| 8 | samples/nasa-http/: the real July and August 1995 request lines, for traffic drops and silences in real data. Plus a generated log of 200,000 lines made from 150 known message templates with random numbers, ids and paths filled in and each line's template number in a side file, and a generated log covering 48 hours at a steady rate with one 20-minute stretch where the error rate jumps tenfold. |
| 9 | A generated log folder of 100,000 lines with one rule file, plus a list of five queries with titles and notes. |
| 10 | samples/nasa-http/: the real July and August 1995 request lines, included unchanged as one service's files. Plus a generated log set of five gigabytes across 20 files from five services covering seven days, with the counts the generator recorded for each measured operation. |
