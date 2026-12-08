# Project 13: Image processing application

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/13-image-application.ipynb)

## Problem statement

A lab photographs leaves on white paper, and wants leaf area and percentage of damage for a whole folder. Build a program that a colleague who doesn't write code can use.

## Learning objectives

- Turn an image method into a reliable tool.
- Handle bad files and bad photos.
- Check the measurements against known values.

## Required concepts

OpenCV (Stage 11), automating files (Stage 13), `argparse` and testing (Stage 10).

## Requirements

1. `measure(image, mm_per_px)` takes a BGR image and returns `area_cm2`, `damage_pct` and `spots`. Spots smaller than 20 pixels don't count.
2. It raises a `ValueError` if less than 1% of the image is leaf.
3. `process_folder(folder, output, mm_per_px)` measures every PNG and JPG. It writes `results.csv`, and one picture per leaf with the outlines drawn on it.
4. A bad file must not stop the rest. It goes into `results.csv` with the reason in a column `problem`.
5. It can be started from the terminal: `python leaves.py photos results --mm-per-px 0.2`.

## Step-by-step guidance

1. Start with a drawn leaf whose area you know.
2. Find the leaf as "not white", using saturation. This ignores grey shadows.
3. Find the damage by hue, **inside the leaf only**.
4. Write the folder function, then the command line.
5. Test with five real photos, and compare the area with squared paper.

## Expected output

For the test leaf below, with 0.5 mm per pixel: 25.0 cm² and 4.0% damage, in 1 spot.

## Your program

```python exercise
import cv2
import numpy as np


def measure(image, mm_per_px):
    """Return the leaf area, damage and number of spots."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
from pathlib import Path

import pandas as pd

leaf = np.full((200, 200, 3), 255, dtype=np.uint8)
leaf[50:150, 50:150] = (40, 150, 40)
leaf[70:90, 80:100] = (30, 70, 130)
result = measure(leaf, mm_per_px=0.5)
assert abs(result["area_cm2"] - 25) < 0.5
assert abs(result["damage_pct"] - 4) < 0.5
assert result["spots"] == 1

shadow = leaf.copy()
shadow[160:190, 20:180] = (170, 170, 170)
assert abs(measure(shadow, 0.5)["area_cm2"] - 25) < 0.5

Path("photos").mkdir(exist_ok=True)
cv2.imwrite("photos/leaf.png", leaf)
cv2.imwrite("photos/empty.png", np.full((200, 200, 3), 255, dtype=np.uint8))
Path("photos/broken.jpg").write_text("not a photo", encoding="utf-8")
process_folder("photos", "measured", 0.5)
table = pd.read_csv("measured/results.csv").set_index("file")
assert len(table) == 3
assert table["problem"].notna().sum() == 2
assert Path("measured/leaf.png").exists()
print("All tests passed")
```

## Extension challenges

- Find the scale automatically from a coin or a printed square.
- Build a small web page for it with [Streamlit](https://streamlit.io/).
- Compare your percentages with scores by two people for 30 leaves.

[← Previous project](12-analysis-pipeline.md) | [All projects](../README.md) | [Next project →](14-sequence-analysis.md)
