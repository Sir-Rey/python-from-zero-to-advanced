# Solutions: Stage 11

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: How to learn a library

<details><summary>Show answers</summary>

1. `dir`.
2. `np` and `pd`.
3. A comprehension over `dir`:

```python
import math

print([name for name in dir(math) if "log" in name])
```

Output:

```text
['log', 'log10', 'log1p', 'log2']
```

4. The user guide page on group by: "split-apply-combine".
5. There's no single answer. If you couldn't find the main object in 15 minutes, the documentation may not be very good.

</details>

## Lesson 2: NumPy

<details><summary>Show answers</summary>

1. `array([2, 4, 6])`.
2. 3.
3, 4 and 5. By hand: 20 x 30 = 600 pixels out of 10,000 is 6%.

```python
import numpy as np

print(np.array([18, 25, 31]) * 9 / 5 + 32)

readings = np.array([21, -99, 24, 23])
print(round(readings[readings != -99].mean(), 2))

image = np.zeros((100, 100), dtype=np.uint8)
image[10:30, 40:70] = 255
print(f"{(image == 255).mean():.1%}")
```

Output:

```text
[64.4 77.  87.8]
22.67
6.0%
```

</details>

## Lesson 3: pandas

<details><summary>Show answers</summary>

1. A DataFrame is a whole table. A Series is one column.
2. The number of rows and columns.
3, 4 and 5. `right=False` means that a value of exactly 10 counts as medium:

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(trial.loc[(trial["variety"] == "B") & (trial["protection"] == "none"), "plot"].tolist())
print(trial.groupby(["variety", "protection"])["bird_damage_pct"].mean().round(1).tolist())

trial["damage_class"] = pd.cut(
    trial["bird_damage_pct"], bins=[0, 10, 30, 101], labels=["low", "medium", "high"], right=False
)
print(trial.groupby("damage_class", observed=True).size().to_dict())
```

Output:

```text
[3, 9, 15, 21]
[4.5, 31.2, 3.0, 18.3, 6.5, 40.5]
{'low': 12, 'medium': 4, 'high': 7}
```

The missing value gets no class, so the total is 23.

</details>

## Lesson 4: Matplotlib

<details><summary>Show answers</summary>

1. The figure is the whole page. An axes is one chart on it.
2. A histogram.
3. `ax.bar(range(1, 8), rain)`, with the labels "Day" and "Rain (mm)".
4. Remove missing values first:

```python
import matplotlib.pyplot as plt
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv").dropna(subset=["yield_t_ha"])
names = ["none", "net"]
fig, ax = plt.subplots()
ax.boxplot([trial.loc[trial["protection"] == name, "yield_t_ha"] for name in names])
ax.set_xticks([1, 2], names)
ax.set(xlabel="Protection", ylabel="Yield (t/ha)")
plt.show()
```

5. Loop over the axes and the varieties together:

```python
import matplotlib.pyplot as plt
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
fig, axes = plt.subplots(1, 3, figsize=(8, 3), sharey=True)
for ax, (variety, group) in zip(axes, trial.groupby("variety")):
    ax.scatter(group["protection"], group["yield_t_ha"])
    ax.set_title(f"Variety {variety}")
    ax.margins(x=0.5)
axes[0].set_ylabel("Yield (t/ha)")
fig.tight_layout()
fig.savefig("varieties.png", dpi=300)
plt.close(fig)
print(len(axes), "charts")
```

Output:

```text
3 charts
```

</details>

## Lesson 5: Seaborn

<details><summary>Show answers</summary>

1. It sets the colour by group.
2. One row for each observation, and one column for each variable.
3. `sns.boxplot(data=trial, x="protection", y="bird_damage_pct")`, then `sns.stripplot` with the same arguments.
4. `sns.scatterplot(data=trial, x="height_cm", y="bird_damage_pct", hue="variety")`. The tallest variety (B) has less damage without nets than the others. Height and variety go together here, so we can't tell which one matters.
5. A `pointplot` or a strip plot by variety and protection works well. A title such as "Nets protect yield, most of all in variety C" does half of the reader's work.

</details>

## Lesson 6: SciPy

<details><summary>Show answers</summary>

1. A paired t-test (`ttest_rel`).
2. How large the difference might be.
3, 4 and 5. Both methods give the same line:

```python
import pandas as pd
from scipy import stats
from scipy.optimize import curve_fit

trial = pd.read_csv("sorghum_trial.csv")
damage = trial.dropna(subset=["bird_damage_pct"]).groupby("protection")["bird_damage_pct"]
result = stats.ttest_ind(damage.get_group("none"), damage.get_group("net"), equal_var=False)
print(f"t = {result.statistic:.1f}, p = {result.pvalue:.1g}")

complete = trial.dropna(subset=["bird_damage_pct", "yield_t_ha"])
print(round(stats.pearsonr(complete["bird_damage_pct"], complete["yield_t_ha"]).statistic, 2))

