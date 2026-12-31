# Chapter 2: See what your savings grow into

After this chapter you can estimate what a monthly amount becomes over years, and see what fees and rising prices take out. You will build your own growth table with a phone calculator. Each part is about 20 minutes.

## The whole picture

```mermaid
flowchart LR
  A["1. Money you add"] --> B["2. Balance"]
  B --> C["3. Growth is added"]
  C --> B
  B --> D["Fees leave"]
  B --> E["4. Check what it buys"]
```

The growth goes back into the balance, so next year's growth is worked out on a bigger number.

In words: you add money, the balance grows, and the growth joins the balance. Fees come out along the way. At the end you ask what the total can buy at future prices.

## The project

You will make a one page growth table: your monthly amount at three rates, after 10, 20 and 30 years, with a line for fees and one for prices. It is done when you can say out loud how much of the 30 year figure you put in yourself.

The rates in this chapter are examples you choose in order to see how the sums behave. Nobody can promise you 4% or 6% for decades.

## Guess first

1. You put $1,000 away and it grows 5% a year. After 30 years, is it closer to $2,500 or $4,300?

<details><summary>Answer</summary>

About $4,322. $2,500 is what you would get if only the first $1,000 ever earned anything. Part 1 shows where the other $1,800 or so comes from.

</details>

## Part 1: Growth earns its own growth

**Compound interest** is interest paid on your starting money and on the interest already added. The starting money is called the principal. This is the one idea that makes time worth so much, so it is worth seeing it once by hand.

To grow a number by 5%, multiply it by 1.05. The 1 keeps what you had and the .05 adds the growth. Use that for one year at a time.

### Worked example: $1,000 at 5%

| Year | Sum | Balance at the end |
|---|---|---|
| 1 | 1,000.00 × 1.05 | $1,050.00 |
| 2 | 1,050.00 × 1.05 | $1,102.50 |
| 3 | 1,102.50 × 1.05 | about $1,157.63 |
| 4 | 1,157.63 × 1.05 | about $1,215.51 |
| 5 | 1,215.51 × 1.05 | about $1,276.28 |

In year 1 you earned $50. In year 5 you earned about $61, without adding a cent. The extra $11 is growth on earlier growth.

Keep going and the gap widens. "Only the start earns" means $50 every year forever.

| After | Compound | Only the start earns |
|---|---|---|
| 10 years | about $1,629 | $1,500 |
| 20 years | about $2,653 | $2,000 |
| 30 years | about $4,322 | $2,500 |

On your phone you can skip the rows: multiply 1,000 by 1.05, then keep pressing multiply by 1.05 once for each year and count. Many scientific calculators also have a power button, so 1.05 to the power 30 does it in one go.

The SEC's investor site gives a small daily version. Save the $365 that a $1 candy bar a day would use, put it in once, and at 5% a year it is $465.84 after five years and $1,577.50 after 30.

Where it fails: compounding also works against you. Card debt from chapter 1 grows the same way if you do not pay it.

**Check:** $2,000 grows at 5% for 3 years. What do you have, and how much of it is growth?

<details><summary>Answer</summary>

2,000 × 1.05 = 2,100, then 2,205, then 2,315.25. Growth is $315.25. Three years of 5% on the start alone would be only $300.

</details>

## Part 2: Add monthly, and start early

Most people do not have one lump to invest. You have a paycheck, so the useful question is what a monthly amount becomes.

The sum behind it repeats every month: take the balance, add a month of growth, add your new money. A month of growth is the yearly rate divided by 12. You do not need to do 360 rows by hand, because the table below is worked out for you with exactly that rule. These three rates are a low one (the 0.43% national savings average from chapter 1), and two assumed ones.

### Worked example: $200 a month

Step 1. Work out what you put in: 200 × 12 = $2,400 a year, so 24,000 after 10 years and 72,000 after 30.

Step 2. Read across the row for your number of years.

| Years | You put in | At 0.43% | At 4% | At 6% |
|---|---|---|---|---|
| 5 | $12,000 | $12,128 | $13,260 | $13,954 |
| 10 | $24,000 | $24,519 | $29,450 | $32,776 |
| 20 | $48,000 | $50,115 | $73,355 | $92,408 |
| 30 | $72,000 | $76,836 | $138,810 | $200,903 |

Step 3. Scale it. Every figure grows in step with your monthly amount. For $100 a month, halve the row. For $300, multiply by 1.5.

