# discrete-event-simulation-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated list of 10,000 events with seeded random fire times between 0 and 1,000, each carrying an id. |
| 2 | A generated single-server set-up with seeded random arrivals averaging one every 10 minutes and service averaging 8 minutes, run for 100,000 customers. |
| 3 | A generated model text of about 15 lines describing arrivals every 5 minutes on average, one service step using a clerk, and an exit. |
| 4 | A generated seed value and a request for 1,000,000 uniform draws between zero and one from the new source. |
| 5 | A generated single-desk run of 50,000 jobs that starts empty and idle with the load at 90 percent of capacity. |
| 6 | A generated two-server clinic model run for 30 simulated days, to be repeated under 20 different seeds. |
| 7 | A generated single-server set-up with two job classes, 20 percent urgent and 80 percent routine, at 85 percent load over 50,000 jobs. |
| 8 | A generated machine with a mean of 100 hours between failures and a mean repair of 10 hours, fed a steady stream of 30-minute jobs for 100,000 hours. |
| 9 | A generated experiment file with three settings, staff from 2 to 5, arrival rate at three levels and two queue rules, giving 24 combinations with 10 replications each. |
| 10 | A generated library folder with one working call-centre model, its settings file and stored expected results. |
