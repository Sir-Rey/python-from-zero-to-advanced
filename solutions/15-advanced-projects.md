# Solutions: advanced projects

Finish your own version first. These are examples, not the only right answers.

Try each exercise before you open its answer. There is often more than one good solution.

## Project 12: Analysis pipeline

<details><summary>Show answers</summary>

```python
import re
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd


def load_folder(folder):
    """Return the valid rows and a list of problems."""
    tables, problems = [], []
    for path in sorted(Path(folder).glob("week_*.csv")):
        data = pd.read_csv(path)
        data["week"] = int(re.search(r"\d+", path.stem)[0])
        data["variety"] = data["variety"].str.strip().str.upper()
        height = pd.to_numeric(data["height_cm"], errors="coerce")
        bad_height = ~height.between(1, 400)
        repeated = data.duplicated(subset="plot")
        for index in data.index[bad_height]:
            problems.append(f"{path.name} row {index + 2}: height {data.loc[index, 'height_cm']!r}")
        for index in data.index[repeated & ~bad_height]:
            problems.append(f"{path.name} row {index + 2}: plot {data.loc[index, 'plot']} appears twice")
        tables.append(data.assign(height_cm=height)[~bad_height & ~repeated])
    if not tables:
        raise ValueError(f"no week files in {folder}")
    return pd.concat(tables, ignore_index=True), problems


def store(data, db):
    """Save the rows. Running it again changes nothing."""
    with db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS heights "
            "(plot INTEGER, week INTEGER, variety TEXT, height_cm REAL, PRIMARY KEY (plot, week))"
        )
        rows = data[["plot", "week", "variety", "height_cm"]].astype(object).values.tolist()
        db.executemany("INSERT OR REPLACE INTO heights VALUES (?, ?, ?, ?)", rows)


def growth(db):
    """Return the mean growth per week for each variety."""
    data = pd.read_sql("SELECT * FROM heights ORDER BY plot, week", db)
    plots = data.groupby(["variety", "plot"]).agg(
        first=("height_cm", "first"), last=("height_cm", "last"), start=("week", "first"), end=("week", "last")
    )
    plots = plots[plots["end"] > plots["start"]]
    plots["cm_per_week"] = (plots["last"] - plots["first"]) / (plots["end"] - plots["start"])
    return plots.groupby("variety", as_index=False)["cm_per_week"].mean()


def run(folder, target):
    """Rebuild everything from the raw files."""
    target = Path(target)
    target.mkdir(parents=True, exist_ok=True)
    data, problems = load_folder(folder)
    with closing(sqlite3.connect(target / "heights.db")) as db:
        store(data, db)
        table = growth(db)
    table.to_csv(target / "growth.csv", index=False)
    (target / "problems.txt").write_text("\n".join(problems), encoding="utf-8")
    return table


Path("weeks").mkdir(exist_ok=True)
files = {
    "week_1.csv": "plot,variety,height_cm\n1,A,10\n2,B,12\n3,a ,11\n",
    "week_2.csv": "plot,variety,height_cm\n1,A,25\n2,B,tall\n3,A,27\n3,A,27\n",
    "week_3.csv": "plot,variety,height_cm\n1,A,40\n2,B,52\n3,A,4100\n",
}
for name, text in files.items():
    Path("weeks", name).write_text(text, encoding="utf-8")
print(run("weeks", "output").to_string(index=False))
print(len(load_folder("weeks")[1]), "problems")
```

Output:

```text
variety  cm_per_week
      A         15.5
      B         20.0
3 problems
```

**Why it's built this way.** Row numbers in the problem list match those in Excel (the header is row 1), so the person who typed the data can find them. One weakness: if a row is removed from a raw file later, the old value stays in the database. Deleting `heights.db` before each run solves that, because the raw files are the real source.

</details>

## Project 13: Image application

<details><summary>Show answers</summary>

