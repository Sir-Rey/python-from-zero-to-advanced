# Solutions: Stage 03

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Lists

<details><summary>Show answers</summary>

1. `6`, `7` and `3`.
2. `['x', 'y']`. `a` and `b` are two names for the same list.
3. Append inside the loop:

```python
squares = []
for n in range(1, 6):
    squares.append(n ** 2)
print(squares)
```

Output:

```text
[1, 4, 9, 16, 25]
```

4. Build a new list rather than removing from the old one:

```python
cleaned = []
for value in [12, 0, 15, 0, 9]:
    if value != 0:
        cleaned.append(value)
print(cleaned)
```

Output:

```text
[12, 15, 9]
```

5. Putting each item at the front reverses the order:

```python
reversed_letters = []
for letter in ["a", "b", "c"]:
    reversed_letters.insert(0, letter)
print(reversed_letters)
```

Output:

```text
['c', 'b', 'a']
```

</details>

## Lesson 2: Slicing and looping

<details><summary>Show answers</summary>

1. `[20, 30]`, `[10, 20]` and `[50]`. The last is a list with one item, because slices always give a list.
2. `0`.
3. Use `start=1`:

```python
for number, item in enumerate(["seeds", "gloves", "twine"], start=1):
    print(f"{number}. {item}")
```

Output:

```text
1. seeds
2. gloves
3. twine
```

4. Walk through both lists together:

```python
planted = [50, 40, 60]
germinated = [45, 38, 48]
for seeds, sprouts in zip(planted, germinated):
    print(f"{sprouts / seeds:.1%}")
```

Output:

```text
90.0%
95.0%
80.0%
```

5. This combines `zip`, `enumerate` and the "largest" pattern. The inner brackets unpack each pair:

```python
heights = [10, 12, 15, 21, 23]
best_gap = 0
best_growth = heights[1] - heights[0]
for gap, (before, after) in enumerate(zip(heights, heights[1:]), start=1):
    if after - before >= best_growth:
        best_growth = after - before
        best_gap = gap
print(f"Gap {best_gap}: {best_growth} cm")
```

Output:

```text
Gap 3: 6 cm
```

With `>=`, a tie goes to the later gap.

</details>

## Lesson 3: Tuples

<details><summary>Show answers</summary>

1. `(1, 2)` and `("a",)`. `("a")` is just a string in brackets.
2. `8`.
3. Unpack, then multiply:

```python
width, height = (1920, 1080)
print(f"{width * height:,}")
```

Output:

```text
2,073,600
```

4. Unpack in the loop:

```python
for crop, price in [("maize", 3.5), ("rice", 7.0)]:
    print(f"{crop}: {price:.2f}")
```

Output:

```text
maize: 3.50
rice: 7.00
```

5. Remember both the best area and the pair it came from:

```python
best_area = 0
best_pair = None
for width, height in [(2, 3), (10, 1), (4, 4)]:
    if width * height > best_area:
        best_area = width * height
        best_pair = (width, height)
print(best_pair)
```

Output:

```text
(4, 4)
```

Starting at 0 is safe here, because areas are never negative.

</details>

## Lesson 4: Dictionaries

<details><summary>Show answers</summary>

1. `2`, `0` and `True`.
2. `d["z"]` stops with a `KeyError`. `d.get("z")` gives `None`.
3. Changing the **values** while looping is fine. Adding or removing keys is not:

```python
prices = {"maize": 3.0, "rice": 7.0, "sorghum": 4.0}
for crop, price in prices.items():
    prices[crop] = price * 1.1
for crop, price in prices.items():
    print(f"{crop}: {price:.2f}")
```

Output:

```text
maize: 3.30
rice: 7.70
sorghum: 4.40
```

4. The counting pattern, applied to words:

```python
counts = {}
for word in "rust blight rust healthy rust".split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
```

Output:

```text
{'rust': 3, 'blight': 1, 'healthy': 1}
```

5. Look up each base and join the results:

```python
pairs = {"A": "T", "T": "A", "G": "C", "C": "G"}
complement = ""
for base in "ATGC":
    complement += pairs[base]
print(complement)
```

Output:

```text
TACG
```

</details>

## Lesson 5: Sets

<details><summary>Show answers</summary>

1. `3`.
2. `{3}` and `{1, 2}`.
3. A set is shorter than the list only if something was repeated:

```python
samples = ["S1", "S2", "S1"]
print(len(samples) != len(set(samples)))
```

Output:

```text
True
```

4. Use the intersection:

```python
print(sorted({"g1", "g2", "g5"} & {"g2", "g5", "g9"}))
```

Output:

```text
['g2', 'g5']
```

5. Take away the valid letters and see what is left:

```python
invalid = set("ATGXCA") - set("ATGC")
if invalid:
    print(f"Invalid: {sorted(invalid)}")
else:
    print("Valid")
```

Output:

```text
Invalid: ['X']
```

