# greenhouse-climate-controller — Greenhouse climate controller

## Persona

Controls technician who runs each feature against simulated days with known conditions and reports the numbers the run produced.

## Stack

- Language: C
- Build: cmake -S . -B build && cmake --build build
- Test: ctest --test-dir build --output-on-failure
- Marker: CMakeLists.txt
- Starter: The starting folder is a CMake C executable named greenctl with one CTest smoke test: `greenctl selfcheck` steps a small built-in house through one simulated hour with no sun and no heat and prints the inside temperature at the start and at the end, which must have moved towards the outside value. Use only the C standard library, with no network access. Generated weather tables, fault files, schedules, logs and timing data go in scratch/, which is not kept in the repository; the few short fixed days that tests rely on live in tests/data/.

## Product thinking

I am a controls technician and I need controller logic for a greenhouse that I can test at my desk against a simulated house before it goes anywhere near real equipment. The difficulty is that everything is coupled and slow: heating dries the air, opening vents to cool also dumps humidity and heat, the sun swings the load through the day, sensors drift, stick and drop out, and actuators have limits and wear out if switched too often. The product needs a greenhouse and weather model with a simulated clock, sensor reading and filtering, heating, vent, humidity and irrigation control, daily schedules, fault handling, energy accounting, tuning tools, season-long runs, and event logs with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Greenhouse model and clock** (add) | Please build greenctl with me: greenhouse climate controller logic in C that can be tested against a simulated house before it goes anywhere near real equipment. Start with a simulated greenhouse: air temperature inside that responds to outside temperature, sunshine, a heater and vents, stepped by a simulated clock. Run one day with made-up weather and print the inside temperature every 15 minutes. | The run prints 96 lines of time and inside temperature; the value rises while the sun is up, is higher with the heater on than off for the same weather, and the same input gives identical output twice. | A made-up weather table for one day at 15-minute steps (96 rows) with outside temperature swinging from 4 to 16 degrees and a midday sun peak of 700 W per square metre, plus a fixed heater and vent pattern. | See S1 | None new |
| 2 | **Sensor reading and filtering** (add) | The controller must not see the true values. Add simulated sensors for temperature, humidity, light and soil moisture that have noise, a slow response, limited resolution and a sampling interval, and show true against measured values. | A table prints true and measured values every 10 seconds; the measured values are multiples of the sensor resolution, their scatter matches the set noise within 10 percent, and after the step the measured value reaches 63 percent of the change at the set lag time. | A six-hour true-value trace for temperature, humidity, light and soil moisture at one-second steps (21,600 rows) with a step change at hour 3, read by four simulated sensors with set noise, lag, resolution and a 10-second sampling interval. | See S2 | None new |
| 3 | **Heating, vent, humidity and irrigation control** (add) | Now the first control loops. Hold the inside temperature at a setpoint using the heater when cold and the vents when hot, and run a day showing setpoint, temperature, heater output and vent opening. Once temperature holds, this session moves on to humidity and to watering the beds. | The table lists setpoint, temperature, heater output and vent opening each 15 minutes; the heater is on during the cold night hours, the vents are open during the sunny hours, and the temperature stays within 2 degrees of the setpoint for most of the day. | A generated spring day at one-minute steps (1,440 rows) with outside temperature from 3 to 22 degrees and strong midday sun, and a fixed setpoint of 20 degrees. | See S3 | None new |
| 4 | **Tidying the control loops and actuators** (refactor) | The control code has grown one loop at a time: heating, venting, dehumidifying and watering each read the sensors in their own way, each carry their own copy of minimum on and off times, speed limits and wind-up protection, and the rule for which loop wins is spread through many conditions. Before schedules and fault handling go on top, give me one common shape for a control loop, one for an actuator with its limits, and one place that settles conflicts between loops. Afterwards, adding a loop or an actuator, or feeding a loop its setpoint from somewhere else, should be a small local change. Nothing in the output may change. | The same 24 outputs are byte-identical after the tidy-up, the whole test suite passes, the reply states how many copies of the limit and wind-up code existed before and that one remains, and the notes on how the program is organised are brought up to date. | 24 saved outputs in scratch/before/: 8 generated days (spring, humid, dry, stormy, passing cloud, cold clear night, hot, mild), each with its minute table, quality summary and watering log, captured before the tidy-up starts. | See S4 | None new |
| 5 | **Day schedules and setpoints** (add) | Setpoints change through the day. Let me write a schedule file with periods such as night, morning warm-up, day and evening, each with temperature and humidity targets, and have the controller follow it. | The setpoint column in the output equals the schedule's value for the period at every row, and it changes at the four times written in the file. | A generated schedule file of four periods (night 16 degrees, morning warm-up 19, day 22, evening 18, each with a humidity target) and a generated mild day at one-minute steps. | See S5 | None new |
| 6 | **Sensor fault handling** (add) | Sensors fail. Let me inject faults into the simulation (stuck value, slow drift, dropout, noise burst, a jump) at chosen times, and have the controller notice and react safely. | The log reports a fault against the right sensor for each of the 5 planted faults, and the true inside temperature stays between 10 and 30 degrees for the whole run. | A generated two-day run at one-minute steps with a fault file of 5 planted faults (stuck value at hour 6, drift from hour 12, dropout at hour 20, noise burst at hour 30, a jump at hour 40) spread over 3 temperature sensors and 1 humidity sensor. | See S6 | None new |
| 7 | **Hardening the controller** (reliability) | This logic is meant to end up near real equipment, so go looking for faults in it yourself and fix what you find, each fix with a test that would have caught it. Start with the files: house settings, sensor calibration, schedule, fault file and weather table, each malformed in every way you can think of (empty, cut off, wrong separators, text where a number belongs, values out of range, rows out of time order, repeated names). Each must give a clear message with the line, and the controller must never run on half-loaded settings. Tell me what you found. | Each of the 50 malformed files is refused with a message naming the file, line and fault and a failure exit code, none causes a crash or a run on partial settings, the reply lists every fault found beside the test added for it, and the whole test suite passes. | A generated folder scratch/broken/ of at least 50 malformed files spread over the five file kinds, each with a one-line note of the expected message, plus the good versions as a control group. | See S7 | None new |
| 8 | **Energy accounting and tuning tools** (add) | I need to know what it costs to run. Count the heating energy, pump and fan electricity and water used, per hour and per day, and print a daily table. With costs visible, the second half of this session is about tuning the loops properly. | A daily table of 7 rows prints heating energy, pump and fan electricity and water used, and each day's figures equal the sum of that day's 24 hourly rows. | A generated seven-day winter run at one-minute steps with a 40 kW heater, two pumps, two fans and 4 watered beds. | See S8 | None new |
| 9 | **Speed pass on long runs and the tuning search** (optimise) | The tuning search simulates thousands of days and season runs are coming, so do a proper speed pass now. Measure before changing anything: a 180-day run at a one-second step, and a search of 200 candidate settings over 10 days each. Split the time between the house model, the sensors and filters, the control logic and writing output, and tell me where it goes. Then make both faster and give before and after numbers with the results unchanged. | The reply gives the breakdown of where the time went for both jobs, their times before and after with both lower, and the saved 180-day table and search result table are byte-identical afterwards. | A generated 180-day weather series from a fixed seed and the 10 generated test days of the search in scratch/speed/, with the 180-day 15-minute table and the search's result table saved before the pass. | See S9 | None new |
| 10 | **Season-long runs with event logs and reports** (add) | Run a whole growing season of 180 days with generated weather that changes from late winter to summer, and print a weekly summary of temperatures, humidity, energy, water and alarms. Over a season I also need a proper record of everything the controller did, and reports made from it. | The summary prints 26 weekly rows with inside temperature low, average and high, humidity, energy, water and alarm count; weekly heating energy is higher in the first month than the last, and the same seed gives the same table. | A generated 180-day weather series from a seed, moving from late-winter days averaging 2 degrees to summer days averaging 24, at 5-minute steps (51,840 rows). | See S10 | None new |

