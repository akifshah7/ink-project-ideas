# machine-learning-toolkit — Machine learning toolkit

## Persona

Data science teacher who wants each change proven on generated datasets with known answers and on three small real tables, with the scores written out in the reply.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: The folder starts with pyproject.toml, src/main.py and a tests/ folder of unittest cases for a command called `learnkit`; its first smoke check splits ten numbered rows 80 to 20 with seed 1 and prints the two lists of row numbers. Use only the Python standard library, with no outside packages and no network. `samples/uci/` already holds three real tables, Iris, Wine and handwritten digits, staged before the first session; generated datasets, model files and run logs go in `scratch/`, which is not kept in the repository.

## Product thinking

I am a data science teacher and I want a toolkit of the classic learning methods written from scratch, so my students can read how each one works and trust the scores it reports. The hard parts are honesty and speed: information leaking from the test rows into training, scores that look good only because the classes are unbalanced, trees and neighbour searches that crawl on tens of thousands of rows in plain code, and experiments nobody can repeat a month later. I check every method on generated data where the right answer is known, and on three small well-known real tables kept on the machine. The product needs data splitting and scaling, neighbour and linear models, decision trees, forests and boosting, clustering, cross-validation and metrics, feature pipelines, saved model files with versions, experiment tracking and comparison reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Data splitting and scaling** (add) | I want to put together a machine learning toolkit in Python called learnkit, with the classic learning methods written from scratch so that each one can be read and its scores trusted. To start, I want to load a data table, mark which column is the target, and split the rows into training and test sets from a seed. Generate a sample of 10,000 rows with 20 columns and report the split sizes and class shares. | The report shows 8,000 training and 2,000 test rows with no row in both, class shares printed for each part, and the same seed gives the same split twice. | A generated table of 10,000 rows with 19 feature columns and a two-class target column split 70 to 30, loaded with seed 42 and a 20 percent test share. Plus samples/uci/iris/, samples/uci/wine/ and samples/uci/optdigits/: the real Iris, Wine and handwritten digits tables as published, each with its description file, for the follow-up that loads them. | See S1 | None new |
| 2 | **Nearest neighbours and linear models** (add) | Give me the first two families. Add a nearest-neighbour classifier and linear regression, fit them on the generated data, and report test accuracy and error against the known answer. | The neighbour classifier's test accuracy on the blobs is above 95 percent, and the fitted line's slope and intercept are within 0.05 of 3 and 1 with test error near the planted noise level. | Generated blob data of 2,000 rows in two classes and a noisy line of 2,000 rows built from slope 3 and intercept 1. Plus samples/uci/optdigits/: the real handwritten digits table in its published training and test parts, with the description file that quotes nearest-neighbour accuracy on the test part. | See S2 | None new |
| 3 | **Speed pass on neighbour search** (optimise) | Neighbour search crawls once the tables grow. Measure first: time the classifier on 50,000 generated rows with 1,000 query rows and on the real digits table in samples/uci/optdigits/, and tell me where the time goes. Then build a space-partitioning tree for the search, show it returns the same neighbours as the plain search, and report the before and after times. | The reply says where the time went, the tree search returns the same neighbour ids as the stored plain-search ones for every query row on both tables, and both times are printed for each table, with the tree faster on the generated one and the honest figure stated for the 64-column digits. | A generated blob table of 50,000 rows in 5 columns with 1,000 query rows, and samples/uci/optdigits/: the real handwritten digits table with 64 pixel columns in its published training and test parts. Neighbour ids from the plain search are stored for both before any change. | See S3 | None new |
| 4 | **Decision trees, forests and boosting** (add) | I want a decision tree classifier that picks the best split at each step and can print itself as readable rules. Fit it on the generated data and report depth, leaf count and train and test accuracy. One tree is unstable, so then build a random forest of many trees on resampled rows with random column subsets, and report test accuracy against a single tree as the number of trees goes from 1 to 200. | The tree report prints depth, leaf count and train and test accuracy with train at or above test, the printed rules applied by hand to five rows give the tree's own predictions, and a table of test accuracy at 1, 10, 50, 100 and 200 trees shows the forest above the single tree from 10 trees on and levelling off, repeating exactly with the same seed. | The generated half-moons dataset of 4,000 rows with a little noise, split 80 to 20, and a generated noisy two-class dataset of 5,000 rows with 20 columns, 5 of them useful, split 80 to 20. | See S4 | None new |
| 5 | **Clustering** (add) | Now methods with no target. Add k-means clustering with a careful choice of starting centres from a seed, and report how well it recovers the planted groups on the blob data. | The report shows 4 clusters whose match with the planted groups is above 95 percent of rows, with centres within 0.2 of the planted centres, and the same seed repeats the result. | Generated blob data of 3,000 rows in 4 planted groups in two columns, with seed 5. | See S5 | None new |
| 6 | **Hardening every model against bad and odd data** (reliability) | Time for a hardening round on everything so far. Go looking for faults yourself: give every loader, scaler and model the tables that break things, such as an empty table, one row, one class only, constant columns, repeated rows, columns of enormous or tiny values, text where numbers belong and missing targets, starting from the real tables in samples/uci/ and damaging them one way at a time. Each must give a clear message or a sensible result, never a crash or a score that is not a number. Fix what you find, each with a test that would have caught it, and tell me what you found. | Every damaged table gives its recorded outcome, either a named message or a finite result, with no crash and no not-a-number in any score, the untouched real tables give the same scores as before, and the reply lists each fault found with the name of its new test. | samples/uci/: the real Iris, Wine and handwritten digits tables, used whole and as the starting point for damage. Plus a generated folder of at least 80 damaged tables, each made from a real or generated table by one known fault, with the expected outcome recorded beside each. | See S6 | None new |
| 7 | **Cross-validation and metrics** (add) | One split is a coin toss. Add k-fold cross-validation with the mean and spread of the score across folds, usable with any model in the toolkit. | The output lists five fold scores with their mean and spread, every row is used for testing exactly once, and the same call works with a tree and a neighbour model. | A generated two-class dataset of 2,000 rows and a logistic regression model, checked with 5 folds and seed 9. | See S7 | None new |
| 8 | **One shape for every model and step** (refactor) | Each model family grew its own way of being fitted, asked for predictions and described: neighbours, linear models, trees, forests, boosting and the clustering methods all take their settings and data slightly differently, and cross-validation and the settings search have a branch for each. Next I want to chain preparation steps and a model into one unit and save any of them to a file, which this would make hard. Tidy it so every model and every preparation step offers the same few operations (take settings, fit on rows, predict or transform, describe itself) and the rest of the toolkit uses only those. Behaviour must not change: the whole test suite passes and saved runs give identical output. Bring the notes on how the toolkit is organised up to date. | All 40 saved runs give byte-identical prediction files and printed scores before and after, the full test suite passes, and the organisation notes state the operations every model and step must offer. | A generated set of 40 saved runs covering every model family, scaler, split scheme and measure so far, each with its predictions file and printed scores stored before the tidy-up; six of the runs use the real tables in samples/uci/. | See S8 | None new |
| 9 | **Feature pipelines and model files** (add) | Students keep leaking test data through preparation steps, and a fitted model has to outlive the session. Let me chain steps, such as fill, scale, encode and model, into one pipeline that is fitted on training rows only and behaves as a single model everywhere, including in cross-validation. Then save any fitted model or pipeline to a file in a documented format of our own, reopen it, and show its predictions are identical. | A pipeline of fill, scale, encode and model fits with one call, predicts with one call and runs inside cross-validation with fold scores printed, and the reopened forest pipeline's predictions on all 10,000 rows equal the original's exactly, with the file layout matching the written format description field by field. | A generated table of 3,000 rows with number, category and text columns, planted gaps and a two-class target, plus a forest pipeline fitted on the generated 10,000-row table and saved to a model file. | See S9 | None new |
| 10 | **Experiment tracking and comparison reports** (add) | Nobody remembers what they ran, and I need to show the class which model is really better. Record every training run, with its data fingerprint, pipeline, settings, seed, scores, time and resulting model version, in a local run log I can list and filter. Then produce a plain-text report comparing chosen runs with scores, spread across folds and seeds, fit and predict time, each against its baseline. | The run log lists six entries each with data fingerprint, pipeline, settings, seed, scores, time and model version, filtering by model kind returns two, and the report file has one row per chosen run with mean score, spread, fit time, predict time and gain over baseline, matching the figures in the run log. | Six training runs of three model kinds on two generated datasets with fixed seeds, plus four logged runs of different models on the same generated dataset, each with 5 folds and 3 seeds. | See S10 | None new |

