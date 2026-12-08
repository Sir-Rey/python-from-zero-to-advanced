# Lesson 6: Neural networks from scratch

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/06-neural-networks.ipynb)

## Learning objectives

- Explain what a neuron does.
- Describe loss, gradient and learning rate.
- Train a tiny network with NumPy.

## Introduction

Neural networks sound mysterious. In this lesson you'll build one in plain NumPy, and see that each part is simple.

## The idea in plain English

A **neuron** is a small voter. It multiplies each input by how much it cares about it (a **weight**), adds them up with its own tendency (a **bias**), and gives an answer. A **network** is layers of such voters, each listening to the one before.

**Learning** is like walking down a foggy hill. You can't see the valley, but you can feel which way is down. Take a small step, feel again, repeat.

## Why it matters

The same recipe, with millions of weights, trains U-Net and even large language models.

## One neuron

```python
import numpy as np


def neuron(inputs, weights, bias):
    return np.dot(inputs, weights) + bias


# brown area (%), days without rain
print(neuron([30, 5], weights=[0.1, 0.2], bias=-2))
print(neuron([2, 1], weights=[0.1, 0.2], bias=-2).round(1))
```

Output:

```text
2.0
-1.6
```

A positive result leans towards "damaged", and a negative one towards "healthy".

### Turn it into a probability

```python
import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


print(sigmoid(np.array([-5, 0, 2, 5])).round(2))
```

Output:

```text
[0.01 0.5  0.88 0.99]
```

The **sigmoid** squeezes any number into 0 to 1.

## How wrong are we?

```python
import numpy as np


def loss(predicted, truth):
    return ((predicted - truth) ** 2).mean()


truth = np.array([1.0, 0.0])
print(loss(np.array([0.9, 0.1]), truth).round(3), loss(np.array([0.2, 0.8]), truth).round(3))
```

Output:

```text
0.01 0.64
```

The **loss** is a single number for "how wrong". Training means making it small.

## Walk downhill

Let's find the weight `w` in y = w x, from data made with w = 3:

```python
import numpy as np

x = np.array([1.0, 2.0, 3.0])
y = 3 * x
w = 0.0
for step in range(5):
    error = w * x - y
    gradient = (2 * error * x).mean()
    w -= 0.05 * gradient
    print(f"step {step}: loss {(error**2).mean():6.2f}, w = {w:.2f}")
```

Output:

```text
step 0: loss  42.00, w = 1.40
step 1: loss  11.95, w = 2.15
step 2: loss   3.40, w = 2.54
step 3: loss   0.97, w = 2.76
step 4: loss   0.27, w = 2.87
```

The **gradient** says how the loss changes when `w` grows. We move the opposite way, by a small amount: the **learning rate**, here 0.05. This is **gradient descent**.

### The learning rate matters

```python
import numpy as np

x = np.array([1.0, 2.0, 3.0])
y = 3 * x


def train(rate, steps=20):
    w = 0.0
    for _ in range(steps):
        w -= rate * (2 * (w * x - y) * x).mean()
    return w


for rate in [0.001, 0.05, 0.3]:
    result = train(rate)
    print(rate, round(result, 2) if abs(result) < 100 else "exploded")
```

Output:

```text
0.001 0.51
0.05 3.0
0.3 exploded
```

Too small is slow. Too large jumps over the valley, further each time.

## Why layers?

Some patterns can't be split by one straight line. In this famous example, called XOR, the answer is 1 if exactly **one** input is 1:

```python
import numpy as np
from sklearn.linear_model import LogisticRegression

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 1, 1, 0])
print(LogisticRegression().fit(X, y).score(X, y))
```

Output:

```text
0.5
```

A single neuron does no better than a coin.

## A network with a hidden layer

