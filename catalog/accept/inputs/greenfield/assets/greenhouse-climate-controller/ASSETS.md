# greenhouse-climate-controller fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A made-up weather table for one day at 15-minute steps (96 rows) with outside temperature swinging from 4 to 16 degrees and a midday sun peak of 700 W per square metre, plus a fixed heater and vent pattern. |
| 2 | A six-hour true-value trace for temperature, humidity, light and soil moisture at one-second steps (21,600 rows) with a step change at hour 3, read by four simulated sensors with set noise, lag, resolution and a 10-second sampling interval. |
| 3 | A generated spring day at one-minute steps (1,440 rows) with outside temperature from 3 to 22 degrees and strong midday sun, and a fixed setpoint of 20 degrees. |
| 4 | 24 saved outputs in scratch/before/: 8 generated days (spring, humid, dry, stormy, passing cloud, cold clear night, hot, mild), each with its minute table, quality summary and watering log, captured before the tidy-up starts. |
| 5 | A generated schedule file of four periods (night 16 degrees, morning warm-up 19, day 22, evening 18, each with a humidity target) and a generated mild day at one-minute steps. |
| 6 | A generated two-day run at one-minute steps with a fault file of 5 planted faults (stuck value at hour 6, drift from hour 12, dropout at hour 20, noise burst at hour 30, a jump at hour 40) spread over 3 temperature sensors and 1 humidity sensor. |
| 7 | A generated folder scratch/broken/ of at least 50 malformed files spread over the five file kinds, each with a one-line note of the expected message, plus the good versions as a control group. |
| 8 | A generated seven-day winter run at one-minute steps with a 40 kW heater, two pumps, two fans and 4 watered beds. |
| 9 | A generated 180-day weather series from a fixed seed and the 10 generated test days of the search in scratch/speed/, with the 180-day 15-minute table and the search's result table saved before the pass. |
| 10 | A generated 180-day weather series from a seed, moving from late-winter days averaging 2 degrees to summer days averaging 24, at 5-minute steps (51,840 rows). |
