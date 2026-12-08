# Lesson 12: Segmentation and U-Net

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/12-segmentation-and-unet.ipynb)

## Learning objectives

- Explain how U-Net works.
- Build and train a small U-Net.
- Judge masks with Dice and IoU.
- Plan a segmentation project.

## Introduction

How much of this panicle have birds eaten? A label isn't enough, and a box isn't either. You need to know, for **every pixel**, whether it's damaged. That is **segmentation**, and U-Net is the classic network for it.

## The idea in plain English

Imagine colouring a map. First you step back to understand the whole picture: "that's a panicle, with a damaged patch at the top". Then you come close again to colour the exact borders. But from far away you forgot the fine details. So you keep notes of what you saw up close at each stage, and use them on the way back.

```text
photo                                                   mask
  |                                                       ^
 [details] ------------- notes (skip connection) ------> [draw]
      | smaller                                  larger ^
      [shapes] ---------- notes ---------------> [draw]
           | smaller                       larger ^
           +-------------> [meaning] -------------+
```

- The left side is the **encoder**: it looks, and shrinks.
- The bottom is the **bottleneck**: it understands.
- The right side is the **decoder**: it enlarges, and draws.
- The horizontal lines are **skip connections**: the notes.

Drawn like this, the network has the shape of a U.

## Why it matters

U-Net was designed in 2015 for medical images, where labelled examples are few. That's exactly the situation of most plant scientists.

## Make practice panicles

```python
import cv2
import numpy as np
import torch


def make_panicle(rng, size=64):
    """Return a simple panicle image and the mask of its damaged parts."""
    image = np.full((size, size, 3), (110, 140, 170), dtype=np.float32)
    panicle = np.zeros((size, size), np.uint8)
    cv2.ellipse(panicle, (size // 2, size // 2), (14, 26), 0, 0, 360, 1, -1)
    image[panicle == 1] = (140, 60, 40)
    damage = np.zeros((size, size), np.uint8)
    for _ in range(int(rng.integers(1, 4))):
        centre = (int(rng.integers(22, 42)), int(rng.integers(12, 52)))
        cv2.circle(damage, centre, int(rng.integers(4, 8)), 1, -1)
    damage = damage * panicle
    image[damage == 1] = (200, 180, 120)
    image = np.clip(image * rng.uniform(0.75, 1.25) + rng.normal(0, 15, image.shape), 0, 255)
    picture = torch.from_numpy(image / 255).permute(2, 0, 1).float()
    return picture, torch.from_numpy(damage).float().unsqueeze(0)


rng = np.random.default_rng(0)
image, mask = make_panicle(rng)
print(image.shape, mask.shape, sorted(mask.unique().tolist()))
```

Output:

```text
torch.Size([3, 64, 64]) torch.Size([1, 64, 64]) [0.0, 1.0]
```

A reddish panicle on a blue-grey background, with pale patches where grain is missing. The **mask** is 1 where there's damage. In a real project, you draw the masks by hand.

### Look at one

```python continue
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2)
axes[0].imshow(image.permute(1, 2, 0))
axes[1].imshow(mask[0], cmap="gray")
plt.show()
```

## Build a U-Net

### The building block

```python continue
from torch import nn


def double_convolution(inputs, outputs):
    """Two convolutions, each with normalisation and ReLU."""
    return nn.Sequential(
        nn.Conv2d(inputs, outputs, 3, padding=1), nn.BatchNorm2d(outputs), nn.ReLU(),
        nn.Conv2d(outputs, outputs, 3, padding=1), nn.BatchNorm2d(outputs), nn.ReLU(),
    )


print(double_convolution(3, 8)(torch.zeros(1, 3, 64, 64)).shape)
```

Output:

```text
torch.Size([1, 8, 64, 64])
```

### The whole network

