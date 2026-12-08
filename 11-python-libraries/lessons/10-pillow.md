# Lesson 10: Pillow

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/10-pillow.ipynb)

## Learning objectives

- Open, resize, crop and save images.
- Process a whole folder.
- Move between Pillow and NumPy.

## At a glance

| | |
|---|---|
| **What it is** | A library for everyday image editing |
| **Why it exists** | To open, change and save almost any image format |
| **Install** | `python -m pip install pillow` |
| **Import** | `from PIL import Image` |
| **Main object** | The `Image` |
| **Limits** | Little image analysis. Use OpenCV to measure and detect |
| **Use it when** | You need to resize, crop, convert or label photos |

## The idea in plain English

Pillow is a pair of scissors, a photocopier and a pen for images. It prepares pictures. It doesn't try to understand them.

## Why it matters

Field photos come in thousands, in different sizes. Preparing them by hand would take weeks.

## Simple examples

### Make a picture to practise on

```python
from PIL import Image, ImageDraw

image = Image.new("RGB", (400, 300), "forestgreen")
draw = ImageDraw.Draw(image)
draw.ellipse((150, 100, 250, 200), fill="saddlebrown")
image.save("leaf.png")
print(image.size, image.mode)
```

Output:

```text
(400, 300) RGB
```

The size is (width, height). The box `(150, 100, 250, 200)` means left, top, right, bottom. Coordinates start at the **top left**. In a notebook, put `image` on the last line of a cell to see it.

### Open

```python continue
with Image.open("leaf.png") as opened:
    print(opened.format, opened.size)
```

Output:

```text
PNG (400, 300)
```

With your own photo, use its file name.

### Resize

```python continue
print(image.resize((200, 150)).size)

small = image.copy()
small.thumbnail((100, 100))
print(small.size)
```

Output:

```text
(200, 150)
(100, 75)
```

`resize` uses exactly the size you give, so it can stretch the picture. `thumbnail` keeps the proportions, and changes the image itself.

### Crop and rotate

```python continue
spot = image.crop((150, 100, 250, 200))
print(spot.size)
print(image.rotate(90, expand=True).size)
```

Output:

```text
(100, 100)
(300, 400)
```

### Read one pixel

```python continue
print(image.getpixel((200, 150)))
print(image.getpixel((5, 5)))
```

Output:

```text
(139, 69, 19)
(34, 139, 34)
```

The centre is brown, with more red than green. The corner is green.

## More examples

### Convert to grey and to JPEG

```python continue
grey = image.convert("L")
print(grey.mode, grey.getpixel((5, 5)))
image.convert("RGB").save("leaf.jpg", quality=90)
```

Output:

```text
L 96
```

`"L"` means a single brightness value from 0 to 255. JPEG throws away detail to save space. For measurements, keep PNG or the original file.

### Write on it

```python continue
labelled = image.copy()
ImageDraw.Draw(labelled).text((10, 10), "Plot 3, 14 June", fill="white")
labelled.save("leaf_labelled.png")
print(labelled.getbbox() == image.getbbox(), labelled.tobytes() == image.tobytes())
```

Output:

```text
True False
```

Always write on a **copy**.

### To NumPy and back

```python continue
import numpy as np

pixels = np.asarray(image)
print(pixels.shape)
brown = pixels[:, :, 0] > pixels[:, :, 1]
print(f"{brown.mean():.1%} brown")

mask_image = Image.fromarray((brown * 255).astype(np.uint8))
print(mask_image.size)
```

Output:

```text
(300, 400, 3)
6.7% brown
(400, 300)
```

Watch the order: Pillow says (width, height), while NumPy says (rows, columns, colours). Brown pixels have more red than green. That one comparison measures the spot.

### Process a folder

```python
from pathlib import Path

from PIL import Image

source, target = Path("photos"), Path("small")
source.mkdir(exist_ok=True)
target.mkdir(exist_ok=True)
for number in range(1, 4):
    Image.new("RGB", (4000, 3000), (30, 100 + number * 20, 30)).save(source / f"plot_{number}.jpg")

for path in sorted(source.glob("*.jpg")):
    with Image.open(path) as photo:
        photo.thumbnail((800, 800))
        photo.save(target / path.name)
        print(path.name, photo.size)
```

Output:

```text
plot_1.jpg (800, 600)
plot_2.jpg (800, 600)
plot_3.jpg (800, 600)
```

The originals stay untouched.

### Photos that lie on their side

```python exercise
from PIL import Image, ImageOps

with Image.open("phone_photo.jpg") as photo:
    upright = ImageOps.exif_transpose(photo)
```

Phones often store a photo sideways, with a note saying "turn me". `exif_transpose` follows that note. The same hidden information (EXIF) can include the date and **GPS location**, so think before you publish photos.

### A damaged file

```python
from pathlib import Path

from PIL import Image, UnidentifiedImageError

Path("broken.jpg").write_text("not an image", encoding="utf-8")
try:
    Image.open("broken.jpg")
except UnidentifiedImageError:
    print("broken.jpg can't be opened")
```

Output:

```text
broken.jpg can't be opened
```

> **Coming from R?** The `magick` package does similar things.

## Common mistakes

- Mixing up (width, height) with (rows, columns).
- Saving over your original photos.
- Measuring colours in heavily compressed JPEGs.

## Practical applications

Preparing photos for a neural network, which usually needs them all the same size.

## Exercises

**Level 1**

1. Which method keeps the proportions: `resize` or `thumbnail`?
2. Where is pixel (0, 0)?

**Level 2**

3. Make a 300 by 200 blue image with a yellow rectangle in the middle, and save it.
4. Put two images side by side in a new one with `paste`.

## Challenge

5. Write `crop_square(image)`, which cuts the largest possible square from the centre. Use it on a folder of photos, and resize them all to 256 by 256.

## Summary

Pillow opens, changes and saves images. Work on copies, and remember that its sizes are (width, height).

## Further reading

- [Pillow tutorial](https://pillow.readthedocs.io/en/stable/handbook/tutorial.html)

[← Previous](09-scikit-learn.md) | [Stage overview](../README.md) | [Next: OpenCV →](11-opencv.md)