## Session plans

### S1 — Data splitting and scaling (add)

**Turn-1 intent:** I want to put together a machine learning toolkit in Python called learnkit, with the classic learning methods written from scratch so that each one can be read and its scores trusted. To start, I want to load a data table, mark which column is the target, and split the rows into training and test sets from a seed. Generate a sample of 10,000 rows with 20 columns and report the split sizes and class shares.

**Fixtures:** A generated table of 10,000 rows with 19 feature columns and a two-class target column split 70 to 30, loaded with seed 42 and a 20 percent test share. Plus samples/uci/iris/, samples/uci/wine/ and samples/uci/optdigits/: the real Iris, Wine and handwritten digits tables as published, each with its description file, for the follow-up that loads them.

**Hidden checks:** The report shows 8,000 training and 2,000 test rows with no row in both, class shares printed for each part, and the same seed gives the same split twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add splitting that keeps class shares equal in both parts, and splitting that keeps all rows of one group, such as one person, on the same side. | The share-keeping split gives class shares equal in both parts within 0.1 point, and with 500 generated groups no group id appears on both sides. |
| Now that splits are fair | Add scaling to zero mean and unit spread, to a fixed range, and by median and quartiles, learned from the training rows only and then applied to the test rows. | After each of the three scalings the training columns show the target statistics exactly, such as mean 0 and spread 1, while the test columns show slightly different values. |
| In case scaling was learned from all rows | Add a check that fails when any step has seen test rows, and show the leaked and clean scores differ on a built example. | The leak check passes on the clean flow and fails naming the step when scaling is fitted on all rows, and the leaked and clean scores on the built example are printed and differ. |
| With scaling leak-free | Generate teaching datasets from a seed: separable blobs, two interleaved half-moons, rings, a noisy line, and a table with useless and repeated columns. | Five teaching datasets are written from a seed with the asked row counts, the same seed gives byte-identical files, and the summary of the last one names its useless and repeated columns. |
| When the table has text categories or missing values | Turn categories into indicator columns with unseen categories at test time handled, and fill missing values from training rows only. | A table with a text category and planted gaps turns into indicator columns, a category unseen in training gives all-zero indicators without error, and fill values equal training-row statistics. |
| For the real tables in samples/uci/ | Load the three real tables as well. They have no header row, the class sits in the first column in one and the last in the others, one uses text labels, and some pixel columns of the digits table never change. Let me name the columns and the target in a small schema file, report rows, columns and rows per class for each, and make scaling cope with the constant columns. | For each of the three real tables the printed row count, column count and rows per class equal the figures in the description file staged beside it, the digits table's constant columns are listed by position, and scaling it leaves no not-a-number values. |

