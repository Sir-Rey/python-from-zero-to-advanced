# Stage 02 assessment

## Review questions

1. In an `if`/`elif`/`else` chain, what happens after the first match?
2. Which numbers does `range(3, 9, 2)` give?
3. How do you stop an infinite loop in Colab, and for a script in VS Code?
4. What is the difference between `break` and `continue`?
5. Why should `total = 0` come before the loop?

## Debugging

This should print the average of the valid readings, where -99 means missing. It has two logical mistakes: it runs, but the answer is wrong.

```python exercise
readings = [20, -99, 22, 24]
total = 0
for reading in readings:
    if reading == -99:
        break
    total += reading
print(total / len(readings))
```

## Mini-project: field survey

**Problem.** A technician records plant heights in the field and wants a summary straight away.

**Requirements**

1. Keep asking for a height in cm until the user types `done`.
2. If a height is not between 1 and 500, print "Ignored" and don't count it.
3. At the end, print the number of plants, the mean, the tallest and the shortest.
4. If no valid heights were entered, print "No data" and don't crash.

You may assume the user types either a number or `done`. Stage 06 covers other typing mistakes.

**Expected summary** for `150`, `900`, `170`, `160`, `done`:

```text
Plants: 3
Mean: 160.0 cm
Tallest: 170.0 cm
Shortest: 150.0 cm
```

**Test it**

| Input | Expected |
|---|---|
| `150, 900, 170, 160, done` | 3 plants, mean 160.0 |
| `done` | No data |
| `0, 600, done` | No data |
| `120, done` | 1 plant, with mean, tallest and shortest all 120.0 |

**Extension.** Print a row of `#` characters for each plant as it is entered, one `#` per 10 cm.

**Ready to move on?** You are if your survey passes all four tests. See the [solutions](../solutions/02-control-flow.md) once you have tried it, and check the [roadmap](../README.md#learning-roadmap) to see which stages are available.
