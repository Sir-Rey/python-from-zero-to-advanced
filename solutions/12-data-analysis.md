# Solutions: Stage 12

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Importing and inspecting

<details><summary>Show answers</summary>

1. The ranges and averages of all rows, including impossible values far down the file.
2. It turns text that can't be read as a number into a missing value.
3 and 4. Spaces and capitals make extra "varieties":

```python
import pandas as pd

messy = pd.read_csv("field_messy.csv")
print(sorted(messy["Variety"].unique().tolist()))
print(messy.loc[messy["Plot "].duplicated(), "Plot "].tolist())
```

Output:

```text
[' c', 'A', 'B', 'C', 'a ']
[5]
```

5. Count the rows, including combinations that are completely absent:

```python
import itertools

import pandas as pd


def check_design(data, factors, expected):
    counts = data.groupby(factors).size()
    levels = [sorted(data[factor].unique()) for factor in factors]
    return {
        combination: int(counts.get(combination, 0))
        for combination in itertools.product(*levels)
        if counts.get(combination, 0) != expected
    }


trial = pd.read_csv("sorghum_trial.csv")
print(check_design(trial, ["variety", "protection"], 4))
print(check_design(trial.drop(index=0), ["variety", "protection"], 4))
```

Output:

```text
{}
{('A', 'none'): 3}
```

</details>

## Lesson 2: Cleaning data

<details><summary>Show answers</summary>

1. So that you can always compare with the original, or start again.
2. It's a guess. The plant might have been 180 or 130 cm, or the row might be wrong altogether.
3. Remove the unit, and turn the decimal comma into a point:

```python
import pandas as pd

weights = pd.Series([" 12.5 kg", "13kg", "n/a", "14,2"])
text = weights.str.replace("kg", "").str.replace(",", ".").str.strip()
print(pd.to_numeric(text, errors="coerce").tolist())
```

Output:

```text
[12.5, 13.0, nan, 14.2]
```

4. For example: 2 variety names repaired, 1 unit removed, 1 code for missing, 1 duplicate and 1 impossible height.
5. Write one `if` for each rule, and collect sentences in a list, as in Stage 06.

</details>

## Lesson 3: Missing values

<details><summary>Show answers</summary>

1. Zero means "we measured it, and there was none". Missing means "we don't know".
2. It drops only the rows in which `x` is missing.
3 and 4. Group by both columns. Interpolating rainfall is a bad idea, because rain comes in bursts and doesn't change smoothly from day to day:

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
means = trial.groupby(["variety", "protection"])["bird_damage_pct"].transform("mean")
filled = trial["bird_damage_pct"].fillna(means)
print(round(filled[14], 1), filled.isna().sum())
print(pd.Series([5, None, None, None, 9]).interpolate().tolist())
```

Output:

```text
18.3 0
[5.0, 6.0, 7.0, 8.0, 9.0]
```

5. The mean of `isna()` is the proportion missing:

```python
import pandas as pd


def missing_report(data, by):
    return (data.drop(columns=by).isna().groupby(data[by]).mean() * 100).round(1)


trial = pd.read_csv("sorghum_trial.csv")
print(missing_report(trial[["protection", "height_cm", "yield_t_ha"]], "protection"))
```

Output:

```text
            height_cm  yield_t_ha
protection
net               8.3         8.3
none              0.0         0.0
```

</details>

## Lesson 4: Transforming and combining

<details><summary>Show answers</summary>

1. A left join.
2. That each key appears only once in the second table.
3 and 4. Check the number of rows straight after the join:

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
sowing = pd.DataFrame({"block": [1, 2, 3, 4], "sown": pd.to_datetime(["2026-06-14"] * 2 + ["2026-06-15"] * 2)})
joined = trial.merge(sowing, on="block", how="left", validate="many_to_one")
print(len(joined), joined["sown"].notna().all())

wide = trial.pivot(index=["variety", "block"], columns="protection", values="yield_t_ha")
wide["difference"] = wide["net"] - wide["none"]
print(wide.shape, wide["difference"].round(1).tolist()[:4])
```

Output:

```text
24 True
(12, 3) [1.2, 1.2, 1.5, 1.0]
```

5. Combine `validate` with `indicator`:

