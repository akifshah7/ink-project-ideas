# greenhouse-climate-controller — Greenhouse climate controller

## Persona

Controls technician who runs each feature against simulated days with known conditions and reports the numbers the run produced.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: Start with a CMake C executable and a CTest smoke test that prints the project name and a local smoke check. Use only the C standard library.

## Product thinking

I am a controls technician and I need controller logic for a greenhouse that I can test at my desk against a simulated house before it goes anywhere near real equipment. The difficulty is that everything is coupled and slow: heating dries the air, opening vents to cool also dumps humidity and heat, the sun swings the load through the day, sensors drift, stick and drop out, and actuators have limits and wear out if switched too often. The product needs a greenhouse and weather model with a simulated clock, sensor reading and filtering, heating, vent, humidity and irrigation control, daily schedules, fault handling, energy accounting, tuning tools, season-long runs, and event logs with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Greenhouse model and clock** (add) | Start with a simulated greenhouse: air temperature inside that responds to outside temperature, sunshine, a heater and vents, stepped by a simulated clock. Run one day with made-up weather and print the inside temperature every 15 minutes. | The run prints 96 lines of time and inside temperature; the value rises while the sun is up, is higher with the heater on than off for the same weather, and the same input gives identical output twice. | A made-up weather table for one day at 15-minute steps (96 rows) with outside temperature swinging from 4 to 16 degrees and a midday sun peak of 700 W per square metre, plus a fixed heater and vent pattern. | See S1 | None new |
| 2 | **Sensor reading and filtering** (add) | The controller must not see the true values. Add simulated sensors for temperature, humidity, light and soil moisture that have noise, a slow response, limited resolution and a sampling interval, and show true against measured values. | A table prints true and measured values every 10 seconds; the measured values are multiples of the sensor resolution, their scatter matches the set noise within 10 percent, and after the step the measured value reaches 63 percent of the change at the set lag time. | A six-hour true-value trace for temperature, humidity, light and soil moisture at one-second steps (21,600 rows) with a step change at hour 3, read by four simulated sensors with set noise, lag, resolution and a 10-second sampling interval. | See S2 | None new |
| 3 | **Heating and vent control** (add) | Now the first control loops. Hold the inside temperature at a setpoint using the heater when cold and the vents when hot, and run a day showing setpoint, temperature, heater output and vent opening. | The table lists setpoint, temperature, heater output and vent opening each 15 minutes; the heater is on during the cold night hours, the vents are open during the sunny hours, and the temperature stays within 2 degrees of the setpoint for most of the day. | A generated spring day at one-minute steps (1,440 rows) with outside temperature from 3 to 22 degrees and strong midday sun, and a fixed setpoint of 20 degrees. | See S3 | None new |
| 4 | **Humidity and irrigation** (add) | Add humidity control and watering. Keep humidity below a limit by venting, and with a little heat when venting alone is not enough, and water each bed when its soil gets dry. | Inside humidity stays under the limit for at least 95 percent of rows with the vents and then a small heater output shown as the means, and each bed is watered only after its moisture falls below 25. | A generated humid day at one-minute steps with outside humidity of 85 to 95 percent, a humidity limit of 80 percent, and 4 beds starting at soil moisture of 20, 30, 40 and 50 percent with a dry threshold of 25. | See S4 | None new |
| 5 | **Day schedules and setpoints** (add) | Setpoints change through the day. Let me write a schedule file with periods such as night, morning warm-up, day and evening, each with temperature and humidity targets, and have the controller follow it. | The setpoint column in the output equals the schedule's value for the period at every row, and it changes at the four times written in the file. | A generated schedule file of four periods (night 16 degrees, morning warm-up 19, day 22, evening 18, each with a humidity target) and a generated mild day at one-minute steps. | See S5 | None new |
| 6 | **Sensor fault handling** (add) | Sensors fail. Let me inject faults into the simulation (stuck value, slow drift, dropout, noise burst, a jump) at chosen times, and have the controller notice and react safely. | The log reports a fault against the right sensor for each of the 5 planted faults, and the true inside temperature stays between 10 and 30 degrees for the whole run. | A generated two-day run at one-minute steps with a fault file of 5 planted faults (stuck value at hour 6, drift from hour 12, dropout at hour 20, noise burst at hour 30, a jump at hour 40) spread over 3 temperature sensors and 1 humidity sensor. | See S6 | None new |
| 7 | **Energy accounting** (add) | I need to know what it costs to run. Count the heating energy, pump and fan electricity and water used, per hour and per day, and print a daily table. | A daily table of 7 rows prints heating energy, pump and fan electricity and water used, and each day's figures equal the sum of that day's 24 hourly rows. | A generated seven-day winter run at one-minute steps with a 40 kW heater, two pumps, two fans and 4 watered beds. | See S7 | None new |
| 8 | **Controller tuning** (add) | Help me tune the loops. Run a step test on the simulated house, measure the delay and the response speed, and suggest controller settings from them. | The output prints the measured delay, time constant and gain, each within 10 percent of the values worked out from the house settings, followed by suggested controller settings. | A generated calm night with constant outside temperature of 5 degrees and no sun, on which the heater steps from 0 to 50 percent at hour 2 and the response is logged at 10-second steps for 6 hours. | See S8 | None new |
| 9 | **Season-long runs** (add) | Run a whole growing season of 180 days with generated weather that changes from late winter to summer, and print a weekly summary of temperatures, humidity, energy, water and alarms. | The summary prints 26 weekly rows with inside temperature low, average and high, humidity, energy, water and alarm count; weekly heating energy is higher in the first month than the last, and the same seed gives the same table. | A generated 180-day weather series from a seed, moving from late-winter days averaging 2 degrees to summer days averaging 24, at 5-minute steps (51,840 rows). | See S9 | None new |
| 10 | **Event logs and reports** (add) | Record everything the controller does in an event log: setpoint changes, actuator moves, alarms, overrides and faults, each with the simulated time. Then answer questions from the log. | Every log line has a time, kind and detail, the times never go backwards, and the counts of each kind printed by the question command equal counts made with a plain text search. | A generated three-day run that produces an event log of about 2,000 entries: setpoint changes, actuator moves, 6 alarms, 2 overrides and 3 planted faults, each stamped with the simulated time. | See S10 | None new |