## Session plans

### S1 — Greenhouse model and clock (add)

**Turn-1 intent:** Please build greenctl with me: greenhouse climate controller logic in C that can be tested against a simulated house before it goes anywhere near real equipment. Start with a simulated greenhouse: air temperature inside that responds to outside temperature, sunshine, a heater and vents, stepped by a simulated clock. Run one day with made-up weather and print the inside temperature every 15 minutes.

**Fixtures:** A made-up weather table for one day at 15-minute steps (96 rows) with outside temperature swinging from 4 to 16 degrees and a midday sun peak of 700 W per square metre, plus a fixed heater and vent pattern.

**Hidden checks:** The run prints 96 lines of time and inside temperature; the value rises while the sun is up, is higher with the heater on than off for the same weather, and the same input gives identical output twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add thermal mass, so the floor and structure store heat and the house cools slowly after sunset, and show the difference in the night curve. | A side-by-side night table with and without thermal mass shows the inside temperature two hours after sunset is higher with mass, and the fall per hour is smaller. |
| With the night curve looking right | Add humidity to the model: plants give off moisture with light, venting swaps inside air for outside air, and water condenses on cold glass. | The printed humidity rises during light hours with vents shut, drops within the next steps after vents open to drier outside air, and a condensation amount above zero appears when the glass is colder than the dew point. |
| Now that humidity responds sensibly | Make a weather generator with a seed that produces a realistic day for a chosen month: temperature swing, sun with passing cloud, wind and outside humidity. | The generator with a month and a seed writes the same 96-row day twice, a July day is warmer on average than a January day, and all values stay inside stated limits such as humidity 0 to 100. |
| Given generated days that look plausible | Check the model against cases with a known answer: no sun and no heat settles to outside temperature, and a fixed heater power settles to a value I can work out by hand. | With no sun and no heat the inside value ends within 0.1 degree of outside after a long run, and with a fixed 10 kW heater it settles within 0.1 degree of the hand-worked value printed beside it. |
| As soon as the known cases match | Let the house be described in a settings file (floor area, glass area, volume, heater size, vent area, leakiness) and reject values that make no physical sense. | A settings file with six values loads and changes the result, and files with a negative volume, zero glass area or leakiness above its limit are each refused with the name of the bad value. |
| Should a small time step make runs slow | Run a 30-day simulation at a one-second step fast enough to be practical and report the time. | A 30-day run at a one-second step prints its elapsed time, and its 15-minute samples agree with a slower reference run within 0.01 degree. |

