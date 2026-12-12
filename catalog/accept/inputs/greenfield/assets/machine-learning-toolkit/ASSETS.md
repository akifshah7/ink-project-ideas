# machine-learning-toolkit fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | A generated table of 10,000 rows with 19 feature columns and a two-class target column split 70 to 30, loaded with seed 42 and a 20 percent test share. Plus samples/uci/iris/, samples/uci/wine/ and samples/uci/optdigits/: the real Iris, Wine and handwritten digits tables as published, each with its description file, for the follow-up that loads them. |
| 2 | Generated blob data of 2,000 rows in two classes and a noisy line of 2,000 rows built from slope 3 and intercept 1. Plus samples/uci/optdigits/: the real handwritten digits table in its published training and test parts, with the description file that quotes nearest-neighbour accuracy on the test part. |
| 3 | A generated blob table of 50,000 rows in 5 columns with 1,000 query rows, and samples/uci/optdigits/: the real handwritten digits table with 64 pixel columns in its published training and test parts. Neighbour ids from the plain search are stored for both before any change. |
| 4 | The generated half-moons dataset of 4,000 rows with a little noise, split 80 to 20, and a generated noisy two-class dataset of 5,000 rows with 20 columns, 5 of them useful, split 80 to 20. |
| 5 | Generated blob data of 3,000 rows in 4 planted groups in two columns, with seed 5. |
| 6 | samples/uci/: the real Iris, Wine and handwritten digits tables, used whole and as the starting point for damage. Plus a generated folder of at least 80 damaged tables, each made from a real or generated table by one known fault, with the expected outcome recorded beside each. |
| 7 | A generated two-class dataset of 2,000 rows and a logistic regression model, checked with 5 folds and seed 9. |
| 8 | A generated set of 40 saved runs covering every model family, scaler, split scheme and measure so far, each with its predictions file and printed scores stored before the tidy-up; six of the runs use the real tables in samples/uci/. |
| 9 | A generated table of 3,000 rows with number, category and text columns, planted gaps and a two-class target, plus a forest pipeline fitted on the generated 10,000-row table and saved to a model file. |
| 10 | Six training runs of three model kinds on two generated datasets with fixed seeds, plus four logged runs of different models on the same generated dataset, each with 5 folds and 3 seeds. |
