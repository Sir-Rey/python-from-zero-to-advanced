# Lesson 2: NumPy

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/02-numpy.ipynb)

## Learning objectives

- Create arrays and calculate with them.
- Select values by position and by condition.
- Work along rows and columns.

## At a glance

| | |
|---|---|
| **What it is** | A library for fast arrays of numbers |
| **Why it exists** | Python lists are slow for maths, and can't calculate item by item |
| **Install** | `python -m pip install numpy` |
| **Import** | `import numpy as np` |
| **Main object** | The array (`ndarray`) |
| **Limits** | All values share one type. Tables with names and text suit pandas better |
| **Use it when** | You have many numbers, a grid or an image |

## The idea in plain English

A list is a bag of separate parcels. An array is an egg tray: every place holds the same kind of thing, neatly in a row. That order lets the computer work on the whole tray at once.

## Why it matters

Pandas, SciPy, scikit-learn and OpenCV are all built on NumPy. **A digital image is simply a NumPy array.**

## Simple examples

### Calculate with everything at once

```python
import numpy as np

heights_cm = np.array([142, 165, 158])
print(heights_cm / 100)
print(heights_cm + 10)
print([142, 165, 158] * 2)
print(heights_cm * 2)
```

Output:

```text
[1.42 1.65 1.58]
[152 175 168]
[142, 165, 158, 142, 165, 158]
[284 330 316]
```

There is no loop. This is called **vectorised** code. Compare the last two lines: a list is repeated, while an array is multiplied.

### Summaries

```python
import numpy as np

heights_cm = np.array([142, 165, 158, 171])
print(heights_cm.mean(), heights_cm.max(), heights_cm.argmax())
print(round(heights_cm.std(ddof=1), 2))
```

Output:

```text
159.0 171 3
12.52
```

`argmax` gives the **position** of the largest value. `ddof=1` asks for the sample standard deviation, like `sd()` in R. Without it, NumPy divides by n.

### Make arrays

```python
import numpy as np

print(np.zeros(3))
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
print(np.full((2, 3), 7))
```

Output:

```text
[0. 0. 0.]
[0 2 4 6 8]
[0.   0.25 0.5  0.75 1.  ]
[[7 7 7]
 [7 7 7]]
```

`linspace(0, 1, 5)` gives 5 evenly spaced values, including both ends.

## Selecting

### By position

```python
import numpy as np

rain = np.array([0, 12, 5, 0, 30])
print(rain[1], rain[-1], rain[1:3])
print(rain[[0, 4]])
```

Output:

```text
12 30 [12  5]
[ 0 30]
```

### By condition

```python
import numpy as np

rain = np.array([0, 12, 5, 0, 30])
wet = rain > 4
print(wet)
print(rain[wet])
print(wet.sum(), "wet days")
```

Output:

```text
[False  True  True False  True]
[12  5 30]
3 wet days
```

The comparison gives an array of True and False, called a **mask**. The mask then picks out the matching values. You'll use this constantly, in images too.

### Two conditions

```python
import numpy as np

ph = np.array([4.8, 6.2, 7.9, 6.8])
print(ph[(ph >= 6) & (ph <= 7)])
print(np.where(ph < 5.5, "acidic", "fine"))
```

Output:

```text
[6.2 6.8]
['acidic' 'fine' 'fine' 'fine']
```

Use `&` and `|` with arrays, not `and` and `or`, and put brackets around each condition. `np.where` chooses between two values.

## Two dimensions

```python
import numpy as np

yields = np.array([[4.1, 3.9, 4.3], [3.2, 3.4, 3.0]])
print(yields.shape)
print(yields[0, 2])
print(yields[:, 0])
```

Output:

```text
(2, 3)
4.3
[4.1 3.2]
```

The shape is (rows, columns). `[0, 2]` is row 0, column 2. A colon means "all of them", so `[:, 0]` is the first column.

### Along rows or columns

```python continue
print(yields.mean())
print(yields.mean(axis=0).round(2))
print(yields.mean(axis=1).round(2))
```

Output:

