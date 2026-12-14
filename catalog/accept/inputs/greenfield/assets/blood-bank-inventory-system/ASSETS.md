# blood-bank-inventory-system fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated intake file from a fixed seed of 5,000 units over 60 days: red cells, platelets and plasma in the 8 groups in realistic proportions, each with a donation number carrying a check character from a scheme of your own, and 50 lines with planted single-character slips or swapped neighbours. |
| 2 | The 5,000 generated units placed in 3 fridges, 2 freezers and 1 agitator with 6 shelves each, and a clock that tests can move forward day by day over 60 days. |
| 3 | 2,000 generated patients from a fixed seed, 120 of them with one to three antibodies, the 5,000 units with antigen typing recorded on 1,500 of the red cell units, and a compatibility table written out by hand in the tests for all 64 pairs of groups for each of the three components. |
| 4 | A generated exhaustive grid of every patient group, unit group and component with up to 3 antibodies from a list of 12 and 4 special requirements, around 1,500,000 cases, a second rule set written separately for the tests, and 2,000 seeded random sequences of 200 actions on units. |
| 5 | A generated 30 days of work from a fixed seed: 3,000 requests for the 2,000 patients, with collection, return and transfusion events, 200 requests cancelled, 300 never collected, and the generator's own tally of units transfused per group. |
| 6 | The generated stock and 30 days of work, extended so that 300 units are splits and 150 platelet units are pools of 4 donations each, a donor file linking 4,000 donors to their donations, and 20 generated recall notices with the generator's list of every affected unit and patient. |
| 7 | A generated journal in scratch/ from a fixed seed of 5,000,000 entries for 600,000 units and 150,000 patients over 10 years, with 40,000 splits and pools, plus saved outputs of 200 chosen queries from before the speed work. |
| 8 | A generated year of daily demand per component and group from a fixed seed with weekday patterns and 6 surge days, deliveries each weekday morning, and three ordering rules to compare: fixed top-up, top-up less expected expiry, and a weekday forecast. |
| 9 | A fixed set of 60 runs saved in scratch/ before the tidy-up starts: the 60 days of storage, the 30 days of bench work, the 20 recalls, the ordering trial and the fault-hunt sequences, with every journal, report and printed output kept. |
| 10 | 10,000 generated lab days from seeds 1 to 10,000, each of 300 to 2,000 actions drawn from every command with deliberate collisions, such as two benches reserving the same unit and a recall arriving during an issue, and a list of 15 never-broken rules written as checks. |