<figure>
<svg viewBox="0 0 520 300" width="100%" role="img" aria-label="Line chart of 200 dollars a month for 30 years at three yearly rates">
<line x1="60.0" y1="250.0" x2="390.0" y2="250.0" stroke="currentColor" />
<line x1="60.0" y1="30.0" x2="60.0" y2="250.0" stroke="currentColor" />
<line x1="60.0" y1="250.0" x2="390.0" y2="250.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="254.0" text-anchor="end" font-size="12" fill="currentColor">$0</text>
<line x1="60.0" y1="200.0" x2="390.0" y2="200.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="204.0" text-anchor="end" font-size="12" fill="currentColor">$50k</text>
<line x1="60.0" y1="150.0" x2="390.0" y2="150.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="154.0" text-anchor="end" font-size="12" fill="currentColor">$100k</text>
<line x1="60.0" y1="100.0" x2="390.0" y2="100.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="104.0" text-anchor="end" font-size="12" fill="currentColor">$150k</text>
<line x1="60.0" y1="50.0" x2="390.0" y2="50.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="54.0" text-anchor="end" font-size="12" fill="currentColor">$200k</text>
<text x="60.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">0</text>
<text x="170.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">10</text>
<text x="280.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">20</text>
<text x="390.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">30</text>
<text x="225" y="290" text-anchor="middle" font-size="12" fill="currentColor">years of saving $200 a month</text>
<polyline points="60.0,250.0 71.0,247.5 82.0,244.9 93.0,242.1 104.0,239.2 115.0,236.0 126.0,232.7 137.0,229.2 148.0,225.4 159.0,221.5 170.0,217.2 181.0,212.7 192.0,208.0 203.0,202.9 214.0,197.5 225.0,191.8 236.0,185.8 247.0,179.4 258.0,172.5 269.0,165.3 280.0,157.6 291.0,149.4 302.0,140.8 313.0,131.5 324.0,121.8 335.0,111.4 346.0,100.4 357.0,88.7 368.0,76.3 379.0,63.1 390.0,49.1" fill="none" stroke="currentColor" stroke-width="2.5"/>
<text x="396.0" y="53.096991509476396" text-anchor="start" font-size="12" fill="currentColor">6%: $200,903</text>
<polyline points="60.0,250.0 71.0,247.6 82.0,245.0 93.0,242.4 104.0,239.6 115.0,236.7 126.0,233.8 137.0,230.6 148.0,227.4 159.0,224.1 170.0,220.6 181.0,216.9 192.0,213.1 203.0,209.2 214.0,205.1 225.0,200.8 236.0,196.3 247.0,191.7 258.0,186.9 269.0,181.9 280.0,176.6 291.0,171.2 302.0,165.6 313.0,159.7 324.0,153.5 335.0,147.2 346.0,140.5 357.0,133.6 368.0,126.5 379.0,119.0 390.0,111.2" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="7 4"/>
<text x="396.0" y="115.19011912358684" text-anchor="start" font-size="12" fill="currentColor">4%: $138,810</text>
<polyline points="60.0,250.0 71.0,247.6 82.0,245.2 93.0,242.8 104.0,240.3 115.0,237.9 126.0,235.4 137.0,232.9 148.0,230.5 159.0,228.0 170.0,225.5 181.0,223.0 192.0,220.4 203.0,217.9 214.0,215.4 225.0,212.8 236.0,210.3 247.0,207.7 258.0,205.1 269.0,202.5 280.0,199.9 291.0,197.3 302.0,194.6 313.0,192.0 324.0,189.3 335.0,186.7 346.0,184.0 357.0,181.3 368.0,178.6 379.0,175.9 390.0,173.2" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="2 4"/>
<text x="396.0" y="177.16437066810062" text-anchor="start" font-size="12" fill="currentColor">0.43%: $76,836</text>
</svg>
<figcaption>The same $200 a month ends far apart after 30 years, depending on the rate.</figcaption>
</figure>

In words: you put in $72,000 in all three cases. At 0.43% you end with $76,836, at an assumed 4% with $138,810, and at an assumed 6% with $200,903.

After five years the three rates are close, and your own deposits are doing nearly all the work. This is why money you need soon can sit in savings without much loss.

### Early or late

Two made-up savers both use an assumed 6%. Early saves $200 a month from age 22 to 32 and then stops. Late waits until 32 and saves $200 a month until 52.

| Saver | Years adding money | Put in | Balance at age 52 |
|---|---|---|---|
| Early | 10 | $24,000 | $108,495 |
| Late | 20 | $48,000 | $92,408 |

