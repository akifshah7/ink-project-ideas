# control-systems-designer — Control systems designer

## Persona

Controls engineer who wants each change proven on realistic loops, with the numbers written out in the reply.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The folder starts with pyproject.toml, src/main.py and a tests/ folder of unittest cases for a command called `loopdesign`; its first smoke check takes the transfer function 1 over s plus 1 and prints its single pole at -1 and its steady gain of 1. Use only the Python standard library, with no outside packages and no network. Generated models, response tables and reports go in `scratch/`, which is not kept in the repository, and worked cases with hand-checked answers live in `cases/`.

## Product thinking

I am a controls engineer and I need a design tool for feedback loops that runs on my own machine with nothing else installed. The hard parts are numerical and practical: finding roots of high-order polynomials reliably, phase that wraps and misleads, poles sitting close to the stability boundary, models that change when sampled, and actuators that hit their limits so the neat linear answer no longer holds. I check results against cases with known hand-worked answers. The product needs transfer functions and block diagrams, time responses, frequency responses, stability margins, controller tuning, state-space models, discrete-time conversion, nonlinear limits, disturbance and noise tests, and design files with reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Transfer functions and block diagrams** (add) | I want to write loopdesign, a design tool in Python for feedback control loops that runs with nothing else installed. First, I want to enter a transfer function as numerator and denominator polynomials and get its poles, zeros and steady gain. Show it on a second-order example and a fifth-order one with known answers. | Printed poles, zeros and steady gain for both examples match the known values to six decimal places. | A generated second-order transfer function with known poles and a fifth-order one built by multiplying five known factors. | See S1 | None new |
| 2 | **Step and impulse response** (add) | I want time responses. Work out the step and impulse response of a transfer function and print rise time, settling time, overshoot and final value for a second-order example with known answers. | Printed rise time, settling time, overshoot and final value match the closed-form answers, with overshoot within 0.1 points of 16.3 percent and final value 1. | A generated second-order system with natural frequency 2 and damping 0.5, whose step measures are known in closed form. | See S2 | None new |
| 3 | **Hardening the numerical core** (reliability) | Everything later rests on root finding and time simulation, so before going on I want a hardening round. Go looking for faults yourself: test root finding on polynomials built from known roots, including repeated roots, tight clusters, roots spread over twelve orders of magnitude, leading coefficients of zero and orders up to 40, and compare each answer with the roots it was built from. Fix what you find, each with a test that would have caught it, and tell me what you found. | A table prints the worst root error per family against a stated limit, every polynomial is either inside its limit or carries the poorly-determined warning, none crashes or runs without end, and the reply lists each fault found with the name of its new test. | A generated seeded set of 2,000 polynomials made by multiplying known factors, grouped into well-separated, repeated, clustered, widely scaled and high-order families, with the true roots stored beside each. | See S3 | None new |
| 4 | **Frequency response and stability margins** (add) | I need gain and phase against frequency, and to know how close to unstable a loop is. Compute gain and phase over a chosen range on a log scale, write a table file, and show the values at a few frequencies against hand-worked numbers for a simple lag. Then report gain margin, phase margin and the crossover frequencies for an open loop, checked on an example with known margins. | The table file has 200 rows with gain and phase at 0.1, 1 and 10 matching the hand-worked values, 0.7071 and -45 degrees at 1, and the printed gain margin, phase margin and both crossover frequencies of the third-order loop match the known values within 0.1 dB, 0.1 degree and 0.1 percent. | A generated simple lag with time constant 1 and gain 1 over the range 0.01 to 100 on a log scale with 200 points, plus a generated third-order open loop with gain 2 whose gain margin, phase margin and crossover frequencies are known by hand. | See S4 | None new |
| 5 | **Controller tuning** (add) | I want help choosing a controller. Add a three-term controller with proportional, integral and derivative parts, and tune it for a plant from its step response by a standard rule, then report the closed-loop step measures. | The three controller settings from the rule are printed and match a hand-worked application to the measured delay and time constant, and the closed-loop step measures show a stable loop with zero final error. | A generated plant made of a lag with time constant 10, gain 2 and a 1 second delay, with its step response table. | See S5 | None new |
| 6 | **Speed pass on searches and sweeps** (optimise) | Tuning by search and the 1,000-case uncertainty runs have become the slow part. Measure first: time a search tune from 10 starts on a sixth-order plant with delay, and a 1,000-case margin run on the same loop, and tell me where the time goes. Then make the slowest part faster and report the before and after times with every printed result unchanged. | The reply names where the time went, prints before and after times for both jobs with the after times lower, and the tuned settings, margins and share of unstable cases are identical to the stored results. | A generated sixth-order plant with a 1 second delay and a three-term controller, with a seeded 10-start search tune and a seeded 1,000-case uncertainty run whose printed results are stored before any change. | See S6 | None new |
| 7 | **State-space models and discrete-time conversion** (add) | Some of my systems have several inputs and outputs, and my controller runs on a sampled computer. Add models in state form with matrices, convert to and from transfer functions, and show poles agree both ways on a fourth-order example. Then convert continuous models to sampled ones at a given sample time by the hold-equivalent method and by the trapezoid-rule method, and compare step responses with the continuous one. | Poles from the state form and from the converted transfer functions agree to eight decimal places and converting back gives the same poles, both sampled models are printed, the hold-equivalent step response matches the continuous one at every sample instant to 1e-9, and the trapezoid one differs by a small printed amount. | A generated fourth-order model with two inputs and two outputs, given as matrices built from known poles, plus a generated second-order continuous plant with a sample time of 0.1 seconds. | See S7 | None new |
| 8 | **One simulation engine for every kind of block** (refactor) | Time simulation has grown in three separate places: the transfer function stepper, the state model simulator and the mixed sampled-and-continuous simulator, each with its own step control, its own table writer and its own handling of delay. Next I want limits and other nonlinear blocks inside loops, which would mean a fourth copy. Tidy it into one engine that steps any diagram of blocks, where a block only says how its state moves and what it outputs. Behaviour must not change: the whole test suite passes and saved cases give identical output. Bring the notes on how the program is organised up to date. | All 40 saved cases give byte-identical output tables and printed measures before and after, the full test suite passes, and the organisation notes describe the engine and the few things a block must provide. | A generated set of 40 saved cases covering step, impulse and arbitrary-input responses, delays, stiff systems, state models with initial conditions and mixed sampled loops, each with its output table and printed measures stored before the tidy-up. | See S8 | None new |
| 9 | **Actuator limits, disturbances and noise** (add) | Real actuators have limits and real loops get pushed around. Add output limits and rate limits on the controller output in the time simulation, and show the step response with and without them for a large setpoint change. Then inject a step disturbance at the plant input and random measurement noise from a seed, and report output deviation and control effort. | The limited controller output never leaves the range or exceeds the rate and rise time is printed as longer with the limits, and the disturbance report prints peak and spread of output deviation and of control effort, the output returns to the setpoint, and the same seed gives identical numbers. | A generated loop with a three-term controller, a lag plant, output limits of plus and minus 1, a rate limit of 2 per second and a setpoint step of 10, plus the tuned loop from the tuning session with a step disturbance of size 1 at the plant input at 5 seconds and measurement noise of spread 0.01 from seed 3. | See S9 | None new |
| 10 | **Design files and reports** (add) | I want to keep and share designs. Save a whole design to one text file, with plant, controller, sample time, limits and test settings, reopen it, and reproduce every number. | The saved file reopens and the recomputed poles, margins, step measures and battery results equal the originals to the last printed digit. | A generated design holding a third-order plant, a three-term controller, a sample time of 0.05, output limits and a battery of five tests. | See S10 | None new |

