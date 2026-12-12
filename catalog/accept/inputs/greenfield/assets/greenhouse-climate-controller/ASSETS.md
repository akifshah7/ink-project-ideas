# greenhouse-climate-controller fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A made-up weather table for one day at 15-minute steps (96 rows) with outside temperature swinging from 4 to 16 degrees and a midday sun peak of 700 W per square metre, plus a fixed heater and vent pattern. |
| 2 | A six-hour true-value trace for temperature, humidity, light and soil moisture at one-second steps (21,600 rows) with a step change at hour 3, read by four simulated sensors with set noise, lag, resolution and a 10-second sampling interval. |
| 3 | A generated spring day at one-minute steps (1,440 rows) with outside temperature from 3 to 22 degrees and strong midday sun, and a fixed setpoint of 20 degrees. |
| 4 | A generated humid day at one-minute steps with outside humidity of 85 to 95 percent, a humidity limit of 80 percent, and 4 beds starting at soil moisture of 20, 30, 40 and 50 percent with a dry threshold of 25. |
| 5 | A generated schedule file of four periods (night 16 degrees, morning warm-up 19, day 22, evening 18, each with a humidity target) and a generated mild day at one-minute steps. |
| 6 | A generated two-day run at one-minute steps with a fault file of 5 planted faults (stuck value at hour 6, drift from hour 12, dropout at hour 20, noise burst at hour 30, a jump at hour 40) spread over 3 temperature sensors and 1 humidity sensor. |
| 7 | A generated seven-day winter run at one-minute steps with a 40 kW heater, two pumps, two fans and 4 watered beds. |
| 8 | A generated calm night with constant outside temperature of 5 degrees and no sun, on which the heater steps from 0 to 50 percent at hour 2 and the response is logged at 10-second steps for 6 hours. |
| 9 | A generated 180-day weather series from a seed, moving from late-winter days averaging 2 degrees to summer days averaging 24, at 5-minute steps (51,840 rows). |
| 10 | A generated three-day run that produces an event log of about 2,000 entries: setpoint changes, actuator moves, 6 alarms, 2 overrides and 3 planted faults, each stamped with the simulated time. |
