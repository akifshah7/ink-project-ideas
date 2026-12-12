# machine-learning-toolkit — Machine learning toolkit

## Persona

Data science teacher who tests each change on realistic generated datasets and reports what happened.

## Stack

- Language: Python
- Build: python3 -m compileall -q src
- Test: python3 -m unittest discover -s tests
- Marker: pyproject.toml
- Starter: Start with a pyproject.toml, src/main.py, and a unittest folder that prints the project name and a local smoke check. Use only the Python standard library.

## Product thinking

I am a data science teacher and I want a toolkit of the classic learning methods written from scratch, so my students can read how each one works and trust the scores it reports. The hard parts are honesty and speed: information leaking from the test rows into training, scores that look good only because the classes are unbalanced, trees and neighbour searches that crawl on tens of thousands of rows in plain code, and experiments nobody can repeat a month later. I check every method on generated data where the right answer is known. The product needs data splitting and scaling, neighbour and linear models, decision trees, forests and boosting, clustering, cross-validation and metrics, feature pipelines, saved model files with versions, experiment tracking and comparison reports.

## Roadmap

| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Data splitting and scaling** (add) | I want to load a data table, mark which column is the target, and split the rows into training and test sets from a seed. Generate a sample of 10,000 rows with 20 columns and report the split sizes and class shares. | The report shows 8,000 training and 2,000 test rows with no row in both, class shares printed for each part, and the same seed gives the same split twice. | A generated table of 10,000 rows with 19 feature columns and a two-class target column split 70 to 30, loaded with seed 42 and a 20 percent test share. | See S1 | None new |
| 2 | **Nearest neighbours and linear models** (add) | Give me the first two families. Add a nearest-neighbour classifier and linear regression, fit them on the generated data, and report test accuracy and error against the known answer. | The neighbour classifier's test accuracy on the blobs is above 95 percent, and the fitted line's slope and intercept are within 0.05 of 3 and 1 with test error near the planted noise level. | Generated blob data of 2,000 rows in two classes and a noisy line of 2,000 rows built from slope 3 and intercept 1. | See S2 | None new |
| 3 | **Decision trees** (add) | I want a decision tree classifier that picks the best split at each step and can print itself as readable rules. Fit it on the generated data and report depth, leaf count and train and test accuracy. | The report prints depth, leaf count, and train and test accuracy with train at or above test, and the printed rules applied by hand to five rows give the tree's own predictions. | The generated half-moons dataset of 4,000 rows with a little noise, split 80 to 20. | See S3 | None new |
| 4 | **Forests and boosting** (add) | One tree is unstable. Build a random forest of many trees on resampled rows with random column subsets, and report test accuracy against a single tree as the number of trees goes from 1 to 200. | A table of test accuracy at 1, 10, 50, 100 and 200 trees shows the forest above the single tree from 10 trees on and levelling off, and the same seed repeats the table. | A generated noisy two-class dataset of 5,000 rows with 20 columns, 5 of them useful, split 80 to 20. | See S4 | None new |
| 5 | **Clustering** (add) | Now methods with no target. Add k-means clustering with a careful choice of starting centres from a seed, and report how well it recovers the planted groups on the blob data. | The report shows 4 clusters whose match with the planted groups is above 95 percent of rows, with centres within 0.2 of the planted centres, and the same seed repeats the result. | Generated blob data of 3,000 rows in 4 planted groups in two columns, with seed 5. | See S5 | None new |
| 6 | **Cross-validation and metrics** (add) | One split is a coin toss. Add k-fold cross-validation with the mean and spread of the score across folds, usable with any model in the toolkit. | The output lists five fold scores with their mean and spread, every row is used for testing exactly once, and the same call works with a tree and a neighbour model. | A generated two-class dataset of 2,000 rows and a logistic regression model, checked with 5 folds and seed 9. | See S6 | None new |
| 7 | **Feature pipelines** (add) | Students keep leaking test data through preparation steps. Let me chain steps, such as fill, scale, encode and model, into one pipeline that is fitted on training rows only and behaves as a single model everywhere, including in cross-validation. | A pipeline of fill, scale, encode and model fits with one call, predicts with one call, and runs inside cross-validation with fold scores printed. | A generated table of 3,000 rows with number, category and text columns, planted gaps and a two-class target. | See S7 | None new |
| 8 | **Model files and versioning** (add) | A fitted model has to outlive the session. Save any fitted model or pipeline to a file in a documented format of our own, reopen it, and show predictions on 10,000 rows are identical. | The reopened model's predictions on all 10,000 rows equal the original's exactly, and the file layout matches the written format description field by field. | A forest pipeline fitted on the generated 10,000-row table and saved to a model file. | See S8 | None new |
| 9 | **Experiment tracking** (add) | Nobody remembers what they ran. Record every training run, with its data fingerprint, pipeline, settings, seed, scores, time and resulting model version, in a local run log I can list and filter. | The run log lists six entries each with data fingerprint, pipeline, settings, seed, scores, time and model version, and filtering by model kind returns two. | Six training runs of three model kinds on two generated datasets with fixed seeds. | See S9 | None new |
| 10 | **Comparison reports** (add) | I need to show the class which model is really better. Produce a plain-text report comparing chosen runs with scores, spread across folds and seeds, fit and predict time, each against its baseline. | The report file has one row per run with mean score, spread, fit time, predict time and gain over baseline, matching the figures in the run log. | Four logged runs of different models on the same generated dataset, each with 5 folds and 3 seeds. | See S10 | None new |