### S2 — Nearest neighbours and linear models (add)

**Turn-1 intent:** Give me the first two families. Add a nearest-neighbour classifier and linear regression, fit them on the generated data, and report test accuracy and error against the known answer.

**Fixtures:** Generated blob data of 2,000 rows in two classes and a noisy line of 2,000 rows built from slope 3 and intercept 1. Plus samples/uci/optdigits/: the real handwritten digits table in its published training and test parts, with the description file that quotes nearest-neighbour accuracy on the test part.

**Hidden checks:** The neighbour classifier's test accuracy on the blobs is above 95 percent, and the fitted line's slope and intercept are within 0.05 of 3 and 1 with test error near the planted noise level.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add logistic regression fitted by gradient steps, with the loss printed as it falls, and show it finds the planted boundary. | The printed loss falls at every reported step, and the fitted boundary's direction is within 5 degrees of the planted one with test accuracy above 95 percent. |
| For the real digits in samples/uci/optdigits/ | Try the neighbour classifier on real data: fit on the published training part of the handwritten digits, score on the published test part for each neighbour count the description file quotes, and print my figures beside the quoted ones with the confusion between digits. | The printed test accuracy for each quoted neighbour count is within half a point of the figure in the dataset's description file, and the confusion counts sum to the number of test rows. |
| With both linear models fitting | Add penalties that shrink coefficients, both the squared kind and the kind that drives some to exactly zero, and show the useless columns' coefficients vanish as the penalty grows. | A table of coefficients against penalty strength shows the useless columns reaching exactly zero under the zeroing kind and shrinking without reaching zero under the squared kind. |
| Should gradient steps diverge or crawl | Add step-size control and a stopping rule, warn when the limit of steps is hit, and report steps taken with and without scaling. | Steps taken are printed with and without scaling, fewer with scaling, and a run capped at 10 steps prints a warning that the limit was hit. |
| Now that penalties work | Extend to more than two classes for both families, and add distance weighting and a choice of distance measure for neighbours. | On a generated four-class dataset both families score above 90 percent, and the neighbour results are printed for two distance measures with and without distance weighting. |
| Whenever I want a floor to compare against | Add baseline models that predict the most common class or the mean, and print every model's score next to its baseline. | The score table shows each model beside its baseline, and the baseline accuracy equals the share of the most common class. |

