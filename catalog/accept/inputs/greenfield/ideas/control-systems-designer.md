# control-systems-designer — Control systems designer

## Persona

Controls engineer who tests each change on realistic loops and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a controls engineer and I need a design tool for feedback loops that runs on my own machine with nothing else installed. The hard parts are numerical and practical: finding roots of high-order polynomials reliably, phase that wraps and misleads, poles sitting close to the stability boundary, models that change when sampled, and actuators that hit their limits so the neat linear answer no longer holds. I check results against cases with known hand-worked answers. The product needs transfer functions and block diagrams, time responses, frequency responses, stability margins, controller tuning, state-space models, discrete-time conversion, nonlinear limits, disturbance and noise tests, and design files with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Transfer functions and block diagrams** (add) | I want to enter a transfer function as numerator and denominator polynomials and get its poles, zeros and steady gain. Show it on a second-order example and a fifth-order one with known answers. | Printed poles, zeros and steady gain for both examples match the known values to six decimal places. | A generated second-order transfer function with known poles and a fifth-order one built by multiplying five known factors. | See S1 | None new |
| 2 | **Step and impulse response** (add) | I want time responses. Work out the step and impulse response of a transfer function and print rise time, settling time, overshoot and final value for a second-order example with known answers. | Printed rise time, settling time, overshoot and final value match the closed-form answers, with overshoot within 0.1 points of 16.3 percent and final value 1. | A generated second-order system with natural frequency 2 and damping 0.5, whose step measures are known in closed form. | See S2 | None new |
| 3 | **Frequency response** (add) | I need gain and phase against frequency. Compute them over a chosen range on a log scale, write a table file, and show the values at a few frequencies against hand-worked numbers for a simple lag. | The table file has 200 rows, and gain and phase at 0.1, 1 and 10 match the hand-worked values, 0.7071 and -45 degrees at 1. | A generated simple lag with time constant 1 and gain 1, over the range 0.01 to 100 on a log scale with 200 points. | See S3 | None new |
| 4 | **Stability margins** (add) | I need to know how close to unstable a loop is. Report gain margin, phase margin and the crossover frequencies for an open loop, checked on an example with known margins. | Printed gain margin, phase margin and both crossover frequencies match the known values within 0.1 dB, 0.1 degree and 0.1 percent. | A generated third-order open loop with gain 2 whose gain margin, phase margin and crossover frequencies are known by hand. | See S4 | None new |
| 5 | **Controller tuning** (add) | I want help choosing a controller. Add a three-term controller with proportional, integral and derivative parts, and tune it for a plant from its step response by a standard rule, then report the closed-loop step measures. | The three controller settings from the rule are printed and match a hand-worked application to the measured delay and time constant, and the closed-loop step measures show a stable loop with zero final error. | A generated plant made of a lag with time constant 10, gain 2 and a 1 second delay, with its step response table. | See S5 | None new |
| 6 | **State-space models** (add) | Some of my systems have several inputs and outputs. Add models in state form with matrices, convert to and from transfer functions, and show poles agree both ways on a fourth-order example. | Poles from the state form and from the converted transfer functions are printed side by side and agree to eight decimal places, and converting back gives the same poles. | A generated fourth-order model with two inputs and two outputs, given as matrices built from known poles. | See S6 | None new |
| 7 | **Discrete-time conversion** (add) | My controller runs on a sampled computer. Convert continuous models to sampled ones at a given sample time by the hold-equivalent method and by the trapezoid-rule method, and compare step responses with the continuous one. | Both sampled models are printed, the hold-equivalent step response matches the continuous one at every sample instant to 1e-9, and the trapezoid one differs by a small printed amount. | A generated second-order continuous plant with a sample time of 0.1 seconds. | See S7 | None new |
| 8 | **Nonlinear limits and saturation** (add) | Real actuators have limits. Add output limits and rate limits on the controller output in the time simulation, and show the step response with and without them for a large setpoint change. | Two response tables are written, the limited controller output never leaves the range or exceeds the rate, and rise time is printed as longer with the limits. | A generated loop with a three-term controller, a lag plant, output limits of plus and minus 1, a rate limit of 2 per second and a setpoint step of 10. | See S8 | None new |
| 9 | **Disturbance and noise tests** (add) | I need to see how a design copes with the real world. Inject a step disturbance at the plant input and random measurement noise from a seed, and report output deviation and control effort. | The report prints peak and spread of output deviation and of control effort, the output returns to the setpoint after the disturbance, and the same seed gives identical numbers. | The tuned loop from session five with a step disturbance of size 1 at the plant input at 5 seconds and measurement noise of spread 0.01 from seed 3. | See S9 | None new |
| 10 | **Design files and reports** (add) | I want to keep and share designs. Save a whole design to one text file, with plant, controller, sample time, limits and test settings, reopen it, and reproduce every number. | The saved file reopens and the recomputed poles, margins, step measures and battery results equal the originals to the last printed digit. | A generated design holding a third-order plant, a three-term controller, a sample time of 0.05, output limits and a battery of five tests. | See S10 | None new |

