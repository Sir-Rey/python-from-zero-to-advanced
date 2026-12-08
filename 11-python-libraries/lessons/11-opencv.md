# Lesson 11: OpenCV

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/11-opencv.ipynb)

## Learning objectives

- Explain how images and colours are stored.
- Separate an object from its background.
- Count and measure objects.

## At a glance

| | |
|---|---|
| **What it is** | The best-known computer vision library |
| **Why it exists** | To **analyse** images fast, even live video |
| **Install** | `python -m pip install opencv-python` |
| **Import** | `import cv2` |
| **Main object** | A NumPy array |
| **Limits** | You choose the rules yourself. Varied, messy scenes may need deep learning |
| **Use it when** | You want to measure, count or detect things in images |

## The idea in plain English

To you, a photo shows a leaf with spots. To a computer, it's a grid of numbers. OpenCV has tools that turn those numbers into answers: which pixels are brown, how many groups they form, and how big each one is.

## Why it matters

This is the classic way to measure disease or damage from photos, and it prepares the ground for U-Net in Stage 14.

## Make a practice leaf

```python
import cv2
import numpy as np

leaf = np.full((300, 400, 3), 255, dtype=np.uint8)
cv2.ellipse(leaf, (200, 150), (160, 90), 0, 0, 360, (40, 150, 40), -1)
for centre, radius in [((130, 140), 18), ((220, 170), 25), ((280, 130), 12)]:
    cv2.circle(leaf, centre, radius, (30, 70, 130), -1)
cv2.imwrite("leaf.png", leaf)
print(leaf.shape, leaf.dtype)
```

Output:

```text
(300, 400, 3) uint8
```

A white background, a green leaf and three brown spots. The `-1` fills the shape.

### Colours are in BGR order

```python continue
print(leaf[150, 60].tolist())
print(leaf[140, 130].tolist())
```

Output:

```text
[40, 150, 40]
[30, 70, 130]
```

OpenCV stores **blue, green, red**, not red, green, blue. Brown here is `[30, 70, 130]`: little blue, much red. Positions are `[row, column]`.

### Show it

```python continue
import matplotlib.pyplot as plt

plt.imshow(cv2.cvtColor(leaf, cv2.COLOR_BGR2RGB))
plt.axis("off")
plt.show()
```