<figure>
<svg viewBox="0 0 520 300" width="100%" role="img" aria-label="Line chart comparing saving from age 22 to 32 with saving from age 32 to 52">
<line x1="60.0" y1="250.0" x2="390.0" y2="250.0" stroke="currentColor" />
<line x1="60.0" y1="30.0" x2="60.0" y2="250.0" stroke="currentColor" />
<line x1="60.0" y1="250.0" x2="390.0" y2="250.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="254.0" text-anchor="end" font-size="12" fill="currentColor">$0</text>
<line x1="60.0" y1="195.0" x2="390.0" y2="195.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="199.0" text-anchor="end" font-size="12" fill="currentColor">$30k</text>
<line x1="60.0" y1="140.0" x2="390.0" y2="140.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="144.0" text-anchor="end" font-size="12" fill="currentColor">$60k</text>
<line x1="60.0" y1="85.0" x2="390.0" y2="85.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="89.0" text-anchor="end" font-size="12" fill="currentColor">$90k</text>
<line x1="60.0" y1="30.0" x2="390.0" y2="30.0" stroke="currentColor" stroke-opacity="0.2"/>
<text x="54" y="34.0" text-anchor="end" font-size="12" fill="currentColor">$120k</text>
<text x="60.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">22</text>
<text x="170.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">32</text>
<text x="280.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">42</text>
<text x="390.0" y="268" text-anchor="middle" font-size="12" fill="currentColor">52</text>
<text x="225" y="290" text-anchor="middle" font-size="12" fill="currentColor">your age</text>
<polyline points="60.0,250.0 71.0,245.5 82.0,240.7 93.0,235.6 104.0,230.2 115.0,224.4 126.0,218.3 137.0,211.8 148.0,205.0 159.0,197.7 170.0,189.9 181.0,186.2 192.0,182.3 203.0,178.1 214.0,173.7 225.0,168.9 236.0,163.9 247.0,158.6 258.0,153.0 269.0,147.0 280.0,140.7 291.0,133.9 302.0,126.8 313.0,119.2 324.0,111.1 335.0,102.5 346.0,93.4 357.0,83.8 368.0,73.5 379.0,62.6 390.0,51.1" fill="none" stroke="currentColor" stroke-width="2.5"/>
<text x="396.0" y="55.09281265991669" text-anchor="start" font-size="12" fill="currentColor">Early: $108,495</text>
<polyline points="60.0,250.0 71.0,250.0 82.0,250.0 93.0,250.0 104.0,250.0 115.0,250.0 126.0,250.0 137.0,250.0 148.0,250.0 159.0,250.0 170.0,250.0 181.0,245.5 192.0,240.7 203.0,235.6 214.0,230.2 225.0,224.4 236.0,218.3 247.0,211.8 258.0,205.0 269.0,197.7 280.0,189.9 291.0,181.7 302.0,172.9 313.0,163.7 324.0,153.8 335.0,143.4 346.0,132.3 357.0,120.5 368.0,108.0 379.0,94.7 390.0,80.6" fill="none" stroke="currentColor" stroke-width="2.5" stroke-dasharray="7 4"/>
<text x="396.0" y="84.58500510745642" text-anchor="start" font-size="12" fill="currentColor">Late: $92,408</text>
</svg>
<figcaption>Ten early years of saving nearly match twenty later years.</figcaption>
</figure>

In words: the early saver adds $24,000 from age 22 to 32 and then stops. The late saver adds $48,000 from 32 to 52. At 52 the early saver has $108,495 and the late saver has $92,408.

Early puts in half as much and ends about $16,000 ahead, because that first money had 20 more years to compound. If you are late already, the same table says today beats next year.

Where it fails: these smooth lines are a picture of the arithmetic. Real investments go up and down, and chapter 3 deals with that.

**Check:** At the assumed 4%, about what does $300 a month become in 20 years, and how much of it did you put in?

<details><summary>Answer</summary>

The $200 row says $73,355, so multiply by 1.5: about $110,000. You put in 300 × 12 × 20 = $72,000.

</details>

## Part 3: Subtract fees and rising prices

A balance on a screen can flatter you in two ways. Some of it may be going to fees, and the dollars at the end will buy less than dollars do now.

A fund charges a yearly fee as a percent of your money, called the **expense ratio**. It is taken from the fund, so you never see a bill. On $10,000, a 0.5% fee is 10,000 × 0.005 = $50 a year. As your balance grows, so does the fee.

### Worked example: the SEC's fee comparison

The SEC shows $100,000 growing 4% a year for 20 years with three fees.

