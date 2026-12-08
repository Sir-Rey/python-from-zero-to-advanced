# Lesson 8: Datasets and the training loop

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/08-training-loop.ipynb)

## Learning objectives

- Write a `Dataset` and use a `DataLoader`.
- Write a complete training loop with validation.
- Save the best model.

## Introduction

You have 2,000 photos. They don't all fit in memory, and you need to mix them, batch them, train, validate and keep the best version. PyTorch has a standard pattern for this. Learn it once, and use it everywhere.

## The idea in plain English

The **Dataset** is a librarian who can fetch item number 17. The **DataLoader** is an assistant who shuffles the list and brings items in boxes of 16. The **training loop** is you, studying one box after another.

## Why it matters

This loop stays the same for tables, images and U-Net. Only the dataset and the model change.

## A Dataset

```python
import torch
from torch.utils.data import DataLoader, Dataset


class PointsDataset(Dataset):
    """Points, labelled 1 if they lie inside a circle."""

    def __init__(self, count, seed):
        generator = torch.Generator().manual_seed(seed)
        self.points = torch.rand(count, 2, generator=generator) * 2 - 1
        self.labels = (self.points.norm(dim=1) < 0.7).float()

    def __len__(self):
        return len(self.points)

    def __getitem__(self, index):
        return self.points[index], self.labels[index]


training = PointsDataset(400, seed=1)
validation = PointsDataset(100, seed=2)
point, label = training[0]
print(len(training), point.shape, label.shape)
```

Output:

```text
400 torch.Size([2]) torch.Size([])
```

A dataset needs only two special methods: `__len__` and `__getitem__`, from Stage 07.

### A DataLoader

```python continue
train_loader = DataLoader(training, batch_size=32, shuffle=True)
validation_loader = DataLoader(validation, batch_size=32)
points, labels = next(iter(train_loader))
print(points.shape, labels.shape, len(train_loader))
```

Output:

```text
torch.Size([32, 2]) torch.Size([32]) 13
```

400 points in batches of 32 make 13 batches. Shuffle the training data, but not the validation data.

## The training loop

```python continue
from torch import nn


def train_one_epoch(model, loader, loss_function, optimizer, device="cpu"):
    """Train on every batch once, and return the mean loss."""
    model.train()
    total = 0
    for inputs, targets in loader:
        inputs, targets = inputs.to(device), targets.to(device)
        loss = loss_function(model(inputs).squeeze(1), targets)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total += loss.item() * len(inputs)
    return total / len(loader.dataset)


@torch.no_grad()
def evaluate(model, loader, loss_function, device="cpu"):
    """Return the mean loss and the accuracy."""
    model.eval()
    total = correct = 0
    for inputs, targets in loader:
        inputs, targets = inputs.to(device), targets.to(device)
        outputs = model(inputs).squeeze(1)
        total += loss_function(outputs, targets).item() * len(inputs)
        correct += ((outputs > 0) == (targets > 0.5)).sum().item()
    return total / len(loader.dataset), correct / len(loader.dataset)


print("ready")
```

Output:

```text
ready
```

**The important parts**

- `model.train()` and `model.eval()` switch between two modes. Some layers behave differently in each.
- `.squeeze(1)` changes the shape from (32, 1) to (32,), to match the targets.
- A logit above 0 means a probability above 0.5.
- Evaluation never changes the weights.

### Run it

```python continue
torch.manual_seed(0)
model = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))
loss_function = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

best_loss = float("inf")
history = []
for epoch in range(25):
    train_loss = train_one_epoch(model, train_loader, loss_function, optimizer)
    validation_loss, accuracy = evaluate(model, validation_loader, loss_function)
    history.append((train_loss, validation_loss))
    if validation_loss < best_loss:
        best_loss = validation_loss
        torch.save(model.state_dict(), "best.pt")
print(history[-1][0] < history[0][0], accuracy > 0.85)
```

Output:

```text
True True
```

We keep the version with the lowest **validation** loss, not simply the last one.

### Load the best version

```python continue
fresh = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))
fresh.load_state_dict(torch.load("best.pt", weights_only=True))
loss, _ = evaluate(fresh, validation_loader, loss_function)
print(abs(loss - best_loss) < 1e-5)
```

Output:

```text
True
```

`state_dict` holds the weights. You need the same model code to load them. `weights_only=True` is the safe way to open such a file.

### Draw the curves

```python continue
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([train for train, _ in history], label="training")
ax.plot([validation for _, validation in history], label="validation")
ax.set(xlabel="Epoch", ylabel="Loss")
ax.legend()
plt.show()
```

| What you see | Meaning |
|---|---|
| Both fall together | Good: keep going |
| Training falls, validation rises | Overfitting: stop, or get more data |
| Neither falls | The learning rate is wrong, or there's a bug |
| It jumps wildly | Lower the learning rate |

## More examples

### Stop early

```python
class EarlyStopping:
    """Say when validation has stopped improving."""

    def __init__(self, patience):
        self.patience = patience
        self.best = float("inf")
        self.waited = 0

    def should_stop(self, loss):
        if loss < self.best:
            self.best = loss
            self.waited = 0
        else:
            self.waited += 1
        return self.waited >= self.patience


stopper = EarlyStopping(patience=2)
print([stopper.should_stop(loss) for loss in [0.9, 0.5, 0.6, 0.4, 0.5, 0.45]])
```

Output:

```text
[False, False, False, False, False, True]
```

### A dataset of image files

```python
import tempfile
from pathlib import Path

import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset


class LeafPhotos(Dataset):
    """Photos in folders named after their class."""

    def __init__(self, folder, size=64):
        self.paths = sorted(Path(folder).glob("*/*.png"))
        self.classes = sorted({path.parent.name for path in self.paths})
        self.size = size

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, index):
        path = self.paths[index]
        with Image.open(path) as photo:
            pixels = np.array(photo.convert("RGB").resize((self.size, self.size)))
        return torch.from_numpy(pixels).permute(2, 0, 1).float() / 255, self.classes.index(path.parent.name)


with tempfile.TemporaryDirectory() as folder:
    for name, colour in {"damaged": "brown", "healthy": "green"}.items():
        Path(folder, name).mkdir()
        Image.new("RGB", (200, 150), colour).save(Path(folder, name, "1.png"))
    photos = LeafPhotos(folder)
    image, label = photos[1]
    print(len(photos), photos.classes, image.shape, label)
```

Output:

```text
2 ['damaged', 'healthy'] torch.Size([3, 64, 64]) 1
```

Only the file **names** are kept in memory. Each photo is opened when it's needed.

### First test: can it memorise one batch?

```python
import torch
from torch import nn

torch.manual_seed(0)
inputs, targets = torch.randn(8, 10), torch.tensor([0.0, 1, 0, 1, 1, 0, 1, 0])
model = nn.Sequential(nn.Linear(10, 64), nn.ReLU(), nn.Linear(64, 1))
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
for _ in range(200):
    loss = nn.functional.binary_cross_entropy_with_logits(model(inputs).squeeze(1), targets)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
print(loss.item() < 0.05)
```

Output:

```text
True
```

A healthy network can learn 8 random examples by heart. If yours can't, there's a bug. Do this before any long training run.

> **Coming from R?** The `luz` package for R wraps this loop. In Python, PyTorch Lightning does.

## Common mistakes

- Forgetting `model.eval()` before you evaluate.
- Outputs of shape (32, 1) with targets of shape (32,). Print both.
- Judging by the training loss.
- Losing a Colab model. Save it to Google Drive.

## Practical applications

Lessons 9 to 12 all use this loop.

## Exercises

**Level 1**

1. Which two methods must a Dataset have?
2. Training loss falls while validation loss rises. What is happening?

**Level 2**

3. Train with batch sizes of 8 and 200. Compare the speed and the curves.
4. Add `EarlyStopping` to the loop.

## Challenge

5. Write a Dataset for the farm survey, and train a network to predict severe damage. Split by district. Does it beat logistic regression from Lesson 4?

## Summary

Dataset, DataLoader, train, evaluate, keep the best. Test that the model can memorise one batch first.

## Further reading

- [PyTorch: Datasets and DataLoaders](https://docs.pytorch.org/tutorials/beginner/basics/data_tutorial.html)

[← Previous](07-pytorch-tensors.md) | [Stage overview](../README.md) | [Next: Image classification with CNNs →](09-cnns.md)