## Session plans

### S1 — Transfer functions and block diagrams (add)

**Turn-1 intent:** I want to enter a transfer function as numerator and denominator polynomials and get its poles, zeros and steady gain. Show it on a second-order example and a fifth-order one with known answers.

**Fixtures:** A generated second-order transfer function with known poles and a fifth-order one built by multiplying five known factors.

**Hidden checks:** Printed poles, zeros and steady gain for both examples match the known values to six decimal places.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Combine blocks in series, in parallel and in a feedback loop, and show the closed-loop result for a plant with a controller and a sensor against the hand-worked answer. | The closed-loop numerator and denominator for a generated plant, controller and sensor match the hand-worked polynomials coefficient by coefficient. |
| If root finding is inaccurate for repeated or clustered roots | Improve it, report the error on a polynomial with a triple root and on a twentieth-order one, and warn when roots are poorly determined. | Root errors are printed for a triple-root polynomial and a twentieth-order one, under 1e-4 and 1e-6, and a warning line appears for the triple root. |
| Once blocks combine | Cancel matching poles and zeros within a tolerance when simplifying, list what was cancelled, and warn when an unstable pole is among them. | Simplifying a function with two planted matching pairs lists both cancellations, and a warning is printed when the cancelled pole has a positive real part. |
| Once simplifying works | Describe a whole block diagram in a text file, with named blocks, summing points and connections, and work out the transfer function between any two named signals. | A generated diagram file of six named blocks and two summing points gives a transfer function between two named signals equal to the hand-reduced one. |
| If the diagram file has a mistake | Explain unconnected inputs, unknown block names and a loop with no dynamics in it, with line numbers. | Three generated bad diagram files each give a message with the correct line number for the unconnected input, unknown block and loop without dynamics. |
| If a block contains a pure time delay | Add delay as its own element, keep it exact where possible, and offer a rational approximation of chosen order with the error reported. | The rational approximation of a 0.5 second delay at orders 1, 2 and 4 is printed with its phase error at a test frequency, falling as order rises. |

### S2 — Step and impulse response (add)

**Turn-1 intent:** I want time responses. Work out the step and impulse response of a transfer function and print rise time, settling time, overshoot and final value for a second-order example with known answers.

**Fixtures:** A generated second-order system with natural frequency 2 and damping 0.5, whose step measures are known in closed form.

