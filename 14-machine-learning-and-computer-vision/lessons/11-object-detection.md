# Lesson 11: Object detection

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/11-object-detection.ipynb)

## Learning objectives

- Describe objects with boxes.
- Judge a detection with IoU.
- Explain how detectors are trained and evaluated.

## Introduction

Classification says "this photo contains birds". **Detection** says "there are seven birds, here, here and here".

## The idea in plain English

A detector draws many possible boxes, gives each a label and a confidence, and throws away the doubtful and double ones.

| Task | Answer | Example |
|---|---|---|
| Classification | One label | Damaged |
| **Detection** | Boxes with labels | 7 birds |
| Segmentation | Every pixel | 23% of the area |

## Why it matters

Counting panicles, birds, fruits or insects from photos or drones.

## Boxes

```python
def to_corners(x, y, width, height):
    """Convert (left, top, width, height) to (left, top, right, bottom)."""
    return x, y, x + width, y + height


def to_yolo(x, y, width, height, image_width, image_height):
    """Convert to centre and size, as shares of the image."""
    return (
        (x + width / 2) / image_width,
        (y + height / 2) / image_height,
        width / image_width,
        height / image_height,
    )


print(to_corners(100, 50, 40, 20))
print(to_yolo(100, 50, 40, 20, 400, 200))
```

Output:

```text
(100, 50, 140, 70)
(0.3, 0.3, 0.1, 0.1)
```

Formats differ: COCO uses the first form, Pascal VOC uses corners, and YOLO uses the last. Mixing them up is the classic beginner's bug.

## IoU: how good is a box?

**Intersection over union** is the shared area divided by the total area covered.

```python
def iou(a, b):
    """Return the overlap of two boxes given by their corners."""
    width = min(a[2], b[2]) - max(a[0], b[0])
    height = min(a[3], b[3]) - max(a[1], b[1])
    if width <= 0 or height <= 0:
        return 0.0
    shared = width * height
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    return shared / (area_a + area_b - shared)


print(iou((0, 0, 10, 10), (0, 0, 10, 10)))
print(round(iou((0, 0, 10, 10), (5, 0, 15, 10)), 2))
print(iou((0, 0, 10, 10), (20, 20, 30, 30)))
```

Output:

```text
1.0
0.33
0.0
```

1 is perfect, and 0 means no overlap. Half overlapping gives only 0.33. A detection usually counts as correct from an IoU of 0.5.

## Remove doubles

A detector often finds the same bird several times. **Non-maximum suppression** (NMS) keeps the most confident box, and removes those that overlap it:

```python continue
def remove_doubles(boxes, limit=0.5):
    """Keep the best box of each overlapping group."""
    kept = []
    for box in sorted(boxes, key=lambda box: box["score"], reverse=True):
        if all(iou(box["box"], other["box"]) < limit for other in kept):
            kept.append(box)
    return kept


boxes = [
    {"box": (10, 10, 50, 50), "score": 0.9},
    {"box": (12, 11, 52, 49), "score": 0.7},
    {"box": (80, 80, 120, 120), "score": 0.8},
]
print([box["score"] for box in remove_doubles(boxes)])
```

Output:

```text
[0.9, 0.8]
```

## Evaluate

```python continue
def match(found, truth, limit=0.5):
    """Return the numbers of correct, extra and missed boxes."""
    remaining = list(truth)
    correct = 0
    for box in sorted(found, key=lambda box: box["score"], reverse=True):
        best = max(remaining, key=lambda other: iou(box["box"], other), default=None)
        if best is not None and iou(box["box"], best) >= limit:
            remaining.remove(best)
            correct += 1
    return correct, len(found) - correct, len(remaining)


truth = [(10, 10, 50, 50), (80, 80, 120, 120), (200, 10, 240, 50)]
correct, extra, missed = match(remove_doubles(boxes), truth)
print(correct, extra, missed)
print(f"precision {correct / (correct + extra):.2f}, recall {correct / (correct + missed):.2f}")
```

Output:

```text
2 0 1
precision 1.00, recall 0.67
```

Each real object can be matched only once. Papers report **mAP** (mean average precision), which sums up precision over all confidence levels.

### Counting needs its own check

```python
import numpy as np

counted_by_hand = np.array([12, 30, 8, 22])
counted_by_model = np.array([11, 24, 8, 18])
difference = counted_by_model - counted_by_hand
print("mean error", np.abs(difference).mean(), "bias", difference.mean())
```

