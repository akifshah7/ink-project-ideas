# discrete-event-simulation-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated list of 10,000 events with seeded random fire times between 0 and 1,000, each carrying an id. |
| 2 | A generated single-server set-up with seeded random arrivals averaging one every 10 minutes and service averaging 8 minutes, run for 100,000 customers. |
| 3 | A generated seed value and a request for 1,000,000 uniform draws between zero and one from the new source. |
| 4 | A generated model text of about 15 lines describing arrivals every 5 minutes on average, one service step using a clerk, and an exit. |
| 5 | A set of 40 seeded sample runs covering every feature so far (calendar workloads, single and several servers, queue orders, stores and tanks, every distribution, changing arrival rates, the clinic and warehouse models in the language), with their logs and reports saved to scratch/ before the tidy-up. |
| 6 | A generated single-desk run of 50,000 jobs that starts empty and idle with the load at 90 percent of capacity. Plus a generated two-server clinic model run for 30 simulated days, to be repeated under 20 different seeds. |
| 7 | Generated copies of every kind of input (model text, hourly rate schedule, table of observed values), each damaged on purpose in many ways and kept in scratch/. Plus a set of queue set-ups with known textbook answers at loads from 30 to 95 percent, a run of 100,000,000 events, and models built to go wrong: a step that takes no time in a loop, a resource never released, a negative delay. |
| 8 | A generated single-server set-up with two job classes, 20 percent urgent and 80 percent routine, at 85 percent load over 50,000 jobs. Plus a generated machine with a mean of 100 hours between failures and a mean repair of 10 hours, fed a steady stream of 30-minute jobs for 100,000 hours. |
| 9 | The 30-station warehouse model with 5,000 orders a day, run for 30 simulated days under seeds 1 to 100, with the results file saved to scratch/ before any change. |
| 10 | A generated experiment file with three settings, staff from 2 to 5, arrival rate at three levels and two queue rules, giving 24 combinations with 10 replications each. Plus a library folder with one working call-centre model, its settings file and stored expected results. |