**Hidden checks:** Printed rise time, settling time, overshoot and final value match the closed-form answers, with overshoot within 0.1 points of 16.3 percent and final value 1.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Write the response as a table file of time and output with a sensible automatic time span and step, and let me override both. | A table file of time and output is written whose automatic span covers the settling time, and the override options change the row count and last time as asked. |
| If a stiff system with very fast and very slow parts gives a wrong or slow answer | Choose the step size automatically with an error check, and report steps taken and the error against an exact answer. | For a generated system with poles at -1 and -10,000 the report prints steps taken and a largest error against the exact answer under 1e-6. |
| Once tables are written | Simulate the response to any input signal given as a table file, plus built-in ramp, sine and square inputs. | Responses to ramp, sine and square inputs and to a generated 500-row input table are written, and the sine response's steady amplitude matches the gain at that frequency. |
| If the system is unstable or has a pole at zero | Report that the output grows without limit or ramps, give the growth rate, and skip measures that have no meaning. | For an unstable system the output states that the response grows with the printed rate, for a pole at zero that it ramps, and settling time and overshoot are left out. |
| Once arbitrary inputs work | Report tracking error measures over the run, such as the integrated absolute and squared error and steady-state error for step and ramp inputs. | Integrated absolute and squared error are printed, and steady-state error for step and ramp inputs matches the values from the loop's low-frequency gain. |
| If a system has a time delay | Simulate the delay exactly in the time response and show the dead time appears in the output table. | For a system with a 0.7 second delay the output table is exactly zero up to 0.7 seconds and matches the undelayed response shifted by 0.7 after. |

### S3 — Frequency response (add)

**Turn-1 intent:** I need gain and phase against frequency. Compute them over a chosen range on a log scale, write a table file, and show the values at a few frequencies against hand-worked numbers for a simple lag.

**Fixtures:** A generated simple lag with time constant 1 and gain 1, over the range 0.01 to 100 on a log scale with 200 points.

**Hidden checks:** The table file has 200 rows, and gain and phase at 0.1, 1 and 10 match the hand-worked values, 0.7071 and -45 degrees at 1.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Unwrap the phase so it is continuous across the range, including systems with delay, and report the total phase change. | The unwrapped phase table has no jump over 180 degrees between rows, and the total phase change for a third-order lag with delay matches the worked value. |
| If sharp resonances are missed between table points | Place extra points around lightly damped peaks automatically and report the peak height and frequency against the exact values. | For a system with damping 0.01 the reported peak height and frequency are within 0.5 percent of the exact values, and the table has extra rows near the peak. |
| Once phase is continuous | Produce the polar form of the open-loop response as a table and count encirclements of the critical point to judge closed-loop stability, checked on a stable and an unstable loop. | The polar table is written and the encirclement count gives stable for a generated stable loop and unstable for an unstable one, agreeing with the closed-loop poles. |
| Once the polar table works | Add closed-loop measures from the open loop: bandwidth, peak closed-loop gain and its frequency. | Bandwidth, peak closed-loop gain and its frequency are printed and match values read from the directly computed closed-loop response. |
| If I have measured data instead of a model | Read a table of measured gain and phase and fit a low-order transfer function to it, reporting the fit error. | A generated table of 100 gain and phase points from a known second-order system with 1 percent noise is fitted, and the recovered coefficients are within 3 percent with the fit error printed. |
| If the open loop has poles on the stability boundary | Handle integrators and undamped pairs correctly in the encirclement count and explain the detour taken around them. | Loops with an integrator and with an undamped pair give encirclement verdicts that agree with the closed-loop poles, and the output describes the detour. |

### S4 — Stability margins (add)

**Turn-1 intent:** I need to know how close to unstable a loop is. Report gain margin, phase margin and the crossover frequencies for an open loop, checked on an example with known margins.

**Fixtures:** A generated third-order open loop with gain 2 whose gain margin, phase margin and crossover frequencies are known by hand.

