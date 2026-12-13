# weather-record-quality-controller fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated network of 50 stations with 10 years of hourly records from seed 1, with daily and yearly cycles and passing weather systems shared between nearby stations, in which the generator removes and records 4,000 gaps from one hour to three months long. |
| 2 | The 50-station network with planted and recorded faults: 2,000 impossible values, 3,000 single-point spikes of 4 to 20 degrees, 800 short spikes of two or three points, 1,500 inconsistent element pairs, alongside 400 genuine sharp frontal temperature drops recorded as real weather. |
| 3 | The network with 600 planted stuck runs of 6 hours to 40 days across all elements, including 100 in conditions where a constant reading is genuine (calm nights for wind, saturated air for humidity), and the flags from the earlier checks to be stored. |
| 4 | A seeded generator of 300 awkward station records: a record of one value, one day, all missing, all identical, a year of 29 February dates, records crossing a century, a station on the date line, values at the exact limits; 60 damaged files; and five full networks with faults planted at the very start and end of records and right beside gaps. |
| 5 | A generated network of 200 stations over a region with hills and a coast, 10 years of hourly records, with planted and recorded faults too subtle for single-station checks: 3,000 moderate errors of 2 to 4 degrees, 150 slow drifts reaching 3 degrees over a month, and 200 regional cold snaps that are real. |
| 6 | The 200-station network with a further 6,000 artificial gaps cut from good data, from one hour to 60 days long, whose true values are held back for scoring. |
| 7 | Saved outputs for the 50-station and 200-station networks from every session so far: flag stores, caught-and-false tables, neighbour lists, filled series and daily and monthly summaries, taken before the reshaping. |
| 8 | A generated archive of 3,000 stations by 50 years hourly with planted faults, and stored flag stores, filled series and tables for a 100-station, 5-year slice taken before any change; timings come from an optimised build. |
| 9 | A generated network of 200 stations with 60 years of monthly values built from the hourly generator, a shared regional warming trend of a known size, and 350 planted and recorded shifts of 0.2 to 2 degrees, including pairs close together and shifts that hit several neighbours in the same year; plus a second network with no shifts at all. |
| 10 | The 200-station network with all planted faults, its last 60 days held back and fed in one day at a time as new files, and into those days the generator plants 20 new sensor failures, 5 late-arriving corrections to earlier days and 3 days where a file arrives twice. |