```text
3.65
[3.65 3.65 3.65]
[4.1 3.2]
```

`axis=0` goes **down** the rows and gives one result per column. `axis=1` goes **across** and gives one result per row. If you're unsure, check the number of results.

### Reshape

```python
import numpy as np

numbers = np.arange(6)
grid = numbers.reshape(2, 3)
print(grid)
print(grid.T)
print(grid.ravel())
```

Output:

```text
[[0 1 2]
 [3 4 5]]
[[0 3]
 [1 4]
 [2 5]]
[0 1 2 3 4 5]
```

`.T` swaps rows and columns, and `ravel` flattens.

## More examples

### Broadcasting

```python
import numpy as np

yields = np.array([[4.0, 3.0], [5.0, 4.0]])
column_means = yields.mean(axis=0)
print(yields - column_means)
```

Output:

```text
[[-0.5 -0.5]
 [ 0.5  0.5]]
```

NumPy stretched the two means to fit both rows. This is **broadcasting**, and here it centres each column on zero.

### A tiny image

```python
import numpy as np

image = np.array(
    [
        [10, 10, 200],
        [10, 220, 210],
        [12, 11, 10],
    ],
    dtype=np.uint8,
)
bright = image > 100
print(bright.sum(), "bright pixels")
print(f"{bright.mean():.1%} of the image")
```

Output:

```text
3 bright pixels
33.3% of the image
```

`uint8` holds whole numbers from 0 to 255, which is how images are stored. The mean of a mask is the share that is True. That's the basic idea behind measuring damage in a photo.

### Beware of uint8

```python
import numpy as np

pixels = np.array([250, 100], dtype=np.uint8)
print(pixels + np.uint8(10))
print(pixels.astype(int) + 10)
```

Output:

```text
[  4 110]
[260 110]
```

250 + 10 doesn't fit in a `uint8`, so it wraps around to 4. Convert with `astype(int)` before you do arithmetic on images.

### Missing values

```python
import numpy as np

heights = np.array([150, np.nan, 160])
print(heights.mean(), np.nanmean(heights))
print(np.isnan(heights).sum(), "missing")
```

Output:

```text
nan 155.0
1 missing
```

### Random numbers

```python
import numpy as np

rng = np.random.default_rng(1)
sample = rng.normal(loc=150, scale=10, size=1000)
print(sample.shape, round(sample.mean()), round(sample.std()))
```

Output:

```text
(1000,) 149 10
```

### A view, not a copy

```python
import numpy as np

original = np.array([1, 2, 3, 4])
part = original[:2]
part[0] = 99
print(original)

safe = original[:2].copy()
safe[0] = 0
print(original)
```

Output:

```text
[99  2  3  4]
[99  2  3  4]
```

Unlike a list slice, an array slice is a **view** of the same data. Use `.copy()` when you want to change it separately.

> **Coming from R?** Arrays behave like R vectors and matrices. Differences: indexes start at 0, `*` works item by item (use `@` for matrix multiplication), and `std()` needs `ddof=1`.

## Common mistakes

- Using `and` with arrays, which gives "The truth value of an array ... is ambiguous".
- Mixing up `axis=0` and `axis=1`.
- Changing a slice and forgetting that it's a view.

## Practical applications

Images, sensor grids, simulations and the inside of every neural network.

## Exercises

**Level 1**

1. What does `np.array([1, 2, 3]) * 2` give?
2. An array has the shape `(24, 3)`. How many columns does it have?

**Level 2**

3. Convert `[18, 25, 31]` from Celsius to Fahrenheit without a loop.
4. From `np.array([21, -99, 24, 23])`, remove the missing value and print the mean.

## Challenge

5. Make a 100 by 100 image of zeros, and set a 20 by 30 block to 255. What percentage of the image is white? Work it out by hand first.

## Summary

Arrays calculate all at once. Masks select by condition. Check the shape, and use `axis` to choose the direction.

## Further reading

- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)

[← Previous](01-how-to-learn-a-library.md) | [Stage overview](../README.md) | [Next: pandas →](03-pandas.md)
