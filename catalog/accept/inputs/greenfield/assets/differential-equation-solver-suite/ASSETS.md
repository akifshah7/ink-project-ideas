# differential-equation-solver-suite fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A built-in library of eight test problems with known closed-form solutions, including linear decay, a harmonic oscillator, a logistic curve and a three-variable linear system, written out as problem files by a generate command. |
| 2 | The eight known-solution problems plus four harder ones written out by the generator: an orbit with a close approach, a rapidly switching oscillator, a problem with a sharp front and a slowly decaying one over a very long span. |
| 3 | A falling-and-bouncing ball problem with a restitution factor whose bounce times follow a known geometric series, a pendulum whose zero crossings are known from its period, and an oscillator sampled on a grid of 10,000 output times. |
| 4 | Five stiff test problems written out by the generator: a linear system with rates 1 and 1e6 and a known solution, a three-species reaction with rates spanning nine orders of magnitude, a relaxation oscillator with a large stiffness parameter, and two more with reference solutions computed at very tight tolerance by a different method. |
| 5 | A generated diffusion problem on 20,000 cells with a known series solution, a two-species reaction-diffusion problem on 10,000 cells, and stored solution tables for both at reduced size taken before any change; timings come from an optimised build. |
| 6 | The twelve non-stiff and five stiff test problems, and a generated problem that is mild until t = 50, then stiff until t = 150, then mild again, with a reference solution from a tight-tolerance run of an independent one-step method. |
| 7 | A seeded generator of 2,000 random linear systems of size 2 to 8 with known solutions through their eigenvalues, 500 random nonlinear problems with solutions manufactured by adding a forcing term, and a hand-written set of 40 awkward problems with the expected behaviour of each written beside it. |
| 8 | A two-body orbit with known period and energy, a pendulum, a chain of 32 coupled oscillators and a three-body figure with a known repeating path, each run for 10,000 periods. |
| 9 | Saved runs of every method on the seventeen test problems and the long-run problems at three tolerances each, with their output tables, event logs, step histories and summaries stored before the reshaping. |
| 10 | The logistic and decay problems whose sensitivities have closed forms, a generated set of 200 noisy measurements from a three-parameter reaction model with known true parameters, and two boundary-value problems with known solutions, one linear and one nonlinear. |