```python continue
class UNet(nn.Module):
    """A small U-Net with two levels."""

    def __init__(self, inputs=3, outputs=1, width=8):
        super().__init__()
        self.down1 = double_convolution(inputs, width)
        self.down2 = double_convolution(width, width * 2)
        self.bottom = double_convolution(width * 2, width * 4)
        self.pool = nn.MaxPool2d(2)
        self.grow2 = nn.ConvTranspose2d(width * 4, width * 2, kernel_size=2, stride=2)
        self.up2 = double_convolution(width * 4, width * 2)
        self.grow1 = nn.ConvTranspose2d(width * 2, width, kernel_size=2, stride=2)
        self.up1 = double_convolution(width * 2, width)
        self.final = nn.Conv2d(width, outputs, kernel_size=1)

    def forward(self, x):
        details = self.down1(x)
        shapes = self.down2(self.pool(details))
        meaning = self.bottom(self.pool(shapes))
        x = self.up2(torch.cat([self.grow2(meaning), shapes], dim=1))
        x = self.up1(torch.cat([self.grow1(x), details], dim=1))
        return self.final(x)


model = UNet()
print(model(torch.zeros(2, 3, 64, 64)).shape)
```

Output:

```text
torch.Size([2, 1, 64, 64])
```

**Read `forward` line by line**

1. `details`: full size (64), 8 channels. We keep it for later.
2. `shapes`: half size (32), 16 channels. We keep this too.
3. `meaning`: quarter size (16), 32 channels. The bottom of the U.
4. `grow2` doubles the size back to 32. `torch.cat` puts the notes (`shapes`) next to it. That's the **skip connection**. Two convolutions then combine them.
5. The same again, with `details`, back to 64.
6. `final` gives one logit for each pixel.

The original U-Net has four levels and starts with 64 channels. Ours is small, so that it trains in seconds. The height and width must be divisible by 4 here (by 16 with four levels).

## Judge a mask

Suppose 5% of the pixels are damaged. A mask that's completely empty is 95% "accurate". So we measure overlap:

```python continue
def dice(guess, truth):
    """Return the overlap of two masks, from 0 to 1."""
    guess, truth = guess.bool(), truth.bool()
    total = guess.sum() + truth.sum()
    return 1.0 if total == 0 else (2 * (guess & truth).sum() / total).item()


truth = torch.tensor([1, 1, 1, 1, 0, 0])
print(dice(torch.tensor([1, 1, 1, 1, 0, 0]), truth), round(dice(torch.tensor([1, 1, 0, 0, 0, 0]), truth), 2))
print(dice(torch.tensor([0, 0, 0, 0, 0, 0]), truth))
```

Output:

```text
1.0 0.67
0.0
```

**Dice** is twice the shared area, divided by the sum of both areas. **IoU** from the last lesson is closely related: Dice = 2 x IoU / (1 + IoU).

## A loss for small areas

```python continue
def dice_loss(logits, truth):
    """Return a loss that is small when the masks overlap."""
    chance = torch.sigmoid(logits)
    shared = (chance * truth).sum()
    return 1 - (2 * shared + 1) / (chance.sum() + truth.sum() + 1)


def loss_function(logits, truth):
    return nn.functional.binary_cross_entropy_with_logits(logits, truth) + dice_loss(logits, truth)


perfect = torch.where(mask > 0, 20.0, -20.0)
print(loss_function(perfect, mask).item() < 0.01, loss_function(-perfect, mask).item() > 1)
```

Output:

```text
True True
```

Cross-entropy looks at each pixel, and Dice at the overlap. Together they work well when the damaged area is small.

## Train it

```python continue
from torch.utils.data import DataLoader


def make_set(count, seed):
    rng = np.random.default_rng(seed)
    return [make_panicle(rng) for _ in range(count)]


torch.manual_seed(0)
loader = DataLoader(make_set(64, seed=1), batch_size=8, shuffle=True)
model = UNet()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
losses = []
for epoch in range(8):
    model.train()
    total = 0
    for images, masks in loader:
        loss = loss_function(model(images), masks)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total += loss.item()
    losses.append(total / len(loader))
print("loss fell:", losses[-1] < losses[0] / 2)
```

Output:

```text
loss fell: True
```

It's the same loop as always. Only the data, the model and the loss are new.

### Test it on new panicles

```python continue
model.eval()
test_set = make_set(20, seed=2)
with torch.no_grad():
    guesses = [torch.sigmoid(model(image.unsqueeze(0)))[0] > 0.5 for image, _ in test_set]
scores = [dice(guess, mask) for guess, (_, mask) in zip(guesses, test_set)]
print("mean Dice above 0.8:", sum(scores) / len(scores) > 0.8)
```

Output:

```text
mean Dice above 0.8: True
```

### From mask to measurement