## Session plans

### S1 — Transfer functions and block diagrams (add)

**Turn-1 intent:** I want to write loopdesign, a design tool in Python for feedback control loops that runs with nothing else installed. First, I want to enter a transfer function as numerator and denominator polynomials and get its poles, zeros and steady gain. Show it on a second-order example and a fifth-order one with known answers.

**Fixtures:** A generated second-order transfer function with known poles and a fifth-order one built by multiplying five known factors.

**Hidden checks:** Printed poles, zeros and steady gain for both examples match the known values to six decimal places.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Combine blocks in series, in parallel and in a feedback loop, and show the closed-loop result for a plant with a controller and a sensor against the hand-worked answer. | The closed-loop numerator and denominator for a generated plant, controller and sensor match the hand-worked polynomials coefficient by coefficient. |
| Should root finding be inaccurate for repeated or clustered roots | Improve it, report the error on a polynomial with a triple root and on a twentieth-order one, and warn when roots are poorly determined. | Root errors are printed for a triple-root polynomial and a twentieth-order one, under 1e-4 and 1e-6, and a warning line appears for the triple root. |
| With blocks combining correctly | Cancel matching poles and zeros within a tolerance when simplifying, list what was cancelled, and warn when an unstable pole is among them. | Simplifying a function with two planted matching pairs lists both cancellations, and a warning is printed when the cancelled pole has a positive real part. |
| Now that simplifying works | Describe a whole block diagram in a text file, with named blocks, summing points and connections, and work out the transfer function between any two named signals. | A generated diagram file of six named blocks and two summing points gives a transfer function between two named signals equal to the hand-reduced one. |
| When the diagram file has a mistake | Explain unconnected inputs, unknown block names and a loop with no dynamics in it, with line numbers. | Three generated bad diagram files each give a message with the correct line number for the unconnected input, unknown block and loop without dynamics. |
| For a block that contains a pure time delay | Add delay as its own element, keep it exact where possible, and offer a rational approximation of chosen order with the error reported. | The rational approximation of a 0.5 second delay at orders 1, 2 and 4 is printed with its phase error at a test frequency, falling as order rises. |