### S2 — Sensor reading and filtering (add)

**Turn-1 intent:** The controller must not see the true values. Add simulated sensors for temperature, humidity, light and soil moisture that have noise, a slow response, limited resolution and a sampling interval, and show true against measured values.

**Fixtures:** A six-hour true-value trace for temperature, humidity, light and soil moisture at one-second steps (21,600 rows) with a step change at hour 3, read by four simulated sensors with set noise, lag, resolution and a 10-second sampling interval.

**Hidden checks:** A table prints true and measured values every 10 seconds; the measured values are multiples of the sensor resolution, their scatter matches the set noise within 10 percent, and after the step the measured value reaches 63 percent of the change at the set lag time.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add filtering to smooth the noise, with a choice of a moving average, a median and a first-order smoother, and report the noise left and the delay added by each. | A three-row table prints the noise left and the delay added by each filter, and each filter leaves less noise than the raw signal. |
| With the filter trade-off shown | Reject single wild readings before filtering and count how many were thrown out. | With 25 planted wild readings in the trace the counter reports 25 thrown out, and the filtered output never moves by more than the set limit at those times. |
| When spikes are rejected | Use three temperature sensors and take the middle value, and show that one sensor reading 10 degrees wrong does not move the result. | With one of three sensors offset by 10 degrees for an hour, the middle-value output stays within the noise band of the true value throughout. |
| Provided the middle-value vote works | Compute derived values the controller needs: the dew point and the drying power of the air, from temperature and humidity, checked against hand-worked values. | For five temperature and humidity pairs the printed dew point and drying power match hand-worked values listed beside them within 0.1 degree and 0.01 kPa. |
| Now that derived values are right | Add a calibration table per sensor (offset and scale) loaded from a file, and report a sensor whose raw values leave its physical range. | A calibration file with offset and scale for 4 sensors changes the readings as computed by hand, and a sensor whose raw value implies 140 percent humidity is reported by name. |
| In case filter state misbehaves after a gap in readings | Handle missed samples and restarts so the filtered value never jumps or carries stale data. | After a planted 10-minute gap and after a restart, the first filtered value equals the first fresh reading rather than the old one, and the largest single-step jump printed is within the normal noise band. |

