# Predict house prices without fooling yourself

## Learner brief

- Who is learning: a made-up learner who works in spreadsheets all day and knows a little Python.
- What they know: rows, columns, averages, running a script, loops and functions at a basic level.
- At the end they can: build a price guesser on generated sales, test it on sales it has not seen, and catch leaks that make it look better than it is.
- Deadline and optional topics: no deadline; sittings of about 2 hours, one chapter per sitting; no optional topics.
- Style preset: data-ai

## Table of contents

| No. | Chapter | What you build | Hours | Needs | Why here |
|---|---|---|---|---|---|
| 1 | [Measure a miss and beat a simple guess](01-beat-a-simple-guess.md) | A sales file and `score.py` with two baselines | 2 | none | You need a score and a bar to beat before any model |
| 2 | [Test your model on sales it has not seen](02-test-on-unseen-sales.md) | `fit.py`: train and test misses for five models | 2 | 1 | Uses the score to grade models fairly |
| 3 | [Find the leak before your friend does](03-find-the-leak.md) | `leaks.py`, `later.py` and an honest final number | 2 | 1, 2 | Leaks only make sense once you trust a test split |

The hours are one sitting each, shorter than the course factory's usual chapter size, because the course has three small chapters.

## Questions and their home chapter

| No. | Question | Home |
|---|---|---|
| 1 | What is mean absolute error and how do I compute it? | 1 |
| 2 | How is MAE different from RMSE? | 1 |
| 3 | What is a baseline and why start with one? | 1 |
| 4 | Why does a number read from a CSV file behave like text? | 1 |
| 5 | Why hold out a test set, and how large? | 2 |
| 6 | How do I fit a line, or several columns, with only the standard library? | 2 |
| 7 | What is overfitting and how do I see it? | 2 |
| 8 | How much can one split mislead me? | 2 |
| 9 | What is data leakage? | 3 |
| 10 | Which columns would I not have at prediction time? | 3 |
| 11 | Why must averages and fill-in values come from training rows only? | 3 |
| 12 | When should I split by time instead of at random? | 3 |

## Sources

### Chapter 1

#### Part 1: Make the sales and look at them

- [Python random module](https://docs.python.org/3/library/random.html): seeds, and which random calls are promised to repeat.
- [Python csv module](https://docs.python.org/3/library/csv.html): rows are read as strings, and files open with newline=''.

#### Part 2: Score a guess in dollars

- [Google Machine Learning Crash Course: loss](https://developers.google.com/machine-learning/crash-course/linear-regression/loss): MAE, MSE, RMSE and how squaring weighs large misses.

#### Part 3: Set the bar with a baseline

- [Python statistics module](https://docs.python.org/3/library/statistics.html): median is the middle value and is less affected by outliers.
- [scikit-learn: metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html): comparing a model with simple rules of thumb.
- [Google: Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml): start without machine learning if a simple rule will do.

### Chapter 2

- [Google Crash Course: dividing the dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets): three sets, test sets wear out, duplicates.

#### Part 1: Hold some sales back

- [scikit-learn: cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html): testing on training data is a mistake; validation sets.
- [scikit-learn: train_test_split](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html): the default test share is 0.25 and a fixed random state repeats the split.
- [Forecasting: Principles and Practice, accuracy](https://otexts.com/fpp3/accuracy.html): test sets of about 20% are typical; MAE and RMSE.

#### Part 2: Fit a line, then use more columns

- [NIST handbook: linear least squares](https://www.itl.nist.gov/div898/handbook/pmd/section1/pmd141.htm): what least squares minimises, and trouble with outliers and extrapolation.
- [Python statistics module](https://docs.python.org/3/library/statistics.html): linear_regression, added in 3.10.

#### Part 3: Compare train and test

- [Google Crash Course: overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting): overfit and underfit.

### Chapter 3

- [Kapoor and Narayanan: Leakage and the Reproducibility Crisis](https://arxiv.org/abs/2207.07048): leakage found in 17 fields, 329 papers, in the 2022 version.
- [Princeton reproducibility page](https://reproducible.cs.princeton.edu/): the later table, 30 fields and 648 papers, with leakage types.
- [scikit-learn: GroupShuffleSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupShuffleSplit.html): keeping a whole group on one side of a split.

#### Part 1: A column from the future

- [scikit-learn: common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html): definition of data leakage; split first and fit only on train.

#### Part 2: A number computed with test rows

- [scikit-learn: common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html): definition of data leakage; split first and fit only on train.

#### Part 3: Training on the future

- [Forecasting: Principles and Practice, time series cross-validation](https://otexts.com/fpp3/tscv.html): rolling origin testing with no future observations.
- [scikit-learn: TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html): random style splits on ordered data train on the future.
- [Google: Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml): rule 33, test on data from after the training period.