### S2 — Step and impulse response (add)

**Turn-1 intent:** I want time responses. Work out the step and impulse response of a transfer function and print rise time, settling time, overshoot and final value for a second-order example with known answers.

**Fixtures:** A generated second-order system with natural frequency 2 and damping 0.5, whose step measures are known in closed form.

**Hidden checks:** Printed rise time, settling time, overshoot and final value match the closed-form answers, with overshoot within 0.1 points of 16.3 percent and final value 1.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given step measures that match the closed-form answers | Write the response as a table file of time and output with a sensible automatic time span and step, and let me override both. | A table file of time and output is written whose automatic span covers the settling time, and the override options change the row count and last time as asked. |
| Where a stiff system with very fast and very slow parts gives a wrong or slow answer | Choose the step size automatically with an error check, and report steps taken and the error against an exact answer. | For a generated system with poles at -1 and -10,000 the report prints steps taken and a largest error against the exact answer under 1e-6. |
| As soon as tables are written | Simulate the response to any input signal given as a table file, plus built-in ramp, sine and square inputs. | Responses to ramp, sine and square inputs and to a generated 500-row input table are written, and the sine response's steady amplitude matches the gain at that frequency. |
| In case the system is unstable or has a pole at zero | Report that the output grows without limit or ramps, give the growth rate, and skip measures that have no meaning. | For an unstable system the output states that the response grows with the printed rate, for a pole at zero that it ramps, and settling time and overshoot are left out. |
| Having got arbitrary inputs working | Report tracking error measures over the run, such as the integrated absolute and squared error and steady-state error for step and ramp inputs. | Integrated absolute and squared error are printed, and steady-state error for step and ramp inputs matches the values from the loop's low-frequency gain. |
| Whenever a system has a time delay | Simulate the delay exactly in the time response and show the dead time appears in the output table. | For a system with a 0.7 second delay the output table is exactly zero up to 0.7 seconds and matches the undelayed response shifted by 0.7 after. |

### S3 — Hardening the numerical core (reliability)

**Turn-1 intent:** Everything later rests on root finding and time simulation, so before going on I want a hardening round. Go looking for faults yourself: test root finding on polynomials built from known roots, including repeated roots, tight clusters, roots spread over twelve orders of magnitude, leading coefficients of zero and orders up to 40, and compare each answer with the roots it was built from. Fix what you find, each with a test that would have caught it, and tell me what you found.

**Fixtures:** A generated seeded set of 2,000 polynomials made by multiplying known factors, grouped into well-separated, repeated, clustered, widely scaled and high-order families, with the true roots stored beside each.

