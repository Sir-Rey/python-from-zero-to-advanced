# Lesson 10: Augmentation and transfer learning

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/10-transfer-learning.ipynb)

## Learning objectives

- Create useful variations of your photos.
- Reuse a network trained on millions of images.
- Choose a strategy for a small dataset.

## Introduction

You have 300 field photos. Good networks are trained on a million. Two tricks close most of the gap.

## The idea in plain English

- **Augmentation:** show the student the same plant from the left, from the right, in shade and in sun.
- **Transfer learning:** hire someone who already knows how to see, and teach them only your crop.

## Why it matters

Almost every student project in computer vision depends on these two.

## Augmentation

### Flip

```python
import torch

image = torch.tensor([[[1, 2], [3, 4]]])
print(image.flip(-1).tolist(), image.flip(-2).tolist())
```

Output:

```text
[[[2, 1], [4, 3]]] [[[3, 4], [1, 2]]]
```

`-1` is the width (left to right), and `-2` the height.

### A random recipe

```python
import torch
from torchvision.transforms import v2

torch.manual_seed(0)
augment = v2.Compose(
    [
        v2.RandomHorizontalFlip(),
        v2.RandomRotation(15),
        v2.RandomResizedCrop(64, scale=(0.7, 1.0), antialias=True),
        v2.ColorJitter(brightness=0.3, contrast=0.3),
    ]
)
photo = torch.rand(3, 100, 100)
first, second = augment(photo), augment(photo)
print(first.shape, torch.equal(first, second))
```

Output:

```text
torch.Size([3, 64, 64]) False
```

Each time, the photo looks a little different. `v2` is the current version of torchvision's transforms.

### Image and mask together

```python
import torch
from torchvision import tv_tensors
from torchvision.transforms import v2

pixels = torch.zeros(3, 8, 8)
pixels[:, :, :2] = 1
mask = torch.zeros(1, 8, 8)
mask[:, :, :2] = 1
new_image, new_mask = v2.RandomHorizontalFlip(p=1)(tv_tensors.Image(pixels), tv_tensors.Mask(mask))
print(new_image[0, 0].tolist() == new_mask[0, 0].tolist(), new_mask[0, 0, -2:].tolist())
```

Output:

```text
True [1.0, 1.0]
```

For segmentation, the photo and its mask must be changed in **exactly** the same way. Marking them as `Image` and `Mask` takes care of that. Colour changes are applied only to the photo.

### Is it realistic?

| Change | Good idea? |
|---|---|
| Flip left to right | Yes, for most plants |
| Flip upside down | For leaves on a table, yes. For standing panicles, no |
| Small changes in brightness | Yes |
| Large changes in colour | Not if colour is your clue, as with rust |
| Crop | Yes, if the damage stays visible |

**Augment only the training set**, and look at 20 results before you train.

## Transfer learning

### Take a trained network

This downloads weights learnt from over a million photos (about 45 MB):

```python download
from torchvision import models

weights = models.ResNet18_Weights.DEFAULT
model = models.resnet18(weights=weights)
print(len(weights.meta["categories"]), "classes known")
```

You should see `1000 classes known`.

### Replace the last layer

```python
import torch
from torch import nn
from torchvision import models

model = models.resnet18(weights=None)
print(model.fc)
model.fc = nn.Linear(model.fc.in_features, 2)
print(model(torch.zeros(2, 3, 64, 64)).shape)
```

Output:

```text
Linear(in_features=512, out_features=1000, bias=True)
torch.Size([2, 2])
```

The network now answers **your** question, with two classes. (For this demonstration we use `weights=None`, which skips the download. In real work, use the trained weights.)

### Freeze the rest

```python continue
for parameter in model.parameters():
    parameter.requires_grad = False
for parameter in model.fc.parameters():
    parameter.requires_grad = True
trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
total = sum(p.numel() for p in model.parameters())
print(f"{trainable:,} of {total:,}")
```

Output:

```text
1,026 of 11,177,538
```

We train only about a thousand weights, which is possible even with 100 photos.

### Then fine-tune gently

```python continue
for parameter in model.layer4.parameters():
    parameter.requires_grad = True
optimizer = torch.optim.Adam(
    [{"params": model.layer4.parameters(), "lr": 1e-5}, {"params": model.fc.parameters(), "lr": 1e-3}]
)
print([group["lr"] for group in optimizer.param_groups])
```

Output:

```text
[1e-05, 0.001]
```

Unfreeze the last block, with a learning rate 100 times smaller, so that it keeps what it knows.

### Prepare photos the same way

```python
import torch
from torchvision.transforms import v2

prepare = v2.Compose(
    [
        v2.Resize((224, 224), antialias=True),
        v2.ToDtype(torch.float32, scale=True),
        v2.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ]
)
photo = torch.randint(0, 256, (3, 480, 640), dtype=torch.uint8)
print(prepare(photo).shape, prepare(photo).dtype)
```

Output:

```text
torch.Size([3, 224, 224]) torch.float32
```

The network learnt with these exact means and standard deviations, so your photos need the same. `weights.transforms()` gives you the right recipe.

## Use it as a feature extractor

```python
import torch
from torch import nn
from torchvision import models

network = models.resnet18(weights=None)
network.fc = nn.Identity()
network.eval()
with torch.no_grad():
    features = network(torch.zeros(5, 3, 64, 64))
print(features.shape)
```

Output:

```text
torch.Size([5, 512])
```

Each photo becomes 512 numbers. Give those to logistic regression from scikit-learn. With trained weights, this is often the best method for 50 to 300 photos, and it takes minutes.

## Which strategy?

| Photos per class | Try |
|---|---|
| Under 50 | Your own features (Lesson 5), or ResNet features with logistic regression |
| 50 to 500 | A frozen network with a new last layer, plus augmentation |
| 500 and more | Fine-tune the last blocks, or everything |

Transfer learning works for U-Net too. The `segmentation-models-pytorch` package offers U-Nets whose first half is already trained.

> **Coming from R?** `torchvision` exists for R as well.

## Common mistakes

- Augmenting before splitting.
- Normalising differently in training and in use.
- A normal learning rate for trained layers, which destroys what they know.
- Counting 10 augmented copies as 10 photos. Your n is the number of real ones.

## Practical applications

A disease classifier from a few hundred phone photos.

## Exercises

**Level 1**

1. Why freeze the early layers?
2. Should validation photos be augmented?

**Level 2**

3. Write an augmentation recipe for top-down photos of leaves on white paper. Explain each choice.
4. Replace the last layer of `models.mobilenet_v3_small` for 3 classes. (It's `model.classifier[-1]`.)

## Challenge

5. In Colab, extract ResNet features from 40 of your own photos of two kinds of leaf. Classify them with logistic regression and grouped cross-validation. Compare with your features from Lesson 5.

## Summary

Augment realistically, and only the training set. Start from a trained network, replace the last layer, then fine-tune gently.

## Further reading

- [PyTorch: Transfer learning tutorial](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html)

[← Previous](09-cnns.md) | [Stage overview](../README.md) | [Next: Object detection →](11-object-detection.md)
