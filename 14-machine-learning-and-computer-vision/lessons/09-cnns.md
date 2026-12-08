# Lesson 9: Image classification with CNNs

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/09-cnns.ipynb)

## Learning objectives

- Explain what a convolution does.
- Build a small CNN.
- Train it to recognise damaged leaves.

## Introduction

Connecting every pixel to every neuron needs far too many weights, and a spot in the corner looks like something new each time. **Convolutional neural networks** (CNNs) solve both problems.

## The idea in plain English

Slide a small magnifying glass over the photo and ask the same question everywhere: "is there an edge here?" That's a **convolution**. The first layers find edges and colours, the next ones combine them into spots and textures, and later ones into whole objects.

Because the same question is asked everywhere, a spot is recognised wherever it is.

## Why it matters

CNNs changed computer vision, and U-Net is built from them.

## A filter by hand

```python
import numpy as np
from scipy.ndimage import correlate

image = np.array([[0, 0, 9, 9], [0, 0, 9, 9], [0, 0, 9, 9]])
edge_filter = np.array([[-1, 0, 1]])
print(correlate(image, edge_filter, mode="nearest"))
```

Output:

```text
[[0 9 9 0]
 [0 9 9 0]
 [0 9 9 0]]
```

The filter subtracts the left neighbour from the right one. The result is large exactly where dark meets bright. A CNN **learns** the numbers in its filters.

## In PyTorch

```python
import torch
from torch import nn

convolution = nn.Conv2d(in_channels=3, out_channels=8, kernel_size=3, padding=1)
photos = torch.zeros(16, 3, 64, 64)
print(convolution(photos).shape)
print(sum(p.numel() for p in convolution.parameters()))
```

Output:

```text
torch.Size([16, 8, 64, 64])
224
```

8 filters, each 3 by 3 pixels over 3 colours, give 8 new "images" called **channels** or feature maps. That's only 224 weights, for a photo of **any** size. `padding=1` keeps the width and height.

### Make it smaller

```python
import torch
from torch import nn

tiny = torch.tensor([[[[1.0, 2, 5, 0], [3, 4, 1, 1], [0, 0, 7, 8], [0, 1, 9, 6]]]])
print(nn.MaxPool2d(2)(tiny))
```

Output:

```text
tensor([[[[4., 5.],
          [1., 9.]]]])
```

**Max pooling** keeps the strongest value in each 2 by 2 square. The image gets smaller, and later filters see a larger area.

## A small CNN

```python
import torch
from torch import nn


def block(inputs, outputs):
    """Convolution, normalisation, ReLU and pooling."""
    return nn.Sequential(
        nn.Conv2d(inputs, outputs, 3, padding=1), nn.BatchNorm2d(outputs), nn.ReLU(), nn.MaxPool2d(2)
    )


class LeafNet(nn.Module):
    """Classify small leaf images."""

    def __init__(self, classes=2):
        super().__init__()
        self.features = nn.Sequential(block(3, 8), block(8, 16), block(16, 32))
        self.classifier = nn.Sequential(nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(32, classes))

    def forward(self, x):
        return self.classifier(self.features(x))


model = LeafNet()
x = torch.zeros(4, 3, 32, 32)
print(model.features(x).shape, model(x).shape)
print(sum(p.numel() for p in model.parameters()), "parameters")
```

Output:

```text
torch.Size([4, 32, 4, 4]) torch.Size([4, 2])
6210 parameters
```

**Follow the shapes:** 32 by 32 becomes 16, then 8, then 4, while the channels grow from 3 to 32. `AdaptiveAvgPool2d(1)` averages each channel, so the network accepts any image size. **Batch normalisation** keeps the numbers in a good range, which speeds up training.

## Train it

### Make the images