## Session plans

### S1 — Data splitting and scaling (add)

**Turn-1 intent:** I want to load a data table, mark which column is the target, and split the rows into training and test sets from a seed. Generate a sample of 10,000 rows with 20 columns and report the split sizes and class shares.

**Fixtures:** A generated table of 10,000 rows with 19 feature columns and a two-class target column split 70 to 30, loaded with seed 42 and a 20 percent test share.

**Hidden checks:** The report shows 8,000 training and 2,000 test rows with no row in both, class shares printed for each part, and the same seed gives the same split twice.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add splitting that keeps class shares equal in both parts, and splitting that keeps all rows of one group, such as one person, on the same side. | The share-keeping split gives class shares equal in both parts within 0.1 point, and with 500 generated groups no group id appears on both sides. |
| Once splits are fair | Add scaling to zero mean and unit spread, to a fixed range, and by median and quartiles, learned from the training rows only and then applied to the test rows. | After each of the three scalings the training columns show the target statistics exactly, such as mean 0 and spread 1, while the test columns show slightly different values. |
| If scaling was learned from all rows | Add a check that fails when any step has seen test rows, and show the leaked and clean scores differ on a built example. | The leak check passes on the clean flow and fails naming the step when scaling is fitted on all rows, and the leaked and clean scores on the built example are printed and differ. |
| Once scaling is leak-free | Generate teaching datasets from a seed: separable blobs, two interleaved half-moons, rings, a noisy line, and a table with useless and repeated columns. | Five teaching datasets are written from a seed with the asked row counts, the same seed gives byte-identical files, and the summary of the last one names its useless and repeated columns. |
| If the table has text categories or missing values | Turn categories into indicator columns with unseen categories at test time handled, and fill missing values from training rows only. | A table with a text category and planted gaps turns into indicator columns, a category unseen in training gives all-zero indicators without error, and fill values equal training-row statistics. |
| If a column is constant or the target is missing in some rows | Report it clearly, drop or stop by a rule I choose, and never divide by a zero spread. | A constant column and rows with a missing target are reported by name and count, handled by the chosen rule, and no not-a-number values appear in the output. |

### S2 — Nearest neighbours and linear models (add)

**Turn-1 intent:** Give me the first two families. Add a nearest-neighbour classifier and linear regression, fit them on the generated data, and report test accuracy and error against the known answer.

**Fixtures:** Generated blob data of 2,000 rows in two classes and a noisy line of 2,000 rows built from slope 3 and intercept 1.

