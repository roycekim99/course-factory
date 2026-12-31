# Chapter 1: Measure a miss and beat a simple guess

After this chapter you can make a sales file, score any price guess in dollars, and tell whether a new idea beats the lazy one. You need Python 3.10 or newer, a text editor and one folder.

## The whole picture

```mermaid
flowchart LR
  A["1. make_sales.py"] --> B["2. sales.csv"]
  B --> C["3. a guessing rule"]
  C --> D["4. average miss in dollars"]
  D -->|"try a better rule"| C
```

Caption: A rule is only as good as its average miss.

In words: one script writes the sales file, a rule guesses each price, you average how far off the guesses are, then you change the rule and measure again.

## The project

A friend who sells houses asks, "Can a computer guess a price from the listing?" You build `score.py`, which prints the average miss of two simple rules. It is done when `python3 score.py` shows two dollar amounts and you can say which rule wins and by how much.

## Guess first

1. You guess the same price, the middle one, for every house. Will the average miss be nearer $10,000 or $100,000?

<details><summary>Answer</summary>

Nearer $100,000. In the file you are about to make it is $121,609, because houses from 700 to 3,000 sqft cannot share one price.

</details>

## Part 1: Make the sales and look at them

The sales here are generated. No real house was sold. That is useful for learning, because you know what went into each price and can later check what a model picked up. Save this as `make_sales.py`:

```python
import csv
import random

random.seed(7)                                  # same seed, same "sales"

streets = [f"S{i:03d}" for i in range(1, 121)]
street_quality = {s: random.uniform(0.7, 1.3) for s in streets}

rows = []
for sale_id in range(1, 501):
    month = random.randint(1, 24)               # month 1 is the first month
    street = random.choice(streets)
    sqft = random.randint(700, 3000)
    bedrooms = max(1, min(5, round(sqft / 600 + random.gauss(0, 0.6))))
    age = random.randint(0, 80)
    value = 40000 + 170 * sqft * street_quality[street] + 6000 * bedrooms - 700 * age
    market = 1 + 0.01 * (month - 1)             # prices drift up every month
    price = round(value * market + random.gauss(0, 20000), -2)
    closing_fee = round(price * 0.025 + random.gauss(0, 200))  # paid AFTER the sale
    rows.append([sale_id, month, street, sqft, bedrooms, age, closing_fee, int(price)])

with open("sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["sale_id", "month", "street", "sqft", "bedrooms", "age",
                     "closing_fee", "price"])
    writer.writerows(rows)

print("wrote", len(rows), "generated sales to sales.csv")
```

Run `python3 make_sales.py`:

```text
wrote 500 generated sales to sales.csv
```

The first lines of the file:

```text
sale_id,month,street,sqft,bedrooms,age,closing_fee,price
1,13,S051,2334,3,51,15359,611600
2,7,S057,1364,2,14,5530,219000
3,1,S073,1319,1,78,6010,224300
4,20,S049,1308,2,32,8985,362400
```

It opens like any spreadsheet. `price` is the column you want to guess. The others are what you might guess it from. Keep an eye on `closing_fee`; it comes back in chapter 3.

The seed line makes the random numbers repeat from run to run. The numbers on this page came from Python 3.10.12. Python promises that its basic `random()` call repeats for the same seed, but other random helpers can change between versions, so your figures may differ a little.

One thing is unlike a spreadsheet: Python's CSV reader hands you every cell as text.

**Check:** this is meant to print the highest price. It prints `86800`. Fix it.

```python
import csv

with open("sales.csv", newline="") as f:
    rows = list(csv.DictReader(f))

print("highest price:", max(row["price"] for row in rows))
```

<details><summary>Answer</summary>

The prices are text, so `max` compares them character by character, and "86800" beats "758600" because "8" comes after "7". Convert each one:

```python
print("highest price:", max(int(row["price"]) for row in rows))
```

```text
highest price: 758600
```

</details>

## Part 2: Score a guess in dollars

Save this as `score.py`. Every later script imports from it.

```python
import csv
from statistics import mean, median


def load(path="sales.csv"):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for name in row:
            if name != "street":
                row[name] = int(row[name])      # CSV cells arrive as text
    return rows


def mae(rows, predict):
    return mean(abs(row["price"] - predict(row)) for row in rows)


def fit_median(rows):
    middle = median(row["price"] for row in rows)
    return lambda row: middle


def fit_per_sqft(rows):
    rate = median(row["price"] / row["sqft"] for row in rows)
    return lambda row: rate * row["sqft"]


if __name__ == "__main__":
    sales = load()
    print(f"sales: {len(sales)}")
    for name, fit in [("median price", fit_median), ("price per sqft", fit_per_sqft)]:
        print(f"{name:15} average miss: ${mae(sales, fit(sales)):,.0f}")
```

`mae` is the mean absolute error. For each house you take the real price minus the guess, drop the minus sign with `abs`, then average. In a spreadsheet it is one column of `ABS(price - guess)` and an average under it. The answer is in dollars, so your friend can understand it.

`predict` is a function that takes one house and returns a price. Each `fit_` function looks at some sales and hands back such a function. `lambda row: middle` is a short way to write "for any row, answer `middle`".

The other common score squares each miss before averaging, and its square root is called RMSE. Squaring makes a large miss count for much more. Use MAE when you want "how far off am I usually", and RMSE when one huge miss is much worse than several small ones.

**Check:** someone reports an average miss of only $15,191 for the median rule. Their line is `mean(row['price'] - predict(row) for row in sales)`. What is wrong?

<details><summary>Answer</summary>