**Hidden checks:** A table prints the worst root error per family against a stated limit, every polynomial is either inside its limit or carries the poorly-determined warning, none crashes or runs without end, and the reply lists each fault found with the name of its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the root table is inside its limits | Check the time responses against an independent way of working out the same answer: for 500 seeded stable systems with distinct poles, write the step response exactly as a sum of exponential terms in a separate file that shares no code with the stepper, and compare. Fix every disagreement. | The comparison over 500 seeded systems prints the largest difference between the stepped and exact responses, under 1e-6 of the final value, and the seed of any system that fails. |
| With the stepper agreeing with exact answers | Go through every way the inputs can be malformed: an empty polynomial, a denominator of all zeros, a numerator of higher order than the denominator, text where a number belongs, a diagram file cut off halfway, an input table with missing rows or times that go backwards. Each gives a clear message and no half-written output. | A generated folder of at least 60 bad inputs each produces a message naming the file, line and fault with a non-zero exit, none crashes, and no output table is left behind. |
| For values at the extremes | Try coefficients from 1e-150 to 1e150, time constants from microseconds to years in one system, and gains of zero. No printed result may be a value that is not a real number, and the automatic time span must stay sensible. | A test over 50 generated extreme systems reports zero non-finite values in any printed result or table, each refused case gives a reason, and the automatic span for each covers the slowest mode. |
| Where a diagram is reduced to one transfer function | Check the reduction a second way: for 300 seeded random diagrams of 10 to 30 blocks, work out the response at 50 complex frequencies by solving the signal equations directly as numbers, and compare with the reduced transfer function evaluated at the same points. | The two methods agree within 1e-8 relative error at all 50 frequencies for all 300 seeded diagrams, and any failing diagram is printed with its seed. |
| Should very large or deeply nested diagrams be accepted without limit | Load a chain of 5,000 blocks, feedback loops nested 500 deep and a diagram whose reduced order would be in the thousands. Give each a clear outcome: a correct answer in reasonable time, or a stated limit with a message. | Three generated oversize diagrams each finish or stop at a named limit within a stated time, with no crash, and a diagram just under each limit reduces correctly. |
| Before moving on, provided table files are the last thing unchecked | Look at writing output: a missing folder, a path that is a folder, a write stopped halfway. An earlier good table must never be replaced by half a file. Then add a seeded random tester that builds systems, runs every command on them and can replay any failure from its seed, and run 5,000 systems. | Three failed-write tests each exit non-zero with the earlier table byte-identical afterwards, and the random tester reports 5,000 seeded systems run with zero crashes and zero non-finite outputs. |

### S4 — Frequency response and stability margins (add)

**Turn-1 intent:** I need gain and phase against frequency, and to know how close to unstable a loop is. Compute gain and phase over a chosen range on a log scale, write a table file, and show the values at a few frequencies against hand-worked numbers for a simple lag. Then report gain margin, phase margin and the crossover frequencies for an open loop, checked on an example with known margins.

**Fixtures:** A generated simple lag with time constant 1 and gain 1 over the range 0.01 to 100 on a log scale with 200 points, plus a generated third-order open loop with gain 2 whose gain margin, phase margin and crossover frequencies are known by hand.

**Hidden checks:** The table file has 200 rows with gain and phase at 0.1, 1 and 10 matching the hand-worked values, 0.7071 and -45 degrees at 1, and the printed gain margin, phase margin and both crossover frequencies of the third-order loop match the known values within 0.1 dB, 0.1 degree and 0.1 percent.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Unwrap the phase so it is continuous across the range, including systems with delay, and report the total phase change. | The unwrapped phase table has no jump over 180 degrees between rows, and the total phase change for a third-order lag with delay matches the worked value. |
| Now that phase is continuous | Produce the polar form of the open-loop response as a table and count encirclements of the critical point to judge closed-loop stability, checked on a stable and an unstable loop. | The polar table is written and the encirclement count gives stable for a generated stable loop and unstable for an unstable one, agreeing with the closed-loop poles. |
| For loops with more than one crossover | Handle loops with several crossovers, reporting every one and the worst case, on an example that is only stable for a middle range of gain. | For a generated loop stable only for gain between 2 and 20, every crossover is listed and the worst-case margins give that same gain range. |
| With margins reliable | Add delay margin and the closest distance of the open-loop response to the critical point as a single robustness number. | The printed delay margin equals phase margin in radians divided by crossover frequency, and the closest distance to the critical point matches a dense search. |
| Following a robustness number that matches the dense search | Trace how closed-loop poles move as gain goes from zero upward, write the paths to a table, and report the gain at which the loop goes unstable. | A path table of pole positions against gain is written, and the reported gain at which the loop goes unstable matches the gain margin found earlier. |
| Unless plant values are known exactly | Vary named plant values over ranges I give, 1,000 random combinations from a seed, and report the worst margins and the share of unstable cases. | A 1,000-case seeded run prints the worst gain and phase margins and the share of unstable cases, and repeats exactly with the same seed. |

### S5 — Controller tuning (add)

**Turn-1 intent:** I want help choosing a controller. Add a three-term controller with proportional, integral and derivative parts, and tune it for a plant from its step response by a standard rule, then report the closed-loop step measures.