```python continue
def damaged_share(damage_mask, panicle_mask):
    """Return the damaged percentage of the panicle."""
    return (damage_mask.sum() / panicle_mask.sum() * 100).item()


panicle = torch.zeros(64, 64, dtype=torch.uint8).numpy()
cv2.ellipse(panicle, (32, 32), (14, 26), 0, 0, 360, 1, -1)
panicle = torch.from_numpy(panicle)
errors = [
    abs(damaged_share(guess, panicle) - damaged_share(mask, panicle)) for guess, (_, mask) in zip(guesses, test_set)
]
print("mean error below 5 points:", sum(errors) / len(errors) < 5)
```

Output:

```text
mean error below 5 points: True
```

This is the number your research needs. For real photos, the network must find the **panicle** as well: use two outputs (panicle and damage), or a second network.

### Do the skip connections matter?

```python continue
class NoNotes(UNet):
    """The same network without its skip connections."""

    def forward(self, x):
        details = self.down1(x)
        shapes = self.down2(self.pool(details))
        meaning = self.bottom(self.pool(shapes))
        x = self.up2(torch.cat([self.grow2(meaning), torch.zeros_like(shapes)], dim=1))
        return self.final(self.up1(torch.cat([self.grow1(x), torch.zeros_like(details)], dim=1)))


print(NoNotes()(torch.zeros(1, 3, 64, 64)).shape)
```

Output:

```text
torch.Size([1, 1, 64, 64])
```

Train it in the same way, and compare the borders of the masks. (That's exercise 4.)

### Save it

```python continue
torch.save(model.state_dict(), "unet.pt")
again = UNet()
again.load_state_dict(torch.load("unet.pt", weights_only=True))
again.eval()
with torch.no_grad():
    print(torch.allclose(again(image.unsqueeze(0)), model(image.unsqueeze(0)), atol=1e-5))
```

Output:

```text
True
```

## Plan a real project

1. **Define damage.** Write rules with example photos. What about shadows, or unripe grain?
2. **Photograph** with the same distance and background, a scale and a label. Include different varieties, times of day and levels of damage, **and healthy panicles**.
3. **Start small:** 30 photos, from start to finish. You'll change your plan.
4. **Draw masks** with [CVAT](https://www.cvat.ai/) or [Label Studio](https://labelstud.io/). Expect several minutes for each photo.
5. **Two people** draw the same 20 masks. Their Dice is a realistic ceiling for your model.
6. **Split by plot or field** (Lesson 2).
7. **Baseline:** colour thresholds with OpenCV (Stage 11). Report it too.
8. **Train** a U-Net with a pretrained encoder, augmentation and 256 or 512 pixel images, on Colab's GPU.
9. **Check the number that matters:** compare the predicted percentage with a careful hand measurement, such as weighing grain. Report the bias.
10. **Test on something new:** another field, season or phone.

A model that works on sorghum photos from one phone in one field is a good start. Say honestly where it hasn't been tested.

> **Coming from R?** You can run this through `reticulate`, or analyse the resulting table of percentages in R.

## Common mistakes

- Judging by pixel accuracy.
- Masks saved as JPEG, which blurs 0 and 255. Use PNG.
- Resizing a mask with smooth interpolation. Use nearest neighbour.
- Image and mask augmented differently.
- Photos of one panicle in both training and test.

## Practical applications

Bird damage, leaf disease, weed cover, root images and drone maps.

## Exercises

**Level 1**

1. What do the skip connections carry?
2. Why is pixel accuracy misleading here?

**Level 2**

3. Calculate the mean IoU of the test set, as well as Dice.
4. Train `NoNotes` in the same way. How do its Dice and its masks differ?

## Challenge

5. Give the network two output channels: panicle and damage. Change `make_panicle` to return both masks, train it, and calculate the percentage of damage using only predicted masks.

## Summary

U-Net shrinks to understand, grows to draw, and uses skip connections to keep the details. Judge it with Dice, and then by the number you really need.

## Further reading

- [Ronneberger et al. (2015): U-Net](https://arxiv.org/abs/1505.04597)
- [segmentation-models-pytorch](https://smp.readthedocs.io/)

[← Previous](11-object-detection.md) | [Stage overview](../README.md) | [Next: Stage 14 assessment →](../assessment.md)
