# Datasets

All data here is **simulated** for teaching. Don't use it as evidence about real crops.

## sorghum_trial.csv

A small field trial with 3 varieties, 2 kinds of bird protection and 4 blocks (24 plots). A few values are missing on purpose.

| Column | Meaning |
|---|---|
| `plot` | Plot number |
| `block` | Block, 1 to 4 |
| `variety` | A, B or C |
| `protection` | `none` or `net` (a net over the panicles) |
| `height_cm` | Mean plant height |
| `bird_damage_pct` | Percentage of grain lost to birds |
| `yield_t_ha` | Grain yield in tonnes per hectare |

## farm_survey.csv

A survey of 240 sorghum farms in 12 districts: farm size, variety, sowing day, distance to trees, bird protection, rain, bird damage and yield. Some values are missing, and one farm size is a typing mistake.

## field_messy.csv

Ten rows with typical mistakes: extra spaces, mixed capitals, units in cells, codes for missing values, a duplicate and an impossible height. Use it to practise cleaning.

## Download

**To use the trial in Colab or VS Code**, run this once. It saves the file next to your notebook:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```