**Hidden checks:** The neighbour classifier's test accuracy on the blobs is above 95 percent, and the fitted line's slope and intercept are within 0.05 of 3 and 1 with test error near the planted noise level.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add logistic regression fitted by gradient steps, with the loss printed as it falls, and show it finds the planted boundary. | The printed loss falls at every reported step, and the fitted boundary's direction is within 5 degrees of the planted one with test accuracy above 95 percent. |
| If neighbour search is slow on 10,000 rows | Build a space-partitioning tree for the search, show it returns the same neighbours as the plain search, and report both times at 50,000 rows. | On 50,000 rows the tree search returns the same neighbour ids as the plain search for 1,000 query rows, and both times are printed with the tree faster. |
| Once the linear models fit | Add penalties that shrink coefficients, both the squared kind and the kind that drives some to exactly zero, and show the useless columns' coefficients vanish as the penalty grows. | A table of coefficients against penalty strength shows the useless columns reaching exactly zero under the zeroing kind and shrinking without reaching zero under the squared kind. |
| If gradient steps diverge or crawl | Add step-size control and a stopping rule, warn when the limit of steps is hit, and report steps taken with and without scaling. | Steps taken are printed with and without scaling, fewer with scaling, and a run capped at 10 steps prints a warning that the limit was hit. |
| Once penalties work | Extend to more than two classes for both families, and add distance weighting and a choice of distance measure for neighbours. | On a generated four-class dataset both families score above 90 percent, and the neighbour results are printed for two distance measures with and without distance weighting. |
| If I want a floor to compare against | Add baseline models that predict the most common class or the mean, and print every model's score next to its baseline. | The score table shows each model beside its baseline, and the baseline accuracy equals the share of the most common class. |

### S3 — Decision trees (add)

**Turn-1 intent:** I want a decision tree classifier that picks the best split at each step and can print itself as readable rules. Fit it on the generated data and report depth, leaf count and train and test accuracy.

**Fixtures:** The generated half-moons dataset of 4,000 rows with a little noise, split 80 to 20.

**Hidden checks:** The report prints depth, leaf count, and train and test accuracy with train at or above test, and the printed rules applied by hand to five rows give the tree's own predictions.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add limits on depth, leaf size and minimum gain, and show train accuracy falling and test accuracy rising as the tree is restrained. | A table over five depth limits shows train accuracy falling as the limit tightens and test accuracy highest at a middle setting. |
| If growing a tree on 50,000 rows is slow | Find splits by sorting each column once rather than at every step, and report the time before and after with identical trees. | Time to grow on 50,000 rows is printed before and after, and the printed rules of the two trees are identical text. |
| Once limits work | Add regression trees that predict a number, and pruning back a full tree by a cost setting chosen on held-out rows. | A regression tree on the noisy line gives test error below the mean-predicting baseline, and the pruned tree chosen on held-out rows has fewer leaves and no worse held-out error. |
| Once pruning works | Handle category columns and missing values directly in splits, and print rules that say which way missing values go. | On a table with a category column and 10 percent planted gaps the tree fits without filling, and each printed rule with a gap-affected column states which branch missing values take. |
| If two splits tie | Break ties by a fixed rule so the same data and seed always give the same tree, and prove it across repeated runs. | Ten repeated fits on a dataset built with tied splits produce rule text with one identical checksum. |
| If I want to know what the tree relies on | Report each column's importance by total gain and by the score drop when the column is shuffled, and show they disagree on the repeated-columns dataset. | Both importance tables are printed, and on the repeated-columns dataset gain puts all weight on one copy while shuffling shows a small drop for each copy. |

### S4 — Forests and boosting (add)

**Turn-1 intent:** One tree is unstable. Build a random forest of many trees on resampled rows with random column subsets, and report test accuracy against a single tree as the number of trees goes from 1 to 200.

**Fixtures:** A generated noisy two-class dataset of 5,000 rows with 20 columns, 5 of them useful, split 80 to 20.