## Session plans

### S1 — Greenhouse model and clock (add)

**Turn-1 intent:** Start with a simulated greenhouse: air temperature inside that responds to outside temperature, sunshine, a heater and vents, stepped by a simulated clock. Run one day with made-up weather and print the inside temperature every 15 minutes.

**Fixtures:** A made-up weather table for one day at 15-minute steps (96 rows) with outside temperature swinging from 4 to 16 degrees and a midday sun peak of 700 W per square metre, plus a fixed heater and vent pattern.

**Hidden checks:** The run prints 96 lines of time and inside temperature; the value rises while the sun is up, is higher with the heater on than off for the same weather, and the same input gives identical output twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add thermal mass, so the floor and structure store heat and the house cools slowly after sunset, and show the difference in the night curve. | A side-by-side night table with and without thermal mass shows the inside temperature two hours after sunset is higher with mass, and the fall per hour is smaller. |
| If the night curve looks right | Add humidity to the model: plants give off moisture with light, venting swaps inside air for outside air, and water condenses on cold glass. | The printed humidity rises during light hours with vents shut, drops within the next steps after vents open to drier outside air, and a condensation amount above zero appears when the glass is colder than the dew point. |
| Once humidity responds sensibly | Make a weather generator with a seed that produces a realistic day for a chosen month: temperature swing, sun with passing cloud, wind and outside humidity. | The generator with a month and a seed writes the same 96-row day twice, a July day is warmer on average than a January day, and all values stay inside stated limits such as humidity 0 to 100. |
| If generated days look plausible | Check the model against cases with a known answer: no sun and no heat settles to outside temperature, and a fixed heater power settles to a value I can work out by hand. | With no sun and no heat the inside value ends within 0.1 degree of outside after a long run, and with a fixed 10 kW heater it settles within 0.1 degree of the hand-worked value printed beside it. |
| Once the known cases match | Let the house be described in a settings file (floor area, glass area, volume, heater size, vent area, leakiness) and reject values that make no physical sense. | A settings file with six values loads and changes the result, and files with a negative volume, zero glass area or leakiness above its limit are each refused with the name of the bad value. |
| If a small time step is slow | Run a 30-day simulation at a one-second step fast enough to be practical and report the time. | A 30-day run at a one-second step prints its elapsed time, and its 15-minute samples agree with a slower reference run within 0.01 degree. |