x, y = [4, 18, 28, 32, 41], [4.1, 3.4, 3.1, 2.9, 2.6]
(slope, intercept), _ = curve_fit(lambda x, a, b: a * pd.Series(x) + b, x, y)
line = stats.linregress(x, y)
print(round(slope, 3), round(line.slope, 3))
```

Output:

```text
t = 9.1, p = 2e-06
-0.94
-0.04 -0.04
```

</details>

## Lesson 7: Statsmodels

<details><summary>Show answers</summary>

1. Both factors and their interaction.
2. The block numbers are names, not amounts.
3. R² is the share of the variation that variety accounts for:

```python
import pandas as pd
import statsmodels.formula.api as smf

trial = pd.read_csv("sorghum_trial.csv")
print(round(smf.ols("height_cm ~ C(variety)", data=trial).fit().rsquared, 2))
```

Output:

```text
0.98
```

4. Yes, a strong one. Without nets the varieties differ a lot, and with nets they hardly differ.
5. Use `data=trial[trial["protection"] == "none"]`. The slope is about -0.035, a little less steep than for all plots together. With one kind of protection you compare like with like, so part of the steeper slope came from mixing two groups.

</details>

## Lesson 8: SymPy

<details><summary>Show answers</summary>

1. `[4]`.
2. `1/3` becomes a rounded decimal before SymPy sees it.
3, 4 and 5. If the length is L, the width is 20 - L:

```python
import sympy as sp

c, f, x, length = sp.symbols("c f x length")
print(sp.solve(sp.Eq(f, c * sp.Rational(9, 5) + 32), c))
print(sp.diff(5 * x**2 + 3 * x, x), sp.diff(5 * x**2 + 3 * x, x).subs(x, 2))
print(sp.solve(sp.diff(length * (20 - length), length), length))
```

Output:

```text
[5*f/9 - 160/9]
10*x + 3 23
[10]
```

The best plot is a 10 by 10 m square.

</details>

## Lesson 9: scikit-learn

<details><summary>Show answers</summary>

1. Features are the measurements. Labels are the answers to learn.
2. A model can memorise its training data. Only new data shows whether it has learnt something general.
3 and 4. Loop over the depths:

```python
from sklearn.datasets import load_wine
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

X, y = load_wine(return_X_y=True)
print(cross_val_score(RandomForestClassifier(random_state=0), X, y).mean() > 0.9)
scores = {
    depth: cross_val_score(DecisionTreeClassifier(max_depth=depth, random_state=0), X, y).mean()
    for depth in range(1, 11)
}
print("depth 1 is worst:", min(scores, key=scores.get) == 1)
```

Output:

```text
True
depth 1 is worst: True
```

Beyond a depth of 3 or so, extra depth adds little. Choose the simplest tree that does well.

5. Use `pd.get_dummies(trial[["height_cm", "bird_damage_pct", "variety"]])`. With 21 complete plots, one unusual plot can change the score a lot, and the plots all come from one field and one season. The model may not work anywhere else.

</details>

## Lesson 10: Pillow

<details><summary>Show answers</summary>

1. `thumbnail`.
2. At the top left.
3, 4 and 5. Work out the margins first:

```python
from PIL import Image, ImageDraw


def crop_square(image):
    """Return the largest square from the centre."""
    width, height = image.size
    side = min(width, height)
    left, top = (width - side) // 2, (height - side) // 2
    return image.crop((left, top, left + side, top + side))


blue = Image.new("RGB", (300, 200), "blue")
ImageDraw.Draw(blue).rectangle((100, 50, 200, 150), fill="yellow")
pair = Image.new("RGB", (600, 200))
pair.paste(blue, (0, 0))
pair.paste(blue, (300, 0))
print(pair.size, crop_square(blue).resize((256, 256)).size)
```

Output:

```text
(600, 200) (256, 256)
```

</details>

## Lesson 11: OpenCV

<details><summary>Show answers</summary>

1. Blue, green, red.
2. 255 where the condition is true, and 0 elsewhere.
3 and 5. A drawn leaf has known damage, so you can check the result:

```python
import cv2
import numpy as np

dots = np.zeros((300, 400), dtype=np.uint8)
for row in range(3):
    for column in range(4):
        cv2.circle(dots, (50 + column * 100, 50 + row * 100), 20, 255, -1)
print(len(cv2.findContours(dots, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]))


