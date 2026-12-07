# Stage 03 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. Why does `backup = original` not protect a list from changes?
2. When would you choose a tuple over a list?
3. What does `.get("x", 0)` do that `["x"]` doesn't?
4. How do you make an empty set?
5. What does `x = x.sort()` do to `x`?

## Debugging

This should print the mean yield of each variety. It has two mistakes.

```python exercise
plots = [("A", 4.0), ("B", 3.0), ("A", 5.0)]
groups = {}
for variety, value in plots:
    groups[variety] = []
    groups[variety].append(value)
for variety, values in groups:
    print(variety, sum(values) / len(values))
```

## Mini-project: trial analyser

**Problem.** You have the results of a small trial, and want a ranked summary.

Use this data (simulated, with -99 for a missing yield):

```python
plots = [
    {"variety": "A", "yield_t_ha": 4.2},
    {"variety": "B", "yield_t_ha": 3.6},
    {"variety": "C", "yield_t_ha": 5.0},
    {"variety": "A", "yield_t_ha": 4.6},
    {"variety": "B", "yield_t_ha": -99},
    {"variety": "C", "yield_t_ha": 4.6},
]
```

**Requirements**

1. Leave out missing yields, and report how many there were.
2. Calculate the mean yield of each variety.
3. Print the varieties from highest to lowest mean.

**Expected output**

```text
Missing: 1
C: 4.80 t/ha from 2 plots
A: 4.40 t/ha from 2 plots
B: 3.60 t/ha from 1 plots
```

**Test it**

- [ ] The output matches.
- [ ] Adding `{"variety": "D", "yield_t_ha": 6.0}` puts D first, with no other changes.
- [ ] Changing a yield of C to -99 gives `Missing: 2`.

**Extension.** Print "1 plot" instead of "1 plots".

**Ready to move on?** Continue to [Stage 04](../04-functions/README.md) once your analyser passes the tests. See the [solutions](../solutions/03-data-structures.md) when you have tried it.