### S3 — Speed pass on neighbour search (optimise)

**Turn-1 intent:** Neighbour search crawls once the tables grow. Measure first: time the classifier on 50,000 generated rows with 1,000 query rows and on the real digits table in samples/uci/optdigits/, and tell me where the time goes. Then build a space-partitioning tree for the search, show it returns the same neighbours as the plain search, and report the before and after times.

**Fixtures:** A generated blob table of 50,000 rows in 5 columns with 1,000 query rows, and samples/uci/optdigits/: the real handwritten digits table with 64 pixel columns in its published training and test parts. Neighbour ids from the plain search are stored for both before any change.

**Hidden checks:** The reply says where the time went, the tree search returns the same neighbour ids as the stored plain-search ones for every query row on both tables, and both times are printed for each table, with the tree faster on the generated one and the honest figure stated for the 64-column digits.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the first before and after numbers are in | Look harder at the digits case, where 64 columns may leave the tree little to skip. Measure the share of points visited per query as the column count goes from 2 to 8, 32 and 64, and choose between tree and plain search automatically by a measured rule. | A table prints the share of points visited at 2, 8, 32 and 64 columns, the automatic choice is never more than 10 percent slower than the better method on each, and neighbour ids are unchanged. |
| With the search method chosen automatically | Speed up the plain search itself: stop adding up a distance once it passes the current worst neighbour and keep only the best few candidates as you go, then report the gain on the digits table. | Plain-search time on the digits table is printed before and after with the after time lower, and neighbour ids and test accuracy are identical. |
| Should fitting the linear models show up next in the timings | Time logistic regression by gradient steps on the 10,000-row, 20-column table, report time per step and where it goes, and cut it without changing the path the loss takes. | Time per step is printed before and after, and the printed loss at every reported step is identical to the stored run. |
| For loading and preparing large tables | Time loading, splitting and scaling a generated 500,000-row table with peak memory, store columns compactly by type and remove repeated passes over the rows. | Load, split and scale times and peak memory are printed before and after, all lower after, with the same split and the same scaling statistics. |
| Now that single runs are quick | Predict in batches on several processor cores with results that do not depend on the number of cores, and report times for 100,000 query rows. | Times at 1, 2 and 4 cores are printed for 100,000 generated query rows, and the predictions file is byte-identical at each. |
| Before returning to features, provided results are still identical | Keep the gains: add a timing command that runs four fixed jobs, records each time in a history file and flags any job more than 15 percent slower than its last record. | The history file gains one line per job per run, and a job slowed on purpose by more than 15 percent is flagged while the others are not. |

### S4 — Decision trees, forests and boosting (add)

**Turn-1 intent:** I want a decision tree classifier that picks the best split at each step and can print itself as readable rules. Fit it on the generated data and report depth, leaf count and train and test accuracy. One tree is unstable, so then build a random forest of many trees on resampled rows with random column subsets, and report test accuracy against a single tree as the number of trees goes from 1 to 200.

**Fixtures:** The generated half-moons dataset of 4,000 rows with a little noise, split 80 to 20, and a generated noisy two-class dataset of 5,000 rows with 20 columns, 5 of them useful, split 80 to 20.

