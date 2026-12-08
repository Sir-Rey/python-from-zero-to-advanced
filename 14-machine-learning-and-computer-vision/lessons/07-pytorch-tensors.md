# Lesson 7: PyTorch: tensors and gradients

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/07-pytorch-tensors.ipynb)

## Learning objectives

- Create and reshape tensors.
- Let PyTorch calculate gradients.
- Build a model from layers.

## Introduction

In the last lesson you worked out gradients by hand. **PyTorch** does it automatically, for networks of any size, and can use a graphics card.

## The idea in plain English

A **tensor** is a NumPy array with two superpowers: it can live on a fast graphics card (GPU), and it can remember how it was calculated. That memory lets PyTorch work backwards and find every gradient.

## Why it matters

Most computer vision research, including U-Net projects, uses PyTorch.

## Tensors

```python
import torch

heights = torch.tensor([142.0, 165.0, 158.0])
print(heights * 2)
print(heights.mean(), heights.shape)
```

Output:

```text
tensor([284., 330., 316.])
tensor(155.) torch.Size([3])
```

Almost everything from NumPy works. `.item()` turns a tensor with one value into a Python number.

### To and from NumPy

```python
import numpy as np
import torch

array = np.array([[1, 2], [3, 4]], dtype=np.float32)
tensor = torch.from_numpy(array)
print(tensor.dtype, tensor.numpy().sum())
```

Output:

```text
torch.float32 10.0
```

Networks expect `float32`. NumPy's default is `float64`, which is a common source of errors.

### The shape of images

```python
import numpy as np
import torch

photo = np.zeros((480, 640, 3), dtype=np.uint8)
tensor = torch.from_numpy(photo).permute(2, 0, 1).float() / 255
print(tensor.shape)
print(tensor.unsqueeze(0).shape)
```

Output:

```text
torch.Size([3, 480, 640])
torch.Size([1, 3, 480, 640])
```

NumPy and OpenCV use (height, width, colours). PyTorch wants **(batch, colours, height, width)**. `permute` changes the order, dividing by 255 scales the values to 0 to 1, and `unsqueeze(0)` adds the batch. Remember this one: you'll need it constantly.

### Shapes that don't fit

```python
import torch

try:
    torch.zeros(4, 3) @ torch.zeros(2, 5)
except RuntimeError as error:
    print("shapes" in str(error))
```

Output:

```text
True
```

When you get such an error, print the shapes.

## Automatic gradients

```python
import torch

w = torch.tensor(2.0, requires_grad=True)
loss = (w * 3 - 12) ** 2
loss.backward()
print(loss.item(), w.grad.item())
```

Output:

```text
36.0 -36.0
```

`requires_grad=True` means "keep track of this". `backward()` works out the gradient. It's negative, so the loss falls if `w` grows. (By hand: 2 x (6 - 12) x 3 = -36.)

### Learn a weight

```python
import torch

x = torch.tensor([1.0, 2.0, 3.0])
y = 3 * x
w = torch.tensor(0.0, requires_grad=True)
optimizer = torch.optim.SGD([w], lr=0.05)
for step in range(50):
    loss = ((w * x - y) ** 2).mean()
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
print(round(w.item(), 2))
```

Output:

```text
3.0
```

The **optimizer** moves the weights for you. These lines are the heart of all deep learning:

1. Calculate the loss.
2. `zero_grad()`: forget the old gradients.
3. `backward()`: work out the new ones.
4. `step()`: move the weights.

### Why zero_grad?

```python
import torch

w = torch.tensor(1.0, requires_grad=True)
for _ in range(2):
    (w * 5).backward()
    print(w.grad.item())
```

Output:

```text
5.0
10.0
```

Gradients add up until you clear them.

## Layers and models

```python
import torch
from torch import nn

layer = nn.Linear(in_features=4, out_features=2)
print(layer(torch.zeros(10, 4)).shape)
print(sum(p.numel() for p in layer.parameters()))
```