`abs` is missing, so a guess that is $100,000 too low cancels one that is $100,000 too high. The same line gives -3,167 for the price per sqft rule, which looks almost perfect and is not. Use `abs(row['price'] - predict(row))`.

</details>

## Part 3: Set the bar with a baseline

A baseline is a rule so simple that anything fancier has to beat it. Without one, a miss of $70,000 is only a number. Google's first rule of machine learning says not to be afraid to launch without it, and a plain rule of thumb is often a good start.

Run `python3 score.py`:

```text
sales: 500
median price    average miss: $121,609
price per sqft  average miss: $58,280
```

<svg viewBox="0 0 360 92" width="100%" role="img" aria-label="Average miss of two baselines" fill="currentColor" font-size="13">
<text x="0" y="15">median price for every house</text>
<rect x="0" y="21" width="260" height="14" opacity="0.6"/>
<text x="266" y="33">$121,609</text>
<text x="0" y="59">median price per sqft</text>
<rect x="0" y="65" width="125" height="14" opacity="0.6"/>
<text x="131" y="77">$58,280</text>
</svg>

Caption: Using the size of the house cuts the miss by more than half.

In words: one price for all misses by $121,609 on average, and price per sqft times size misses by $58,280.

The median is the middle value, so a few mansions do not drag it upward the way they drag an average. The average miss also hides where a rule fails. Split the median rule's miss by size:

<svg viewBox="0 0 360 224" width="100%" role="img" aria-label="Median price baseline miss by size" fill="currentColor" font-size="13">
<text x="0" y="15">700 to 1,199 sqft</text>
<rect x="0" y="21" width="201" height="14" opacity="0.6"/>
<text x="207" y="33">$154,130</text>
<text x="0" y="59">1,200 to 1,699</text>
<rect x="0" y="65" width="91" height="14" opacity="0.6"/>
<text x="97" y="77">$69,492</text>
<text x="0" y="103">1,700 to 2,199</text>
<rect x="0" y="109" width="96" height="14" opacity="0.6"/>
<text x="102" y="121">$73,899</text>
<text x="0" y="147">2,200 to 2,599</text>
<rect x="0" y="153" width="187" height="14" opacity="0.6"/>
<text x="193" y="165">$143,002</text>
<text x="0" y="191">2,600 to 3,000</text>
<rect x="0" y="197" width="260" height="14" opacity="0.6"/>
<text x="266" y="209">$199,234</text>
</svg>

Caption: One price for all fails worst on the smallest and largest houses.

In words: the miss is about $70,000 for middle sizes and near $200,000 for the biggest ones.

A warning before you trust these numbers: both rules learned their median from the same houses you scored them on. For a single median that flatters you very little. For a bigger model it can flatter you a lot, and chapter 2 fixes it.

**Check:** write `fit_by_bedrooms`, which guesses the median price of houses with the same number of bedrooms. Does it beat price per sqft?

<details><summary>Answer</summary>

```python
from statistics import median
from score import load, mae

sales = load()


def fit_by_bedrooms(rows):
    groups = {}
    for row in rows:
        groups.setdefault(row["bedrooms"], []).append(row["price"])
    typical = {beds: median(prices) for beds, prices in groups.items()}
    return lambda row: typical[row["bedrooms"]]


print(f"median by bedrooms: ${mae(sales, fit_by_bedrooms(sales)):,.0f}")
```

```text
median by bedrooms: $73,158
```

It beats one median and loses to price per sqft ($58,280). Square feet say more about price here than a bedroom count does.

</details>

## The whole again

`make_sales.py` wrote 500 rows. `load` turned the text cells into numbers. `fit_median` and `fit_per_sqft` each learned one number and returned a guessing function. `mae` ran that function on every house and averaged the dollars it was off. The number to beat from now on is price per sqft, not the single median.

## Project finish

Close this page. In a new file, `my_baseline.py`, write a rule that uses median price per sqft, with a separate rate for each combination of bedroom count and "newer than 20 years". It passes if it beats $58,280.

<details><summary>One way to do it</summary>

```python
from statistics import median
from score import load, mae

sales = load()


def band(row):
    return row["bedrooms"], row["age"] < 20


def fit(rows):
    groups = {}
    for row in rows:
        groups.setdefault(band(row), []).append(row["price"] / row["sqft"])
    rate = {group: median(values) for group, values in groups.items()}
    return lambda row: rate[band(row)] * row["sqft"]


print(f"rate by bedrooms and new/old: ${mae(sales, fit(sales)):,.0f}")
```

```text
rate by bedrooms and new/old: $55,779
```

It passes by about $2,500. It also has more numbers to learn from the same rows it is scored on, so hold that win loosely until chapter 2.

</details>

## Chapter quiz

1. Real prices are 200,000 and 300,000. Guesses are 230,000 and 260,000. What is the MAE?
2. Why is the average of signed misses a bad score?
3. A rule misses by $60,000. Is that good?
4. `row["sqft"] * 2` gives `'23342334'`. What happened and how do you fix it?
5. One sale in your data was a $20 million estate. Would you guess with the mean or the median price, and why?
6. Which score would you pick if a single $300,000 miss could lose you a client?

<details><summary>Answers</summary>

1. The misses are 30,000 and 40,000, so the MAE is 35,000.
2. High and low guesses cancel, so a rule that is wildly wrong in both directions can score near zero.
3. You cannot tell without a baseline. Here it would beat one median ($121,609) and lose to price per sqft ($58,280).
4. The cell is still text, and text times 2 repeats it. Convert with `int(row["sqft"])`.
5. The median. The middle value barely moves for one extreme sale, while the mean is pulled toward it.
6. RMSE, because squaring gives large misses more weight. Also look at the largest miss itself.

</details>