### S2 — Sensor reading and filtering (add)

**Turn-1 intent:** The controller must not see the true values. Add simulated sensors for temperature, humidity, light and soil moisture that have noise, a slow response, limited resolution and a sampling interval, and show true against measured values.

**Fixtures:** A six-hour true-value trace for temperature, humidity, light and soil moisture at one-second steps (21,600 rows) with a step change at hour 3, read by four simulated sensors with set noise, lag, resolution and a 10-second sampling interval.

**Hidden checks:** A table prints true and measured values every 10 seconds; the measured values are multiples of the sensor resolution, their scatter matches the set noise within 10 percent, and after the step the measured value reaches 63 percent of the change at the set lag time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add filtering to smooth the noise, with a choice of a moving average, a median and a first-order smoother, and report the noise left and the delay added by each. | A three-row table prints the noise left and the delay added by each filter, and each filter leaves less noise than the raw signal. |
| If the filter trade-off is shown | Reject single wild readings before filtering and count how many were thrown out. | With 25 planted wild readings in the trace the counter reports 25 thrown out, and the filtered output never moves by more than the set limit at those times. |
| Once spikes are rejected | Use three temperature sensors and take the middle value, and show that one sensor reading 10 degrees wrong does not move the result. | With one of three sensors offset by 10 degrees for an hour, the middle-value output stays within the noise band of the true value throughout. |
| If the middle-value vote works | Compute derived values the controller needs: the dew point and the drying power of the air, from temperature and humidity, checked against hand-worked values. | For five temperature and humidity pairs the printed dew point and drying power match hand-worked values listed beside them within 0.1 degree and 0.01 kPa. |
| Once derived values are right | Add a calibration table per sensor (offset and scale) loaded from a file, and report a sensor whose raw values leave its physical range. | A calibration file with offset and scale for 4 sensors changes the readings as computed by hand, and a sensor whose raw value implies 140 percent humidity is reported by name. |
| If filter state misbehaves after a gap in readings | Handle missed samples and restarts so the filtered value never jumps or carries stale data. | After a planted 10-minute gap and after a restart, the first filtered value equals the first fresh reading rather than the old one, and the largest single-step jump printed is within the normal noise band. |

### S3 — Heating and vent control (add)

**Turn-1 intent:** Now the first control loops. Hold the inside temperature at a setpoint using the heater when cold and the vents when hot, and run a day showing setpoint, temperature, heater output and vent opening.

**Fixtures:** A generated spring day at one-minute steps (1,440 rows) with outside temperature from 3 to 22 degrees and strong midday sun, and a fixed setpoint of 20 degrees.