An empty set counts as false, so `if invalid` means "if anything is left".

</details>

## Lesson 6: Nested structures

<details><summary>Show answers</summary>

1. `data["readings"][1]`.
2. `2`.
3 and 4. A comparison is already `True` or `False`, so you can store it directly:

```python
students = [
    {"name": "Ama", "score": 71},
    {"name": "Kofi", "score": 45},
    {"name": "Esi", "score": 50},
]
for student in students:
    student["passed"] = student["score"] >= 50
    if student["passed"]:
        print(student["name"])
```

Output:

```text
Ama
Esi
```

5. The grouping pattern with a set, so repeats don't count:

```python
sightings = [("North", "aphid"), ("South", "moth"), ("North", "moth"), ("North", "aphid")]
species_at = {}
for site, species in sightings:
    if site not in species_at:
        species_at[site] = set()
    species_at[site].add(species)
for site, species in species_at.items():
    print(site, len(species))
```

Output:

```text
North 2
South 1
```

</details>

## Lesson 7: Comprehensions

<details><summary>Show answers</summary>

1. `[0, 2, 4, 6]`.
2. `result = [word.lower() for word in ["Maize", "Rice"]]`
3. The calculation goes first:

```python
print([round(celsius * 9 / 5 + 32, 1) for celsius in [18, 25, 31, 22]])
```

Output:

```text
[64.4, 77.0, 87.8, 71.6]
```

4. The filter goes last:

```python
print([code for code in ["S1", "X9", "S2"] if code.startswith("S")])
```

Output:

```text
['S1', 'S2']
```

5. The set supplies each base once. Here it is sorted, so the order is always the same:

```python
sequence = "GATTACA"
print({base: sequence.count(base) for base in sorted(set(sequence))})
```

Output:

```text
{'A': 3, 'C': 1, 'G': 1, 'T': 2}
```

</details>

## Lesson 8: Sorting and choosing

<details><summary>Show answers</summary>

1. `sorted(x)` gives a new list. `x.sort()` changes `x` itself and gives back `None`.
2. (a) Tuple, (b) dictionary, (c) set, (d) list.
3. Sort, then slice:

```python
print(sorted([9, 4, 7, 1, 8])[:3])
```

Output:

```text
[1, 4, 7]
```

4. Put the score first in each pair:

```python
scores = {"Ama": 71, "Kofi": 85, "Esi": 64}
for score, name in sorted([(s, n) for n, s in scores.items()], reverse=True):
    print(name, score)
```

Output:

```text
Kofi 85
Ama 71
Esi 64
```

5. `//` finds the middle position. An even count needs the two middle values:

```python
for values in [[7, 3, 9, 1, 5], [7, 3, 9, 1]]:
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        print(ordered[middle])
    else:
        print((ordered[middle - 1] + ordered[middle]) / 2)
```

Output:

```text
5
5.0
```

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. It adds a second name for the same list. Use `.copy()`.
2. When a few values belong together and shouldn't change.
3. It gives 0 when the key is missing, instead of stopping with an error.
4. `set()`. Writing `{}` makes a dictionary.
5. It sets `x` to `None`.

**Debugging.** The empty list is created on every pass, which wipes the earlier values. And the second loop needs `.items()`:

```python
plots = [("A", 4.0), ("B", 3.0), ("A", 5.0)]
groups = {}
for variety, value in plots:
    if variety not in groups:
        groups[variety] = []
    groups[variety].append(value)
for variety, values in groups.items():
    print(variety, sum(values) / len(values))
```

Output:

```text
A 4.5
B 3.0
```

**Mini-project**

```python
plots = [
    {"variety": "A", "yield_t_ha": 4.2},
    {"variety": "B", "yield_t_ha": 3.6},
    {"variety": "C", "yield_t_ha": 5.0},
    {"variety": "A", "yield_t_ha": 4.6},
    {"variety": "B", "yield_t_ha": -99},
    {"variety": "C", "yield_t_ha": 4.6},
]

valid = [plot for plot in plots if plot["yield_t_ha"] != -99]
print(f"Missing: {len(plots) - len(valid)}")

groups = {}
for plot in valid:
    variety = plot["variety"]
    if variety not in groups:
        groups[variety] = []
    groups[variety].append(plot["yield_t_ha"])

means = [(sum(values) / len(values), variety) for variety, values in groups.items()]
for mean, variety in sorted(means, reverse=True):
    print(f"{variety}: {mean:.2f} t/ha from {len(groups[variety])} plots")
```

Output:

```text
Missing: 1
C: 4.80 t/ha from 2 plots
A: 4.40 t/ha from 2 plots
B: 3.60 t/ha from 1 plots
```

The steps are filter, group, summarise, sort. You will follow the same steps with pandas in Stage 12.

**Extension.** Inside the last loop, set `word = "plots"`, then add `if len(groups[variety]) == 1: word = "plot"` (on two lines), and use `{word}` in the f-string.

</details>
