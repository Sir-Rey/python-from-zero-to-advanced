# Project 17: Measuring panicle damage with U-Net

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/17-unet-segmentation.ipynb)

## Problem statement

Build a complete segmentation project: make or collect images, split them properly, set a baseline, train a U-Net that finds **both the panicle and the damage**, and report how well it measures the damaged percentage.

Start with the simulated panicles below. Then replace them with your own photos.

## Learning objectives

- Run a deep learning project from start to finish.
- Compare it with a simple method.
- Report the measurement error, and not only Dice.

## Required concepts

Stage 14, Lessons 2, 8, 9 and 12. Colab is recommended.

## Requirements

1. `make_sample(rng)` returns an image tensor (3, 64, 64) and a mask tensor (2, 64, 64): channel 0 is the panicle, and channel 1 the damage.
2. `colour_baseline(image)` predicts both masks from colour rules alone.
3. A U-Net with two output channels, trained on the training set. Keep the version with the best validation loss.
4. `damage_percent(masks)` returns damaged area / panicle area x 100.
5. Evaluate once on the test set: Dice for each channel, and the mean absolute error and bias of the percentage, for the U-Net **and** the baseline.
6. Show the three worst test images with their masks, and explain what went wrong.

## Step-by-step guidance

1. Reuse `make_panicle`, `UNet` and `loss_function` from Lesson 12, with `outputs=2`.
2. Check that the model can learn 8 images by heart.
3. Train on 80 images, with 20 for validation and 20 for the test.
4. Vary the lighting strongly. The colour rules should start to fail, and the U-Net less so.
5. For real photos: 256 pixels or more, a pretrained encoder, augmentation, a GPU, and a split by plot.

## Expected output

Something like this (your numbers will differ):

```text
            dice_panicle  dice_damage  mean_error
baseline            0.95         0.70         9.5
u-net               0.98         0.90         2.5
```

## Your program

```python exercise
import numpy as np
import torch
from torch import nn


def damage_percent(masks):
    """Return the damaged percentage of the panicle."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
masks = torch.zeros(2, 10, 10)
masks[0, :, :5] = 1
masks[1, :5, :5] = 1
assert damage_percent(masks) == 50
assert damage_percent(torch.zeros(2, 10, 10)) == 0
image, mask = make_sample(np.random.default_rng(0))
assert image.shape == (3, 64, 64)
assert mask.shape == (2, 64, 64)
assert (mask[1] <= mask[0]).all()
assert colour_baseline(image).shape == (2, 64, 64)
assert model(image.unsqueeze(0)).shape == (1, 2, 64, 64)
print("All tests passed")
```

The tests check the parts. The evaluation tells you whether it's any good.

## With your own photos

- [ ] Written rules for what counts as damage
- [ ] At least 100 panicles from several plots, including undamaged ones
- [ ] A scale and a label in each photo
- [ ] Masks drawn in CVAT or Label Studio, and saved as PNG
- [ ] 20 masks drawn by two people
- [ ] Split by plot
- [ ] Compared with a hand measurement on at least 30 panicles
- [ ] Tested on another field or day

## Extension challenges

- Use a pretrained encoder with `segmentation-models-pytorch`.
- Test on images with a colour cast or blur. Which augmentation helps?
- Plot predicted against true percentage, with a line of perfect agreement.

**This is the last project of the course. Congratulations!** Now build something that nobody has built before.

[← Previous project](16-damage-risk-model.md) | [All projects](../README.md)