**Hidden checks:** The table lists setpoint, temperature, heater output and vent opening each 15 minutes; the heater is on during the cold night hours, the vents are open during the sunny hours, and the temperature stays within 2 degrees of the setpoint for most of the day.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Report control quality numbers for the day: average error, largest overshoot, time spent more than one degree off, and how often each actuator changed. | A summary prints average error, largest overshoot, minutes more than one degree off and the switch count for each actuator, and the minutes figure matches a recount from the minute table. |
| If the numbers are reported | Stop heater and vents fighting each other: add a neutral band between heating and venting and show that both are never active together. | Across all 1,440 rows there is no row with heater output above zero and vent opening above zero together, and the printed overlap count is 0. |
| Once the fight is gone | Respect actuator limits: the heater has a minimum on time and off time, the vent motor moves at a limited speed, and the loop must not wind up while an output is at its limit. | The shortest heater on and off stretches in the log are at least the set minimum times, the vent never moves faster than its limit per minute, and after an hour at full output the heater drops within a few minutes once the error changes sign. |
| If limits are respected without wind-up | Stage two heaters so the second only comes on when the first is not enough, sharing run hours evenly. | Heater 2 runs only in rows where heater 1 is at full output, and over a 10-day run the two run-hour totals differ by less than 5 percent. |
| Once staging works | Close the vents when wind is strong or it rains, and limit the opening when it is freezing outside, and show the rule taking over in a stormy sample day. | On a generated stormy day the vent opening is 0 in every row where wind exceeds the limit or rain is on, is capped while outside is below freezing, and the log names the rule each time it takes over. |
| If the loop oscillates on a day with passing cloud | Add a feed-forward from the light sensor so the controller reacts to the sun before the temperature moves, and show the improvement. | On a day with 20 passing clouds the printed temperature swing and the vent movement total are both smaller with feed-forward than without. |

### S4 — Humidity and irrigation (add)

**Turn-1 intent:** Add humidity control and watering. Keep humidity below a limit by venting, and with a little heat when venting alone is not enough, and water each bed when its soil gets dry.

**Fixtures:** A generated humid day at one-minute steps with outside humidity of 85 to 95 percent, a humidity limit of 80 percent, and 4 beds starting at soil moisture of 20, 30, 40 and 50 percent with a dry threshold of 25.

**Hidden checks:** Inside humidity stays under the limit for at least 95 percent of rows with the vents and then a small heater output shown as the means, and each bed is watered only after its moisture falls below 25.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a soil model per bed: water drains, plants drink more in strong light, and the moisture sensor lags behind the truth. | Per-bed tables show moisture falling faster in bright hours than at night, falling after watering stops through drainage, and the sensor value trailing the true value by the set lag. |
| If the soil responds sensibly | Water in pulses with a soak time between them so the sensor can catch up, and show that the bed does not get flooded. | The watering log shows pulses separated by at least the soak time, and the true moisture of every bed stays below the flood level of 60 percent all day. |
| Once pulse watering works | Handle several beds on one pump that can feed only two valves at a time, queueing the rest fairly. | With 6 beds dry at once, the valve log never shows more than 2 valves open together and every bed is served within a stated number of minutes, in request order. |
| If the valve queue works | Add misting to raise humidity when the air is too dry, and stop misting and dehumidifying from running against each other. | On a generated dry day misting starts when humidity drops below the low limit, and no row has misting and dehumidifying active together. |
| Once the two do not fight | Prevent condensation: when the glass temperature nears the dew point, act early and log the risk minutes for the night. | For a cold clear night the log counts the minutes when glass temperature was within 1 degree of the dew point, and that count is lower with early action than without. |
| If temperature and humidity loops disturb each other | Decide which one wins in each situation, write the rule down in the output, and show a day where the conflict arises. | The output prints the priority rule as a line of text, and on a day built to cause the conflict each conflicting row shows the winning loop named in agreement with the rule. |

### S5 — Day schedules and setpoints (add)

**Turn-1 intent:** Setpoints change through the day. Let me write a schedule file with periods such as night, morning warm-up, day and evening, each with temperature and humidity targets, and have the controller follow it.

**Fixtures:** A generated schedule file of four periods (night 16 degrees, morning warm-up 19, day 22, evening 18, each with a humidity target) and a generated mild day at one-minute steps.