<figure>
<svg viewBox="0 0 520 170" width="100%" role="img" aria-label="Bar chart of 100,000 dollars after 20 years with three yearly fees">
<text x="10" y="20" text-anchor="start" font-size="13" fill="currentColor">Fee 0.25% a year</text>
<rect x="10" y="27" width="333.5" height="20" fill="currentColor" fill-opacity="0.35" stroke="currentColor"/>
<text x="349.4608" y="42" text-anchor="start" font-size="13" fill="currentColor">$208,413</text>
<text x="10" y="72" text-anchor="start" font-size="13" fill="currentColor">Fee 0.50% a year</text>
<rect x="10" y="79" width="317.1" height="20" fill="currentColor" fill-opacity="0.35" stroke="currentColor"/>
<text x="333.1376" y="94" text-anchor="start" font-size="13" fill="currentColor">$198,211</text>
<text x="10" y="124" text-anchor="start" font-size="13" fill="currentColor">Fee 1.00% a year</text>
<rect x="10" y="131" width="286.7" height="20" fill="currentColor" fill-opacity="0.35" stroke="currentColor"/>
<text x="302.74080000000004" y="146" text-anchor="start" font-size="13" fill="currentColor">$179,213</text>
</svg>
<figcaption>A 1% fee leaves about $29,200 less than a 0.25% fee after 20 years.</figcaption>
</figure>

In words: $100,000 grows 4% a year for 20 years. The yearly fee is taken from the balance. The bars show what is left.

Step 1. Take the cheapest result, about $208,000 at 0.25%.

Step 2. Take the dearest, about $179,000 at 1%.

Step 3. Subtract: 208,000 − 179,000 = $29,000. That is what an extra 0.75% a year took.

The same thing on your monthly saving, at an assumed 6% before fees for 30 years: a 0.05% fee leaves about $198,992, and a 1% fee leaves about $166,452. You can find a fund's expense ratio in its prospectus, the official document that describes it.

### Prices

**Inflation** is the general rise in prices. The Bureau of Labor Statistics measured 3.7% over the 12 months to November 2026. To see what future money buys, divide by 1.037 once for each year.

Step 1. Take $10,000 sitting still for 10 years.

Step 2. Press 10,000 ÷ 1.037, then ÷ 1.037 again, ten times in all.

Step 3. You get about $6,954. That is what it would buy in today's money if inflation stayed at 3.7%, which it may not.

For savings, compare the two percents. Money earning 0.43% while prices rise 3.7% loses a little over 3% of its buying power a year. An emergency fund still belongs in savings, because its job is to be there. This is the reason money for far-off goals often goes into investments.

Where it fails: a fee can hide in more than one place. A workplace plan can pass on running costs on top of each fund's own expense ratio, and some funds charge when you buy or sell.

**Check:** Two funds hold the same things. You have $5,000. One costs 0.04% a year, the other 0.90%. What does each cost in the first year, and which do you take?

<details><summary>Answer</summary>

5,000 × 0.0004 = $2 and 5,000 × 0.009 = $45. Take the $2 one. With the same holdings, the higher fee only lowers what you keep.

</details>

## The whole again

```mermaid
flowchart LR
  A["1. 200 a month"] --> B["2. 30 years at 6 percent"]
  B --> C["3. About 200900"]
  C --> D["1 percent fee leaves 166450"]
  C --> E["4. At 3.7 percent inflation buys about 67550"]
```

One monthly amount followed to the end. The fee and inflation figures are each applied on their own.

In words: $200 a month for 30 years at an assumed 6% is about $200,900, of which you put in $72,000. A 1% fee would leave about $166,450. With no fee but 3.7% inflation every year, $200,900 would buy what about $67,550 buys today. That last figure is lower than the $72,000 you put in because it is counted in today's prices, while your later deposits were made in cheaper dollars.

## Project finish

Without scrolling up, make your own table.

1. Pick your monthly amount. Divide it by 200.
2. Multiply the 10, 20 and 30 year figures at each rate by that number.
3. Write what you put in: monthly × 12 × years.
4. Under it, work out one year of fees at 0.05% and at 1% on your 10 year figure.
5. Divide your 10 year figure by 1.037 ten times.

Check your work: with $100 a month, your 30 year figure at 4% should be about $69,405.

## Chapter quiz

1. $500 grows 4% a year for 2 years. What is it?
2. You save $50 a month. Using the table, about what is that at 6% after 10 years?
3. A friend says "I'll start at 35 and just add a bit more". What does the early and late example tell them?
4. What does a 0.75% fee take in one year from $40,000?
5. Your account pays 4% and prices rise 3.7%. Are you gaining much buying power?
6. From chapter 1: your essentials are $2,000. What is a three month fund, and why keep it in savings although inflation is higher than the average savings rate?

<details><summary>Answers</summary>

1. 500 × 1.04 = 520, and 520 × 1.04 = $540.80.
2. $50 is a quarter of $200, so 32,776 ÷ 4 = about $8,194.
3. Money added early has more years to compound. In the example, 10 early years beat 20 later ones with half the deposits. Starting at 35 still helps, it just takes more money to reach the same place.
4. 40,000 × 0.0075 = $300.
5. Hardly. The difference is about 0.3% a year, so you are roughly keeping pace, before any tax on the interest.
6. $6,000. Its job is to be there, whole, in the month you need it. A fund that can drop might be down that month.

</details>