Output:

```text
mean error 2.75 bias -2.75
```

This model misses more objects when there are many, probably because they overlap.

## Detection without deep learning

```python
import cv2
import numpy as np

field = np.full((200, 300, 3), (60, 160, 90), dtype=np.uint8)
for centre in [(50, 50), (150, 120), (250, 60)]:
    cv2.ellipse(field, centre, (14, 8), 0, 0, 360, (30, 30, 30), -1)

dark = cv2.inRange(field, np.array([0, 0, 0]), np.array([60, 60, 60]))
contours, _ = cv2.findContours(dark, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
found = sorted(cv2.boundingRect(contour) for contour in contours)
print(len(found), found[0])
```

Output:

```text
3 (36, 42, 29, 17)
```

Dark birds on a plain background don't need a neural network.

## A trained detector

Torchvision has detectors that know 80 everyday objects, birds included. This downloads about 75 MB:

```python download
import torch
from torchvision.models.detection import fasterrcnn_mobilenet_v3_large_320_fpn as build
from torchvision.models.detection import FasterRCNN_MobileNet_V3_Large_320_FPN_Weights as Weights

weights = Weights.DEFAULT
detector = build(weights=weights).eval()
photo = torch.rand(3, 320, 320)  # replace this with your own photo
with torch.no_grad():
    result = detector([photo])[0]
keep = result["scores"] > 0.5
print([weights.meta["categories"][label] for label in result["labels"][keep]])
```

Random noise contains no objects, so the list should be empty. With your own photo, the result has `boxes`, `labels` and `scores`.

### What a detector needs for training

```python
import torch
from torchvision.models.detection import fasterrcnn_mobilenet_v3_large_320_fpn

torch.manual_seed(0)
detector = fasterrcnn_mobilenet_v3_large_320_fpn(weights=None, weights_backbone=None, num_classes=2)
images = [torch.rand(3, 120, 160)]
targets = [{"boxes": torch.tensor([[20.0, 30.0, 60.0, 80.0]]), "labels": torch.tensor([1])}]
losses = detector(images, targets)
print(len(losses), all(value.item() >= 0 for value in losses.values()))
```

Output:

```text
4 True
```

Each photo comes with its boxes (as corners) and labels. Class 0 is always the background, so "panicle" is 1 and `num_classes` is 2. In training mode, the detector returns four losses. Add them up, and use the loop from Lesson 8.

## Your own detector, step by step

1. Collect varied photos: different fields, times and distances.
2. Draw boxes with a free tool such as [CVAT](https://www.cvat.ai/) or [Label Studio](https://labelstud.io/).
3. Write labelling **rules** first. Do half-hidden panicles count?
4. Let two people label 30 photos, and compare them with IoU.
5. Split by field.
6. Start from a trained detector.
7. Check the counts against your own.

The `ultralytics` package (YOLO) is popular and easy to use. Its licence (AGPL) has conditions, so read it before you publish or sell something built with it.

> **Coming from R?** Detection is usually done in Python. R can call it through `reticulate`.

## Common mistakes

- Mixing up box formats.
- Boxes around some objects but not others: the model learns that the unlabelled ones are background.
- Very small objects. Cut large photos into tiles.

## Practical applications

Panicles per square metre, birds in a field, or insects on a sticky trap.

## Exercises

**Level 1**

1. What does an IoU of 0 mean?
2. Detection or segmentation? (a) Number of panicles, (b) share of leaf area with rust.

**Level 2**

3. Write `from_yolo`, the reverse of `to_yolo`, and test it.
4. In the `boxes` example, raise the NMS limit to 0.95. What happens?

## Challenge

5. Draw 20 random field images with 5 to 15 dark birds, some overlapping. Count them with contours, and plot your counts against the truth. Where does the method fail?

## Summary

Detectors return boxes, labels and scores. IoU judges boxes, and NMS removes doubles. Check the counts as well.

## Further reading

- [Torchvision: Object detection fine-tuning tutorial](https://docs.pytorch.org/tutorials/intermediate/torchvision_tutorial.html)

[← Previous](10-transfer-learning.md) | [Stage overview](../README.md) | [Next: Segmentation and U-Net →](12-segmentation-and-unet.md)