**Hidden checks:** The setpoint column in the output equals the schedule's value for the period at every row, and it changes at the four times written in the file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Move between periods with a ramp of a chosen rate instead of a step, and show the heater is not slammed on at the change. | With a ramp of 2 degrees per hour the setpoint never changes faster than that between rows, and the heater's peak output at the morning change is lower than with a step. |
| If ramps work | Tie periods to sunrise and sunset computed from the date and latitude, instead of fixed clock times, and print the times for a few dates. | Sunrise and sunset print for four dates at latitude 52, day length is longest in June and shortest in December, and the period start times in the run follow those times. |
| Once sun-based periods work | Raise the day temperature target a little when the light is strong, within limits, and show the setpoint actually used. | On a bright day the setpoint used is higher than the base target during high-light rows, never by more than the stated limit, and equals the base target on a dull day. |
| If light-based adjustment works | Report schedule mistakes with line numbers: overlapping periods, gaps, a night target above the day target limit, missing values. | Four broken schedules (overlap, gap, night target above the limit, missing value) each give a message with the line number, and the controller keeps the last good schedule. |
| Once bad schedules are explained | Support different schedules by crop stage and by date range, and show the handover on the day the stage changes. | With two crop stages switching on day 6 of a 10-day run, the setpoints for days 1 to 5 match the first schedule and days 6 to 10 the second, and the log records the handover time. |
| If a manual override is needed | Let me force a setpoint or an output for a set time, return to automatic afterwards, and record who-did-what in the log. | A forced setpoint of 25 degrees for 30 minutes holds for exactly that long, automatic control resumes afterwards, and the log has start and end entries with the operator name given in the command. |

### S6 — Sensor fault handling (add)

**Turn-1 intent:** Sensors fail. Let me inject faults into the simulation (stuck value, slow drift, dropout, noise burst, a jump) at chosen times, and have the controller notice and react safely.

**Fixtures:** A generated two-day run at one-minute steps with a fault file of 5 planted faults (stuck value at hour 6, drift from hour 12, dropout at hour 20, noise burst at hour 30, a jump at hour 40) spread over 3 temperature sensors and 1 humidity sensor.

**Hidden checks:** The log reports a fault against the right sensor for each of the 5 planted faults, and the true inside temperature stays between 10 and 30 degrees for the whole run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Detect each fault kind with its own test: no change for too long, change too fast, out of range, disagreement with the other sensors, and report the detection delay. | A table lists each fault kind with the test that caught it and the detection delay in minutes, with every delay below its stated limit. |
| If the faults are detected | When a temperature sensor is declared bad, carry on with the remaining ones; with none left, fall back to a safe fixed pattern for heater and vents. | With one sensor bad the control value equals the middle of the remaining ones, and with all three bad the heater and vent outputs follow the fixed fallback pattern exactly while true temperature stays above 8 degrees. |
| Once the fallback holds the house safe | Catch slow drift by comparing against what the model expects from the weather and the actuator outputs. | A drift of 0.2 degrees per hour planted on all three sensors alike is flagged by the model comparison within 24 hours, while a fault-free run of the same days flags nothing. |
| If drift is caught | Add actuator faults too: a vent that does not move, a heater that stays off, a valve stuck open, found from the missing response. | Three planted actuator faults (vent stuck, heater dead, valve stuck open) are each reported by name within the stated time, with the expected and measured response printed. |
| Once actuator faults are found | Rank alarms by severity, avoid repeating the same alarm every minute, and clear an alarm only after the value has been good for a while. | For a fault lasting 3 hours the log shows one raise entry and one clear entry rather than 180, the alarm list is sorted by severity, and the clear time is at least the hold time after the value turned good. |
| If a healthy sensor is wrongly declared bad in some run | Report the false alarm rate over 100 seeded fault-free days and adjust the tests to bring it down. | The false alarm count over 100 seeded fault-free days is printed before and after the change, the second is lower, and the 5 planted faults are still all detected. |

