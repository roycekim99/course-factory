## Setup answers

The learner is made up for this example. Nobody real answered these questions.

- Goal: build a house price guesser and find out whether it works on sales it has not seen.
- Today: works in spreadsheets and knows a little Python (option c, has made something small).
- Starting order: try a small real project and have it explained along the way (option b).
- When stuck: poke at the code and see what happens (option d).
- Time: a couple of hours per sitting, no date (option c).
- Checking: small things to build or fix (option b).
- Helps or hinders: runnable code with real output, and error charts. Long text before any code loses them.
- What this changed in the course: each part leads with code you can run and its printed output, checks are mostly "fix this bug" or "write this piece", and the pictures are annotated code and SVG error charts.

## Research notes

- Test set size has no single rule: the forecasting textbook calls about 20% typical, scikit-learn defaults to 25%, and Google says there is no required percentage.
- The leakage counts differ between two pages by the same authors: the 2022 paper says 329 papers in 17 fields, the later web table says 648 papers in 30 fields. The chapters do not need either number.
- Python only promises that `random()` repeats across versions, so the pages name the version that produced the output.
- A random split hid the rising market completely. The time split showed it, which is why chapter 3 reports the lean as well as the miss.
- Left out: cross-validation in detail, gradient descent, and library tools such as scikit-learn, since the course uses the standard library only.
- The sales are generated, so the exact dollar results say nothing about any real housing market.

## Pilot review

- No real learner read chapter 1. It was reread from the point of view of the made-up beginner.
- Added a plain line on what `predict`, `fit_` and `lambda` mean, since a light Python user would stop there.
- Added the spreadsheet version of the average miss, and the warning that both baselines were scored on their own rows.