**Hidden checks:** The tree report prints depth, leaf count and train and test accuracy with train at or above test, the printed rules applied by hand to five rows give the tree's own predictions, and a table of test accuracy at 1, 10, 50, 100 and 200 trees shows the forest above the single tree from 10 trees on and levelling off, repeating exactly with the same seed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add limits on depth, leaf size and minimum gain, and show train accuracy falling and test accuracy rising as the tree is restrained. | A table over five depth limits shows train accuracy falling as the limit tightens and test accuracy highest at a middle setting. |
| Should growing a tree on 50,000 rows be slow | Find splits by sorting each column once rather than at every step, and report the time before and after with identical trees. | Time to grow on 50,000 rows is printed before and after, and the printed rules of the two trees are identical text. |
| With limits working | Add regression trees that predict a number, and pruning back a full tree by a cost setting chosen on held-out rows. | A regression tree on the noisy line gives test error below the mean-predicting baseline, and the pruned tree chosen on held-out rows has fewer leaves and no worse held-out error. |
| Given a forest that beats the single tree | Estimate the test score from the rows each tree did not see, and show it tracks the real test score. | The unseen-rows estimate is printed beside the real test score at each forest size and stays within 2 points of it from 50 trees on. |
| Next, with forests in place | Add boosting, where each small tree corrects the errors of those before it, for regression and for two-class problems, with a learning rate. | Boosting with a learning rate of 0.1 prints training loss falling every round, and beats a single small tree on both a regression and a two-class test set. |
| Where boosting keeps improving on training rows but worsens on held-out rows | Stop early by watching a held-out set, report the best round, and keep the model from that round. | The round-by-round table shows held-out loss turning upward, the best round is reported, and the kept model has exactly that many trees. |

### S5 — Clustering (add)

**Turn-1 intent:** Now methods with no target. Add k-means clustering with a careful choice of starting centres from a seed, and report how well it recovers the planted groups on the blob data.

**Fixtures:** Generated blob data of 3,000 rows in 4 planted groups in two columns, with seed 5.

**Hidden checks:** The report shows 4 clusters whose match with the planted groups is above 95 percent of rows, with centres within 0.2 of the planted centres, and the same seed repeats the result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Run several restarts, keep the best, and report how often different starts land on different answers. | With 20 restarts the best within-cluster spread is kept, and the output counts how many restarts reached a different final spread. |
| Whenever it fails on the half-moons and rings | Add a density-based method that grows clusters from crowded regions and marks stray points as noise, and show it recovers those shapes. | On half-moons and rings the density method's clusters match the planted shapes for over 95 percent of rows, and 50 planted stray points are marked as noise. |
| Now that two methods exist | Add bottom-up merging of clusters with a choice of linkage rule, the full merge history saved to a file, and a cut at any number of clusters. | A merge history file with one line per merge is written, 2,999 lines for 3,000 rows, and cutting at 4 clusters recovers the planted groups on the blobs under at least one linkage rule. |
| Following a merge history that recovers the planted groups | Add measures that need no true labels, such as within-cluster spread and a separation score per point, and use them to suggest the number of clusters. | A table of within-cluster spread and average separation score for 2 to 8 clusters is printed, and the suggested number on the blob data is 4. |
| For data with many columns | Add reduction to a few main directions of variation, with the share of variation explained by each, and cluster on the reduced data. | On a generated 30-column table whose variation lies in 3 directions the explained shares are printed, the first three sum to over 95 percent, and clustering on them recovers the groups. |
| Should clustering 100,000 rows be slow | Add a small-batch variant of k-means, report time and quality against the full method, and use the neighbour search tree in the density method. | Time and within-cluster spread on 100,000 rows are printed for the full and small-batch methods, with the batch one faster and its spread within 5 percent. |

### S6 — Hardening every model against bad and odd data (reliability)

**Turn-1 intent:** Time for a hardening round on everything so far. Go looking for faults yourself: give every loader, scaler and model the tables that break things, such as an empty table, one row, one class only, constant columns, repeated rows, columns of enormous or tiny values, text where numbers belong and missing targets, starting from the real tables in samples/uci/ and damaging them one way at a time. Each must give a clear message or a sensible result, never a crash or a score that is not a number. Fix what you find, each with a test that would have caught it, and tell me what you found.

