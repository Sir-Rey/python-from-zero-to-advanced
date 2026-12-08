# Solutions: Stage 06

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Errors and tracebacks

<details><summary>Show answers</summary>

1. (a) `ValueError`, (b) `IndexError`, (c) `TypeError`, (d) `KeyError`.
2. Logical errors.
3. `hot_days = 1` sets the count to 1 each time. It should be `hot_days += 1`, which gives 2.
4. For example: `len(5)`, `int("x")` and `"a".append("b")`.
5. The formula should be `46 / 50 * 100`. A percentage can't be above 100:

```python
germination = 46 / 50 * 100
assert 0 <= germination <= 100, f"impossible value {germination}"
print(germination)
```

Output:

```text
92.0
```

</details>

## Lesson 2: try and except

<details><summary>Show answers</summary>

1. `A`, `C`, `D`. The error skips `B`.
2. It also catches mistakes in your own code, such as misspelled names, and hides them.
3. Catch only the `IndexError`:

```python
def safe_get(items, index):
    """Return the item, or None if the position doesn't exist."""
    try:
        return items[index]
    except IndexError:
        return None


print(safe_get([5, 6], 1), safe_get([5, 6], 9))
```

Output:

```text
6 None
```

4. Count the problems instead of ignoring them:

```python
total = 0
invalid = 0
for text in ["3", "four", "5", ""]:
    try:
        total += float(text)
    except ValueError:
        invalid += 1
print(total, invalid)
```

Output:

```text
8.0 2
```

5. `continue` goes back to the question. Here the user typed `abc`, `20` and `6.5`:

<!-- stdin: abc|20|6.5 -->
```python
def read_number(prompt, low, high):
    """Ask until the user types a number from low to high."""
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("That is not a number.")
            continue
        if low <= value <= high:
            return value
        print(f"Please stay between {low} and {high}.")


print("Recorded", read_number("Soil pH: ", 0, 14))
```

Output (including what the user typed):

```text
Soil pH: abc
That is not a number.
Soil pH: 20
Please stay between 0 and 14.
Soil pH: 6.5
Recorded 6.5
```

</details>

## Lesson 3: else, finally and raise

<details><summary>Show answers</summary>

1. `try`, `else` and `finally`.
2. `A`, `C`, `D`.
3 and 4. The message includes the value that caused the problem:

```python
def set_ph(value):
    """Return the pH if it is possible."""
    if not 0 <= value <= 14:
        raise ValueError(f"pH must be from 0 to 14, got {value}")
    return value


for value in [6.5, 15, -1, 7]:
    try:
        print(set_ph(value))
    except ValueError as error:
        print(error)
```

Output:

```text
6.5
pH must be from 0 to 14, got 15
pH must be from 0 to 14, got -1
7
```

5. `isinstance` accepts a tuple of types:

```python
def mean(values):
    """Return the mean of a list of numbers."""
    if not values:
        raise ValueError("values is empty")
    for value in values:
        if not isinstance(value, (int, float)):
            raise TypeError(f"{value!r} is not a number")
    return sum(values) / len(values)


for values in [[4, 6], [], [4, "six"]]:
    try:
        print(mean(values))
    except (TypeError, ValueError) as error:
        print(type(error).__name__, "-", error)
```

Output:

```text
5.0
ValueError - values is empty
TypeError - 'six' is not a number
```

</details>

## Lesson 4: Debugging

<details><summary>Show answers</summary>

1. `x=5`.
2. After the halfway point.
3. Each word ends with a hidden `\n`, so `"weed\n" != "weed"` is true. Strip first:

```python
crops = ["maize\n", "weed\n", "rice\n"]
print([crop.strip() for crop in crops if crop.strip() != "weed"])
```

Output:

```text
['maize', 'rice']
```

4. The range starts at 1 and skips the first value. Looping over the values avoids the problem altogether:

```python
total = 0
for value in [10, 20, 30]:
    total += value
print(total)
```

Output:

```text
60
```

5. With a tie for first place, the second item from the end is the same value. A set removes the repeats:

```python
def second_largest(values):
    """Return the second-largest different value."""
    different = sorted(set(values))
    if len(different) < 2:
        raise ValueError("need at least two different values")
    return different[-2]


assert second_largest([5, 5, 3]) == 3
assert second_largest([1, 2, 3]) == 2
assert second_largest([-1, -5]) == -5
print("All tests passed")
```

Output:

```text
All tests passed
```

</details>

## Lesson 5: Defensive code

<details><summary>Show answers</summary>

1. The person can fix everything in one go.
2. For example: an empty list, one item, repeated values, negative numbers or a missing value.
3. Standardise, check, then return:

```python
def clean_site(text):
    """Return 'north' or 'south'."""
    site = text.strip().lower()
    if site not in {"north", "south"}:
        raise ValueError(f"unknown site {text!r}")
    return site


print(clean_site(" North "))
```

Output:

```text
north
```

4. Check for missing first, because an empty string isn't a number either:

```python
def check_damage(value):
    """Describe whether a damage percentage is usable."""
    if value.strip() == "":
        return "missing"
    try:
        number = float(value)
    except ValueError:
        return "not a number"
    if 0 <= number <= 100:
        return "ok"
    return "out of range"


print([check_damage(value) for value in ["12", "", "lots", "130"]])
```

Output:

```text
['ok', 'missing', 'not a number', 'out of range']
```

5. A dictionary holds the limits for each column:

```python
import csv

limits = {"height_cm": (1, 400), "bird_damage_pct": (0, 100), "yield_t_ha": (0, 15)}

with open("sorghum_trial.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        for column, (low, high) in limits.items():
            if row[column] == "":
                print(f"Plot {row['plot']}: {column} is missing")
            elif not low <= float(row[column]) <= high:
                print(f"Plot {row['plot']}: {column} is out of range")
```

Output:

```text
Plot 10: height_cm is missing
Plot 15: bird_damage_pct is missing
Plot 22: yield_t_ha is missing
```

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. A logical error.
2. The last line. The real cause is often higher up, in the code that passed in a bad value.
3. So that other, unexpected bugs aren't hidden.
4. Always, whether or not there was an error.
5. `raise` stops and reports a problem. `return None` hands back "nothing" and carries on.

**Debugging.** The value is never converted, so nothing fails. Converting raises a `ValueError`, not a `TypeError`. And `vaild` is misspelled. (`skipped = 1` happens to work here, but `+= 1` is right.)

```python
values = ["4.2", "n/a", "5.0"]
valid = []
skipped = 0
for value in values:
    try:
        valid.append(float(value))
    except ValueError:
        skipped += 1
print(f"Valid: {valid}")
print(f"Skipped: {skipped}")
```

Output:

```text
Valid: [4.2, 5.0]
Skipped: 1
```

**Mini-project**

```python
def check_value(text, low, high):
    """Return a description of the problem, or None."""
    if text.strip() == "":
        return "missing"
    try:
        value = float(text)
    except ValueError:
        return "not a number"
    if not low <= value <= high:
        return "out of range"
    return None


def check_rows(rows, limits):
    """Return (row number, column, problem) for every problem found."""
    report = []
    for number, row in enumerate(rows, start=1):
        for column, (low, high) in limits.items():
            if column not in row:
                raise ValueError(f"missing column: {column}")
            problem = check_value(row[column], low, high)
            if problem is not None:
                report.append((number, column, problem))
    return report


limits = {"height_cm": (1, 400), "damage_pct": (0, 100)}
rows = [
    {"height_cm": "150", "damage_pct": "12"},
    {"height_cm": "", "damage_pct": "120"},
    {"height_cm": "tall", "damage_pct": "0"},
]
assert check_value("150", 1, 400) is None
for line in check_rows(rows, limits):
    print(line)
```

Output:

```text
(2, 'height_cm', 'missing')
(2, 'damage_pct', 'out of range')
(3, 'height_cm', 'not a number')
```

A missing **value** goes in the report, because it is normal. A missing **column** raises an error, because then the whole file is probably wrong.

</details>