### S7 — Energy accounting (add)

**Turn-1 intent:** I need to know what it costs to run. Count the heating energy, pump and fan electricity and water used, per hour and per day, and print a daily table.

**Fixtures:** A generated seven-day winter run at one-minute steps with a 40 kW heater, two pumps, two fans and 4 watered beds.

**Hidden checks:** A daily table of 7 rows prints heating energy, pump and fan electricity and water used, and each day's figures equal the sum of that day's 24 hourly rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a price table with different rates by time of day and report the daily cost split by heater, pumps and fans. | With a price table of three rate bands the daily cost splits into heater, pumps and fans, and one day's heater cost matches a hand sum of hourly energy times the hourly rate. |
| If the cost table prints | Show where the heat went: lost through the glass, lost through the vents, lost to leaks, stored in the structure, with the totals adding up to the input. | The heat balance prints five parts per day (glass, vents, leaks, stored, input) and the first four add up to the input within 0.5 percent. |
| Once the heat balance closes | Add a thermal screen that is drawn at night to cut losses, with its own control rule, and report the saving. | With the screen drawn between sunset and sunrise the glass loss at night is lower, and the weekly heating total is printed for both cases with the saving in percent. |
| If the screen saves energy | Shift heating into cheap hours where the thermal mass allows it without leaving the allowed temperature band, and show cost before and after. | The cost with load shifting is lower than without, heating energy during cheap hours is higher, and the temperature never leaves the allowed band in any row. |
| Once load shifting works | Add a daily energy budget: when it is nearly used up, relax the setpoints within limits and log every relaxation. | With a daily budget of 300 kWh the log lists each relaxation with time and new setpoint, setpoints never go below the stated floor, and daily energy stays at or under the budget on days it was reachable. |
| If the totals drift from the model over a long run | Find the rounding or step-size cause and make the accounts agree to a tight margin. | Over a 180-day run the difference between the summed accounts and the model's own energy total is printed before and after the fix, and afterwards it is below 0.01 percent. |

### S8 — Controller tuning (add)

**Turn-1 intent:** Help me tune the loops. Run a step test on the simulated house, measure the delay and the response speed, and suggest controller settings from them.

**Fixtures:** A generated calm night with constant outside temperature of 5 degrees and no sun, on which the heater steps from 0 to 50 percent at hour 2 and the response is logged at 10-second steps for 6 hours.

**Hidden checks:** The output prints the measured delay, time constant and gain, each within 10 percent of the values worked out from the house settings, followed by suggested controller settings.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Apply the suggested settings and report overshoot, settling time and actuator movement against the old settings. | A two-row table compares old and suggested settings on a setpoint step of 3 degrees, giving overshoot, settling time and total actuator movement for each. |
| If the suggested settings are better | Search for the best settings automatically over a set of test days, scoring error, actuator wear and energy with weights I choose. | The search over 5 generated test days prints the best settings and their score, the score is no worse than that of the suggested settings, and changing the weights changes the winner. |
| Once the search runs | Check the tuned settings on a different house (twice the glass, half the heater) and on a windy cold day, and report where they fail. | A table of three cases (original house, altered house, windy cold day) prints the control quality numbers and marks each case that breaks a stated limit. |
| If the settings are too fragile | Switch between sets of settings for night, calm day and bright day, without a bump in the output at the switch. | With three settings sets, the controller output changes by less than 1 percent across each switch moment in the log, and the active set is named in every row. |
| Once switching is smooth | Run a relay test that makes the loop swing gently, and derive settings from the swing size and period as a second method. | The relay test prints the swing size and period, the swing stays within 1 degree, and the derived settings are printed beside the step-test ones. |
| If the search over many days is slow | Speed it up and report the time for 200 candidate settings over 10 days each. | The 200-candidate search over 10 days each prints its time before and after the speed-up and picks the same best settings both times. |

