# Chapter 2: Test your model on sales it has not seen

After this chapter you can hold back part of your sales, fit a model on the rest, and report a miss that tells you something about the next sale. You can also spot a model that only memorised its data.

## The whole picture

```mermaid
flowchart LR
  A["1. all 500 sales"] --> B["2. train: 400"]
  A --> C["3. test: 100, hidden"]
  B --> D["4. fit the model"]
  D --> E["5. predict the test sales"]
  C --> E
  E --> F["6. test miss"]
```

Caption: The model learns from one pile and is graded on the other.

In words: you shuffle the sales, keep 100 aside, fit on the other 400, and only then measure the miss on the 100.

## The project

Your friend wants to know how far off the next guess will be. You build `fit.py`, which prints train and test misses for five models. It is done when the script runs and you can name the model you would use and the one that fooled you. It uses `score.py` and `sales.csv` from chapter 1, with the same generated sales.

## Guess first

1. A model looks up the most similar house it has seen and repeats that price. What is its miss on the houses it learned from?

<details><summary>Answer</summary>

Close to zero, because the most similar house is usually the house itself. The number says nothing about new houses.

</details>

## Part 1: Hold some sales back

Grading a model on rows it learned from is like handing out the exam with the answers. So you split first. Put this at the top of `fit.py`:

```python
import random
from statistics import linear_regression, mean

from score import load, mae, fit_median, fit_per_sqft


def split(rows, test_share=0.2, seed=1):
    shuffled = rows[:]                              # copy, keep the original order
    random.Random(seed).shuffle(shuffled)
    cut = round(len(shuffled) * test_share)
    return shuffled[cut:], shuffled[:cut]           # train, test
```

`shuffled[:cut]` is the first 100 rows after shuffling and `shuffled[cut:]` is the rest, so no row is in both. The seed keeps the same 100 aside every run, which lets you compare two ideas fairly.

How big should the test pile be? There is no law. One forecasting textbook says about 20% is typical, and scikit-learn's split function uses 25% if you say nothing. Every test row is one row fewer to learn from, and a tiny test pile gives a jumpy score.

**Check:** this prints a test miss of $0. Find the bug.

```python
import random
from fit import fit_memorizer
from score import load, mae

sales = load()
shuffled = sales[:]
random.Random(1).shuffle(shuffled)
test = shuffled[:100]
train = shuffled
print(len(train), len(test), f"test miss ${mae(test, fit_memorizer(train)):,.0f}")
```

(`fit_memorizer` is in Part 3. Come back and run it after you add it.)

<details><summary>Answer</summary>

`train = shuffled` is all 500 rows, including the 100 test rows. It must be `shuffled[100:]`:

```text
500 100 test miss $0
400 100 test miss $73,952
```

The first line is the bug, the second is the fix. Printing the two sizes would have caught it: 500 plus 100 is more rows than you own.

</details>

## Part 2: Fit a line, then use more columns

A straight line says: price equals a starting amount plus a rate times sqft. Unlike the per sqft rule, it is free to choose the starting amount. "Least squares" picks the two numbers that make the sum of squared misses on the training rows as small as possible. Add to `fit.py`:

```python
def fit_line(rows):
    slope, base = linear_regression([r["sqft"] for r in rows],
                                    [r["price"] for r in rows])
    return lambda row: base + slope * row["sqft"]
```

`linear_regression` is built into Python's `statistics` module from version 3.10. On the training rows here, one more square foot adds $195.43 to the guess.

It takes only one input column. For several, you solve a small set of equations yourself. You do not need to follow the algebra to use it:

```python
def solve(a, b):
    """Solve a small system of linear equations (Gaussian elimination)."""
    n = len(b)
    m = [a[i] + [b[i]] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[pivot] = m[pivot], m[col]
        for r in range(n):
            if r != col:
                k = m[r][col] / m[col][col]
                m[r] = [x - k * y for x, y in zip(m[r], m[col])]
    return [m[i][n] / m[i][i] for i in range(n)]


def fit_least_squares(rows, features):
    x = [[1] + [r[f] for f in features] for r in rows]   # the 1 is the start amount
    y = [r["price"] for r in rows]
    n = len(x[0])
    a = [[sum(row[i] * row[j] for row in x) for j in range(n)] for i in range(n)]
    b = [sum(row[i] * price for row, price in zip(x, y)) for i in range(n)]
    w = solve(a, b)                                      # one weight per column
    return lambda row: w[0] + sum(wi * row[f] for wi, f in zip(w[1:], features))
```

A "feature" is an input column. `features` is the list of column names the model may use, so trying a new idea means editing that list. Least squares has a weak spot: one or two odd sales can drag the line, and it can behave badly for houses far outside the sizes it saw.

**Check:** what does this tell you, and which line is the honest one?

```python
from fit import split, fit_three, fit_memorizer   # add Part 3 first
from score import load, mae

train, test = split(load())
for f in (fit_three, fit_memorizer):
    print(f"{f.__name__}: fit on test ${mae(test, f(test)):,.0f}, "
          f"fit on train ${mae(test, f(train)):,.0f}")
```

<details><summary>Answer</summary>

```text
fit_three: fit on test $49,665, fit on train $49,741
fit_memorizer: fit on test $0, fit on train $73,952
```

