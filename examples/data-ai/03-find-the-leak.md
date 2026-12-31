# Chapter 3: Find the leak before your friend does

After this chapter you can catch the three leaks that make a price model look far better than it is: a column from the future, a number computed with test rows, and training on later sales than you test on.

## The whole picture

```mermaid
flowchart LR
  A["closing_fee: known after the sale"] -->|"leak 1"| M["model"]
  B["test prices in a street average"] -->|"leak 2"| M
  C["later months in training"] -->|"leak 3"| M
  M --> S["score looks too good"]
```

Caption: A leak is any route for information you would not have at guessing time.

In words: a fee from after the sale, test prices hidden in an average and sales from the future each reach the model and improve its score dishonestly.

## The project

You build `leaks.py` and `later.py`, then report one honest miss for your friend. It is done when you can say what the model would know on the day a house is listed. You need the files from chapters 1 and 2. The sales are still the generated ones.

## Guess first

1. You add one column and the test miss drops from $50,000 to $6,000. Good news?

<details><summary>Answer</summary>

Treat it as a bug until proven otherwise. A jump that large usually means the column contains the answer.

</details>

## Part 1: A column from the future

Data leakage means using information to build the model that would not be available when you make a real prediction. The score looks great and real use goes badly. Save this as `leaks.py`:

```python
from statistics import mean

from fit import split, fit_least_squares
from score import load, mae

BASE = ["sqft", "bedrooms", "age"]


def add_street_value(rows, learn_from):
    """street_value = the street's typical price per sqft times this house's sqft."""
    rates = {}
    for r in learn_from:
        rates.setdefault(r["street"], []).append(r["price"] / r["sqft"])
    overall = mean(r["price"] / r["sqft"] for r in learn_from)
    for r in rows:
        rate = mean(rates[r["street"]]) if r["street"] in rates else overall
        r["street_value"] = rate * r["sqft"]


def report(label, train, test, features):
    predict = fit_least_squares(train, features)
    print(f"{label:28} test miss: ${mae(test, predict):>7,.0f}")


if __name__ == "__main__":
    sales = load()
    train, test = split(sales)

    report("honest 3 columns", train, test, BASE)
    report("+ closing_fee (leak)", train, test, BASE + ["closing_fee"])

    add_street_value(train + test, learn_from=sales)    # WRONG: reads test prices
    report("+ street, all rows (leak)", train, test, BASE + ["street_value"])

    add_street_value(train + test, learn_from=train)    # right: train prices only
    report("+ street, train rows only", train, test, BASE + ["street_value"])
```

```text
honest 3 columns             test miss: $ 49,741
+ closing_fee (leak)         test miss: $  5,981
+ street, all rows (leak)    test miss: $ 20,569
+ street, train rows only    test miss: $ 26,805
```

<svg viewBox="0 0 360 180" width="100%" role="img" aria-label="Test miss with and without leaks" fill="currentColor" font-size="13">
<text x="0" y="15">honest, 3 columns</text>
<rect x="0" y="21" width="260" height="14" opacity="0.6"/>
<text x="266" y="33">$49,741</text>
<text x="0" y="59">honest, plus street</text>
<rect x="0" y="65" width="140" height="14" opacity="0.6"/>
<text x="146" y="77">$26,805</text>
<text x="0" y="103">street, all rows (leak)</text>
<rect x="0" y="109" width="108" height="14" opacity="0.6"/>
<text x="114" y="121">$20,569</text>
<text x="0" y="147">closing_fee (leak)</text>
<rect x="0" y="153" width="31" height="14" opacity="0.6"/>
<text x="37" y="165">$5,981</text>
</svg>

Caption: The two lowest scores here both come from leaks.

In words: the fee column gives $5,981, the leaky street column $20,569, the clean street column $26,805, and the plain model $49,741.

The fee is about 2.5% of the price and is paid at closing. On the listing day it does not exist. Note that you split correctly and the leak still happened, because it sits inside a column. No code error will warn you. For every column, ask: "Would I have this value at the moment I need the guess?"

**Check:** how would you have spotted `closing_fee` from the data alone?

<details><summary>Answer</summary>

Compare each column with the price. This prints the fee divided by the price, then how closely each column moves with price (1.000 is in lockstep):

```python
from statistics import correlation
from score import load

sales = load()
ratios = [r["closing_fee"] / r["price"] for r in sales]
print(f"fee / price: lowest {min(ratios):.4f}, highest {max(ratios):.4f}")
for name in ["sqft", "bedrooms", "age", "month", "closing_fee"]:
    values = [r[name] for r in sales]
    print(f"{name:12} {correlation(values, [r['price'] for r in sales]):+.3f}")
```

```text
fee / price: lowest 0.0225, highest 0.0279
sqft         +0.865
bedrooms     +0.775
age          -0.096
month        +0.138
closing_fee  +0.999
```

A column at 0.999 is the price in disguise. The number raises the question; knowing when the value gets written down answers it.

</details>

## Part 2: A number computed with test rows

A street average is a fair idea, since buyers do care about the street. The leak is in which rows built it. With `learn_from=sales`, a test house's own price goes into its street's average. There are 119 streets in the file with about 4 sales each, so one house is a large share of its own average. That is why the leaky score is $6,236 better than the clean one.

The rule to remember: split first, then learn everything from train. That covers averages, fill-in values for blank cells, scaling and the choice of columns. Apply the result to the test rows afterwards. The clean version still helps a lot ($49,741 down to $26,805), so keep it.