### S9 — Season-long runs (add)

**Turn-1 intent:** Run a whole growing season of 180 days with generated weather that changes from late winter to summer, and print a weekly summary of temperatures, humidity, energy, water and alarms.

**Fixtures:** A generated 180-day weather series from a seed, moving from late-winter days averaging 2 degrees to summer days averaging 24, at 5-minute steps (51,840 rows).

**Hidden checks:** The summary prints 26 weekly rows with inside temperature low, average and high, humidity, energy, water and alarm count; weekly heating energy is higher in the first month than the last, and the same seed gives the same table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a simple crop growth figure that builds up with light and suitable temperature and is set back by stress hours, and report it per week. | A growth column appears per week, it never falls in weeks without stress hours, and a run with a 5-day forced cold spell ends with a lower final figure than the plain run. |
| If growth responds to conditions | Scatter realistic trouble through the season with a seed: sensor faults, a pump failure, a cold snap, a heat wave, a power cut, and report how each was handled. | The season report lists each planted trouble (at least 6 from the seed) with start time, the controller's response and the outcome, and the run reaches day 180. |
| Once the troubled season completes | Save the full state at any day and resume from it, giving exactly the same result as an unbroken run. | A run saved at day 90 and resumed produces a weekly table byte-identical to the unbroken run. |
| Once the saved file reopens | Compare two control strategies over the same season and print cost, growth, stress hours and actuator switch counts for both. | A two-column table prints cost, growth, stress hours and switch counts for both strategies on the same weather, with the differences shown. |
| If strategies can be compared | Repeat a season over 20 weather seeds and report the average and the worst case for each figure. | For each figure the output prints the average and the worst case over 20 seeds, and the worst case is never better than the average. |
| If a season at fine time steps is slow | Make it faster and report the time for one 180-day run. | One 180-day run prints its time before and after the speed-up, and the weekly table is unchanged within the stated rounding. |

### S10 — Event logs and reports (add)

**Turn-1 intent:** Record everything the controller does in an event log: setpoint changes, actuator moves, alarms, overrides and faults, each with the simulated time. Then answer questions from the log.

**Fixtures:** A generated three-day run that produces an event log of about 2,000 entries: setpoint changes, actuator moves, 6 alarms, 2 overrides and 3 planted faults, each stamped with the simulated time.

**Hidden checks:** Every log line has a time, kind and detail, the times never go backwards, and the counts of each kind printed by the question command equal counts made with a plain text search.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Let me filter the log by time range, kind and severity, and print the story of one alarm from first sign to clearing. | A filter for day 2, kind alarm, severity high returns only matching lines, and the story of one alarm prints its first sign, raise, any repeats and its clearing in time order. |
| If log queries work | Write measurements to a compact data file at a chosen interval and read back any time range as a table. | The data file written at a one-minute interval holds 4,320 rows, and reading back hours 30 to 36 returns 361 rows equal to the values in the run output. |
| Once the saved file reopens | Cope with a log cut off by a power failure: recover everything up to the break and say what was lost. | A log cut off mid-entry is opened with every complete entry before the break returned, and the message states the last good time and that the final entry was lost. |
| If recovery works | Produce a daily and a weekly report as text: time inside the target band, energy and water, alarms and the worst hour with its cause. | The daily and weekly text reports print time inside the band, energy, water, alarm counts and the worst hour with a cause, and the daily totals add up to the weekly ones. |
| Once the reports print | Draw a day's temperature, setpoint and actuator curves to a picture file and print facts measured from the file, such as its size and the number of plotted points per curve. | The picture file exists with the stated width and height read from its header, and the printed point count per curve is 1,440 for a day at one-minute steps. |
| If a season's log is large | Rotate and compress old log files, report sizes before and after, and keep queries across files working. | A generated 180-day log is split into rotated compressed files with sizes printed before and after, and a query spanning two files returns the same lines as on the unrotated log. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