"Fit on train" is the honest column: `fit` must only ever see `train`. The same bug barely moves the three column model and makes the memorizer look perfect. A small effect today does not make the line safe to write.

</details>

## Part 3: Compare train and test

Add the last pieces:

```python
def fit_memorizer(rows):
    def predict(row):
        nearest = min(rows, key=lambda r: (abs(r["sqft"] - row["sqft"]),
                                           abs(r["age"] - row["age"])))
        return nearest["price"]
    return predict


def fit_three(rows):
    return fit_least_squares(rows, ["sqft", "bedrooms", "age"])


MODELS = [("median price", fit_median), ("price per sqft", fit_per_sqft),
          ("line on sqft", fit_line), ("3 columns", fit_three),
          ("memorizer", fit_memorizer)]

if __name__ == "__main__":
    train, test = split(load())
    print(f"train: {len(train)}  test: {len(test)}")
    print(f"{'model':15} {'train miss':>10} {'test miss':>10}")
    for name, fit in MODELS:
        predict = fit(train)                        # learn from train only
        print(f"{name:15} {mae(train, predict):>10,.0f} {mae(test, predict):>10,.0f}")
```

```text
train: 400  test: 100
model           train miss  test miss
median price       122,013    120,024
price per sqft      59,792     52,119
line on sqft        59,507     51,890
3 columns           58,263     49,741
memorizer              545     73,952
```

<svg viewBox="0 0 360 224" width="100%" role="img" aria-label="Test miss of five models" fill="currentColor" font-size="13">
<text x="0" y="15">median price</text>
<rect x="0" y="21" width="260" height="14" opacity="0.6"/>
<text x="266" y="33">$120,024</text>
<text x="0" y="59">price per sqft</text>
<rect x="0" y="65" width="113" height="14" opacity="0.6"/>
<text x="119" y="77">$52,119</text>
<text x="0" y="103">line on sqft</text>
<rect x="0" y="109" width="112" height="14" opacity="0.6"/>
<text x="118" y="121">$51,890</text>
<text x="0" y="147">3 columns</text>
<rect x="0" y="153" width="108" height="14" opacity="0.6"/>
<text x="114" y="165">$49,741</text>
<text x="0" y="191">memorizer</text>
<rect x="0" y="197" width="160" height="14" opacity="0.6"/>
<text x="166" y="209">$73,952</text>
</svg>

Caption: The model that was best on its own data is far from best on new data.

In words: the memorizer misses by $545 on train and $73,952 on test, while the three column model misses by $49,741 on test.

That gap is overfitting: the model matched its training rows so closely that it fails on new ones. A model can also underfit, like the single median, which is bad on both piles.

Now be careful with the close results. The test pile is 100 houses, and a different 100 gives a different score.

**Check:** write a loop over seeds 0 to 19 that counts how often the three column model beats price per sqft on the test rows.

<details><summary>Answer</summary>

```python
from fit import split, fit_three
from score import load, mae, fit_per_sqft

sales = load()
wins = 0
for seed in range(20):
    train, test = split(sales, seed=seed)
    wins += mae(test, fit_three(train)) < mae(test, fit_per_sqft(train))
print(f"3 columns beat price per sqft on {wins} of 20 splits")
```

```text
3 columns beat price per sqft on 14 of 20 splits
```

It usually wins, and 6 times it does not. Over the same 20 splits the three column miss ran from $45,621 to $63,715, average $56,697. Quote a range like that, not only the friendliest split.

</details>

## The whole again

`load` reads 500 rows. `split` shuffles a copy and cuts off 100. Each model in `MODELS` is fitted on the 400, then `mae` scores it twice. You read the test column to choose, and the gap between columns to catch memorising. If you keep changing the model until the test score improves, the test pile has started to steer your choices. A third pile, called a validation set, is the usual answer: tune on validation and open the test pile at the end.

## Project finish

Without looking, write `try_columns.py`: fit on train with `["sqft"]`, then add `"age"`, then `"bedrooms"`, then `"month"`, and print both misses each time. It is done when you can say which column helped on test.

<details><summary>Result to compare with</summary>

```text
sqft                           train $59,507  test $51,890
sqft+age                       train $59,039  test $49,483
sqft+age+bedrooms              train $58,263  test $49,741
sqft+age+bedrooms+month        train $56,255  test $50,505
```

The train miss falls with every column you add. The test miss does not. `age` helps on this split, the other two do not, and the differences are small enough that 20 splits would be a better judge.

</details>

## Chapter quiz

1. Why does the split happen before fitting?
2. Model A: train $500, test $74,000. Model B: train $58,000, test $50,000. Which do you ship, and why?
3. You forgot the seed and your score changes on each run. What is going on?
4. Explain what least squares chooses.
5. You tried 30 column lists and kept the one with the lowest test miss. What can you no longer claim?
6. Train and test misses are both about $120,000. What is the problem?

<details><summary>Answers</summary>

1. So the test rows cannot shape the model. Otherwise the test miss partly measures memory.
2. B. You care about new sales, and A's gap between train and test shows memorising.
3. Each run holds back a different 100 houses, and houses differ in how hard they are to guess.
4. The weights that make the sum of squared misses on the training rows as small as possible.
5. That the test miss is a fair estimate for new sales. You picked using it, so choose with a validation set next time.
6. Underfitting. The model is too simple for the pattern, like one price for every house.

</details>