**Hidden checks:** Printed gain margin, phase margin and both crossover frequencies match the known values within 0.1 dB, 0.1 degree and 0.1 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Handle loops with several crossovers, reporting every one and the worst case, on an example that is only stable for a middle range of gain. | For a generated loop stable only for gain between 2 and 20, every crossover is listed and the worst-case margins give that same gain range. |
| If margins disagree with the closed-loop poles | Cross-check by computing closed-loop poles directly and explain any mismatch. | A cross-check prints closed-loop poles beside the margin verdict for five generated loops, the two agree on stability, and any mismatch gets an explaining line. |
| Once margins are reliable | Add delay margin and the closest distance of the open-loop response to the critical point as a single robustness number. | The printed delay margin equals phase margin in radians divided by crossover frequency, and the closest distance to the critical point matches a dense search. |
| Once robustness numbers exist | Trace how closed-loop poles move as gain goes from zero upward, write the paths to a table, and report the gain at which the loop goes unstable. | A path table of pole positions against gain is written, and the reported gain at which the loop goes unstable matches the gain margin found earlier. |
| If the pole paths cross or swap between table rows | Track each pole continuously through near-meetings and breakaway points, and report where branches leave the real axis. | Each column of the path table changes smoothly with no swapped rows, and the reported real-axis leaving points match hand-worked values for a third-order example. |
| If plant values are uncertain | Vary named plant values over ranges I give, 1,000 random combinations from a seed, and report the worst margins and the share of unstable cases. | A 1,000-case seeded run prints the worst gain and phase margins and the share of unstable cases, and repeats exactly with the same seed. |

### S5 — Controller tuning (add)

**Turn-1 intent:** I want help choosing a controller. Add a three-term controller with proportional, integral and derivative parts, and tune it for a plant from its step response by a standard rule, then report the closed-loop step measures.

**Fixtures:** A generated plant made of a lag with time constant 10, gain 2 and a 1 second delay, with its step response table.

**Hidden checks:** The three controller settings from the rule are printed and match a hand-worked application to the measured delay and time constant, and the closed-loop step measures show a stable loop with zero final error.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Tune instead by search to minimise a tracking error measure subject to a minimum phase margin, and compare with the rule-based result. | The search result is printed beside the rule result, with a lower error measure and a phase margin at or above the set minimum. |
| If the derivative part amplifies high frequencies badly | Add a filter on the derivative, apply it to the measurement only if I ask, and report the high-frequency controller gain before and after. | Controller gain at 100 times the crossover frequency is printed before and after the filter and is lower after, and the measurement-only option removes the output jump at a setpoint step. |
| Once search tuning works | Design a lead or lag compensator to hit a target phase margin and crossover frequency, and report what was achieved. | For a target of 50 degrees at crossover 2, the achieved phase margin and crossover are printed within 1 degree and 2 percent. |
| If the search lands on different answers from different starting points | Run from several starts with a seed, report the spread, and pick the best with a note on how flat the optimum is. | Results from 10 seeded starts are listed with the spread of each setting, the best is chosen, and a flatness note states how much the score changes for a 10 percent change in settings. |
| Once compensators can be designed | Add a feedforward path and a setpoint filter, and show setpoint tracking improves without changing disturbance rejection. | Setpoint tracking error is lower with feedforward and the setpoint filter, and the disturbance response table is identical to the one without them. |
| If the plant has a long delay | Add a predictor arrangement that uses a plant model to compensate for the delay, and report its sensitivity to a 20 percent model error. | With the predictor the step response for a 5 second delay settles faster than without it, and the report shows overshoot and margin when the model delay is off by 20 percent. |

### S6 — State-space models (add)

**Turn-1 intent:** Some of my systems have several inputs and outputs. Add models in state form with matrices, convert to and from transfer functions, and show poles agree both ways on a fourth-order example.

**Fixtures:** A generated fourth-order model with two inputs and two outputs, given as matrices built from known poles.

**Hidden checks:** Poles from the state form and from the converted transfer functions are printed side by side and agree to eight decimal places, and converting back gives the same poles.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Simulate state models in time with initial conditions and report every state, not only the outputs. | A time simulation from a non-zero initial condition writes a table with a column for every state, matching the exact answer for a decoupled test model to 1e-6. |
| If the conversion loses accuracy at higher order | Balance and scale the model before converting and report the pole error for a tenth-order example before and after. | The pole error for a generated tenth-order example is printed before and after balancing and is at least 100 times smaller after. |
| Once state simulation works | Test whether every state can be driven by the inputs and seen at the outputs, and report which modes fail. | For a model with one planted mode that cannot be driven and one that cannot be seen, the report names exactly those two modes. |
| Once those tests work | Place closed-loop poles by state feedback at locations I choose, and report the gains and the resulting poles. | The printed gains place the closed-loop poles at the four requested locations within 1e-6, checked by recomputing the poles. |
| If not all states are measured | Design a state estimator, combine it with the feedback, and show the estimation error dying away from a wrong initial guess. | The estimation error table starts at the wrong initial guess and shrinks below 1 percent of it within the time the chosen estimator poles predict. |
| If I want the best trade-off rather than chosen poles | Compute the feedback gain that minimises a weighted sum of state error and control effort, and check the result on an example with a known answer. | The computed gain for a double-integrator example with unit weights matches the known answer of 1 and 1.7321 to four decimal places. |