```python
import argparse
from pathlib import Path

import cv2
import numpy as np
import pandas as pd

MIN_SPOT_PX = 20


def find_masks(image):
    """Return the masks of the leaf and its damage."""
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    leaf = cv2.inRange(hsv, np.array([0, 60, 20]), np.array([179, 255, 255]))
    damage = cv2.inRange(hsv, np.array([5, 60, 20]), np.array([25, 255, 255]))
    return leaf, cv2.bitwise_and(damage, leaf)


def spot_contours(damage):
    """Return the outlines of spots that are large enough."""
    count, labels, stats, _ = cv2.connectedComponentsWithStats(damage)
    large = [n for n in range(1, count) if stats[n, cv2.CC_STAT_AREA] >= MIN_SPOT_PX]
    mask = np.isin(labels, large).astype(np.uint8) * 255
    return mask, cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]


def measure(image, mm_per_px):
    """Return the leaf area, damage and number of spots."""
    leaf, damage = find_masks(image)
    leaf_px = cv2.countNonZero(leaf)
    if leaf_px < 0.01 * leaf.size:
        raise ValueError("no leaf found")
    spots, contours = spot_contours(damage)
    return {
        "area_cm2": leaf_px * mm_per_px**2 / 100,
        "damage_pct": cv2.countNonZero(spots) / leaf_px * 100,
        "spots": len(contours),
    }


def process_folder(folder, output, mm_per_px):
    """Measure every image, and draw what was found."""
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    for path in sorted(Path(folder).iterdir()):
        if path.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
            continue
        row = {"file": path.name, "problem": None}
        try:
            image = cv2.imread(str(path))
            if image is None:
                raise ValueError("can't be opened")
            row.update(measure(image, mm_per_px))
            cv2.drawContours(image, spot_contours(find_masks(image)[1])[1], -1, (0, 0, 255), 2)
            cv2.imwrite(str(output / f"{path.stem}.png"), image)
        except ValueError as error:
            row["problem"] = str(error)
        rows.append(row)
    table = pd.DataFrame(rows)
    table.to_csv(output / "results.csv", index=False)
    return table


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Measure leaf area and damage")
    parser.add_argument("folder")
    parser.add_argument("output")
    parser.add_argument("--mm-per-px", type=float, required=True)
    options = parser.parse_args(arguments)
    table = process_folder(options.folder, options.output, options.mm_per_px)
    print(f"{table['problem'].isna().sum()} measured, {table['problem'].notna().sum()} with problems")


leaf = np.full((200, 200, 3), 255, dtype=np.uint8)
leaf[50:150, 50:150] = (40, 150, 40)
leaf[70:90, 80:100] = (30, 70, 130)
Path("demo_photos").mkdir(exist_ok=True)
cv2.imwrite("demo_photos/leaf.png", leaf)
print(measure(leaf, 0.5))
main(["demo_photos", "demo_results", "--mm-per-px", "0.5"])
```

Output:

```text
{'area_cm2': 25.0, 'damage_pct': 4.0, 'spots': 1}
1 measured, 0 with problems
```

**Why it's built this way.** A shadow is grey, so it has almost no saturation, and the leaf mask ignores it. The pictures with outlines let a colleague check each measurement at a glance. In a real script, end with `if __name__ == "__main__": main()`.

</details>

## Project 14: Sequence analysis

<details><summary>Show answers</summary>

```python
import pandas as pd
from Bio.Seq import Seq
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import squareform

SEQUENCES = {
    "Line1": "ATGGCTGAAAAATTTTGA",
    "Line2": "ATGGCCGAAAAATTTTGA",
    "Line3": "ATGGTTGAAAAATTTTGA",
    "Line4": "ATGGCTGAACGATACTGA",
    "Line5": "ATGGCTGAACGATATTGA",
}


def variants(sequences):
    """Return the bases at each variable position."""
    columns = zip(*sequences.values(), strict=True)
    return {
        position: dict(zip(sequences, bases))
        for position, bases in enumerate(columns, start=1)
        if len(set(bases)) > 1
    }


def effect(reference, other):
    """Return the changed amino acids."""
    pairs = zip(str(Seq(reference).translate()), str(Seq(other).translate()))
    return [f"{a}{position}{b}" for position, (a, b) in enumerate(pairs, start=1) if a != b]


def distances(sequences):
    """Return the number of differences between every pair."""
    return pd.DataFrame(
        {a: {b: sum(x != y for x, y in zip(sequences[a], sequences[b])) for b in sequences} for a in sequences}
    )


def groups(sequences, limit):
    """Return lists of lines linked by small distances."""
    tree = linkage(squareform(distances(sequences).to_numpy()), method="single")
    numbers = fcluster(tree, limit, criterion="distance")
    return [[name for name, n in zip(sequences, numbers) if n == number] for number in sorted(set(numbers))]


for name in ["Line2", "Line3", "Line4"]:
    print(f"Line1 -> {name}: {effect(SEQUENCES['Line1'], SEQUENCES[name])}")
```

Output:

```text
Line1 -> Line2: []
Line1 -> Line3: ['A2V']
Line1 -> Line4: ['K4R', 'F5Y']
```

**Interpretation.** Lines 1 to 3 form one group, and lines 4 and 5 another, which shares two changed amino acids. GCT to GCC in Line2 is silent, because both code for alanine. With such a short region from five lines, this is a hint, not a family tree.

</details>

## Project 15: Farm survey

<details><summary>Show answers</summary>

