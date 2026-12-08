# Stage 14 assessment

Work in a [new Colab notebook](https://colab.research.google.com/#create=true), or in VS Code.

## Review questions

1. Why isn't 95% accuracy always good?
2. You have 8 photos of each of 50 plants. How do you split them?
3. What are the four steps inside a training loop?
4. Why does a CNN need fewer weights than a fully connected network?
5. What does each side of the U in U-Net do?
6. Which would you try first with 60 photos: U-Net from scratch, or colour thresholds? Why?

## Debugging

This training step has four mistakes. Find them.

```python exercise
model = nn.Sequential(nn.Conv2d(3, 8, 3, padding=1), nn.ReLU(), nn.Conv2d(8, 1, 1), nn.Sigmoid())
images = torch.rand(4, 64, 64, 3)
masks = torch.ones(4, 1, 64, 64)
for step in range(10):
    loss = nn.BCEWithLogitsLoss()(model(images), masks)
    loss.backward()
```

## Mini-project: an honest experiment

**Problem.** A classmate claims: "My model detects damaged leaves with 99% accuracy." They took 10 photos of each of 12 leaves, and split the photos at random. Show what the model can really do.

Use this data. Every leaf has its own colour, and damage changes the photos only slightly:

```python exercise
import numpy as np


def make_photos(seed=0):
    """Return features, labels and leaf numbers for 120 photos."""
    rng = np.random.default_rng(seed)
    leaf = np.repeat(np.arange(12), 10)
    damaged = np.array([0, 1] * 6)[leaf]
    look = rng.normal(0, 1, (12, 6))[leaf]
    signal = np.c_[damaged * 0.5, np.zeros((120, 5))]
    return look + signal + rng.normal(0, 0.1, (120, 6)), damaged, leaf
```

**Requirements**

1. `random_score(X, y)` returns the mean accuracy of a random forest (`random_state=0`) with 5 shuffled folds.
2. `grouped_score(X, y, leaf)` does the same with 6 folds that keep each leaf together.
3. `baseline(y)` returns the accuracy of always guessing the most common class.
4. Write three sentences for your classmate: what went wrong, what the true performance is, and what to do next.

**Test it**

```python exercise
X, y, leaf = make_photos()
assert baseline(y) == 0.5
assert random_score(X, y) > 0.9
assert grouped_score(X, y, leaf) < 0.8
assert random_score(X, y) > grouped_score(X, y, leaf) + 0.15
print("All tests passed")
```

**Extension.** Change `make_photos` to use 200 leaves with 1 photo each. Compare the grouped score with 12 leaves and 10 photos. Which is the better use of a day in the field?

**Finished?** You've reached the end of the lessons. Choose an [advanced project](../15-capstone-projects/README.md), and make something of your own. See the [solutions](../solutions/14-machine-learning-and-computer-vision.md) when you have tried it.
