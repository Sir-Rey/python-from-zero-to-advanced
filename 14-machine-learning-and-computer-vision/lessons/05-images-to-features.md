# Lesson 5: From images to features

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/05-images-to-features.ipynb)

## Learning objectives

- Turn images into numbers that a model can use.
- Train a classical image classifier.
- Know when deep learning is worth it.

## Introduction

Scikit-learn wants a table. A photo is a grid of millions of numbers. How do you turn one into the other?

## The idea in plain English

You wouldn't describe a friend by listing every skin cell. You'd say: tall, curly hair, glasses. **Features** are such descriptions: average colour, share of brown pixels, roughness.

## Why it matters

With 100 photos, good features and a simple model often beat a neural network, and you can explain the result.

## Practice images

```python
import cv2
import numpy as np


def make_leaf(damaged, rng):
    """Return a 64 by 64 RGB leaf image."""
    image = np.full((64, 64, 3), (50, 140, 50), dtype=np.int16)
    if damaged:
        for _ in range(rng.integers(2, 6)):
            centre = tuple(int(value) for value in rng.integers(8, 56, 2))
            cv2.circle(image, centre, int(rng.integers(3, 8)), (130, 85, 40), -1)
    light = rng.uniform(0.7, 1.3)
    noise = rng.normal(0, 12, image.shape)
    return np.clip(image * light + noise, 0, 255).astype(np.uint8)


rng = np.random.default_rng(0)
labels = np.array([0, 1] * 100)
images = np.array([make_leaf(label, rng) for label in labels])
print(images.shape, images.dtype)
```

Output:

```text
(200, 64, 64, 3) uint8
```

200 images, each 64 by 64 with 3 colours, in changing light.

## Attempt 1: raw pixels

```python continue
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

pixels = images.reshape(len(images), -1)
print(pixels.shape)
raw_score = cross_val_score(make_pipeline(StandardScaler(), LogisticRegression(max_iter=200)), pixels, labels).mean()
print(raw_score < 0.95)
```

Output:

```text
(200, 12288)
True
```

Over 12,000 columns for 200 rows. Each pixel alone says little, because spots can be anywhere and the light changes.

## Attempt 2: features

```python continue
def features(image):
    """Describe an image with a few numbers."""
    hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    grey = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    red, green = image[..., 0].astype(int), image[..., 1].astype(int)
    return {
        "mean_hue": hsv[..., 0].mean(),
        "hue_spread": hsv[..., 0].std(),
        "brown_share": (red > green).mean(),
        "roughness": cv2.Laplacian(grey, cv2.CV_64F).std(),
    }


example = features(images[1])
print(sorted(example))
```

Output:

```text
['brown_share', 'hue_spread', 'mean_hue', 'roughness']
```

- **Hue** hardly changes with brightness.
- **Brown share** uses a comparison (red above green), which also ignores brightness.
- The **Laplacian** responds to sudden changes, so its spread measures texture.

```python continue
import pandas as pd

table = pd.DataFrame([features(image) for image in images])
print(table.groupby(labels)["brown_share"].mean().round(3).tolist())
feature_score = cross_val_score(make_pipeline(StandardScaler(), LogisticRegression()), table, labels).mean()
print(feature_score > 0.95, feature_score > raw_score)
```

Output:

```text
[0.0, 0.073]
True True
```

Four thoughtful numbers beat 12,288 raw ones.

## More features

### A colour histogram

```python continue
def hue_histogram(image, bins=9):
    """Return the share of pixels in each range of hue."""
    hue = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)[..., 0]
    counts, _ = np.histogram(hue, bins=bins, range=(0, 180))
    return counts / counts.sum()


print(hue_histogram(images[0]).round(2).tolist())
print(hue_histogram(images[1]).sum().round(2))
```

Output:

```text
[0.0, 0.0, 0.46, 0.54, 0.0, 0.0, 0.0, 0.0, 0.0]
1.0
```

Each number is the share of pixels in a band of 20 hue units. Our green has a hue of 60, right on the border between two bands, so it's split over both.

### Shape

```python
import cv2
import numpy as np


def roundness(mask):
    """Return 1 for a circle, and less for other shapes."""
    contour = max(cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
    return 4 * np.pi * cv2.contourArea(contour) / cv2.arcLength(contour, True) ** 2


circle = cv2.circle(np.zeros((100, 100), np.uint8), (50, 50), 30, 255, -1)
stick = cv2.rectangle(np.zeros((100, 100), np.uint8), (10, 45), (90, 55), 255, -1)
print(roundness(circle) > 0.8, roundness(stick) < 0.5)
```

Output:

```text
True True
```

### Correct for the light

```python
import numpy as np


def grey_world(image):
    """Remove a colour cast by making the channel means equal."""
    image = image.astype(float)
    means = image.mean(axis=(0, 1))
    return np.clip(image * means.mean() / means, 0, 255)


yellowish = np.full((4, 4, 3), (200.0, 180.0, 100.0))
print(grey_world(yellowish)[0, 0].round().tolist())
```

Output:

```text
[160.0, 160.0, 160.0]
```

The **grey world** method assumes that a scene is grey on average. For a green field that isn't true, so a grey card in the photo is better.

### Is the photo sharp?

```python
import cv2
import numpy as np

sharp = np.random.default_rng(0).integers(0, 255, (100, 100), dtype=np.uint8)
blurred = cv2.GaussianBlur(sharp, (9, 9), 3)


def sharpness(image):
    return cv2.Laplacian(image, cv2.CV_64F).var()


print(sharpness(sharp) > 10 * sharpness(blurred))
```

Output:

```text
True
```

Use it to reject blurred photos while you can still take another.

## Check every photo in the field

```python
def photo_problems(width, height, brightness, sharpness):
    """Return a list of problems with a photo."""
    rules = [
        (min(width, height) < 1000, "too small"),
        (brightness < 50, "too dark"),
        (brightness > 205, "too bright"),
        (sharpness < 100, "blurred"),
    ]
    return [message for failed, message in rules if failed]


print(photo_problems(4000, 3000, 120, 350), photo_problems(4000, 3000, 30, 20))
```

Output:

```text
[] ['too dark', 'blurred']
```

Adjust the limits to your own phone.

## Features or deep learning?

| | Features + simple model | Deep learning |
|---|---|---|
| Photos needed | Tens to hundreds | Hundreds to thousands |
| Conditions | Controlled light and background | Varied |
| Can you explain it? | Yes | With difficulty |
| Computer | Any | A graphics card helps |

Try features first. They're also the baseline that a neural network has to beat.

> **Coming from R?** `EBImage::computeFeatures()` gives many such measures.

## Common mistakes

- Features that change with the light, such as raw brightness.
- Measuring the background as well. Make a mask first.
- 50 features for 60 photos.

## Practical applications

Sorting seed lots, checking photo quality and quick disease scores.

## Exercises

**Level 1**

1. Why is hue better than raw red, green and blue in changing light?
2. What does a high Laplacian variance tell you?

**Level 2**

3. Train a model on `brown_share` alone. How well does it do?
4. Make the spots greener, at (100, 110, 45). Which features still work?

## Challenge

5. Take 20 photos each of two kinds of leaf. Extract features, and classify them with cross-validation. Keep all photos of the same leaf in one fold.

## Summary

Good features ignore what doesn't matter, such as light. They're a strong and explainable baseline.

## Further reading

- [scikit-image: Examples](https://scikit-image.org/docs/stable/auto_examples/)

[← Previous](04-improving-models.md) | [Stage overview](../README.md) | [Next: Neural networks from scratch →](06-neural-networks.md)