```python
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


def load(path):
    """Return the farms and a list of notes."""
    farms = pd.read_csv(path)
    impossible = farms["area_ha"] > 20
    notes = [f"farm {row.farm}: area of {row.area_ha} ha set to missing" for row in farms[impossible].itertuples()]
    farms["area_ha"] = farms["area_ha"].mask(impossible)
    return farms, notes


def by_protection(farms):
    """Return n, mean and standard error of damage."""
    return farms.groupby("protection", as_index=False).agg(
        n=("bird_damage_pct", "count"), mean=("bird_damage_pct", "mean"), se=("bird_damage_pct", "sem")
    )


def adjusted_effects(farms):
    """Return the effects of net and scaring, compared with none."""
    formula = (
        "bird_damage_pct ~ C(protection, Treatment('none')) + C(variety) + trees_m"
        " + np.log(area_ha) + sowing_day + C(district)"
    )
    model = smf.ols(formula, data=farms).fit()
    return {name: model.params[f"C(protection, Treatment('none'))[T.{name}]"] for name in ["net", "scaring"]}


farms, notes = load("farm_survey.csv")
print(notes)
effects = adjusted_effects(farms)
print(effects["net"] < effects["scaring"] < 0)
```

Output:

```text
['farm 58: area of 31.0 ha set to missing']
True
```

**A short brief**

> **Who loses most?** Farms close to trees, small farms, and farms growing variety C.
>
> **What seems to help?** Farms that used nets lost about 2% of their grain, against 25% without protection. Bird scaring was in between, at about 15%. These differences remain when we compare similar farms.
>
> **What we suggest.** Offer nets first to small farms near trees. Promote scaring where nets are too expensive. Plant variety B in high-risk places.
>
> **What this survey can't tell us.** Farmers chose their own protection. Those with nets may also have guarded their fields more carefully, so the true effect could be smaller. The data covers one season. A trial that assigns nets at random would give a firm answer.

</details>

## Project 16: Risk model

<details><summary>Show answers</summary>

```python
import numpy as np
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

FEATURES = ["area_ha", "variety", "sowing_day", "trees_m"]


def prepare(path):
    """Return farms without nets, with a column high_damage."""
    farms = pd.read_csv(path)
    farms["area_ha"] = farms["area_ha"].where(farms["area_ha"] < 20)
    farms = farms[(farms["protection"] != "net") & farms["bird_damage_pct"].notna()]
    return farms.assign(high_damage=(farms["bird_damage_pct"] > 25).astype(int)).reset_index(drop=True)


def risk(farms):
    """Return a cross-validated risk for every farm."""
    numbers = ["area_ha", "sowing_day", "trees_m"]
    model = make_pipeline(
        make_column_transformer(
            (make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numbers),
            (OneHotEncoder(), ["variety"]),
        ),
        LogisticRegression(),
    )
    return cross_val_predict(
        model, farms[FEATURES], farms["high_damage"], groups=farms["district"], cv=GroupKFold(6),
        method="predict_proba",
    )[:, 1]


def hits(truth, scores, places):
    """Return the share of high-damage farms among the highest scores."""
    chosen = np.argsort(-scores)[:places]
    return truth[chosen].sum() / truth.sum()


farms = prepare("farm_survey.csv")
truth = farms["high_damage"].to_numpy()
print(f"{len(farms)} farms, {truth.sum()} with high damage")
print(f"random choice       {40 / len(farms):.0%}")
print(f"nearest trees first {hits(truth, -farms['trees_m'].to_numpy(), 40):.0%}")
print(f"model               {hits(truth, risk(farms), 40):.0%}")
```

Output:

```text
195 farms, 71 with high damage
random choice       21%
nearest trees first 31%
model               37%
```

**Why it's built this way.** We don't use `protection`, because the nets are handed out before the farmers decide about scaring. Even a perfect list of 40 farms could include only 56% of the 71 high-damage farms, so 37% is better than it sounds. Keeping districts together shows how well the model would do in a district it has never seen.

**Model card, in short.** *Purpose:* ranking farms for a limited number of nets. *Data:* one simulated season, 12 districts. *Limits:* it doesn't know where birds roost this year, and it was never tested in a second season. *Not for:* insurance, or refusing help to a farm.

</details>

## Project 17: U-Net segmentation

<details><summary>Show answers</summary>