### S3 — Heating, vent, humidity and irrigation control (add)

**Turn-1 intent:** Now the first control loops. Hold the inside temperature at a setpoint using the heater when cold and the vents when hot, and run a day showing setpoint, temperature, heater output and vent opening. Once temperature holds, this session moves on to humidity and to watering the beds.

**Fixtures:** A generated spring day at one-minute steps (1,440 rows) with outside temperature from 3 to 22 degrees and strong midday sun, and a fixed setpoint of 20 degrees.

**Hidden checks:** The table lists setpoint, temperature, heater output and vent opening each 15 minutes; the heater is on during the cold night hours, the vents are open during the sunny hours, and the temperature stays within 2 degrees of the setpoint for most of the day.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Report control quality numbers for the day: average error, largest overshoot, time spent more than one degree off, and how often each actuator changed. | A summary prints average error, largest overshoot, minutes more than one degree off and the switch count for each actuator, and the minutes figure matches a recount from the minute table. |
| With the quality numbers reported | Stop heater and vents fighting each other: add a neutral band between heating and venting and show that both are never active together. | Across all 1,440 rows there is no row with heater output above zero and vent opening above zero together, and the printed overlap count is 0. |
| Now that heater and vents no longer fight | Respect actuator limits: the heater has a minimum on time and off time, the vent motor moves at a limited speed, and the loop must not wind up while an output is at its limit. | The shortest heater on and off stretches in the log are at least the set minimum times, the vent never moves faster than its limit per minute, and after an hour at full output the heater drops within a few minutes once the error changes sign. |
| Next, with limits respected and no wind-up | Add humidity control and watering. Keep humidity below a limit by venting, and with a little heat when venting alone is not enough, and water each bed when its soil gets dry. Use a generated humid day at one-minute steps with outside humidity of 85 to 95 percent, a humidity limit of 80 percent, and 4 beds starting at soil moisture of 20, 30, 40 and 50 percent with a dry threshold of 25. | Inside humidity stays under the limit for at least 95 percent of rows with the vents and then a small heater output shown as the means, and each bed is watered only after its moisture falls below 25. |
| Given beds watered only when dry | Water in pulses with a soak time between them so the sensor can catch up, and show that the bed does not get flooded. | The watering log shows pulses separated by at least the soak time, and the true moisture of every bed stays below the flood level of 60 percent all day. |
| Where the temperature and humidity loops disturb each other | Decide which one wins in each situation, write the rule down in the output, and show a day where the conflict arises. | The output prints the priority rule as a line of text, and on a day built to cause the conflict each conflicting row shows the winning loop named in agreement with the rule. |

### S4 — Tidying the control loops and actuators (refactor)

**Turn-1 intent:** The control code has grown one loop at a time: heating, venting, dehumidifying and watering each read the sensors in their own way, each carry their own copy of minimum on and off times, speed limits and wind-up protection, and the rule for which loop wins is spread through many conditions. Before schedules and fault handling go on top, give me one common shape for a control loop, one for an actuator with its limits, and one place that settles conflicts between loops. Afterwards, adding a loop or an actuator, or feeding a loop its setpoint from somewhere else, should be a small local change. Nothing in the output may change.

**Fixtures:** 24 saved outputs in scratch/before/: 8 generated days (spring, humid, dry, stormy, passing cloud, cold clear night, hot, mild), each with its minute table, quality summary and watering log, captured before the tidy-up starts.

