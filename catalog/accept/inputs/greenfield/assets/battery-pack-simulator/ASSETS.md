# battery-pack-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated cell description (a 50 Ah cell with a 21-point voltage curve, 1.2 milliohm series resistance and two pairs with time constants of 12 s and 400 s) and three generated current profiles: a constant 50 A discharge from full, a 100 A pulse of 30 s followed by 1 hour of rest, and a 10,000-step random profile. |
| 2 | The generated cell with a heat capacity of 900 J/K, cooling of 0.8 W/K to ambient, a resistance table across -20 to 60 C and 0 to 100 percent charge (a grid of 9 by 11 values) and an entropy coefficient curve of 21 points; profiles of a 150 A discharge at 25 C ambient, the same at -10 C, and a 4-hour rest after heating. |
| 3 | A generated pack description of 96 groups in series with 4 cells in parallel (384 cells), a capacity spread of 1.5 percent, resistance spread of 5 percent, starting charge spread of 1 percent, 0.05 milliohm link resistance per joint, a neighbour heat link of 0.3 W/K and a seed; a 1-hour discharge profile at the pack's one-hour rate. |
| 4 | 200 generated random packs (1 to 20 groups, 1 to 6 cells in parallel, random spreads, some with leaks and open cells), each with a random 2-hour profile; 60 generated malformed description and profile files; and four small cases with hand-worked answers kept in the tests. |
| 5 | The 96 by 4 pack with a sensor description (voltage noise 2 mV rounded to 1 mV, current offset 0.1 A and noise 0.2 A, 16 temperature probes on chosen cells, a 100 ms sample period) and six generated fault scenarios: overcharge, deep discharge, short circuit, overheating, a stuck voltage reading and a lost temperature probe. |
| 6 | Three generated cycles of 1,800 s each at 1 s resolution with seeded variation (city with 22 stops, motorway at 110 to 130 km/h, a hill route with a 600 m climb and descent); a vehicle description (1,900 kg, drag area, rolling resistance, a drivetrain efficiency map of 8 by 8 points); and a day scenario of two commutes, a fast charge and an overnight charge. |
| 7 | The 96 by 4 pack over a generated 24-hour scenario at a 10 ms step (8.64 million steps, about 3.3 billion cell updates), measured with traces kept in memory at a reduced rate and nothing over 8 MB written; a 960-cell pack for scaling; and 20 saved short reference traces. |
| 8 | The day scenario and a 7-day scenario with the sensor errors from before (0.1 A current offset, 2 mV noise), each starting with the estimator told a starting charge that is wrong by 10 percent; and a generated cold-day variant at -5 C. |
| 9 | 40 saved scenarios covering every feature so far (single cell, packs with faulty cells, the six protection cases, charging, checkpoints, estimators), with their traces, event records and score tables saved before the work begins, each under 1 MB. |
| 10 | Generated ageing parameters (calendar fade following a square-root-of-time law with temperature and charge factors; cycle fade per amp-hour moved with depth, current and temperature factors; resistance growth tied to both); a year plan of weekday commutes, weekend trips, seasonal ambient from -5 to 32 C and two charging habits; a horizon of 8 years. |
