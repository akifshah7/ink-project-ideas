# control-systems-designer fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated second-order transfer function with known poles and a fifth-order one built by multiplying five known factors. |
| 2 | A generated second-order system with natural frequency 2 and damping 0.5, whose step measures are known in closed form. |
| 3 | A generated seeded set of 2,000 polynomials made by multiplying known factors, grouped into well-separated, repeated, clustered, widely scaled and high-order families, with the true roots stored beside each. |
| 4 | A generated simple lag with time constant 1 and gain 1 over the range 0.01 to 100 on a log scale with 200 points, plus a generated third-order open loop with gain 2 whose gain margin, phase margin and crossover frequencies are known by hand. |
| 5 | A generated plant made of a lag with time constant 10, gain 2 and a 1 second delay, with its step response table. |
| 6 | A generated sixth-order plant with a 1 second delay and a three-term controller, with a seeded 10-start search tune and a seeded 1,000-case uncertainty run whose printed results are stored before any change. |
| 7 | A generated fourth-order model with two inputs and two outputs, given as matrices built from known poles, plus a generated second-order continuous plant with a sample time of 0.1 seconds. |
| 8 | A generated set of 40 saved cases covering step, impulse and arbitrary-input responses, delays, stiff systems, state models with initial conditions and mixed sampled loops, each with its output table and printed measures stored before the tidy-up. |
| 9 | A generated loop with a three-term controller, a lag plant, output limits of plus and minus 1, a rate limit of 2 per second and a setpoint step of 10, plus the tuned loop from the tuning session with a step disturbance of size 1 at the plant input at 5 seconds and measurement noise of spread 0.01 from seed 3. |
| 10 | A generated design holding a third-order plant, a three-term controller, a sample time of 0.05, output limits and a battery of five tests. |