```python continue
import cv2
import numpy as np


def make_leaf(damaged, rng, size=32):
    """Return a small leaf image as a tensor."""
    image = np.full((size, size, 3), (50, 140, 50), dtype=np.float32)
    if damaged:
        for _ in range(int(rng.integers(1, 4))):
            centre = tuple(int(value) for value in rng.integers(5, size - 5, 2))
            cv2.circle(image, centre, int(rng.integers(2, 5)), (130, 85, 40), -1)
    image = image * rng.uniform(0.7, 1.3) + rng.normal(0, 12, image.shape)
    return torch.from_numpy(np.clip(image, 0, 255) / 255).permute(2, 0, 1).float()


def make_set(count, seed):
    rng = np.random.default_rng(seed)
    labels = torch.tensor([0, 1] * (count // 2))
    return torch.stack([make_leaf(label, rng) for label in labels.tolist()]), labels


train_images, train_labels = make_set(300, seed=1)
test_images, test_labels = make_set(100, seed=2)
print(train_images.shape)
```

Output:

```text
torch.Size([300, 3, 32, 32])
```

### The loop

```python continue
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(0)
loader = DataLoader(TensorDataset(train_images, train_labels), batch_size=30, shuffle=True)
model = LeafNet()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_function = nn.CrossEntropyLoss()
for epoch in range(12):
    model.train()
    for images, labels in loader:
        loss = loss_function(model(images), labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

model.eval()
with torch.no_grad():
    guesses = model(test_images).argmax(dim=1)
accuracy = (guesses == test_labels).float().mean().item()
print("better than 85%:", accuracy > 0.85)
```

Output:

```text
better than 85%: True
```

`CrossEntropyLoss` takes one logit per class, and the class **numbers** as targets. `argmax` picks the highest.

### How sure is it?

```python continue
with torch.no_grad():
    chances = torch.softmax(model(test_images[:2]), dim=1)
print(chances.shape, chances.sum(dim=1).round().tolist())
```

Output:

```text
torch.Size([2, 2]) [1.0, 1.0]
```

**Softmax** turns logits into numbers that add up to 1. Don't read them as true certainty. Networks are often confident **and** wrong, above all on photos unlike the training set.

### Look at the mistakes

```python continue
wrong = (guesses != test_labels).nonzero().flatten().tolist()
missed = sum(test_labels[i].item() == 1 for i in wrong)
print(len(wrong) < 15, missed <= len(wrong))
```

Output:

```text
True True
```

Show them with `plt.imshow(test_images[i].permute(1, 2, 0))`. They're probably leaves with one small spot.

## Where does it look?

A simple check is to cover part of the image and see whether the answer changes:

```python continue
index = int((test_labels == 1).nonzero()[0])
image = test_images[index : index + 1]
drops = []
with torch.no_grad():
    original = torch.softmax(model(image), 1)[0, 1]
    for row in range(0, 32, 8):
        for column in range(0, 32, 8):
            covered = image.clone()
            covered[:, :, row : row + 8, column : column + 8] = image.mean(dim=(2, 3), keepdim=True)
            drops.append((original - torch.softmax(model(covered), 1)[0, 1]).item())
print(len(drops), "squares tested")
```

Output:

```text
16 squares tested
```

The square with the biggest drop is the one the model relied on. If that's the **background**, your model has learnt the wrong thing. This is called **occlusion**.

> **Coming from R?** `keras3` for R builds the same networks.

## Common mistakes

- Training on photos of one class taken in one place.
- Different preprocessing in training and in use.
- A huge network for 200 photos. See the next lesson.

## Practical applications

Healthy or diseased, variety recognition, and checking whether a photo shows a panicle at all.

## Exercises

**Level 1**

1. Why does a convolution need so few weights?
2. A 64 by 64 image goes through three poolings of 2. What size is left?

**Level 2**

3. Remove one block from `LeafNet`. Does the accuracy change?
4. Test the trained model on much darker images (multiply by 0.4). What happens, and why?

## Challenge

5. Make three classes: healthy, round spots and long streaks. Train the network, and print a confusion matrix.

## Summary

Convolutions ask the same question everywhere, and pooling shrinks the image. Check where your model looks.

## Further reading

- [CNN Explainer](https://poloclub.github.io/cnn-explainer/) (interactive)

[← Previous](08-training-loop.md) | [Stage overview](../README.md) | [Next: Augmentation and transfer learning →](10-transfer-learning.md)