**Fixtures:** samples/uci/: the real Iris, Wine and handwritten digits tables, used whole and as the starting point for damage. Plus a generated folder of at least 80 damaged tables, each made from a real or generated table by one known fault, with the expected outcome recorded beside each.

**Hidden checks:** Every damaged table gives its recorded outcome, either a named message or a finite result, with no crash and no not-a-number in any score, the untouched real tables give the same scores as before, and the reply lists each fault found with the name of its new test.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the damaged tables all give their recorded outcome | Check each model against an independent way of working out the same answer on 300 seeded small tables: the best tree split by trying every possible split, linear regression solved in exact fractions, one k-means step and the forest's vote counts done by plain loops written separately. Fix every disagreement. | The comparison over 300 seeded small tables reports zero differing splits and vote counts and coefficient and centre differences under 1e-9, with the seed of any failure printed. |
| With the models agreeing with the slow versions | Hunt for leaks, since those are the faults that flatter scores: shuffle the target labels and check every model and every preparation flow scores near chance on test rows, and plant a column that equals the target in test rows only. Anything that beats chance on shuffled labels is leaking; find it and fix it. | Over 20 seeds every model's test accuracy on shuffled labels is within 3 points of chance, and the leak check fails naming the step when scaling or filling is fitted on all rows. |
| Where two choices tie | Make sure the same data and seed always give the same model: tied splits in trees, neighbours at exactly equal distance, equal votes in a forest and equal distances to two cluster centres must all be broken by a fixed rule. | Ten repeated fits of each model family on tables built with ties give rule text, predictions and cluster labels with one identical checksum per family. |
| For tables at the extremes of size | Try a million rows of 5 columns, 200 rows of 2,000 columns, a target with 1,000 classes and a tree allowed to grow until every leaf holds one row. State the limits, keep memory bounded where a stream will do, and make sure deep trees do not exhaust the call depth. | Each of the four extreme cases finishes or stops at a stated limit with a clear message, peak memory and time are printed, and a tree 5,000 levels deep fits and predicts without error. |
| Should numbers overflow or vanish | Feed in feature values near 1e300 and 1e-300, predicted probabilities of exactly 0 and 1 in the loss, and gradient steps large enough to blow up. No score or coefficient may come out as not-a-number or infinite without a message saying why. | Tests for each numeric extreme print finite scores or a named warning, and the loss on probabilities of exactly 0 and 1 is a finite stated value. |
| Before moving on, provided each fault so far has its own test | Interrupt the writing of datasets, merge history files and prediction files at 50 points and make sure an earlier good file is never replaced by half a file. Then add a seeded random tester that builds odd tables, fits every model on them and can replay any failure from its seed, and run 2,000 tables. | After each of 50 stopped writes the earlier file is byte-identical, and the random tester reports 2,000 seeded tables with zero crashes and zero not-a-number scores. |

### S7 — Cross-validation and metrics (add)

**Turn-1 intent:** One split is a coin toss. Add k-fold cross-validation with the mean and spread of the score across folds, usable with any model in the toolkit.

**Fixtures:** A generated two-class dataset of 2,000 rows and a logistic regression model, checked with 5 folds and seed 9.

