# Solutions: Stage 14

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: What machine learning is

<details><summary>Show answers</summary>

1. (a) Regression, (b) classification, (c) classification.
2. The score of the simplest possible answer, such as always guessing the most common class.
3. The two classes now overlap, so no single limit can separate them. The best is 7 of 8:

```python
import numpy as np

brownness = np.array([0.1, 0.2, 0.3, 0.55, 0.45, 0.6, 0.7, 0.9])
damaged = np.array([0, 0, 0, 0, 1, 1, 1, 1])
print(max(((brownness > limit) == damaged).mean() for limit in np.linspace(0, 1, 101)))
```

Output:

```text
0.875
```

4. For example: the light, the phone, the growth stage, the variety, dust or the person taking the photos.
5. A good answer names a realistic baseline and says who will use the result.

</details>

## Lesson 2: Preparing data

<details><summary>Show answers</summary>

1. For choosing between models and settings, so that the test set stays untouched.
2. By field if you can. With one field, split by plot, never by photo or panicle.
3 and 4. One column for each kind of protection:

```python
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import OneHotEncoder

farms = pd.read_csv("farm_survey.csv")
train, test = next(GroupShuffleSplit(1, test_size=3, random_state=0).split(farms, groups=farms["district"]))
districts = farms["district"]
print(districts.iloc[test].nunique(), set(districts.iloc[train]) & set(districts.iloc[test]))
print(OneHotEncoder().fit_transform(farms[["protection"]]).shape[1])
```

Output:

```text
3 set()
3
```

5. Compare sets of plots and of names:

```python
def check_split(train, test):
    for what, key in [("file", lambda name: name), ("plot", lambda name: name.split("_")[0])]:
        shared = {key(name) for name in train} & {key(name) for name in test}
        if shared:
            raise ValueError(f"{what} in both sets: {sorted(shared)}")


check_split(["plot1_a.jpg"], ["plot2_a.jpg"])
try:
    check_split(["plot1_a.jpg"], ["plot1_b.jpg"])
except ValueError as error:
    print(error)
```

Output:

```text
plot in both sets: ['plot1']
```

</details>

## Lesson 3: Evaluating models

<details><summary>Show answers</summary>

1. Both are 8 of 10: 0.8.
2. Recall. A missed case can infect many fields.
3. 0.9 and 0.5.
4. Below about 0.6, improve your scoring rules before you collect more data.
5. A low threshold is best, because a miss costs 20 times as much as a false alarm:

```python
import numpy as np

truth = np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 1])
chance = np.array([0.05, 0.1, 0.2, 0.35, 0.4, 0.55, 0.6, 0.7, 0.8, 0.95])
costs = {}
for limit in np.arange(0, 1, 0.05).round(2):
    guess = chance > limit
    costs[float(limit)] = int(1000 * ((truth == 1) & ~guess).sum() + 50 * ((truth == 0) & guess).sum())
print(min(costs.values()), [limit for limit, cost in costs.items() if cost == min(costs.values())])
```

Output:

```text
50 [0.35]
```

</details>

## Lesson 4: Improving models

<details><summary>Show answers</summary>

1. Overfitting.
2. A setting that you choose before training, such as the depth of a tree.
3. Use `scoring="recall"`. The baseline scores 0, because it never says "severe".
4. The score drops clearly, because protection is the strongest predictor.
5. Use `scoring="neg_mean_absolute_error"`. Ridge usually does slightly better here, because the simulated effects are mostly straight lines. It can predict impossible values below 0, while a forest can't.

</details>

## Lesson 5: From images to features

<details><summary>Show answers</summary>

1. Hue describes the kind of colour, and hardly changes with brightness.
2. The image is sharp, or has a lot of texture.
3. Very well: `brown_share` alone separates nearly all the images.
4. Mean hue, hue spread and, surprisingly, `brown_share` all still work. The new spots have slightly more green than red, but noise tips some of their pixels over the line, and healthy areas have none. Without the noise, `brown_share` would be 0. Roughness never helped: on its own it's no better than guessing.
5. With 20 leaves photographed twice each, use the leaf number as the group.

</details>

## Lesson 6: Neural networks

<details><summary>Show answers</summary>

1. How wrong the predictions are.
2. The steps overshoot, and the loss grows.
3 and 4. Two parameters, two gradients:

```python
import numpy as np

x = np.array([1.0, 2.0, 3.0])
w = 5.0
for _ in range(50):
    w -= 0.05 * (2 * (w * x + 2 * x) * x).mean()
print(round(w, 2))

y, w, b = 3 * x + 1, 0.0, 0.0
for _ in range(3000):
    error = w * x + b - y
    w -= 0.05 * (2 * error * x).mean()
    b -= 0.05 * (2 * error).mean()
print(round(w, 2), round(b, 2))
```

Output:

```text
-2.0
3.0 1.0
```

5. AND can be separated with one straight line, so logistic regression solves it without a hidden layer. (Use `C=100`, so that it fits the four points closely.)

</details>

## Lesson 7: PyTorch tensors

<details><summary>Show answers</summary>

1. Batch, colours, height, width.
2. It calculates the gradient of the loss for every parameter.
3 and 4. The network has (4 + 1) x 16 + (16 + 1) x 16 + (16 + 1) x 3 = 403 parameters:

```python
import torch
from torch import nn

x = torch.tensor([1.0, 2.0, 3.0])
w = torch.tensor(0.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)
optimizer = torch.optim.SGD([w, b], lr=0.05)
for _ in range(3000):
    loss = ((w * x + b - (3 * x + 1)) ** 2).mean()
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
print(f"{w.item():.2f} {b.item():.2f}")

network = nn.Sequential(nn.Linear(4, 16), nn.ReLU(), nn.Linear(16, 16), nn.ReLU(), nn.Linear(16, 3))
print(sum(p.numel() for p in network.parameters()))
```

