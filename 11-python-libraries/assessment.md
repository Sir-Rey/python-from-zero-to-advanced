# Stage 11 assessment

Work in a VS Code notebook or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. Why is `array * 2` different from `list * 2`?
2. Which library would you choose for: (a) a regression table with p-values, (b) predicting disease from weather data, (c) resizing 2,000 photos, (d) counting spots on a leaf?
3. What does `axis=0` mean?
4. Why must you judge a model on test data?
5. In what order does OpenCV store colours?

## Debugging

This should print the mean of the valid heights, which is 155.0. It has two mistakes.

```python exercise
import numpy as np

heights = np.array([150, -99, 160, 5000])
valid = heights[heights > 0 and heights < 400]
print(valid.mean(axis=1))
```

## Mini-project: a leaf health report

**Problem.** Combine several libraries to go from images to a chart.

**Requirements**

1. `make_leaf(spots, seed)` draws a green leaf on a white background with a given number of brown spots (NumPy and OpenCV).
2. `measure(image)` returns a dictionary with `leaf_px`, `spot_px` and `damage_pct`.
3. Make 12 leaves: 3 each with 0, 2, 5 and 9 spots. Put the results in a DataFrame.
4. Summarise the mean damage for each number of spots.
5. Draw a chart with every point and proper labels, and save it.
6. Report the correlation between the number of spots and the damage.

**Test it**

```python exercise
clean = make_leaf(spots=0, seed=1)
spotted = make_leaf(spots=5, seed=1)
assert clean.shape == spotted.shape
assert clean.dtype == "uint8"
assert measure(clean)["damage_pct"] == 0
assert 0 < measure(spotted)["damage_pct"] < 50
assert (make_leaf(3, seed=7) == make_leaf(3, seed=7)).all()
print("All tests passed")
```

**Think about it.** Spots can overlap. What does that do to the relationship between number and area?

**Extension.** Take five photos of real leaves on white paper. How well does `measure` work? What would you have to change?

**Ready to move on?** Continue to [Stage 12](../12-data-analysis/README.md). See the [solutions](../solutions/11-python-libraries.md) when you have tried it.