```python
import pandas as pd


def safe_merge(left, right, on):
    joined = left.merge(right, on=on, how="left", validate="many_to_one", indicator=True)
    unmatched = int((joined["_merge"] == "left_only").sum())
    if unmatched:
        print(f"{unmatched} rows had no match")
    return joined.drop(columns="_merge")


plots = pd.DataFrame({"plot": [1, 2], "variety": ["A", "Z"]})
prices = pd.DataFrame({"variety": ["A"], "price": [4.0]})
print(safe_merge(plots, prices, "variety").shape)
```

Output:

```text
1 rows had no match
(2, 3)
```

</details>

## Lesson 5: Filtering and grouping

<details><summary>Show answers</summary>

1. `count` leaves out missing values, and `size` counts all rows.
2. It returns the three rows with the largest `x`.
3, 4 and 5. Build the text first, then pivot:

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(trial.groupby("block")["bird_damage_pct"].agg(["mean", "std", "count"]).round(1))

means = trial.pivot_table(index="variety", columns="protection", values="yield_t_ha")
print(((means["net"] - means["none"]) / means["none"] * 100).round(1).to_dict())

table = trial.groupby(["variety", "protection"])["yield_t_ha"].agg(["mean", "sem", "count"]).reset_index()
table["text"] = [f"{m:.2f} ± {s:.2f} ({n})" for m, s, n in zip(table["mean"], table["sem"], table["count"])]
print(table.pivot(index="variety", columns="protection", values="text").loc["A"].tolist())
```

Output:

```text
       mean   std  count
block
1      17.3  16.0      6
2      16.8  14.5      6
3      18.2  19.7      5
4      17.0  14.5      6
{'A': 41.9, 'B': 19.4, 'C': 73.3}
['4.15 ± 0.06 (4)', '2.92 ± 0.09 (4)']
```

</details>

## Lesson 6: Descriptive statistics

<details><summary>Show answers</summary>

1. The mean.
2. SD.
3 and 4. Use the t distribution, because the sample is small:

```python
import pandas as pd
from scipy import stats

trial = pd.read_csv("sorghum_trial.csv")
none = trial.loc[trial["protection"] == "none", "yield_t_ha"]
low, high = stats.t.interval(0.95, len(none) - 1, loc=none.mean(), scale=none.sem())
print(f"n={len(none)}, mean={none.mean():.2f}, SD={none.std():.2f}, SE={none.sem():.2f}, CI {low:.2f} to {high:.2f}")

groups = trial.groupby(["variety", "protection"])["yield_t_ha"]
cv = groups.std() / groups.mean() * 100
print(cv.idxmax(), round(cv.max(), 1))
```

Output:

```text
n=12, mean=2.97, SD=0.34, SE=0.10, CI 2.75 to 3.18
('C', 'none') 6.5
```

5. A circle or a U shape works: for example, `x` from -5 to 5 and `y = x**2`.

</details>

## Lesson 7: Exploratory data analysis

<details><summary>Show answers</summary>

1. The data probably contains two different groups.
2. Patterns that arose by chance are still there in the same data, so the test would "confirm" them.
3. Use `sns.stripplot(data=trial[trial["protection"] == "none"], x="block", y="bird_damage_pct", hue="variety")`. The blocks look similar, with C highest and B lowest in each.
4. One finding is Simpson's paradox again: bill length and depth seem negatively related overall, but are positively related within each species.
5. A good summary mentions the question, the main pattern, one surprise, a limitation and the next step.

</details>

## Lesson 8: Analysing experiments

<details><summary>Show answers</summary>

1. 4 for each treatment. The leaves are subsamples.
2. If the effect of one factor depends on the other, the average effect may describe neither situation.
3. Nets have no clear effect on height, while variety has a huge one:

```python
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

trial = pd.read_csv("sorghum_trial.csv")
model = smf.ols("height_cm ~ C(block) + C(variety) * C(protection)", data=trial).fit()
p_values = anova_lm(model, typ=2)["PR(>F)"]
print(p_values["C(protection)"] > 0.05, p_values["C(variety)"] < 0.001)
```

Output:

```text
True True
```

4. Try several numbers with the `power` function. It passes 80% at about 7 plots.
5. Without nets, damage varies far more than with them, so the residuals fan out. A logarithm or a model for percentages would be better. A fair sentence: "Damage was 16 to 44% without nets and 2 to 8% with them."

</details>

## Lesson 9: Reproducible workflows

<details><summary>Show answers</summary>

1. `results`, because the code can rebuild it.
2. To prove which version of the data gave these results.
3. Add a `column` parameter to `summarise`, and call it twice.
4. In `load`, after the other checks:

```python
import pandas as pd


