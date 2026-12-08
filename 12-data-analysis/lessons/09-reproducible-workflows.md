# Lesson 9: Reproducible workflows

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/09-reproducible-workflows.ipynb)

## Learning objectives

- Turn an analysis into a pipeline that runs in one step.
- Test and document each stage.
- Record what is needed to repeat it.

## Introduction

Your supervisor finds a typing error in the raw data, one week before the deadline. Will it take five minutes or three days to update everything?

## The idea in plain English

A reproducible analysis is like a recipe with a list of ingredients, not a photo of the finished cake. Anyone can bake it again, and swap one ingredient.

## Why it matters

It saves you time, catches mistakes and lets others trust your work.

## The principles

1. **Raw data is read-only.**
2. **Everything else is made by code.**
3. **One command rebuilds it all.**
4. **Record versions and random seeds.**
5. **Check the data at every step.**

## Build a pipeline

We'll write one small function for each step. First, get the data:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

### Load, with checks

```python
from pathlib import Path

import pandas as pd

REQUIRED = {"plot", "block", "variety", "protection", "bird_damage_pct", "yield_t_ha"}


def load(path):
    """Read the trial and check its columns and plots."""
    data = pd.read_csv(path)
    missing = REQUIRED - set(data.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    if not data["plot"].is_unique:
        raise ValueError("a plot number appears twice")
    return data


print(len(load("sorghum_trial.csv")))
```

Output:

```text
24
```

### Clean, and say what was removed

```python continue
def clean(data):
    """Return plots with a usable yield, and a log of removals."""
    usable = data["yield_t_ha"].between(0, 15)
    log = [f"plot {plot}: no usable yield" for plot in data.loc[~usable, "plot"]]
    return data[usable].copy(), log


cleaned, log = clean(load("sorghum_trial.csv"))
print(len(cleaned), log)
```

Output:

```text
23 ['plot 22: no usable yield']
```

### Summarise

```python continue
def summarise(data):
    """Return n, mean and SE for each treatment."""
    return (
        data.groupby(["variety", "protection"], as_index=False)
        .agg(n=("yield_t_ha", "count"), mean=("yield_t_ha", "mean"), se=("yield_t_ha", "sem"))
        .round({"mean": 2, "se": 3})
    )


print(summarise(cleaned))
```

Output:

```text
  variety protection  n  mean     se
0       A        net  4  4.15  0.065
1       A       none  4  2.92  0.085
2       B        net  3  4.00  0.058
3       B       none  4  3.35  0.065
4       C        net  4  4.55  0.065
5       C       none  4  2.62  0.085
```

Chaining methods in brackets, one per line, reads like a list of steps.

### Draw

```python continue
import matplotlib.pyplot as plt


def draw(summary, path):
    """Save a chart of the treatment means."""
    fig, ax = plt.subplots(figsize=(5, 3.5))
    for protection, group in summary.groupby("protection"):
        ax.errorbar(group["variety"], group["mean"], yerr=group["se"], marker="o", capsize=4, label=protection)
    ax.set(xlabel="Variety", ylabel="Yield (t/ha, mean ± SE)", ylim=(0, None))
    ax.legend(title="Protection")
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


draw(summarise(cleaned), "test.png")
print(Path("test.png").exists())
```

Output:

```text
True
```

### Run everything

```python continue
def run(source, target):
    """Rebuild all results from the raw data."""
    target = Path(target)
    target.mkdir(parents=True, exist_ok=True)
    data, removed = clean(load(source))
    summary = summarise(data)
    summary.to_csv(target / "summary.csv", index=False)
    draw(summary, target / "yield.png")
    (target / "removed.txt").write_text("\n".join(removed), encoding="utf-8")
    return summary


run("sorghum_trial.csv", "results")
print(sorted(path.name for path in Path("results").iterdir()))
```

Output:

```text
['removed.txt', 'summary.csv', 'yield.png']
```

Delete the `results` folder, call `run` again, and it all comes back. **That's the test of a reproducible analysis.**

## More examples

### Fingerprint the raw data