### S7 — Discrete-time conversion (add)

**Turn-1 intent:** My controller runs on a sampled computer. Convert continuous models to sampled ones at a given sample time by the hold-equivalent method and by the trapezoid-rule method, and compare step responses with the continuous one.

**Fixtures:** A generated second-order continuous plant with a sample time of 0.1 seconds.

**Hidden checks:** Both sampled models are printed, the hold-equivalent step response matches the continuous one at every sample instant to 1e-9, and the trapezoid one differs by a small printed amount.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Simulate a sampled controller around a continuous plant with the hold between them, and report behaviour between samples as well as at them. | The mixed simulation table has ten points between each pair of samples, the controller output is constant within each sample period, and peak overshoot between samples is printed. |
| If the loop degrades at slow sample rates | Sweep the sample time, report phase margin and overshoot for each, and suggest the slowest rate that keeps margins within a limit I set. | A sweep over eight sample times prints phase margin and overshoot for each, and the suggested rate is the slowest row still inside the set limit. |
| Once mixed simulation works | Write the sampled controller as a difference equation with coefficients, and check it reproduces the simulated controller output sample for sample over 10,000 samples. | The printed difference equation run over 10,000 generated input samples matches the simulated controller output with a largest difference under 1e-12. |
| If coefficients are rounded to limited precision | Round them to a chosen number of bits, report how far the poles move, and warn when the rounded controller is unstable. | With coefficients rounded to 8, 12 and 16 bits the pole movement is printed for each, and a warning appears for the case where a pole leaves the unit circle. |
| Once difference equations are exported | Add one sample of computation delay and report its effect on margins. | Margins are printed with and without the one-sample delay, and the phase margin drop equals the crossover frequency times the sample time in angle. |
| If the plant has a delay that is not a whole number of samples | Handle fractional delay correctly in the conversion and check it against the continuous response. | For a delay of 2.5 samples the sampled step response matches the continuous delayed response at every sample instant to 1e-9. |

### S8 — Nonlinear limits and saturation (add)

**Turn-1 intent:** Real actuators have limits. Add output limits and rate limits on the controller output in the time simulation, and show the step response with and without them for a large setpoint change.

**Fixtures:** A generated loop with a three-term controller, a lag plant, output limits of plus and minus 1, a rate limit of 2 per second and a setpoint step of 10.

**Hidden checks:** Two response tables are written, the limited controller output never leaves the range or exceeds the rate, and rise time is printed as longer with the limits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the integral part overshoots badly after hitting the limit | Add protection against integrator wind-up by two methods and compare overshoot and recovery time. | Overshoot and recovery time are printed for no protection and for the two methods, and both methods give lower overshoot than none. |
| If the opening check passes | Add a dead zone, backlash and a relay with hysteresis as blocks usable in the diagram file. | A diagram file using a dead zone, backlash and a hysteresis relay loads, and each block's output for a generated triangle-wave input matches hand-worked values. |
| Once those blocks exist | Detect a sustained oscillation in a simulation and report its amplitude and period, on a loop with a relay. | For a relay loop the detector reports a sustained oscillation with amplitude and period that match a direct reading of the output table within 1 percent. |
| Once oscillations are measured | Predict the oscillation from the linear part's frequency response and an equivalent gain for the nonlinear block, and compare the prediction with the simulation. | The predicted amplitude and period are printed beside the simulated ones and agree within 10 percent for a third-order lag plant. |
| If the plant itself is nonlinear | Let me give plant equations as formulas in a text file, find an operating point, and produce the linear model around it with the linearisation checked by small steps. | For a generated tank-style plant given as formulas the operating point is found, and the linear model's response to a 1 percent step matches the full model within 1 percent. |
| If sensor readings are quantised | Add measurement quantisation with a step size and report the resulting small oscillation in the output. | With a quantisation step of 0.05 the report gives the amplitude and period of the small output oscillation, and the amplitude scales with the step size. |