**Hidden checks:** A table of test accuracy at 1, 10, 50, 100 and 200 trees shows the forest above the single tree from 10 trees on and levelling off, and the same seed repeats the table.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Estimate the test score from the rows each tree did not see, and show it tracks the real test score. | The unseen-rows estimate is printed beside the real test score at each forest size and stays within 2 points of it from 50 trees on. |
| If 200 trees take too long | Grow trees side by side on several processor cores with the same forest for a given seed whatever the number of cores, and report the times. | Forests grown on 1, 2 and 4 cores with the same seed give identical predictions on the test rows, and the three times are printed. |
| Once forests are quick | Add boosting, where each small tree corrects the errors of those before it, for regression and for two-class problems, with a learning rate. | Boosting with a learning rate of 0.1 prints training loss falling every round, and beats a single small tree on both a regression and a two-class test set. |
| If boosting keeps improving on training rows but worsens on held-out rows | Stop early by watching a held-out set, report the best round, and keep the model from that round. | The round-by-round table shows held-out loss turning upward, the best round is reported, and the kept model has exactly that many trees. |
| Once boosting stops sensibly | Add row and column subsampling per round and a minimum leaf weight, and show the effect of each on the noisy dataset. | A table shows test score on the noisy dataset for each of the three settings turned on in turn against the plain run. |
| If I want to compare the families fairly | Report accuracy, fit time and predict time for a single tree, the forest and boosting on five generated datasets. | A 15-row table gives accuracy, fit time and predict time for the three families on five generated datasets. |

### S5 — Clustering (add)

**Turn-1 intent:** Now methods with no target. Add k-means clustering with a careful choice of starting centres from a seed, and report how well it recovers the planted groups on the blob data.

**Fixtures:** Generated blob data of 3,000 rows in 4 planted groups in two columns, with seed 5.

**Hidden checks:** The report shows 4 clusters whose match with the planted groups is above 95 percent of rows, with centres within 0.2 of the planted centres, and the same seed repeats the result.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Run several restarts, keep the best, and report how often different starts land on different answers. | With 20 restarts the best within-cluster spread is kept, and the output counts how many restarts reached a different final spread. |
| If it fails on the half-moons and rings | Add a density-based method that grows clusters from crowded regions and marks stray points as noise, and show it recovers those shapes. | On half-moons and rings the density method's clusters match the planted shapes for over 95 percent of rows, and 50 planted stray points are marked as noise. |
| Once two methods exist | Add bottom-up merging of clusters with a choice of linkage rule, the full merge history saved to a file, and a cut at any number of clusters. | A merge history file with one line per merge is written, 2,999 lines for 3,000 rows, and cutting at 4 clusters recovers the planted groups on the blobs under at least one linkage rule. |
| Once merging works | Add measures that need no true labels, such as within-cluster spread and a separation score per point, and use them to suggest the number of clusters. | A table of within-cluster spread and average separation score for 2 to 8 clusters is printed, and the suggested number on the blob data is 4. |
| If the data have many columns | Add reduction to a few main directions of variation, with the share of variation explained by each, and cluster on the reduced data. | On a generated 30-column table whose variation lies in 3 directions the explained shares are printed, the first three sum to over 95 percent, and clustering on them recovers the groups. |
| If clustering 100,000 rows is slow | Add a small-batch variant of k-means, report time and quality against the full method, and use the neighbour search tree in the density method. | Time and within-cluster spread on 100,000 rows are printed for the full and small-batch methods, with the batch one faster and its spread within 5 percent. |

### S6 — Cross-validation and metrics (add)

**Turn-1 intent:** One split is a coin toss. Add k-fold cross-validation with the mean and spread of the score across folds, usable with any model in the toolkit.

**Fixtures:** A generated two-class dataset of 2,000 rows and a logistic regression model, checked with 5 folds and seed 9.

**Hidden checks:** The output lists five fold scores with their mean and spread, every row is used for testing exactly once, and the same call works with a tree and a neighbour model.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add the full set of classification measures: confusion table, precision, recall, their combined score, balanced accuracy and averaged versions for several classes. | On a hand-worked set of 20 predictions the confusion table, precision, recall, combined score and balanced accuracy match the hand values, as do both averaged versions for three classes. |
| If accuracy looks high on unbalanced classes | Show on a 95 to 5 dataset how accuracy misleads, and add the area under the true-positive against false-positive curve and under the precision against recall curve, with curve points written to a table. | On a generated 95 to 5 dataset the always-majority model scores 95 percent accuracy and 0.5 area under the curve, and both curve tables are written with areas matching hand sums on a small example. |
| Once measures are complete | Add regression measures, such as squared error, absolute error and share of variation explained, and probability measures, such as log loss and a calibration table. | Regression and probability measures on hand-worked sets of 10 values match the hand values to six digits, and the calibration table's counts sum to the row count. |
| Once all measures exist | Add grid and random search over model settings with cross-validation inside, and a held-out test score reported once at the end. | The search prints a score for every settings combination, names the best, and reports a single held-out test score from rows never used in the search. |
| If the chosen settings' score is optimistic | Add nested cross-validation and show the gap between the inner best score and the honest outer score on a small noisy dataset. | On a small noisy dataset with 30 settings tried, the inner best score is printed above the outer honest score, with the gap stated. |
| If rows are time-ordered or grouped | Add fold schemes that never train on the future and never split a group, and show the ordinary scheme overstates the score on a built example. | On a built time-ordered example the ordinary scheme's score is clearly above the forward-only scheme's, and a check confirms no fold trains on later rows or splits a group. |