Output:

```text
3.00 1.00
403
```

5. Targets for `CrossEntropyLoss` are class numbers of type `long`. About 95% is normal for both.

</details>

## Lesson 8: Training loop

<details><summary>Show answers</summary>

1. `__len__` and `__getitem__`.
2. Overfitting.
3. Small batches take more steps per epoch and have noisier curves. Large batches are smoother, but may need more epochs.
4. At the end of each epoch: `if stopper.should_stop(validation_loss): break`.
5. With about 230 farms, the network usually doesn't beat logistic regression. For small tables, simple models are hard to beat.

</details>

## Lesson 9: CNNs

<details><summary>Show answers</summary>

1. The same small filter is used everywhere in the image.
2. 8 by 8.
3. Usually only a little, because these images are simple.
4. The accuracy drops a lot. The network never saw such dark images, so darkness is something new. Add it to the augmentation.
5. Draw the streaks with `cv2.line`, use `classes=3`, and `confusion_matrix` from scikit-learn.

</details>

## Lesson 10: Transfer learning

<details><summary>Show answers</summary>

1. They already recognise edges and textures, and a small dataset would spoil that.
2. No. Validation should look like real use.
3. All flips and any rotation are fine, because a leaf on paper has no "up". Change the brightness a little, and leave the hue alone if colour shows the disease.
4. Keep the number of inputs:

```python
import torch
from torch import nn
from torchvision import models

model = models.mobilenet_v3_small(weights=None)
model.classifier[-1] = nn.Linear(model.classifier[-1].in_features, 3)
model.eval()
print(model(torch.zeros(1, 3, 64, 64)).shape)
```

Output:

```text
torch.Size([1, 3])
```

5. With trained weights, ResNet features usually match or beat hand-made ones, but they can't be explained as easily.

</details>

## Lesson 11: Object detection

<details><summary>Show answers</summary>

1. The boxes don't overlap at all.
2. (a) Detection, (b) segmentation.
3. Undo each step:

```python
def from_yolo(cx, cy, width, height, image_width, image_height):
    """Return left, top, width and height in pixels."""
    width, height = width * image_width, height * image_height
    return cx * image_width - width / 2, cy * image_height - height / 2, width, height


print([round(value) for value in from_yolo(0.3, 0.3, 0.1, 0.1, 400, 200)])
```

Output:

```text
[100, 50, 40, 20]
```

4. Both boxes on the first object are kept, so it's counted twice.
5. Overlapping birds merge into one contour, so the method counts too few, above all when there are many.

</details>

## Lesson 12: Segmentation and U-Net

<details><summary>Show answers</summary>

1. The fine details from the encoder, so that the decoder can draw exact borders.
2. Most pixels are undamaged, so an empty mask already scores high.
3. Use `(guess & mask.bool()).sum() / (guess | mask.bool()).sum()`, or the formula IoU = Dice / (2 - Dice).
4. Its Dice is usually lower, and the borders look blocky, because the small image in the middle has lost the exact positions.
5. Use `UNet(outputs=2)`, and stack the two masks along the channel dimension. Project 17 does exactly this.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. If one class makes up 95% of the data, always guessing it scores 95%.
2. Keep all 8 photos of a plant in the same set.
3. Forward and loss, `zero_grad`, `backward`, `step`.
4. Each small filter is shared across the whole image.
5. The left side shrinks the image to understand it. The right side enlarges it to draw the mask.
6. Colour thresholds. They need no training, give a baseline, and may be good enough.

**Debugging**

1. `BCEWithLogitsLoss` already includes a sigmoid, so remove the one in the model.
2. The images are in (batch, height, width, colours) order. Use `permute(0, 3, 1, 2)`.
3. There's no optimizer, so no `step()`.
4. There's no `zero_grad()`.

**Mini-project**

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupKFold, KFold, cross_val_score


def make_photos(seed=0):
    """Return features, labels and leaf numbers for 120 photos."""
    rng = np.random.default_rng(seed)
    leaf = np.repeat(np.arange(12), 10)
    damaged = np.array([0, 1] * 6)[leaf]
    look = rng.normal(0, 1, (12, 6))[leaf]
    signal = np.c_[damaged * 0.5, np.zeros((120, 5))]
    return look + signal + rng.normal(0, 0.1, (120, 6)), damaged, leaf


def random_score(X, y):
    folds = KFold(5, shuffle=True, random_state=0)
    return cross_val_score(RandomForestClassifier(random_state=0), X, y, cv=folds).mean()


def grouped_score(X, y, leaf):
    return cross_val_score(RandomForestClassifier(random_state=0), X, y, groups=leaf, cv=GroupKFold(6)).mean()


def baseline(y):
    return np.bincount(y).max() / len(y)


X, y, leaf = make_photos()
print(f"baseline {baseline(y):.2f}, photos mixed {random_score(X, y):.2f}, leaves apart {grouped_score(X, y, leaf):.2f}")
```

Output:

```text
baseline 0.50, photos mixed 0.96, leaves apart 0.20
```

**For your classmate.** "Photos of the same leaf were in both training and test, so the model recognised leaves and not damage. With leaves kept apart, it does no better than guessing. Twelve leaves are too few: photograph many more leaves, once each, and split by leaf."

The grouped score is even below 0.5. With only 12 leaves, such scores jump around a lot, so don't read more into it than "nothing useful was learnt".

</details>