Output:

```text
torch.Size([10, 2])
10
```

10 examples with 4 features go in, and 2 numbers each come out. There are 4 x 2 weights and 2 biases.

### A model is a class

```python
import torch
from torch import nn


class SmallNet(nn.Module):
    """A network with one hidden layer."""

    def __init__(self, inputs, hidden, outputs):
        super().__init__()
        self.layers = nn.Sequential(nn.Linear(inputs, hidden), nn.ReLU(), nn.Linear(hidden, outputs))

    def forward(self, x):
        return self.layers(x)


model = SmallNet(2, 8, 1)
print(model(torch.zeros(5, 2)).shape)
print(sum(p.numel() for p in model.parameters()), "parameters")
```

Output:

```text
torch.Size([5, 1])
33 parameters
```

Here's your Stage 07 knowledge at work: inheritance, `super().__init__()` and methods. You write `forward`, and call the model like a function.

### Solve XOR again

```python continue
torch.manual_seed(0)
X = torch.tensor([[0.0, 0], [0, 1], [1, 0], [1, 1]])
y = torch.tensor([[0.0], [1], [1], [0]])
model = nn.Sequential(nn.Linear(2, 16), nn.Tanh(), nn.Linear(16, 1))
optimizer = torch.optim.Adam(model.parameters(), lr=0.05)
loss_function = nn.BCEWithLogitsLoss()
for step in range(500):
    loss = loss_function(model(X), y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
print((torch.sigmoid(model(X)) > 0.5).int().flatten().tolist())
```

Output:

```text
[0, 1, 1, 0]
```

**Adam** is an optimizer that adapts its steps, and a good first choice. `BCEWithLogitsLoss` is the loss for yes-or-no questions. It includes the sigmoid, so the model ends without one. Raw outputs like these are called **logits**.

## Use the graphics card

```python
import torch

device = "cuda" if torch.cuda.is_available() else "cpu"
data = torch.ones(3).to(device)
print(data.sum().item(), data.device.type == device)
```

Output:

```text
3.0 True
```

Move both the model and the data with `.to(device)`. This code works with or without a GPU. (On recent Macs, the device is called `"mps"`.)

### Switch off tracking when you only predict

```python
import torch
from torch import nn

model = nn.Linear(2, 1)
with torch.no_grad():
    output = model(torch.ones(1, 2))
print(output.requires_grad)
```

Output:

```text
False
```

It saves memory and time.

## Which loss?

| Task | Last layer | Loss |
|---|---|---|
| Yes or no | 1 output | `BCEWithLogitsLoss` |
| One of several classes | 1 output per class | `CrossEntropyLoss` |
| A number | 1 output | `MSELoss` |
| Segmentation | 1 output per pixel | `BCEWithLogitsLoss`, Dice, or both |

> **Coming from R?** The `torch` package for R has nearly the same functions.

## Common mistakes

- Forgetting `zero_grad()`.
- A sigmoid in the model **and** `BCEWithLogitsLoss`.
- The model on the GPU and the data on the CPU.
- Images in (height, width, colours) order.

## Practical applications

Every PyTorch model you'll ever meet is made of these parts.

## Exercises

**Level 1**

1. In what order does PyTorch expect the dimensions of a batch of images?
2. What does `backward()` do?

**Level 2**

3. Learn both `w` and `b` for y = 3x + 1 with an optimizer.
4. Build a network with 4 inputs, two hidden layers of 16 and 3 outputs. How many parameters does it have?

## Challenge

5. Train a small network on the iris data with `CrossEntropyLoss`. Split the data and scale it first. Can you match scikit-learn?

## Summary

Tensors are arrays that remember. The core is: loss, `zero_grad`, `backward`, `step`.

## Further reading

- [PyTorch: Learn the basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)

[← Previous](06-neural-networks.md) | [Stage overview](../README.md) | [Next: Datasets and the training loop →](08-training-loop.md)