### S9 — Disturbance and noise tests (add)

**Turn-1 intent:** I need to see how a design copes with the real world. Inject a step disturbance at the plant input and random measurement noise from a seed, and report output deviation and control effort.

**Fixtures:** The tuned loop from session five with a step disturbance of size 1 at the plant input at 5 seconds and measurement noise of spread 0.01 from seed 3.

**Hidden checks:** The report prints peak and spread of output deviation and of control effort, the output returns to the setpoint after the disturbance, and the same seed gives identical numbers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Compute the loop's sensitivity curves and report their peaks, and show the noise and disturbance results match what those curves predict. | The peaks of the sensitivity curves are printed, and the simulated output noise spread matches the value predicted from the curves within 10 percent. |
| If control effort is dominated by noise | Report the noise carried through to the actuator by frequency band and suggest a measurement filter, with the margin cost of adding it. | Actuator noise is printed for five frequency bands, and the suggested filter comes with phase margin before and after adding it. |
| Once sensitivity curves work | Run a standard battery: setpoint step, load step, noise, 20 percent plant gain change and added delay, with pass or fail against limits I set in a file. | The battery prints one pass or fail line per test against a generated limits file, and tightening one limit flips exactly that line to fail. |
| If random runs vary too much to judge | Repeat over 200 seeds and report averages and ranges of each measure. | Average, lowest and highest of each measure over 200 seeds are printed, and the run repeats exactly with the same seeds. |
| Once the battery runs | Add coloured noise and sinusoidal disturbances at chosen frequencies, and report rejection at each frequency against the sensitivity curve. | Measured rejection of sinusoidal disturbances at five chosen frequencies is printed beside the sensitivity curve value at each, agreeing within 5 percent. |
| If the limits file has a mistake | Explain unknown measure names, missing limits and impossible ranges with line numbers before running anything. | A limits file with the three kinds of mistake gives messages with line numbers and no simulation starts. |

### S10 — Design files and reports (add)

**Turn-1 intent:** I want to keep and share designs. Save a whole design to one text file, with plant, controller, sample time, limits and test settings, reopen it, and reproduce every number.

**Fixtures:** A generated design holding a third-order plant, a three-term controller, a sample time of 0.05, output limits and a battery of five tests.

**Hidden checks:** The saved file reopens and the recomputed poles, margins, step measures and battery results equal the originals to the last printed digit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the saved file reopens | Produce a plain-text design report with model summary, poles and zeros, margins, step measures, battery results and warnings. | The report file contains the six named sections, and its margin and pole figures match the values printed by the separate commands. |
| Once the report is produced | Write all the curves behind the report as table files in one folder with a list of what each contains. | A folder of table files is written with a list file naming each one, and every listed file exists with a header row and more than one data row. |
| If I have two candidate designs | Compare two design files side by side and list every difference in settings and in results, marking which is better on each measure. | Comparing two generated designs lists each differing setting and result, with a mark per measure showing which design is better. |
| If a design file is damaged or from an older layout | Give a clear message naming the bad entry, and upgrade older files with a note of what was assumed. | A file with one damaged entry gives a message naming it, and a generated older-layout file is upgraded with a note of each assumed value. |
| Once comparison works | Run a folder of 50 design files in one go, with a summary table and a non-zero exit when any design fails its limits. | A generated folder of 50 designs with 3 built to fail prints a 50-row summary and exits with a non-zero code. |
| If the folder run is slow | Report time per design, reuse results for files that have not changed, and run the rest side by side with identical output. | Time per design is printed, a second run reports 50 reused results, and after changing two files only those two are rerun with an identical summary. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