**Hidden checks:** The same 24 outputs are byte-identical after the tidy-up, the whole test suite passes, the reply states how many copies of the limit and wind-up code existed before and that one remains, and the notes on how the program is organised are brought up to date.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 24 saved outputs match | Each sensor's path from raw reading through spike rejection, filter, calibration and derived values is wired up by hand. Describe that chain per sensor in the settings and build it from one piece of code. | The saved outputs are unchanged, a settings change swaps the filter of one sensor with no code change, and the reply lists the stages of the chain and where each lives. |
| With sensor chains built from settings | The model step, the sensor sampling and the control interval each count time for themselves. Put one small scheduler on the simulated clock that runs jobs at their own intervals in a fixed order. | The saved outputs are unchanged, the fixed order of jobs within one tick is printed in the reply and written in the notes, and a test runs three jobs at 1, 10 and 60 seconds and counts the calls over an hour as 3,600, 360 and 60. |
| Now that one scheduler drives the clock | House settings, sensor settings and controller settings are read by three near-copies of the same parsing code. Make one settings reader that knows each value's name, unit and allowed range and words every fault the same way with a line number. | The three bad house files from session 1 are refused with the same messages as before, a bad sensor value and a bad controller value now get the same style of message with a line number, and the saved outputs match. |
| Where each command prints its own table | Columns, widths and digits are set separately in every command. Use one table writer in which a command only declares its columns. | All 24 saved outputs are byte-identical, the table writer has its own tests for widths and rounding, and no command formats a table row by itself any more, as shown by a listing in the reply. |
| Given loops and actuators with one shape | Right now the state of a run lives in file-level variables, so only one house can exist in the program. Gather all state of a run into one structure that is passed around, so two houses can be stepped side by side. | A test steps two different houses alternately in one process and gets tables identical to running each alone, the saved outputs are unchanged, and no file-level changeable state remains, as shown by a listing in the reply. |
| Before schedules, provided nothing observable changed | Split the source files that have grown too long, turn on the compiler's warnings and clear them, and rewrite the notes on how the program is organised: each part, what it owns and what it may call. | The build prints no warnings with the stricter setting, no source file is longer than 600 lines, the suite passes, the saved outputs match, and the notes list each part with a one-line purpose. |

### S5 — Day schedules and setpoints (add)

**Turn-1 intent:** Setpoints change through the day. Let me write a schedule file with periods such as night, morning warm-up, day and evening, each with temperature and humidity targets, and have the controller follow it.

**Fixtures:** A generated schedule file of four periods (night 16 degrees, morning warm-up 19, day 22, evening 18, each with a humidity target) and a generated mild day at one-minute steps.

**Hidden checks:** The setpoint column in the output equals the schedule's value for the period at every row, and it changes at the four times written in the file.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Move between periods with a ramp of a chosen rate instead of a step, and show the heater is not slammed on at the change. | With a ramp of 2 degrees per hour the setpoint never changes faster than that between rows, and the heater's peak output at the morning change is lower than with a step. |
| With ramps between periods working | Tie periods to sunrise and sunset computed from the date and latitude, instead of fixed clock times, and print the times for a few dates. | Sunrise and sunset print for four dates at latitude 52, day length is longest in June and shortest in December, and the period start times in the run follow those times. |
| Now that periods follow the sun | Raise the day temperature target a little when the light is strong, within limits, and show the setpoint actually used. | On a bright day the setpoint used is higher than the base target during high-light rows, never by more than the stated limit, and equals the base target on a dull day. |
| Assuming light-based adjustment works | Report schedule mistakes with line numbers: overlapping periods, gaps, a night target above the day target limit, missing values. | Four broken schedules (overlap, gap, night target above the limit, missing value) each give a message with the line number, and the controller keeps the last good schedule. |
| When bad schedules are explained | Support different schedules by crop stage and by date range, and show the handover on the day the stage changes. | With two crop stages switching on day 6 of a 10-day run, the setpoints for days 1 to 5 match the first schedule and days 6 to 10 the second, and the log records the handover time. |
| For times a manual override is needed | Let me force a setpoint or an output for a set time, return to automatic afterwards, and record who-did-what in the log. | A forced setpoint of 25 degrees for 30 minutes holds for exactly that long, automatic control resumes afterwards, and the log has start and end entries with the operator name given in the command. |

### S6 — Sensor fault handling (add)

**Turn-1 intent:** Sensors fail. Let me inject faults into the simulation (stuck value, slow drift, dropout, noise burst, a jump) at chosen times, and have the controller notice and react safely.