**Fixtures:** A generated plant made of a lag with time constant 10, gain 2 and a 1 second delay, with its step response table.

**Hidden checks:** The three controller settings from the rule are printed and match a hand-worked application to the measured delay and time constant, and the closed-loop step measures show a stable loop with zero final error.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given rule-based settings that match the hand-worked ones | Tune instead by search to minimise a tracking error measure subject to a minimum phase margin, and compare with the rule-based result. | The search result is printed beside the rule result, with a lower error measure and a phase margin at or above the set minimum. |
| Should the derivative part amplify high frequencies badly | Add a filter on the derivative, apply it to the measurement only if I ask, and report the high-frequency controller gain before and after. | Controller gain at 100 times the crossover frequency is printed before and after the filter and is lower after, and the measurement-only option removes the output jump at a setpoint step. |
| As soon as search tuning works | Design a lead or lag compensator to hit a target phase margin and crossover frequency, and report what was achieved. | For a target of 50 degrees at crossover 2, the achieved phase margin and crossover are printed within 1 degree and 2 percent. |
| Whenever the search lands on different answers from different starting points | Run from several starts with a seed, report the spread, and pick the best with a note on how flat the optimum is. | Results from 10 seeded starts are listed with the spread of each setting, the best is chosen, and a flatness note states how much the score changes for a 10 percent change in settings. |
| Now that compensators can be designed | Add a feedforward path and a setpoint filter, and show setpoint tracking improves without changing disturbance rejection. | Setpoint tracking error is lower with feedforward and the setpoint filter, and the disturbance response table is identical to the one without them. |
| In case the plant has a long delay | Add a predictor arrangement that uses a plant model to compensate for the delay, and report its sensitivity to a 20 percent model error. | With the predictor the step response for a 5 second delay settles faster than without it, and the report shows overshoot and margin when the model delay is off by 20 percent. |

### S6 — Speed pass on searches and sweeps (optimise)

**Turn-1 intent:** Tuning by search and the 1,000-case uncertainty runs have become the slow part. Measure first: time a search tune from 10 starts on a sixth-order plant with delay, and a 1,000-case margin run on the same loop, and tell me where the time goes. Then make the slowest part faster and report the before and after times with every printed result unchanged.

**Fixtures:** A generated sixth-order plant with a 1 second delay and a three-term controller, with a seeded 10-start search tune and a seeded 1,000-case uncertainty run whose printed results are stored before any change.

**Hidden checks:** The reply names where the time went, prints before and after times for both jobs with the after times lower, and the tuned settings, margins and share of unstable cases are identical to the stored results.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before and after numbers are in | Take frequency sweeps next: time a 100,000-point sweep of a twentieth-order loop, find what is recomputed for every point, and cut it out. | Sweep time before and after is printed with the after time lower, and the gain and phase table is byte-identical. |
| With sweeps no longer the slow spot | Time a long step response of a twentieth-order stiff system, say how many steps are taken and where the time goes inside a step, and make it faster while keeping the same error check. | Steps taken and run time are printed before and after, the largest error against the exact answer stays under 1e-6, and the printed step measures are unchanged. |
| Should the pole paths take long at fine gain steps | Trace pole paths over 10,000 gain values and speed up the root finding by starting each step from the previous roots, with a fallback when a start fails. | Time for the 10,000-row path table is printed before and after, the table matches the earlier one to the last printed digit, and the count of fallbacks is reported. |
| For jobs made of many independent cases | Run the uncertainty cases and the search starts side by side on several processor cores, with results that do not depend on how many are used. | Times at 1, 2, 4 and 8 workers are printed for the 1,000-case run, and the results file is byte-identical at every worker count. |
| Now that the runs are spread over cores | Look at memory: simulate 10 million samples of a response, report peak memory, and write rows out as they are made instead of holding the whole table. | Peak memory before and after is printed with the after figure a small fraction of the before, and the first and last 1,000 rows of the table are identical. |
| Before returning to features, provided results are still identical | Keep the gains: add a timing command that runs four fixed jobs, records each time in a history file and flags any job more than 15 percent slower than its last record. | The history file gains one line per job per run, and a job slowed on purpose by more than 15 percent is flagged while the others are not. |

### S7 — State-space models and discrete-time conversion (add)

