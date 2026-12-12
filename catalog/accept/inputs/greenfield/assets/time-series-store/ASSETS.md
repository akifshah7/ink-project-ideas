# time-series-store fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated text file of 60,000 measurement lines covering 300 series (6 metrics, 10 hosts, 5 regions), 200 points each at 10-second spacing. |
| 2 | A generated set of 100 series of 10,000 points each, with near-regular 10-second timestamps and slowly drifting decimal values. |
| 3 | A generated series of 100,000 points at 10-second spacing, of which the first 95,000 sit in closed blocks and the last 5,000 are still in memory. |
| 4 | A generated year of 10-second data for 5 series, about 3.15 million points each, with values from a seeded daily wave. |
| 5 | A generated set of 20 counter series and 20 gauge series with 5,000 points each, plus a file of 30 sample queries with expected first results. |
| 6 | A generated set of 2,000 series for metrics "requests" and "errors" with labels host (200 values), region (5 values) and env (2 values). |
| 7 | A generated store with 120 days of data for 50 series: raw 10-second points plus 1-minute and 1-hour roll-ups, with a fixed "now" at the end of the data. |
| 8 | A generated stream of 100,000 points for 20 series in which 10% arrive up to 5 minutes late and 2,000 are exact repeats. |
| 9 | A generated day of processor-use data for 30 hosts at 10-second spacing, in which 3 hosts have a seeded stretch above 90% lasting 25 minutes. |
| 10 | A generated store of 500 series with 20,000 points each, plus a file of 10 standard queries whose answers are saved as text. |