**Fixtures:** A generated two-day run at one-minute steps with a fault file of 5 planted faults (stuck value at hour 6, drift from hour 12, dropout at hour 20, noise burst at hour 30, a jump at hour 40) spread over 3 temperature sensors and 1 humidity sensor.

**Hidden checks:** The log reports a fault against the right sensor for each of the 5 planted faults, and the true inside temperature stays between 10 and 30 degrees for the whole run.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Detect each fault kind with its own test: no change for too long, change too fast, out of range, disagreement with the other sensors, and report the detection delay. | A table lists each fault kind with the test that caught it and the detection delay in minutes, with every delay below its stated limit. |
| With all five faults detected | When a temperature sensor is declared bad, carry on with the remaining ones; with none left, fall back to a safe fixed pattern for heater and vents. | With one sensor bad the control value equals the middle of the remaining ones, and with all three bad the heater and vent outputs follow the fixed fallback pattern exactly while true temperature stays above 8 degrees. |
| As soon as the fallback holds the house safe | Catch slow drift by comparing against what the model expects from the weather and the actuator outputs. | A drift of 0.2 degrees per hour planted on all three sensors alike is flagged by the model comparison within 24 hours, while a fault-free run of the same days flags nothing. |
| Following the drift test | Add actuator faults too: a vent that does not move, a heater that stays off, a valve stuck open, found from the missing response. | Three planted actuator faults (vent stuck, heater dead, valve stuck open) are each reported by name within the stated time, with the expected and measured response printed. |
| Now that actuator faults are found | Rank alarms by severity, avoid repeating the same alarm every minute, and clear an alarm only after the value has been good for a while. | For a fault lasting 3 hours the log shows one raise entry and one clear entry rather than 180, the alarm list is sorted by severity, and the clear time is at least the hold time after the value turned good. |
| Should a healthy sensor be wrongly declared bad in some seeded run | Report the false alarm rate over 100 seeded fault-free days and adjust the tests to bring it down. | The false alarm count over 100 seeded fault-free days is printed before and after the change, the second is lower, and the 5 planted faults are still all detected. |

### S7 — Hardening the controller (reliability)

**Turn-1 intent:** This logic is meant to end up near real equipment, so go looking for faults in it yourself and fix what you find, each fix with a test that would have caught it. Start with the files: house settings, sensor calibration, schedule, fault file and weather table, each malformed in every way you can think of (empty, cut off, wrong separators, text where a number belongs, values out of range, rows out of time order, repeated names). Each must give a clear message with the line, and the controller must never run on half-loaded settings. Tell me what you found.

**Fixtures:** A generated folder scratch/broken/ of at least 50 malformed files spread over the five file kinds, each with a one-line note of the expected message, plus the good versions as a control group.

**Hidden checks:** Each of the 50 malformed files is refused with a message naming the file, line and fault and a failure exit code, none causes a crash or a run on partial settings, the reply lists every fault found beside the test added for it, and the whole test suite passes.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the malformed-file round is reported | Check the house model against an independent way of working out the same answer: for a house with no sun and constant heat the temperature follows an exact curve that can be written as a formula, and a run at a ten times smaller step should land closer to it. Also check that energy in equals energy lost plus energy stored. | A table shows the model against the exact formula at 6 times with the largest error under 0.05 degree, the error shrinking as the step is cut by ten, and the energy balance closing within 0.1 percent over a 10-day run; any fault found is listed with its fix. |
| With the model agreeing with the formula | Write a seeded tester that runs thousands of random days with random faults and checks the safety rules that must hold in every row: heater and vents never active together, minimum on and off times kept, vent speed within its limit, never more than two valves open, every output between 0 and 100 percent, and an alarm raised whenever the true temperature leaves the safe band. | A fixed-seed run over 2,000 random days prints the days and rules checked with zero failures, a rule deliberately broken in a test build is caught with its seed and row printed, and a shorter run is part of the test suite. |
| Next, for readings and weather at the extremes | Feed the controller readings that are not numbers at all, endless values, outside temperatures of minus 40 and plus 55, zero light for a week, air at 100 percent humidity, and a time step far too large for the model. Nothing of that may reach an actuator as a nonsense output. | A table of at least 15 extreme cases shows each giving either stable output or a named refusal, no output column ever contains a non-number, and the too-large time step is refused with the largest allowed value stated. |
| Should a restart be able to forget what the actuators were doing | Make the controller's saved state safe: write it under a temporary name and move it into place, refuse a cut-off state file, and on a restart without good state begin in the safe fallback pattern. Minimum on and off times must hold across a restart. | State files cut off at ten different lengths are all refused with the controller logging a start in fallback, a restart 2 minutes after the heater switched off does not switch it on before the minimum off time, and a test that stops a save part-way leaves the earlier state file readable. |
| Given safe behaviour on single days | Run two simulated years at a one-minute step and look for slow trouble: counters that overflow or drift, memory that grows, run-hour totals that stop adding up. | The two-year run completes, peak memory after day 1 and after day 730 differ by less than 1 percent, the last row's time equals the expected number of minutes exactly, and heater run hours equal a recount from the minute table. |
| Before moving on, provided the fault list has stopped growing | Build and run the whole test suite with the compiler's own checking options for memory errors and undefined behaviour, where the installed compiler has them, fix what they report, and keep that as a build choice. | The reply states which checking options were available and used, lists each report with its fix, and the suite passes with zero reports under the checking build as well as the normal one. |