**Hidden checks:** The output lists five fold scores with their mean and spread, every row is used for testing exactly once, and the same call works with a tree and a neighbour model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| Given five fold scores with their mean and spread | Add the full set of classification measures: confusion table, precision, recall, their combined score, balanced accuracy and averaged versions for several classes. | On a hand-worked set of 20 predictions the confusion table, precision, recall, combined score and balanced accuracy match the hand values, as do both averaged versions for three classes. |
| Where accuracy looks high on unbalanced classes | Show on a 95 to 5 dataset how accuracy misleads, and add the area under the true-positive against false-positive curve and under the precision against recall curve, with curve points written to a table. | On a generated 95 to 5 dataset the always-majority model scores 95 percent accuracy and 0.5 area under the curve, and both curve tables are written with areas matching hand sums on a small example. |
| As soon as the measures are complete | Add regression measures, such as squared error, absolute error and share of variation explained, and probability measures, such as log loss and a calibration table. | Regression and probability measures on hand-worked sets of 10 values match the hand values to six digits, and the calibration table's counts sum to the row count. |
| Having added every measure | Add grid and random search over model settings with cross-validation inside, and a held-out test score reported once at the end. | The search prints a score for every settings combination, names the best, and reports a single held-out test score from rows never used in the search. |
| Unless the chosen settings' score can be trusted as it stands | Add nested cross-validation and show the gap between the inner best score and the honest outer score on a small noisy dataset. | On a small noisy dataset with 30 settings tried, the inner best score is printed above the outer honest score, with the gap stated. |
| When rows are time-ordered or grouped | Add fold schemes that never train on the future and never split a group, and show the ordinary scheme overstates the score on a built example. | On a built time-ordered example the ordinary scheme's score is clearly above the forward-only scheme's, and a check confirms no fold trains on later rows or splits a group. |

### S8 — One shape for every model and step (refactor)

**Turn-1 intent:** Each model family grew its own way of being fitted, asked for predictions and described: neighbours, linear models, trees, forests, boosting and the clustering methods all take their settings and data slightly differently, and cross-validation and the settings search have a branch for each. Next I want to chain preparation steps and a model into one unit and save any of them to a file, which this would make hard. Tidy it so every model and every preparation step offers the same few operations (take settings, fit on rows, predict or transform, describe itself) and the rest of the toolkit uses only those. Behaviour must not change: the whole test suite passes and saved runs give identical output. Bring the notes on how the toolkit is organised up to date.

**Fixtures:** A generated set of 40 saved runs covering every model family, scaler, split scheme and measure so far, each with its predictions file and printed scores stored before the tidy-up; six of the runs use the real tables in samples/uci/.

**Hidden checks:** All 40 saved runs give byte-identical prediction files and printed scores before and after, the full test suite passes, and the organisation notes state the operations every model and step must offer.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the 40 saved runs match exactly | Prove the new layout by adding a throwaway model, a nearest-centre classifier, using only the notes, and run it through cross-validation and the settings search without touching either. Say which files were changed, then take it out again. | The throwaway model prints fold scores and a search table, the reply lists the files touched (one new model and its registration), and the 40 runs are unchanged after removal. |
| With one shape in place | Every model checks its own settings in its own way. Give each a declared list of settings with types, ranges and defaults, checked in one place, so a bad setting is refused the same way everywhere and any model's settings can be listed. | A command lists the settings of every model with defaults, a bad value for any of them gives a message in one shared layout naming the setting and its allowed range, and the 40 runs are unchanged. |
| Next, for the tree code | The single tree, the forest and boosting each carry a near-copy of the code that grows a tree. Reduce them to one grower that all three use. | Printed rules of the single trees, forest predictions and the round-by-round boosting losses in the saved runs are identical before and after, and a search shown in the reply finds split finding written once. |
| Where seeds are handed down in different ways | Splits, resampling, starting centres and column subsets each take their seed differently. Give me one way of handing the seed down to every part, keeping every drawn number exactly as it is today. | All 40 saved runs are byte-identical, and a test shows two parts given the same seed through the new route draw the same numbers as before. |
| Should scores still be worked out in more than one place | Accuracy, error and the other measures are computed inside models, inside cross-validation and inside the search. Move them into one measures module that everything calls by name. | The hand-worked measure tests give the same values, fold scores in the saved runs are identical, and an unknown measure name gives a message listing the available ones. |
| Before moving on, provided the outputs are unchanged throughout | Tidy the tests: many build the same small datasets by hand. Give them shared dataset builders and one helper that fits and compares with stored predictions, drop tests that duplicate each other, and report the test count and suite time before and after. | The reply lists test counts and suite time before and after, each removed test is named beside the one that covers the same thing, and the full suite passes. |

### S9 — Feature pipelines and model files (add)

**Turn-1 intent:** Students keep leaking test data through preparation steps, and a fitted model has to outlive the session. Let me chain steps, such as fill, scale, encode and model, into one pipeline that is fitted on training rows only and behaves as a single model everywhere, including in cross-validation. Then save any fitted model or pipeline to a file in a documented format of our own, reopen it, and show its predictions are identical.

