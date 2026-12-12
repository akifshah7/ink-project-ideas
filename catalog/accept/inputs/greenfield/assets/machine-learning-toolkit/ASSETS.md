# machine-learning-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated table of 10,000 rows with 19 feature columns and a two-class target column split 70 to 30, loaded with seed 42 and a 20 percent test share. |
| 2 | Generated blob data of 2,000 rows in two classes and a noisy line of 2,000 rows built from slope 3 and intercept 1. |
| 3 | The generated half-moons dataset of 4,000 rows with a little noise, split 80 to 20. |
| 4 | A generated noisy two-class dataset of 5,000 rows with 20 columns, 5 of them useful, split 80 to 20. |
| 5 | Generated blob data of 3,000 rows in 4 planted groups in two columns, with seed 5. |
| 6 | A generated two-class dataset of 2,000 rows and a logistic regression model, checked with 5 folds and seed 9. |
| 7 | A generated table of 3,000 rows with number, category and text columns, planted gaps and a two-class target. |
| 8 | A forest pipeline fitted on the generated 10,000-row table and saved to a model file. |
| 9 | Six training runs of three model kinds on two generated datasets with fixed seeds. |
| 10 | Four logged runs of different models on the same generated dataset, each with 5 folds and 3 seeds. |