### S7 — Feature pipelines (add)

**Turn-1 intent:** Students keep leaking test data through preparation steps. Let me chain steps, such as fill, scale, encode and model, into one pipeline that is fitted on training rows only and behaves as a single model everywhere, including in cross-validation.

**Fixtures:** A generated table of 3,000 rows with number, category and text columns, planted gaps and a two-class target.

**Hidden checks:** A pipeline of fill, scale, encode and model fits with one call, predicts with one call, and runs inside cross-validation with fold scores printed.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Apply different steps to different columns by name or type, and report the final column list with where each came from. | The final column list is printed with each output column's source column and step, and number and category columns show different steps applied. |
| If a pipeline step sees test rows during cross-validation | Prove with a counting check that each fold refits every step, and show the leaked and clean scores on the built example. | The counting check shows every step fitted exactly 5 times in 5-fold cross-validation and only on training rows, and the leaked and clean scores on the built example are printed and differ. |
| Once column-wise steps work | Add feature-making steps: powers and products of columns, binning, log transforms, and counts and simple word weights from a text column. | Each feature-making step applied to a 5-row hand-worked table gives the hand-worked columns, including word counts and weights for the text column. |
| Once features can be made | Add feature selection steps, by score with the target, by model importance and by stepwise removal, done inside the pipeline so selection is also leak-free. | Each of the three selection steps keeps the planted useful columns on the useless-columns dataset, and the counting check shows selection refitted in every fold. |
| If I search over settings | Let the search reach into any step's settings by name, including turning steps on and off, and reuse fitted early steps when only later ones change. | A search over settings named by step, including a step switched off, prints one row per combination, and a fit counter shows early steps fitted fewer times than the model step. |
| If a pipeline is put together wrongly | Explain a missing column, a step that outputs nothing, a model that is not last, and number-only steps given text, before any fitting starts. | Four wrongly built pipelines each fail before fitting with a message naming the step and the problem. |

### S8 — Model files and versioning (add)

**Turn-1 intent:** A fitted model has to outlive the session. Save any fitted model or pipeline to a file in a documented format of our own, reopen it, and show predictions on 10,000 rows are identical.

**Fixtures:** A forest pipeline fitted on the generated 10,000-row table and saved to a model file.

**Hidden checks:** The reopened model's predictions on all 10,000 rows equal the original's exactly, and the file layout matches the written format description field by field.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the saved file reopens | Store with each model the column names and types it expects, the training data fingerprint, settings, seed and scores, and print them with an inspect command. | The inspect command prints expected column names and types, the training data fingerprint, settings, seed and scores, all equal to the values at fit time. |
| Once model files describe themselves | Refuse to predict on a table whose columns do not match, saying exactly which are missing, extra or of the wrong type. | Predicting on tables with a missing column, an extra column and a wrong-typed column is refused each time with that column named under the right heading. |
| Once mismatches are caught | Keep a local model store with names and version numbers, with list, compare and mark-as-current commands. | After saving three versions under one name, the list command shows three, compare prints their setting and score differences, and mark-as-current changes which one loads by default. |
| If a model file is damaged or from an older format version | Detect it by a checksum and a format number, explain it, and upgrade older files where possible. | A file with one byte flipped is rejected by checksum, and a generated older-format file is upgraded and predicts the same as before. |
| If large forests make huge or slow files | Store trees compactly, report file size and load time for a 500-tree forest, and predict on a million rows in a stream with bounded memory. | File size and load time for a 500-tree forest are printed before and after compaction, and streamed prediction of a million generated rows keeps peak memory under a fixed limit. |
| If I want predictions from the command line | Add a predict command that takes a model name, an input table and an output file, with per-row probabilities and a summary. | The predict command writes an output file with one probability row per input row and prints a summary of predicted class counts that sum to the row count. |