```python
import copy

import cv2
import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader


def make_sample(rng, size=64):
    """Return an image and the masks of its panicle and damage."""
    image = np.full((size, size, 3), (110, 140, 170), dtype=np.float32)
    panicle, damage = np.zeros((size, size), np.uint8), np.zeros((size, size), np.uint8)
    centre = (int(rng.integers(26, 38)), int(rng.integers(28, 36)))
    cv2.ellipse(panicle, centre, (int(rng.integers(10, 16)), int(rng.integers(20, 27))), 0, 0, 360, 1, -1)
    image[panicle == 1] = (140, 60, 40)
    for _ in range(int(rng.integers(0, 4))):
        spot = (centre[0] + int(rng.integers(-9, 10)), centre[1] + int(rng.integers(-18, 19)))
        cv2.circle(damage, spot, int(rng.integers(4, 8)), 1, -1)
    damage = damage * panicle
    image[damage == 1] = (200, 180, 120)
    light = rng.uniform(0.5, 1.3) * rng.uniform(0.85, 1.15, 3)
    image = np.clip(image * light + rng.normal(0, 15, image.shape), 0, 255)
    masks = torch.from_numpy(np.stack([panicle, damage])).float()
    return torch.from_numpy(image / 255).permute(2, 0, 1).float(), masks


def colour_baseline(image):
    """Predict both masks from fixed colour rules."""
    red, green, blue = image
    panicle = red > blue
    damage = panicle & (green > 0.5)
    return torch.stack([panicle, damage]).float()


def damage_percent(masks):
    """Return the damaged percentage of the panicle."""
    panicle = masks[0].sum().item()
    return 0 if panicle == 0 else masks[1].sum().item() / panicle * 100


def convolutions(inputs, outputs):
    return nn.Sequential(
        nn.Conv2d(inputs, outputs, 3, padding=1), nn.BatchNorm2d(outputs), nn.ReLU(),
        nn.Conv2d(outputs, outputs, 3, padding=1), nn.BatchNorm2d(outputs), nn.ReLU(),
    )


class UNet(nn.Module):
    """A small U-Net with two levels."""

    def __init__(self, outputs=2, width=8):
        super().__init__()
        self.down1, self.down2 = convolutions(3, width), convolutions(width, width * 2)
        self.bottom, self.pool = convolutions(width * 2, width * 4), nn.MaxPool2d(2)
        self.grow2 = nn.ConvTranspose2d(width * 4, width * 2, 2, stride=2)
        self.grow1 = nn.ConvTranspose2d(width * 2, width, 2, stride=2)
        self.up2, self.up1 = convolutions(width * 4, width * 2), convolutions(width * 2, width)
        self.final = nn.Conv2d(width, outputs, 1)

    def forward(self, x):
        details = self.down1(x)
        shapes = self.down2(self.pool(details))
        x = self.grow2(self.bottom(self.pool(shapes)))
        x = self.grow1(self.up2(torch.cat([x, shapes], dim=1)))
        return self.final(self.up1(torch.cat([x, details], dim=1)))


def loss_function(logits, truth):
    """Cross-entropy plus Dice loss, averaged over both channels."""
    chance = torch.sigmoid(logits)
    shared = (chance * truth).sum(dim=(0, 2, 3))
    total = (chance + truth).sum(dim=(0, 2, 3))
    dice = (2 * shared + 1) / (total + 1)
    return nn.functional.binary_cross_entropy_with_logits(logits, truth) + (1 - dice).mean()


torch.manual_seed(0)
rng = np.random.default_rng(0)
samples = [make_sample(rng) for _ in range(120)]
training, validation, test = samples[:80], samples[80:100], samples[100:]
model = UNet()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
best_loss, best_weights = float("inf"), None
for epoch in range(12):
    model.train()
    for images, masks in DataLoader(training, batch_size=8, shuffle=True):
        loss = loss_function(model(images), masks)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    model.eval()
    with torch.no_grad():
        images, masks = next(iter(DataLoader(validation, batch_size=20)))
        validation_loss = loss_function(model(images), masks).item()
    if validation_loss < best_loss:
        best_loss, best_weights = validation_loss, copy.deepcopy(model.state_dict())
model.load_state_dict(best_weights)
model.eval()


def unet_masks(image):
    with torch.no_grad():
        return (model(image.unsqueeze(0))[0] > 0).float()


def mean_error(predict):
    """Return the mean absolute error of the damaged percentage."""
    return float(np.mean([abs(damage_percent(predict(image)) - damage_percent(masks)) for image, masks in test]))


print("U-Net error below 6 points:", mean_error(unet_masks) < 6)
print("U-Net beats the colour rules:", mean_error(unet_masks) < mean_error(colour_baseline))
```

Output:

```text
U-Net error below 6 points: True
U-Net beats the colour rules: True
```

**Why it's built this way.** The light changes a lot between images, so a fixed limit such as `green > 0.5` fails in dark ones. The U-Net compares each area with its surroundings. The validation set chooses the best version, and the test set is used only at the end.

With real photos, expect lower numbers. Simulated panicles are far simpler than real ones, so this result says that your **code** works, not that your method does.

</details>