def measure_damage(path):
    """Return the leaf area, damaged area, percentage and number of spots."""
    image = cv2.imread(str(path))
    if image is None:
        raise FileNotFoundError(f"could not read {path}")
    grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, leaf = cv2.threshold(grey, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    spots = cv2.inRange(hsv, np.array([5, 80, 40]), np.array([25, 255, 220]))
    contours, _ = cv2.findContours(spots, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    leaf_px, spot_px = cv2.countNonZero(leaf), cv2.countNonZero(spots)
    return {"leaf": leaf_px, "spots": spot_px, "percent": spot_px / leaf_px * 100, "count": len(contours)}


leaf = np.full((200, 200, 3), 255, dtype=np.uint8)
leaf[50:150, 50:150] = (40, 150, 40)
leaf[60:80, 60:110] = (30, 70, 130)
cv2.imwrite("test_leaf.png", leaf)
print(measure_damage("test_leaf.png"))
```

Output:

```text
12
{'leaf': 10000, 'spots': 1000, 'percent': 10.0, 'count': 1}
```

The leaf is 100 by 100 and the spot 20 by 50, so 10% is exactly right.

4. Use limits around a hue of 60, such as `[40, 80, 40]` to `[80, 255, 255]`. Green and brown add up to the whole leaf here, because the drawing has only these colours. In real photos, some pixels fit neither.

</details>

## Lesson 12: Requests

<details><summary>Show answers</summary>

1. The address wasn't found.
2. So that your program doesn't wait for ever.
3 and 4. Use `"daily": "temperature_2m_max,precipitation_sum"`, then `pd.DataFrame(response.json()["daily"])`.
5. Combine `get_json` and `cached` from the lesson. Return `sum(data["daily"]["precipitation_sum"])`, and decide what to do when `get_json` gives `None`. Don't save that.

</details>

## Lesson 13: Biopython

<details><summary>Show answers</summary>

1. A stop codon.
2. It reads one record at a time.
3 and 4. Use `sorted(records, key=lambda record: gc_fraction(record.seq))`, and `sequence.reverse_complement()` with the loop from the lesson.
5. Search the translated text of each frame:

```python
import re

from Bio.Seq import Seq


def longest_orf(sequence):
    """Return the longest protein from M to a stop, in six frames."""
    best = ""
    for strand in [Seq(sequence), Seq(sequence).reverse_complement()]:
        for frame in range(3):
            length = 3 * ((len(strand) - frame) // 3)
            protein = str(strand[frame : frame + length].translate())
            for match in re.finditer(r"M[^*]*(?=\*)", protein):
                best = max(best, match.group(), key=len)
    return best


print(longest_orf("CATGGCCTGAA"))
print(longest_orf("CCATGAAATTTCCCTAGATGGGATAA"))
```

Output:

```text
MA
MKFP
```

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. An array multiplies every value. A list is repeated.
2. (a) Statsmodels, (b) scikit-learn, (c) Pillow, (d) OpenCV.
3. Down the rows, giving one result per column.
4. It may have memorised the training data.
5. Blue, green, red.

**Debugging.** Use `&` with brackets, not `and`. And a one-dimensional array has no `axis=1`:

```python
import numpy as np

heights = np.array([150, -99, 160, 5000])
valid = heights[(heights > 0) & (heights < 400)]
print(valid.mean())
```

Output:

```text
155.0
```

**Mini-project**

```python
import cv2
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def make_leaf(spots, seed):
    """Draw a green leaf with brown spots."""
    rng = np.random.default_rng(seed)
    image = np.full((300, 400, 3), 255, dtype=np.uint8)
    cv2.ellipse(image, (200, 150), (160, 90), 0, 0, 360, (40, 150, 40), -1)
    for _ in range(spots):
        centre = (int(rng.integers(110, 290)), int(rng.integers(110, 190)))
        cv2.circle(image, centre, int(rng.integers(8, 20)), (30, 70, 130), -1)
    return image


def measure(image):
    """Return the leaf area, spot area and damage percentage."""
    leaf = (image < 250).any(axis=2)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    spots = cv2.inRange(hsv, np.array([5, 80, 40]), np.array([25, 255, 220])) > 0
    return {
        "leaf_px": int(leaf.sum()),
        "spot_px": int(spots.sum()),
        "damage_pct": float(spots.sum() / leaf.sum() * 100),
    }


rows = [
    {"spots": spots, **measure(make_leaf(spots, seed=spots * 10 + repeat))}
    for spots in [0, 2, 5, 9]
    for repeat in range(3)
]
leaves = pd.DataFrame(rows)
means = leaves.groupby("spots")["damage_pct"].mean()
print(len(leaves), means.is_monotonic_increasing)
print(leaves["spots"].corr(leaves["damage_pct"]) > 0.8)

fig, ax = plt.subplots()
ax.scatter(leaves["spots"], leaves["damage_pct"])
ax.set(xlabel="Number of spots", ylabel="Damaged area (%)")
fig.savefig("leaf_report.png", dpi=300)
plt.close(fig)
```

Output:

```text
12 True
True
```

**Think about it.** Overlapping spots share pixels, so the area grows more slowly as spots are added. Counting spots and measuring area answer different questions.

</details>
