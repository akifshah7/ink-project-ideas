# pharmacokinetic-dosing-modeller fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A hand-worked case built into the tests: 500 mg injected at once, volume 50 L, clearance 5 L per hour, with concentrations asked for at 25 times from 0 to 48 hours. |
| 2 | A hand-worked two-volume case: clearance 5 L per hour, central volume 10 L, exchange clearance 10 L per hour, side volume 40 L, 500 mg injected at once; plus a generated three-volume case with a regimen of 10 infusions. |
| 3 | The hand-worked one-volume injection sampled at 12 times without noise, and a generated study file of 24 subjects with 14 timed levels each after one oral dose, with 10 percent random error from a fixed seed and each subject's true values kept by the generator. |
| 4 | Generated level files from a fixed seed with known true values: one oral subject with clearance 5 L per hour, volume 50 L and absorption rate 1 per hour sampled at 12 times, once without noise and once with 5 percent noise; and a two-volume infusion subject with 16 levels. |
| 5 | A generated folder in scratch/ of at least 160 broken regimen and level files from a fixed seed, each damaged in one named way with the message expected, plus the hand-worked cases and study files from the earlier sessions. |
| 6 | A population description file with typical clearance 5 L per hour and volume 50 L for a 70 kg patient, 30 percent spread between patients on each, and a generated set of 10,000 virtual patients with weights from 40 to 140 kg and a kidney function figure from 15 to 150. |
| 7 | A generated population of 100,000 virtual patients from a fixed seed, a regimen of 42 infusions over 14 days and a time grid of 1,345 points, which is about 134 million concentration values, plus the 10,000-patient tables from the previous session saved in scratch/ for comparison. |
| 8 | A targets file asking for a settled trough between 10 and 20 mg/L and a settled 24-hour exposure of at least 400 mg hours per litre; four candidate regimens of 750, 1,000, 1,250 and 1,500 mg every 12 hours as 1-hour infusions; and the 10,000-patient population. |
| 9 | The population description from before, and 1,000 generated patients from a fixed seed with known true clearance and volume, each with their dose history and either one trough level or a peak and a trough, with 10 percent measurement error. |
| 10 | A fixed set of 60 runs saved in scratch/ before the tidy-up starts: curves for every model and route, summary measures, fits, a 10,000-patient population table, the regimen comparison, the banded dosing table and 20 individual estimates, with every output file kept. |
