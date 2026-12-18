# Kenya Inflation Nowcast

Every month, the Kenya National Bureau of Statistics (KNBS) tells the country how fast prices are rising. This is the inflation rate. It comes out on the last day of the month.

This project estimates that number about two weeks early, around the 15th of the month, using only information that is already public. It also looks ahead to where inflation is likely to go over the next six months.

![Kenya inflation outlook](images/inflation_outlook_dec2026.png)

## The latest numbers

Made on 18 December 2026, thirteen days before KNBS publishes:

| Month | Estimate | Likely between | How sure |
|---|---|---|---|
| **December 2026** | **7.5%** | 6.7% and 8.1% | Most sure |
| January 2027 | 7.4% | 6.3% and 8.4% | Fairly sure |
| February 2027 | 7.6% | 6.3% and 8.8% | Fairly sure |
| March 2027 | 7.6% | 5.8% and 8.8% | Direction only |
| April 2027 | 7.1% | 5.0% and 8.8% | Direction only |
| May 2027 | 6.6% | 4.3% and 8.2% | Direction only |

**In short:** inflation stays close to 7.5% until March, then eases from April.

**Why December levels off:** prices are still rising this month, by about 0.55%, but more slowly than last December, when they rose 0.64%. Because inflation compares today with a year ago, a smaller rise than last year pulls the yearly figure down slightly, from 7.6% to 7.5%.

For context, November 2026 was 7.6%. That is just above the government's target range of 2.5% to 7.5%, for the first time since June 2023.

## What is driving inflation now

From the KNBS November 2026 report:

| Part of the basket | Share of the basket | Yearly rise | Points of the 7.6% |
|---|---|---|---|
| Food | 32.9% | 10.8% | 3.4 |
| Transport | 9.6% | 16.9% | 1.7 |
| Housing, water and electricity | 14.6% | 4.0% | 0.6 |
| Everything else | 42.9% | 0.2% to 3.9% | about 1.9 |

Food and transport give about two thirds of today's inflation. Diesel is up 32.5% and kerosene 41.6% on a year ago, and potatoes, cabbages and tomatoes are up by 28% to 34%.

**One thing to watch:** core inflation, the prices that usually move slowly such as rent, school fees and manufactured goods, has risen from 2.3% to 4.6% over the past year. Fuel and food costs are spreading into everyday prices. The six month outlook assumes food and fuel calm down, so if core inflation keeps rising, the easing from April may come later.

## Why inflation matters

Inflation affects almost everyone:

1. **Families:** when it rises, the same money buys less food, transport and rent.
2. **Savers and investors:** it decides whether a bank account or Treasury bill really grows your money.
3. **The Central Bank of Kenya:** it watches inflation closely when deciding interest rates, which affect loans for businesses and households.
4. **Businesses:** it shapes prices, wages and planning.

Knowing where inflation is heading, even a few days or months early, helps all of them plan.

## How it works, in plain words

**1. Inflation mostly repeats itself.**
Inflation compares today's prices with prices one year ago. So this month's figure is mostly last month's figure, plus one new piece: how much prices moved this month. The project only needs to estimate that one new piece.

**2. Prices follow the seasons.**
Kenya's prices rise and fall with the farming calendar, almost every year:
- Prices rise most in **May** (about 1% in the month). This is the lean season, when last year's maize is running out and the long rains harvest has not arrived.
- Prices rise least in **February** (they even fall slightly). The short rains harvest has just come in, so food is plentiful.
- **January** is high too, with school fees and the restart after the holidays.

So the best single clue for this month is what happened in the same month last year.

**3. Fuel moves prices fast.**
Diesel runs matatus, buses and the lorries that carry food from farms to markets. When diesel goes up, fares and food prices follow within weeks. The Energy and Petroleum Regulatory Authority (EPRA) announces pump prices on the 14th of each month, so diesel is known well before KNBS publishes.

**4. Food prices across all 47 counties.**
Monthly market prices for maize, beans, potatoes and other foods come from SokoRadar, a food price app built by the same author. Maize matters most: it is Kenya's staple, and its price follows national food inflation more closely than any other food.

**5. The shilling.**
A weaker shilling makes imported goods, like fuel and wheat, more expensive.

These four clues are combined into one estimate. The method is deliberately simple. More complex methods were tried and did worse, because 20 years of monthly data is not enough for them to learn from.

## How accurate is it?

The estimates were tested against what really happened, year by year, from 2015 to 2024. Each year was estimated using only information from the years before it, as if it were happening live.

The comparison is a simple rule anyone could use: "this month's inflation will be the same as last month's".

| | Average miss | Simple rule's average miss | Improvement |
|---|---|---|---|
| This month (the early estimate) | 0.43 points | 0.52 points | 16% closer |
| 1 month ahead | 0.68 points | 0.84 points | 19% closer |
| 2 months ahead | 0.88 points | 1.09 points | 19% closer |
| 5 months ahead | 1.26 points | 1.49 points | 15% closer |

**What "0.43 points" means:** if the estimate says 7.5%, the real figure is typically between about 7.1% and 7.9%.