```python continue
def relu(x):
    return np.maximum(0, x)


hidden_weights = np.array([[1.0, 1.0], [1.0, 1.0]])
hidden_bias = np.array([0.0, -1.0])
output_weights = np.array([1.0, -2.0])

hidden = relu(X @ hidden_weights + hidden_bias)
print(hidden.tolist())
print((hidden @ output_weights).tolist())
```

Output:

```text
[[0.0, 0.0], [1.0, 0.0], [1.0, 0.0], [2.0, 1.0]]
[0.0, 1.0, 1.0, 0.0]
```

Two hidden neurons solve it. `relu` replaces negative numbers with 0. Without such a bend between the layers, any number of layers would still make just one straight line. `@` is matrix multiplication: it runs all neurons at once.

### Let it learn the weights itself

```python continue
def sigmoid(x):
    return 1 / (1 + np.exp(-x))


rng = np.random.default_rng(3)
W1, b1 = rng.normal(size=(2, 8)), np.zeros(8)
W2, b2 = rng.normal(size=(8, 1)), np.zeros(1)
target = y.reshape(-1, 1)
losses = []
for step in range(3000):
    hidden = np.tanh(X @ W1 + b1)
    output = sigmoid(hidden @ W2 + b2)
    losses.append(((output - target) ** 2).mean())
    output_error = (output - target) * output * (1 - output)
    hidden_error = (output_error @ W2.T) * (1 - hidden**2)
    W2 -= 0.5 * hidden.T @ output_error
    b2 -= 0.5 * output_error.sum(axis=0)
    W1 -= 0.5 * X.T @ hidden_error
    b1 -= 0.5 * hidden_error.sum(axis=0)
print(losses[0] > 0.2, losses[-1] < 0.01)
print(output.round().ravel().tolist())
```

Output:

```text
True True
[0.0, 1.0, 1.0, 0.0]
```

**What happens in each step**

1. **Forward:** calculate the answer.
2. **Loss:** how wrong is it?
3. **Backward:** pass the blame back through the layers (**backpropagation**).
4. **Update:** move every weight a little.

The two error lines use calculus. Don't worry: from the next lesson on, PyTorch does them for you.

## Count the weights

```python
def parameters(sizes):
    """Return the number of weights and biases in a network."""
    return sum((inputs + 1) * outputs for inputs, outputs in zip(sizes, sizes[1:]))


print(parameters([2, 8, 1]))
print(f"{parameters([256 * 256 * 3, 100, 2]):,}")
```

Output:

```text
33
19,661,102
```

A small photo fed straight into 100 neurons already needs nearly 20 million weights. Lesson 9 shows a smarter way for images.

## Words you'll meet

| Word | Meaning |
|---|---|
| **Epoch** | One pass through all the training data |
| **Batch** | A small group of examples handled together |
| **Parameters** | The weights and biases |
| **Activation** | The bend between layers, such as ReLU |
| **Deep** | Many layers |

> **Coming from R?** `torch` and `keras3` exist for R as well.

## Common mistakes

- A learning rate that is far too large. The loss becomes `nan`.
- Inputs of very different sizes. Scale them first.
- Believing that a network "understands". It fits patterns.

## Practical applications

Understanding what training curves and settings mean when you train real models.

## Exercises

**Level 1**

1. What does the loss measure?
2. What happens if the learning rate is too large?

**Level 2**

3. Find `w` for data made with y = -2x, starting from w = 5.
4. Add a bias: learn both `w` and `b` for y = 3x + 1.

## Challenge

5. Change the target of the hidden-layer network to AND (1 only if both inputs are 1). Does it need a hidden layer? Test it with logistic regression.

## Summary

Neurons multiply, add and bend. Training repeats four steps: forward, loss, backward, update.

## Further reading

- [3Blue1Brown: Neural networks](https://www.3blue1brown.com/topics/neural-networks) (wonderful videos)

[← Previous](05-images-to-features.md) | [Stage overview](../README.md) | [Next: PyTorch: tensors and gradients →](07-pytorch-tensors.md)