```python continue
import hashlib


def fingerprint(path):
    """Return a short code that changes if the file changes."""
    text = Path(path).read_text(encoding="utf-8")
    return hashlib.sha256(text.encode()).hexdigest()[:12]


before = fingerprint("sorghum_trial.csv")
Path("changed.csv").write_text(Path("sorghum_trial.csv").read_text(encoding="utf-8") + " ", encoding="utf-8")
print(len(before), before == fingerprint("sorghum_trial.csv"), before == fingerprint("changed.csv"))
```

Output:

```text
12 True False
```

Even one extra space gives a different code. Save it with your results, to prove which data you used.

### Record the run

```python continue
import json
import platform
from datetime import datetime, timezone


def record(source, target):
    """Save the facts needed to repeat this run."""
    facts = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": platform.python_version(),
        "pandas": pd.__version__,
        "data": fingerprint(source),
    }
    Path(target, "run_info.json").write_text(json.dumps(facts, indent=2), encoding="utf-8")
    return sorted(facts)


print(record("sorghum_trial.csv", "results"))
```

Output:

```text
['data', 'pandas', 'python', 'time']
```

### Test with tiny data

```python continue
tiny = pd.DataFrame(
    {
        "plot": [1, 2, 3],
        "variety": ["A", "A", "A"],
        "protection": ["net", "net", "net"],
        "yield_t_ha": [4.0, 5.0, None],
    }
)
usable, removed = clean(tiny)
assert len(usable) == 2
assert removed == ["plot 3: no usable yield"]
assert summarise(usable)["mean"].tolist() == [4.5]
print("All tests passed")
```

Output:

```text
All tests passed
```

The answer is easy to work out by hand. Put tests like these in a `tests` folder (Stage 10).

### Check the claims in your text

```python continue
summary = summarise(cleaned).pivot(index="variety", columns="protection", values="mean")
gain = summary["net"] - summary["none"]
assert gain.idxmax() == "C", "The text says that C gains most"
assert (gain > 0).all(), "The text says that every variety gains"
print("The text still matches the data")
```

Output:

```text
The text still matches the data
```

If the data is corrected later, this tells you which sentences to rewrite.

### Numbers straight into the text

```python continue
sentence = f"Nets raised yield by {gain.min():.2f} to {gain.max():.2f} t/ha, most of all in variety {gain.idxmax()}."
print(sentence)
```

Output:

```text
Nets raised yield by 0.65 to 1.93 t/ha, most of all in variety C.
```

No copying, so no copying mistakes. (Earlier lessons gave 1.92 for variety C. Here the means were rounded before subtracting. It is better to round only at the very end.)

## Notebook or script?

| Notebook | Script |
|---|---|
| Exploring, explaining, showing | Steps that are finished and will be rerun |

A good pattern: functions in a `.py` file, imported by a notebook that tells the story. Before you share a notebook, **restart it and run all cells**.

## A complete project

```text
sorghum-nets/
├── README.md           Question, how to run, data source
├── requirements.txt
├── data/raw/           Never changed
├── src/pipeline.py     The functions above
├── tests/
├── notebooks/          Exploration
└── results/            Made by code
```

> **Coming from R?** Quarto works with Python too, and turns notebooks into papers. For larger pipelines, `snakemake` plays the part of `targets`.

## Common mistakes

- Cleaning by hand in Excel "just this once".
- Results that no code can recreate.
- Forgetting the seed of a random step.

## Practical applications

A thesis that you can update in five minutes.

## Exercises

**Level 1**

1. Which folder may you safely delete: `data/raw` or `results`?
2. Why save a fingerprint of the data?

**Level 2**

3. Add a step to the pipeline that summarises bird damage in the same way.
4. Make `load` reject any protection other than `net` or `none`, and test it.

## Challenge

5. Put the pipeline into a real project folder with tests, a README and a GitHub Actions workflow. Ask a friend to reproduce your figure using only the README.

## Summary

Keep raw data untouched, write one function per step, and rebuild everything with one command. Test it, and record the run.

## Further reading

- [The Turing Way: Guide for reproducible research](https://book.the-turing-way.org/reproducible-research/reproducible-research)

[← Previous](08-analysing-experiments.md) | [Stage overview](../README.md) | [Next: Stage 12 assessment →](../assessment.md)