Convert to RGB before showing an image with Matplotlib. Otherwise red and blue are swapped. (`cv2.imshow` doesn't work in notebooks.)

### Read an image

```python continue
image = cv2.imread("leaf.png")
missing = cv2.imread("no_such_file.png")
print(image.shape, missing is None)
```

Output:

```text
(300, 400, 3) True
```

If the file isn't found, `imread` gives `None` and **no error**. Always check.

## Find the leaf

### Grey and threshold

```python continue
grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
limit, leaf_mask = cv2.threshold(grey, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
print(sorted(np.unique(leaf_mask).tolist()))
print(cv2.countNonZero(leaf_mask), "leaf pixels")
```

Output:

```text
[0, 255]
45601 leaf pixels
```

A **threshold** splits pixels into two groups by brightness. **Otsu's method** picks the limit for you. `INV` (inverse) makes the dark leaf white (255) and the background black (0). The result is a **mask**.

## Find the spots by colour

BGR values change a lot with light and shadow. **HSV** separates the colour itself (hue) from its strength (saturation) and brightness (value):

```python continue
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
print("green:", hsv[150, 60].tolist())
print("brown:", hsv[140, 130].tolist())
```

Output:

```text
green: [60, 187, 150]
brown: [12, 196, 130]
```

In OpenCV, hue goes from 0 to 179. Green is near 60, and brown is near 12.

```python continue
low = np.array([5, 80, 40])
high = np.array([25, 255, 220])
spots_mask = cv2.inRange(hsv, low, high)
print(cv2.countNonZero(spots_mask), "spot pixels")
```

Output:

```text
3411 spot pixels
```

`inRange` keeps the pixels between the two limits.

### The answer

```python continue
damage = cv2.countNonZero(spots_mask) / cv2.countNonZero(leaf_mask) * 100
print(f"{damage:.1f}% of the leaf is damaged")
```

Output:

```text
7.5% of the leaf is damaged
```

### Count and measure each spot

```python continue
contours, _ = cv2.findContours(spots_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print(len(contours), "spots")
for contour in sorted(contours, key=cv2.contourArea, reverse=True):
    x, y, width, height = cv2.boundingRect(contour)
    print(f"area {cv2.contourArea(contour):.0f}, box {width} by {height}")
```

Output:

```text
3 spots
area 1890, box 51 by 51
area 958, box 37 by 37
area 408, box 25 by 25
```

A **contour** is the outline of an object.

### Draw the result

```python continue
result = image.copy()
cv2.drawContours(result, contours, -1, (0, 0, 255), 2)
for contour in contours:
    x, y, width, height = cv2.boundingRect(contour)
    cv2.rectangle(result, (x, y), (x + width, y + height), (255, 0, 0), 1)
cv2.imwrite("result.png", result)
print((result != image).any())
```

Output:

```text
True
```

**Always look at the outlines on the photo.** A number alone can't tell you that the program measured a shadow.

## More examples

### Remove noise

```python
import cv2
import numpy as np

rng = np.random.default_rng(0)
mask = np.zeros((100, 100), dtype=np.uint8)
cv2.circle(mask, (50, 50), 20, 255, -1)
mask[rng.integers(0, 100, 40), rng.integers(0, 100, 40)] = 255

kernel = np.ones((3, 3), np.uint8)
clean = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
before, _ = cv2.connectedComponents(mask)
after, _ = cv2.connectedComponents(clean)
print(before > 20, after - 1, "object left")
```

Output:

```text
True 1 object left
```

**Opening** removes small specks. Its partner, **closing** (`MORPH_CLOSE`), fills small holes. `connectedComponents` counts the background as well, so we subtract 1.

### Blur

```python
import cv2
import numpy as np

noisy = np.random.default_rng(1).integers(90, 110, (50, 50), dtype=np.uint8)
smooth = cv2.GaussianBlur(noisy, (5, 5), 0)
print(noisy.std() > smooth.std())
```

Output:

```text
True
```

A little blur before thresholding often gives a cleaner mask.

### Find edges

```python
import cv2
import numpy as np

square = np.zeros((100, 100), dtype=np.uint8)
square[30:70, 30:70] = 255
edges = cv2.Canny(square, 100, 200)
print(edges[50, 50], edges[50].max())
```

Output:

```text
0 255
```

The middle of the square has no edge, but its sides do.

### From pixels to real sizes

```python
coin_width_px = 120
coin_width_mm = 24
mm_per_px = coin_width_mm / coin_width_px
spot_area_px = 1960
print(f"{spot_area_px * mm_per_px**2:.1f} mm2")
```

Output:

```text
78.4 mm2
```

Put an object of known size in every photo. For **areas**, square the scale.

## A workflow for real photos

1. Take good photos: even light, a plain background, a scale, the same distance.
2. Look at the HSV values of a few damaged and healthy places.
3. Set limits, and look at the mask.
4. Clean the mask with opening and closing.
5. Measure, then check 20 or more photos against measurements by eye or by hand.

Simple colour limits often fail when light or varieties change. Then a trained model, such as U-Net, is the next step.

> **Coming from R?** The `EBImage` package offers similar tools.

## Common mistakes

- Forgetting BGR.
- Not checking for `None` after `imread`.
- Arithmetic on `uint8` images that wraps around at 255.
- Tuning the limits on one photo and trusting them for all.

## Practical applications

Leaf area, disease severity, seed counting and bird damage on panicles.

## Exercises

**Level 1**

1. In what order does OpenCV store colours?
2. What does a mask contain?

**Level 2**

3. Draw an image with 12 separate circles, and count them with `findContours`.
4. Measure the green area of the practice leaf with `inRange`. Do green and brown add up to the whole leaf?

## Challenge

5. Write `measure_damage(path)`, which returns the leaf area, damaged area, percentage and number of spots, and raises a clear error for a missing file. Test it on three leaves that you draw with known damage.

## Summary

Make a mask with a threshold or colour limits, clean it, then count and measure. Always look at the result on the image.

## Further reading

- [OpenCV-Python tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)

[← Previous](10-pillow.md) | [Stage overview](../README.md) | [Next: Requests →](12-requests.md)