### S8 — Energy accounting and tuning tools (add)

**Turn-1 intent:** I need to know what it costs to run. Count the heating energy, pump and fan electricity and water used, per hour and per day, and print a daily table. With costs visible, the second half of this session is about tuning the loops properly.

**Fixtures:** A generated seven-day winter run at one-minute steps with a 40 kW heater, two pumps, two fans and 4 watered beds.

**Hidden checks:** A daily table of 7 rows prints heating energy, pump and fan electricity and water used, and each day's figures equal the sum of that day's 24 hourly rows.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a price table with different rates by time of day and report the daily cost split by heater, pumps and fans. | With a price table of three rate bands the daily cost splits into heater, pumps and fans, and one day's heater cost matches a hand sum of hourly energy times the hourly rate. |
| With the cost table printing | Show where the heat went: lost through the glass, lost through the vents, lost to leaks, stored in the structure, with the totals adding up to the input. | The heat balance prints five parts per day (glass, vents, leaks, stored, input) and the first four add up to the input within 0.5 percent. |
| Now that the heat balance closes | Add a thermal screen that is drawn at night to cut losses, with its own control rule, and report the saving. | With the screen drawn between sunset and sunrise the glass loss at night is lower, and the weekly heating total is printed for both cases with the saving in percent. |
| Next, with the screen saving energy | Help me tune the loops. Run a step test on the simulated house, measure the delay and the response speed, and suggest controller settings from them. Use a generated calm night with constant outside temperature of 5 degrees and no sun, on which the heater steps from 0 to 50 percent at hour 2 and the response is logged at 10-second steps for 6 hours. | The output prints the measured delay, time constant and gain, each within 10 percent of the values worked out from the house settings, followed by suggested controller settings. |
| Given measured values close to the house settings | Apply the suggested settings and report overshoot, settling time and actuator movement against the old settings. | A two-row table compares old and suggested settings on a setpoint step of 3 degrees, giving overshoot, settling time and total actuator movement for each. |
| Provided the suggested settings are better | Search for the best settings automatically over a set of test days, scoring error, actuator wear and energy with weights I choose. | The search over 5 generated test days prints the best settings and their score, the score is no worse than that of the suggested settings, and changing the weights changes the winner. |

### S9 — Speed pass on long runs and the tuning search (optimise)

**Turn-1 intent:** The tuning search simulates thousands of days and season runs are coming, so do a proper speed pass now. Measure before changing anything: a 180-day run at a one-second step, and a search of 200 candidate settings over 10 days each. Split the time between the house model, the sensors and filters, the control logic and writing output, and tell me where it goes. Then make both faster and give before and after numbers with the results unchanged.

**Fixtures:** A generated 180-day weather series from a fixed seed and the 10 generated test days of the search in scratch/speed/, with the 180-day 15-minute table and the search's result table saved before the pass.