**Turn-1 intent:** Some of my systems have several inputs and outputs, and my controller runs on a sampled computer. Add models in state form with matrices, convert to and from transfer functions, and show poles agree both ways on a fourth-order example. Then convert continuous models to sampled ones at a given sample time by the hold-equivalent method and by the trapezoid-rule method, and compare step responses with the continuous one.

**Fixtures:** A generated fourth-order model with two inputs and two outputs, given as matrices built from known poles, plus a generated second-order continuous plant with a sample time of 0.1 seconds.

**Hidden checks:** Poles from the state form and from the converted transfer functions agree to eight decimal places and converting back gives the same poles, both sampled models are printed, the hold-equivalent step response matches the continuous one at every sample instant to 1e-9, and the trapezoid one differs by a small printed amount.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Simulate state models in time with initial conditions and report every state, not only the outputs. | A time simulation from a non-zero initial condition writes a table with a column for every state, matching the exact answer for a decoupled test model to 1e-6. |
| With state simulation working | Test whether every state can be driven by the inputs and seen at the outputs, and report which modes fail. | For a model with one planted mode that cannot be driven and one that cannot be seen, the report names exactly those two modes. |
| Now that undriven and unseen modes are named | Place closed-loop poles by state feedback at locations I choose, and report the gains and the resulting poles. | The printed gains place the closed-loop poles at the four requested locations within 1e-6, checked by recomputing the poles. |
| Given sampled models that match at the sample instants | Simulate a sampled controller around a continuous plant with the hold between them, and report behaviour between samples as well as at them. | The mixed simulation table has ten points between each pair of samples, the controller output is constant within each sample period, and peak overshoot between samples is printed. |
| As soon as mixed simulation works | Write the sampled controller as a difference equation with coefficients, and check it reproduces the simulated controller output sample for sample over 10,000 samples. | The printed difference equation run over 10,000 generated input samples matches the simulated controller output with a largest difference under 1e-12. |
| Following an exported difference equation | Add one sample of computation delay and report its effect on margins. | Margins are printed with and without the one-sample delay, and the phase margin drop equals the crossover frequency times the sample time in angle. |

### S8 — One simulation engine for every kind of block (refactor)

**Turn-1 intent:** Time simulation has grown in three separate places: the transfer function stepper, the state model simulator and the mixed sampled-and-continuous simulator, each with its own step control, its own table writer and its own handling of delay. Next I want limits and other nonlinear blocks inside loops, which would mean a fourth copy. Tidy it into one engine that steps any diagram of blocks, where a block only says how its state moves and what it outputs. Behaviour must not change: the whole test suite passes and saved cases give identical output. Bring the notes on how the program is organised up to date.

**Fixtures:** A generated set of 40 saved cases covering step, impulse and arbitrary-input responses, delays, stiff systems, state models with initial conditions and mixed sampled loops, each with its output table and printed measures stored before the tidy-up.

**Hidden checks:** All 40 saved cases give byte-identical output tables and printed measures before and after, the full test suite passes, and the organisation notes describe the engine and the few things a block must provide.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved cases match exactly | Prove the new layout by adding a throwaway block, a sign-flipping gain, using only the steps in the notes, simulate a loop containing it, and tell me which files had to be touched. Then take it out again. | The reply lists the files touched (one new block and its registration), the loop's response matches the same loop built with a gain of minus one, and after removal the 40 cases are unchanged. |
| With one engine in place | Transfer functions, state models and sampled models are converted into each other by code spread across the commands, with polynomial helpers copied in several files. Give me one model type with the conversions in one place and one polynomial module. | Poles, zeros and conversions for the earlier fourth- and tenth-order examples print exactly as before, and a search shown in the reply finds polynomial multiplication defined once. |
| Next, for the measures | Rise time, settling time, overshoot, error integrals and oscillation checks are worked out inside the simulators. Move them into separate functions that take any time table, so the same measures work on every kind of run. | Printed measures for the 40 saved cases are identical before and after, and a test computes all measures from a table file alone with no model present. |
| Where table files are written by several pieces of code | Response tables, frequency tables and path tables each have their own writer with its own header and number layout. Put them behind one table module for writing and reading. | Every table file from the 40 saved cases and the frequency and path examples is byte-identical before and after, and a round-trip test reads each back with no change. |
| Should each command still read its own options | Describe all commands and their options in one place, generate the help text from that description, and make unknown options fail the same way everywhere. | The help text lists every command and option from the single description, outputs of the 40 saved cases are unchanged, and an unknown option on any command gives the same style of message naming it. |
| Before moving on, provided nothing in the output has changed | Tidy the tests: many build the same systems by hand. Give them shared builders and one helper that runs a case and compares with a stored table, drop tests that duplicate each other, and report the test count and suite time before and after. | The reply lists test counts and suite time before and after, each removed test is named beside the one that covers the same thing, and the full suite passes. |