def check_protection(data):
    unknown = set(data["protection"]) - {"net", "none"}
    if unknown:
        raise ValueError(f"unknown protection: {sorted(unknown)}")


check_protection(pd.DataFrame({"protection": ["net", "none"]}))
try:
    check_protection(pd.DataFrame({"protection": ["nett"]}))
except ValueError as error:
    print(error)
```

Output:

```text
unknown protection: ['nett']
```

5. If your friend gets stuck, improve the README and not the explanation.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. The shape, types, missing values, ranges and categories, all compared with the design.
2. It means "unknown", not "none".
3. Rows can be duplicated or lost. Use `how="left"` and `validate`, and compare row counts.
4. SD describes the variation between units. SE describes the uncertainty of the mean.
5. 4.
6. Delete the results, run one command, and get the same results.

**Debugging.** -99 means missing, not zero. `a` and `A` are the same variety. And plot 3 is there twice:

```python
import pandas as pd

data = pd.DataFrame(
    {"plot": [1, 2, 3, 3, 4], "variety": ["A", "a", "B", "B", "B"], "height": [150, 154, -99, -99, 170]}
)
data = data.drop_duplicates()
data["variety"] = data["variety"].str.upper()
data["height"] = data["height"].where(data["height"] > 0)
print(data.groupby("variety")["height"].agg(["count", "mean"]))
```

Output:

```text
         count   mean
variety
A            2  152.0
B            1  170.0
```

**Mini-project**

```python
from pathlib import Path

import pandas as pd
from scipy import stats

Path("seed_test.csv").write_text(
    "Tray,Lot ,Treatment,Planted,Germinated\n"
    "1,X,primed,50,46\n"
    "2,x,Primed ,50,44\n"
    "3,X,control,50,38\n"
    "4,X,control,50,\n"
    "5,Y,primed,50,48\n"
    "6,Y,primed,50,52\n"
    "7,Y,control,50,41\n"
    "7,Y,control,50,41\n"
    "8,Y,CONTROL,50,39\n",
    encoding="utf-8",
)


def clean(path):
    """Return the usable trays and notes about the rest."""
    data = pd.read_csv(path)
    data.columns = data.columns.str.strip().str.lower()
    data["lot"] = data["lot"].str.strip().str.upper()
    data["treatment"] = data["treatment"].str.strip().str.lower()
    notes = []
    for problem, mask in [
        ("duplicate row", lambda table: table.duplicated()),
        ("no result", lambda table: table["germinated"].isna()),
        ("more germinated than planted", lambda table: table["germinated"] > table["planted"]),
    ]:
        rows = mask(data)
        notes += [f"tray {tray}: {problem}" for tray in data.loc[rows, "tray"]]
        data = data[~rows]
    return data.assign(percent=data["germinated"] / data["planted"] * 100), notes


def summarise(data):
    """Return the number of trays and the mean percentage for each treatment."""
    return data.groupby("treatment", as_index=False).agg(trays=("tray", "count"), mean=("percent", "mean"))


data, notes = clean("seed_test.csv")
print(notes)
print(summarise(data).round(1))
totals = data.groupby("treatment")[["planted", "germinated"]].sum()
table = [[g, p - g] for p, g in zip(totals["planted"], totals["germinated"])]
print(f"p = {stats.chi2_contingency(table).pvalue:.4f}")
```

Output:

```text
['tray 7: duplicate row', 'tray 4: no result', 'tray 6: more germinated than planted']
  treatment  trays  mean
0   control      3  78.7
1    primed      3  92.0
p = 0.0019
```

**Think about it.** The chi-squared test treats all 300 seeds as independent, but the trays are the real replicates. The p-value is therefore too optimistic. With only three trays per treatment, a careful conclusion would be: "Primed seed germinated better (92% against 79%). The trial was small, so it should be repeated with more trays."

</details>