### S9 — Experiment tracking (add)

**Turn-1 intent:** Nobody remembers what they ran. Record every training run, with its data fingerprint, pipeline, settings, seed, scores, time and resulting model version, in a local run log I can list and filter.

**Fixtures:** Six training runs of three model kinds on two generated datasets with fixed seeds.

**Hidden checks:** The run log lists six entries each with data fingerprint, pipeline, settings, seed, scores, time and model version, and filtering by model kind returns two.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a rerun command that reproduces any past run from the log and confirms the scores match exactly, or says precisely what differs. | Rerunning any logged run prints matching scores, and after one data value is changed the rerun reports the fingerprint as the difference. |
| If a rerun does not match | Track down sources of run-to-run difference, such as row order, parallel work or unseeded choices, and remove them. | A test that shuffles row order and varies the number of cores reruns one run ten times and reports identical scores every time. |
| Once reruns match | Describe a set of runs in an experiment file, with models, setting grids, datasets and seeds, and run it with one command, skipping runs already in the log. | A generated experiment file of 3 models, 4 settings and 2 seeds runs 24 jobs with one command, and a second invocation reports 24 skipped. |
| If an experiment is interrupted | Resume from where it stopped with no duplicate or half-written entries in the log. | An experiment stopped after 10 of 24 jobs resumes to finish 14 more, and the log holds exactly 24 complete entries with no duplicates. |
| Once experiments resume | Run an experiment's jobs side by side, with a progress line and an estimate of time left, and the log identical to a one-by-one run apart from timings. | The side-by-side run prints progress lines with time left, and its log equals the one-by-one log once timing fields are removed. |
| If the log grows to thousands of runs | Keep listing and filtering fast, add tags and notes, and add archiving of old runs without losing the ability to rerun them. | With 5,000 generated log entries a filtered listing returns in under a second, tags and notes show in listings, and an archived run still reruns to the same scores. |

### S10 — Comparison reports (add)

**Turn-1 intent:** I need to show the class which model is really better. Produce a plain-text report comparing chosen runs with scores, spread across folds and seeds, fit and predict time, each against its baseline.

**Fixtures:** Four logged runs of different models on the same generated dataset, each with 5 folds and 3 seeds.

**Hidden checks:** The report file has one row per run with mean score, spread, fit time, predict time and gain over baseline, matching the figures in the run log.

Candidate turns

| When | Intent | Check |
| --- | --- | --- |
| If the opening check passes | Add a paired comparison across the same folds with a test and an interval for the difference, and say plainly when two models cannot be told apart. | The paired section prints the mean difference, interval and p-value per pair of models, and for two near-equal models states they cannot be told apart. |
| Once differences are tested | Add learning curves, the score against training set size, and validation curves, the score against one setting, as table files. | Learning-curve and validation-curve table files are written with one row per training size or setting value, with test score rising with training size. |
| Once curve tables are written | Add an error analysis section: the rows most often wrong, the confusion between classes, and the score by subgroup of a chosen column. | The error section lists the 20 rows most often wrong with counts, a confusion table summing to the test row count, and a score per subgroup of the chosen column. |
| If many models are compared at once | Adjust for the number of comparisons and rank models across several datasets with average ranks. | Adjusted p-values are printed beside the raw ones and are never smaller, and average ranks over five generated datasets sum to the expected total. |
| If the report must be traceable | Stamp it with run identifiers, data fingerprints and model versions, and refuse to compare runs scored on different test rows unless I say so. | The report carries run identifiers, fingerprints and model versions, and comparing runs scored on different test rows is refused unless the override option is given. |
| If the report takes long to build | Reuse stored fold scores from the run log instead of refitting, and report the time for a 40-run comparison. | The time to build a 40-run comparison from stored fold scores is printed, and a fit counter shows zero models refitted. |

[Source idea](https://github.com/akifshah7/ink-project-ideas/blob/main/new-ideas/README.md)