### S9 — Actuator limits, disturbances and noise (add)

**Turn-1 intent:** Real actuators have limits and real loops get pushed around. Add output limits and rate limits on the controller output in the time simulation, and show the step response with and without them for a large setpoint change. Then inject a step disturbance at the plant input and random measurement noise from a seed, and report output deviation and control effort.

**Fixtures:** A generated loop with a three-term controller, a lag plant, output limits of plus and minus 1, a rate limit of 2 per second and a setpoint step of 10, plus the tuned loop from the tuning session with a step disturbance of size 1 at the plant input at 5 seconds and measurement noise of spread 0.01 from seed 3.

**Hidden checks:** The limited controller output never leaves the range or exceeds the rate and rise time is printed as longer with the limits, and the disturbance report prints peak and spread of output deviation and of control effort, the output returns to the setpoint, and the same seed gives identical numbers.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Should the integral part overshoot badly after hitting the limit | Add protection against integrator wind-up by two methods and compare overshoot and recovery time. | Overshoot and recovery time are printed for no protection and for the two methods, and both methods give lower overshoot than none. |
| After the opening check passes | Add a dead zone, backlash and a relay with hysteresis as blocks usable in the diagram file. | A diagram file using a dead zone, backlash and a hysteresis relay loads, and each block's output for a generated triangle-wave input matches hand-worked values. |
| With those blocks usable in a diagram | Detect a sustained oscillation in a simulation and report its amplitude and period, on a loop with a relay. | For a relay loop the detector reports a sustained oscillation with amplitude and period that match a direct reading of the output table within 1 percent. |
| Given a repeatable disturbance and noise report | Compute the loop's sensitivity curves and report their peaks, and show the noise and disturbance results match what those curves predict. | The peaks of the sensitivity curves are printed, and the simulated output noise spread matches the value predicted from the curves within 10 percent. |
| Now that sensitivity curves work | Run a standard battery: setpoint step, load step, noise, 20 percent plant gain change and added delay, with pass or fail against limits I set in a file. | The battery prints one pass or fail line per test against a generated limits file, and tightening one limit flips exactly that line to fail. |
| In case random runs vary too much to judge | Repeat over 200 seeds and report averages and ranges of each measure. | Average, lowest and highest of each measure over 200 seeds are printed, and the run repeats exactly with the same seeds. |

### S10 — Design files and reports (add)

**Turn-1 intent:** I want to keep and share designs. Save a whole design to one text file, with plant, controller, sample time, limits and test settings, reopen it, and reproduce every number.

**Fixtures:** A generated design holding a third-order plant, a three-term controller, a sample time of 0.05, output limits and a battery of five tests.

**Hidden checks:** The saved file reopens and the recomputed poles, margins, step measures and battery results equal the originals to the last printed digit.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| As soon as the saved file reopens | Produce a plain-text design report with model summary, poles and zeros, margins, step measures, battery results and warnings. | The report file contains the six named sections, and its margin and pole figures match the values printed by the separate commands. |
| With the report produced | Write all the curves behind the report as table files in one folder with a list of what each contains. | A folder of table files is written with a list file naming each one, and every listed file exists with a header row and more than one data row. |
| When I have two candidate designs | Compare two design files side by side and list every difference in settings and in results, marking which is better on each measure. | Comparing two generated designs lists each differing setting and result, with a mark per measure showing which design is better. |
| For a design file that is damaged or from an older layout | Give a clear message naming the bad entry, and upgrade older files with a note of what was assumed. | A file with one damaged entry gives a message naming it, and a generated older-layout file is upgraded with a note of each assumed value. |
| Having compared two designs | Run a folder of 50 design files in one go, with a summary table and a non-zero exit when any design fails its limits. | A generated folder of 50 designs with 3 built to fail prints a 50-row summary and exits with a non-zero code. |
| Should the folder run be slow | Report time per design, reuse results for files that have not changed, and run the rest side by side with identical output. | Time per design is printed, a second run reports 50 reused results, and after changing two files only those two are rerun with an identical summary. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