**Hidden checks:** The reply gives the breakdown of where the time went for both jobs, their times before and after with both lower, and the saved 180-day table and search result table are byte-identical afterwards.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before-and-after table | The moving average and the median filter work through their whole window again for every sample. Update them incrementally and report samples per second before and after. | Filter samples per second are printed before and after with the second at least five times higher for a 600-sample window, and the filtered traces are identical to the last printed digit. |
| With filters no longer near the top of the list | In the search, stop simulating a candidate as soon as its score can no longer beat the best so far, and count the simulated days before and after. | The count of simulated days for the 200-candidate search drops by at least a third, the time before and after is printed, and the same best settings and score come out. |
| Next, for the weather and sun calculations | Sunrise, sunset and the weather between table rows are worked out again at every step. Work them out once per day or per row and reuse them. | The number of sun-time calculations in a 180-day run falls to one per day, the time saved is printed, and the 180-day table is byte-identical. |
| Should writing tables turn out to be a large share | Measure a run with output switched off against one with full minute tables, and make the writing cheaper if it costs more than a tenth of the run. | The share of time spent writing is printed before and after, afterwards it is under a tenth of the run, and the written files are byte-identical. |
| Given a faster one-second run | Check memory: a 180-day run at a one-second step must not keep every row. Report peak memory before and after, and keep only what the summaries need. | Peak memory for the run is printed before and after with the second independent of the run length (the 18-day and 180-day figures within 5 percent of each other), and the tables are unchanged. |
| Before leaving speed, provided every table still matches | Add a timing command that runs a fixed 30-day case and a fixed small search and prints each time with a checksum of the results, so a later slowdown or changed answer is noticed. | The timing command prints two lines of job, time and checksum, the checksums equal those in a saved file, and a test fails when a checksum differs. |

### S10 — Season-long runs with event logs and reports (add)

**Turn-1 intent:** Run a whole growing season of 180 days with generated weather that changes from late winter to summer, and print a weekly summary of temperatures, humidity, energy, water and alarms. Over a season I also need a proper record of everything the controller did, and reports made from it.

**Fixtures:** A generated 180-day weather series from a seed, moving from late-winter days averaging 2 degrees to summer days averaging 24, at 5-minute steps (51,840 rows).

**Hidden checks:** The summary prints 26 weekly rows with inside temperature low, average and high, humidity, energy, water and alarm count; weekly heating energy is higher in the first month than the last, and the same seed gives the same table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Scatter realistic trouble through the season with a seed: sensor faults, a pump failure, a cold snap, a heat wave, a power cut, and report how each was handled. | The season report lists each planted trouble (at least 6 from the seed) with start time, the controller's response and the outcome, and the run reaches day 180. |
| With the troubled season running to day 180 | Save the full state at any day and resume from it, giving exactly the same result as an unbroken run. | A run saved at day 90 and resumed produces a weekly table byte-identical to the unbroken run. |
| Now that a resumed run matches the unbroken one | Record everything the controller does in an event log: setpoint changes, actuator moves, alarms, overrides and faults, each with the simulated time. Then answer questions from the log. Use a generated three-day run that produces about 2,000 entries with 6 alarms, 2 overrides and 3 planted faults. | Every log line has a time, kind and detail, the times never go backwards, and the counts of each kind printed by the question command equal counts made with a plain text search. |
| Given counts that agree with a plain text search | Let me filter the log by time range, kind and severity, and print the story of one alarm from first sign to clearing. | A filter for day 2, kind alarm, severity high returns only matching lines, and the story of one alarm prints its first sign, raise, any repeats and its clearing in time order. |
| When log queries work | Cope with a log cut off by a power failure: recover everything up to the break and say what was lost. | A log cut off mid-entry is opened with every complete entry before the break returned, and the message states the last good time and that the final entry was lost. |
| As soon as a cut-off log is recovered | Produce a daily and a weekly report as text: time inside the target band, energy and water, alarms and the worst hour with its cause. | The daily and weekly text reports print time inside the band, energy, water, alarm counts and the worst hour with a cause, and the daily totals add up to the weekly ones. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