**Fixtures:** A generated table of 3,000 rows with number, category and text columns, planted gaps and a two-class target, plus a forest pipeline fitted on the generated 10,000-row table and saved to a model file.

**Hidden checks:** A pipeline of fill, scale, encode and model fits with one call, predicts with one call and runs inside cross-validation with fold scores printed, and the reopened forest pipeline's predictions on all 10,000 rows equal the original's exactly, with the file layout matching the written format description field by field.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Apply different steps to different columns by name or type, and report the final column list with where each came from. | The final column list is printed with each output column's source column and step, and number and category columns show different steps applied. |
| In case a pipeline step sees test rows during cross-validation | Prove with a counting check that each fold refits every step, and show the leaked and clean scores on the built example. | The counting check shows every step fitted exactly 5 times in 5-fold cross-validation and only on training rows, and the leaked and clean scores on the built example are printed and differ. |
| When a pipeline is put together wrongly | Explain a missing column, a step that outputs nothing, a model that is not last, and number-only steps given text, before any fitting starts. | Four wrongly built pipelines each fail before fitting with a message naming the step and the problem. |
| As soon as the saved file reopens | Store with each model the column names and types it expects, the training data fingerprint, settings, seed and scores, and print them with an inspect command. | The inspect command prints expected column names and types, the training data fingerprint, settings, seed and scores, all equal to the values at fit time. |
| Now that model files describe themselves | Keep a local model store with names and version numbers, with list, compare and mark-as-current commands. | After saving three versions under one name, the list command shows three, compare prints their setting and score differences, and mark-as-current changes which one loads by default. |
| For a model file that is damaged or from an older format version | Detect it by a checksum and a format number, explain it, and upgrade older files where possible. | A file with one byte flipped is rejected by checksum, and a generated older-format file is upgraded and predicts the same as before. |

### S10 — Experiment tracking and comparison reports (add)

**Turn-1 intent:** Nobody remembers what they ran, and I need to show the class which model is really better. Record every training run, with its data fingerprint, pipeline, settings, seed, scores, time and resulting model version, in a local run log I can list and filter. Then produce a plain-text report comparing chosen runs with scores, spread across folds and seeds, fit and predict time, each against its baseline.

**Fixtures:** Six training runs of three model kinds on two generated datasets with fixed seeds, plus four logged runs of different models on the same generated dataset, each with 5 folds and 3 seeds.

**Hidden checks:** The run log lists six entries each with data fingerprint, pipeline, settings, seed, scores, time and model version, filtering by model kind returns two, and the report file has one row per chosen run with mean score, spread, fit time, predict time and gain over baseline, matching the figures in the run log.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| After the opening check passes | Add a rerun command that reproduces any past run from the log and confirms the scores match exactly, or says precisely what differs. | Rerunning any logged run prints matching scores, and after one data value is changed the rerun reports the fingerprint as the difference. |
| Whenever a rerun does not match | Track down sources of run-to-run difference, such as row order, parallel work or unseeded choices, and remove them. | A test that shuffles row order and varies the number of cores reruns one run ten times and reports identical scores every time. |
| With reruns matching | Describe a set of runs in an experiment file, with models, setting grids, datasets and seeds, and run it with one command, skipping runs already in the log. | A generated experiment file of 3 models, 4 settings and 2 seeds runs 24 jobs with one command, and a second invocation reports 24 skipped. |
| Should an experiment be interrupted | Resume from where it stopped with no duplicate or half-written entries in the log. | An experiment stopped after 10 of 24 jobs resumes to finish 14 more, and the log holds exactly 24 complete entries with no duplicates. |
| Given a report that matches the run log | Add a paired comparison across the same folds with a test and an interval for the difference, and say plainly when two models cannot be told apart. | The paired section prints the mean difference, interval and p-value per pair of models, and for two near-equal models states they cannot be told apart. |
| Where the report must be traceable | Stamp it with run identifiers, data fingerprints and model versions, and refuse to compare runs scored on different test rows unless I say so. | The report carries run identifiers, fingerprints and model versions, and comparing runs scored on different test rows is refused unless the override option is given. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