Repeated rows are another way test answers reach the model.

**Check:** an export listed 200 of your 500 sales twice. Fix the script so the score is honest.

```python
import random
from fit import split, fit_memorizer
from score import load, mae

sales = load()
exported_twice = sales + random.Random(3).sample(sales, 200)
train, test = split(exported_twice)
print(f"with repeats: ${mae(test, fit_memorizer(train)):,.0f}")
```

<details><summary>Answer</summary>

Remove repeats by `sale_id` before splitting:

```python
unique = list({r["sale_id"]: r for r in exported_twice}.values())
train, test = split(unique)
print(f"{len(exported_twice)} rows, {len(unique)} unique")
print(f"repeats removed: ${mae(test, fit_memorizer(train)):,.0f}")
```

```text
with repeats: $49,216
700 rows, 500 unique
repeats removed: $73,952
```

With repeats, many test houses had a twin in train, and the memorizer copied it.

</details>

## Part 3: Training on the future

A random split puts sales from month 24 in train and sales from month 3 in test. In real life you only know the past. Prices in this file were generated to rise every month, so save this as `later.py` and compare:

```python
from fit import split, fit_least_squares
from score import load, mae

sales = load()
random_train, random_test = split(sales)
time_train = [r for r in sales if r["month"] <= 19]
time_test = [r for r in sales if r["month"] > 19]
print(f"time split: {len(time_train)} train, {len(time_test)} test")

for features in (["sqft", "bedrooms", "age"], ["sqft", "bedrooms", "age", "month"]):
    print("columns:", ", ".join(features))
    for name, train, test in [("random split", random_train, random_test),
                              ("later months", time_train, time_test)]:
        predict = fit_least_squares(train, features)
        miss = mae(test, predict)
        lean = sum(predict(r) - r["price"] for r in test) / len(test)
        print(f"  {name}: miss ${miss:,.0f}, average lean ${lean:+,.0f}")
```

```text
time split: 397 train, 103 test
columns: sqft, bedrooms, age
  random split: miss $49,741, average lean $+624
  later months: miss $63,068, average lean $-37,020
columns: sqft, bedrooms, age, month
  random split: miss $50,505, average lean $-279
  later months: miss $59,125, average lean $+2,994
```

"Lean" is the signed average you avoided as a score in chapter 1. As a second number it is useful, because it shows the direction. A lean of -$37,020 says the model guesses low on later sales: it learned old prices. Adding `month` nearly removes the lean. The random split showed no sign of the problem.

**Check:** one later period could be luck. Score four of them: train on the months before 13, 16, 19 and 22, and test the next three months each time.

<details><summary>Answer</summary>

```python
from fit import fit_least_squares
from score import load, mae

sales = load()
for start in (13, 16, 19, 22):
    train = [r for r in sales if r["month"] < start]
    test = [r for r in sales if start <= r["month"] < start + 3]
    p = fit_least_squares(train, ["sqft", "bedrooms", "age", "month"])
    print(f"train months 1-{start - 1:2}, test {start}-{start + 2}: "
          f"{len(train)} / {len(test)} rows, miss ${mae(test, p):,.0f}")
```

```text
train months 1-12, test 13-15: 248 / 62 rows, miss $56,562
train months 1-15, test 16-18: 310 / 69 rows, miss $59,568
train months 1-18, test 19-21: 379 / 64 rows, miss $52,976
train months 1-21, test 22-24: 443 / 57 rows, miss $61,939
```

This is called rolling origin testing: the training window grows and the test window is always just after it.

</details>

## The whole again

Trace your columns once. `closing_fee` is out because it is born after the sale. `street_value` stays, built from train rows only. `month` stays, because you know today's date when you guess. The split is by time, since you will always guess sales that have not happened yet.

## Project finish

Write `final.py` from a blank file: time split at month 19, columns `sqft`, `bedrooms`, `age`, `month`, `street_value` from train only. Print your model and both chapter 1 baselines on the same test rows. It passes if you beat price per sqft with no leak.

<details><summary>Result to compare with</summary>

```text
honest final: $26,629 on 103 later sales
median $134,734  per sqft $66,241
```

You can tell your friend: "On 103 later generated sales it missed by about $27,000 on average; price per square foot missed by about $66,000." With `closing_fee` and the all-rows street average left in, the same test gives $5,728, which you could never deliver.

</details>

## Chapter quiz

1. Which leaks here: "days until the sale closed" used to guess price at listing time?
2. You fill blank `age` cells with the average age of all 500 rows, then split. What is wrong?
3. Why did the fee column survive a correct split?
4. Your random split says $50,000 and your time split says $63,000. Which do you report?
5. The same houses sell twice over ten years and you want a score for houses the model never saw. How do you split?
6. Explain leakage to your friend in three sentences.

<details><summary>Answers</summary>

1. A column from the future. On listing day nobody knows when it will close.
2. The average contains test rows. Split first and take the fill value from train. The effect may be small, but the habit is what protects you.
3. The split divides rows. The leak is inside each row, in a column.
4. The time split, because it matches how you will use the model: past sales guessing later ones.
5. By house, so that all sales of one house land on the same side. Libraries call this a group split.
6. A good answer covers: the model saw something it will not have in real use; that made the test score too good; here the fee paid after the sale did it. For example: "My first score cheated. It used a fee that only exists after the sale. Without it the guesses are further off, and that is the number you can rely on."

</details>
