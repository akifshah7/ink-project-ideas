# time-series-store fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated text file of 60,000 measurement lines covering 300 series (6 metrics, 10 hosts, 5 regions), 200 points each at 10-second spacing, for the exact counts. Plus samples/ghcn-daily/: real daily records for about 300 weather stations (station, date, kind of reading, value, quality flags, with days marked as missing), and the station list that comes with them. |
| 2 | A generated set of 100 series of 10,000 points each, with near-regular 10-second timestamps and slowly drifting decimal values. Plus samples/ghcn-daily/: the real daily series loaded earlier, with whole-number readings, long runs of zero rainfall and gaps of days or years. |
| 3 | A generated series of 100,000 points at 10-second spacing, of which the first 95,000 sit in closed blocks and the last 5,000 are still in memory. |
| 4 | A generated folder under scratch/ of 50 malformed measurement files, one fault each, with a note beside each of how many good points it still holds. |
| 5 | A generated year of 10-second data for 5 series, about 3.15 million points each, with values from a seeded daily wave. Plus a generated store with 120 days of data for 50 series and a fixed "now" at the end of the data, for the retention rules. |
| 6 | A generated set of 20 counter series and 20 gauge series with 5,000 points each, plus a file of 30 sample queries with expected first results. A generated set of 2,000 series for metrics "requests" and "errors" with labels host (200 values), region (5 values) and env (2 values). Plus samples/ghcn-daily/: the store built from the real station records, with station and country labels, for grouping checks against a separate script. |
| 7 | A generated store of 500 series with stored roll-ups and some late points, and a file of 200 saved queries of every kind so far with their outputs recorded before the tidy-up. |
| 8 | A generated day of processor-use data for 30 hosts at 10-second spacing, in which 3 hosts have a seeded stretch above 90% lasting 25 minutes. |
| 9 | A generated load under scratch/ of 100 million points over 20,000 series (20 metrics, 200 hosts, 5 regions) at 10-second spacing, plus a file of ten standard queries with answers saved from a small run where they can be worked out by a plain loop. |
| 10 | A generated store of 500 series with 20,000 points each, plus a file of 10 standard queries whose answers are saved as text. Plus samples/ghcn-daily/: the store built from the real station records, for a full round trip. |