**A fair, final test.** The months from January 2025 to November 2026 were kept aside and not looked at while the method was being built. They were checked only once, at the end. On those months the estimate missed by 0.19 points on average, against 0.29 for the simple rule: 33% closer.

**Why the range gets wider further ahead.** For this month, diesel prices are already known. For later months, fuel, food and the shilling all have to be assumed, so the estimate is less sure. That is why March to May are shown as a direction only. Beyond six months, the project makes no estimate at all, because the range becomes too wide to be useful.

## What it cannot see

Being honest about the limits:

1. **Government decisions.** In May 2017, during a severe drought, the government subsidised maize flour (unga). Inflation fell from 11.7% to 9.2% in one month. No price data could have predicted that decision, and the estimate missed it.
2. **Estimated food prices.** Most county food prices are estimates, because markets do not report every month. This weakens the food signal.
3. **Daily data.** Daily food prices and exchange rates were not available for past years, so the historical test used monthly averages instead. The estimate only uses data that is certainly known by the 15th: diesel prices from EPRA, and food prices and the shilling from the month before.
4. **It is an estimate, not a certainty.** The real figure falls inside the "likely between" range about 8 times in 10, so roughly 1 time in 10 it will be higher, and 1 time in 10 lower.

## The track record

Every estimate is saved with the date it was made, in `nowcast_log.csv`. When KNBS publishes the real figure, it is added next to the estimate. Over time this shows, in public, how close the estimates really are.

## What was tested and did not help

A good test also shows what does not work. All of these were tried with the same year by year test, and none of them made the estimate better:

1. **Older data.** Starting the test in 2008 or 2010 instead of 2015 only made the early years worse, because the model had too few years to learn from. The 2015 to 2024 result is the same either way.
2. **Retraining more often.** Updating the model every month or twice a year instead of once a year gave the same accuracy.
3. **More drivers:** rainfall, vegetation, El Niño, world crude oil prices, drought and election flags, and KNBS's own food, fuel and core inflation from the month before.
4. **KNBS's own item prices from the month before.** Item prices for tomatoes, sugar, maize flour, milk and others were collected from every KNBS monthly report from 2012 to 2026. Last month's prices added nothing, because food prices do not carry on from one month to the next.

**But one thing would help.** The same KNBS item prices, for the same month, made the estimate about 10% better (0.46 down to 0.41 points). The real drivers are right; the challenge is seeing them before KNBS publishes.

## What comes next

**Version 2:** collect prices for the main KNBS food items during the second and third weeks of each month, the same weeks KNBS surveys, from KAMIS markets and supermarket websites. Use them as this month's food signal and publish around the 22nd. The KNBS item history in `data/knbs_items_1218` is what these prices will be checked against.

Other ideas:
1. Electricity charges, which EPRA publishes ahead of each month.
2. A way to flag big government announcements, like the 2017 subsidy.

## Where the data comes from

1. **Inflation and prices:** Kenya National Bureau of Statistics (KNBS), including item prices from every monthly CPI report from 2007 to 2026
2. **Exchange rate:** Central Bank of Kenya
3. **Fuel prices:** Energy and Petroleum Regulatory Authority (EPRA)
4. **County food prices:** SokoRadar, built from Ministry of Agriculture (KAMIS), WFP, KNBS and NDMA data

## For technical readers

The project is five Jupyter notebooks in Python. Each one ends with my own notes on what the results mean.

| Notebook | What it does |
|---|---|
| `01_target_and_benchmark.ipynb` | The base effect (12 month inflation ≈ last month + this month's change minus the change a year ago; average gap 0.01 points) and the naive benchmark |
| `02_food_price_index.ipynb` | National food price index from 47 counties; maize alone correlates 0.74 with KNBS food inflation |
| `03_nowcast_inputs.ipynb` | One row per month with the inputs known before the 25th |
| `04_first_model.ipynb` | Walk forward backtest; linear regression beats LightGBM, random forest and gradient boosting, which overfit on about 200 months |
| `05_live_nowcast.ipynb` | Sealed test, the live nowcast and the six month outlook |

Model: linear regression on four inputs (same month last year, diesel this month, food last month as a trimmed mean, shilling last month), predicting this month's CPI change, chained into 12 month inflation with the base effect. Later months assume diesel, food and the shilling are unchanged. Ranges are the 10th and 90th percentiles of backtest misses at each horizon.

Monthly routine: after EPRA announces pump prices on the 14th, add the new diesel price, set the month and last month's CPI in notebook 05, run it, and publish around the 15th. On the last day of the month, add the KNBS figure to `nowcast_log.csv`.

`scripts/get_knbs_reports.py` downloads every KNBS monthly CPI report from the KNBS website. The SokoRadar county price files and national drivers file are not included in this repository.

## Author

Siraj Barre Ali, Nairobi. I work where finance and data meet. I also built SokoRadar, a food price and drought early warning app for Kenyan counties.

LinkedIn: [linkedin.com/in/s-barre-ali-798a642b8](https://www.linkedin.com/in/s-barre-ali-798a642b8)

This is an independent project. It is not an official forecast and not investment advice.
