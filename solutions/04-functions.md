# Solutions: Stage 04

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: What functions are

<details><summary>Show answers</summary>

1. `A`, `Hello`, `Hello`, on three lines.
2. Defining stores the instructions. Calling carries them out.
3. One definition, two calls:

```python
def print_line():
    print("-" * 30)


print_line()
print("Results")
print_line()
```

Output:

```text
------------------------------
Results
------------------------------
```

4. The fourth function uses the other three:

```python
def prepare():
    print("Prepare the soil")


def plant():
    print("Plant the seeds")


def harvest():
    print("Harvest the grain")


def run_season():
    prepare()
    plant()
    harvest()


run_season()
run_season()
```

Output:

```text
Prepare the soil
Plant the seeds
Harvest the grain
Prepare the soil
Plant the seeds
Harvest the grain
```

</details>

## Lesson 2: Parameters and return

<details><summary>Show answers</summary>

1. Arguments. The parameters are `length_m` and `width_m`.
2. `None`. The function works out 5 but never returns it.
3. Two known values make a good test:

```python
def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


print(to_fahrenheit(0), to_fahrenheit(100))
```

Output:

```text
32.0 212.0
```

4. Handle the empty list first:

```python
def mean(values):
    if len(values) == 0:
        return None
    return sum(values) / len(values)


print(mean([4, 6]), mean([]))
```

Output:

```text
5.0 None
```

5. One function can rely on another:

```python
def plot_area(length_m, width_m):
    return length_m * width_m


def yield_t_per_ha(grain_kg, length_m, width_m):
    hectares = plot_area(length_m, width_m) / 10_000
    return grain_kg / 1000 / hectares


print(f"{yield_t_per_ha(6.3, 5, 3):.2f}")
```

Output:

```text
4.20
```

</details>

## Lesson 3: Default and keyword arguments

<details><summary>Show answers</summary>

1. In `f(5)`, `a` is 5 and `b` is 2. In `f(b=1, a=9)`, `a` is 9 and `b` is 1.
2. Parameters with defaults must come last. Otherwise `f(5)` would be unclear.
3 and 4. The inner braces put `digits` into the format:

```python
def make_label(number, prefix="GH", digits=3):
    return f"{prefix}-{number:0{digits}d}"


print(make_label(7))
print(make_label(7, prefix="NG", digits=4))
```

Output:

```text
GH-007
NG-0007
```

5. Build the basic text, then add to it if asked:

```python
def summarise(values, decimals=1, show_count=False):
    mean = sum(values) / len(values)
    text = f"Mean: {mean:.{decimals}f}"
    if show_count:
        text += f" (n={len(values)})"
    return text


print(summarise([4.2, 3.6, 5.0]))
print(summarise([4.2, 3.6, 5.0], show_count=True))
```

Output:

```text
Mean: 4.3
Mean: 4.3 (n=3)
```

</details>

## Lesson 4: \*args and \*\*kwargs

<details><summary>Show answers</summary>

1. `(2, 3)`.
2. A dictionary.
3. With no arguments, the loop doesn't run and the result stays 0:

```python
def total(*numbers):
    result = 0
    for number in numbers:
        result += number
    return result


print(total(1, 2, 3), total())
```

Output:

```text
6 0
```

4. `show(*position)`.
5. Start with the id, then add the rest. `.update()` adds all the entries of another dictionary:

```python
def make_record(sample_id, **measurements):
    record = {"id": sample_id}
    record.update(measurements)
    return record


print(make_record("S1", ph=6.4, moisture=22))
```

Output:

```text
{'id': 'S1', 'ph': 6.4, 'moisture': 22}
```

</details>

## Lesson 5: Scope

<details><summary>Show answers</summary>

1. `1`. The function made its own local `x`.
2. Both.
3. Everything comes in through parameters:

```python
def cost(price, weight):
    return price * weight


print(cost(4, 10))
```

Output:

```text
40
```

4. Work on a copy. `min()` finds the smallest value (Lesson 6). You could also use `sorted(values)[0]`:

```python
def without_lowest(values):
    remaining = values.copy()
    remaining.remove(min(remaining))
    return remaining


scores = [7, 3, 9]
print(without_lowest(scores))
print(scores)
```

Output:

```text
[7, 9]
[7, 3, 9]
```

</details>

## Lesson 6: Built-in functions and lambda

<details><summary>Show answers</summary>

1. `True` and `False`.
2. `12`.
3. Without the key, `plot_12` would come first:

```python
names = ["plot_12", "plot_3", "plot_7"]
print(sorted(names, key=lambda name: int(name[5:])))
```

Output:

```text
['plot_3', 'plot_7', 'plot_12']
```

4. `min` with a key returns the whole tuple:

```python
students = [("Ama", 71), ("Esi", 64), ("Kofi", 85)]
print(min(students, key=lambda student: student[1]))
```

Output:

```text
('Esi', 64)
```

5. Tuples are compared item by item, so the name only matters in a tie:

```python
stock = [("maize", 3), ("rice", 5), ("bean", 3)]
print(sorted(stock, key=lambda item: (-item[1], item[0])))
```

Output:

```text
[('rice', 5), ('bean', 3), ('maize', 3)]
```

</details>

## Lesson 7: Recursion

<details><summary>Show answers</summary>

1. `if n <= 1: return 1`.
2. It never stops calling itself, until Python raises a `RecursionError`.
3 and 4. The loop is easier to read for a simple total:

```python
def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)


def sum_to_loop(n):
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


print(sum_to(4), sum_to_loop(4))
```

Output:

```text
10 10
```

5. The base case is an empty string:

```python
def reverse(text):
    if text == "":
        return ""
    return reverse(text[1:]) + text[0]


print(reverse("ATG"))
```

Output:

```text
GTA
```

In everyday code, use `text[::-1]`. The step of -1 walks backwards.

</details>

## Lesson 8: Modules

<details><summary>Show answers</summary>

1. `st.mean([1, 2, 3])`.
2. 1, 2 and 3.
3. `stdev` is the sample standard deviation, like `sd()` in R:

```python
import statistics

yields = [4.2, 3.6, 5.0]
print(f"{statistics.mean(yields):.2f}")
print(f"{statistics.stdev(yields):.2f}")
```

Output:

```text
4.27
0.70
```

4. Returning 0 for an empty sequence avoids dividing by zero. `None` would also be a fair choice:

```python
def gc_percent(sequence):
    """Return the percentage of G and C, or 0 for an empty sequence."""
    if sequence == "":
        return 0
    gc_count = sequence.count("G") + sequence.count("C")
    return gc_count / len(sequence) * 100


assert gc_percent("ATGC") == 50
assert gc_percent("AT") == 0
assert gc_percent("") == 0
print("All tests passed")
```

Output:

```text
All tests passed
```

5. Shuffle a fresh copy for each block. This is a randomised complete block design:

```python
import random

random.seed(2026)
treatments = ["control", "low", "high"]
for block in range(1, 5):
    layout = treatments.copy()
    random.shuffle(layout)
    print(f"Block {block}: {layout}")
```

Your order depends on the seed. Check that each block has all three treatments, and that running it again gives the same layout.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. `print` shows a value to people. `return` gives it back to the program.
2. All calls share the same list. Use `None`.
3. In a definition it collects arguments. In a call it spreads them out.
4. No. Return its value instead.
5. We are handing over the function itself, not calling it.
6. A base case, and a step that moves towards it.

**Debugging.** The `return` is inside the loop, so the function stops after the first value. And the f-string refers to the function without calling it:

```python
def mean(values):
    total = 0
    for value in values:
        total += value
    return total / len(values)


def report(values):
    print(f"Mean: {mean(values)}")


report([4, 5, 6])
```

Output:

```text
Mean: 5.0
```

**Mini-project**

```python
def clean(sequence):
    """Return the sequence in capitals, without spaces."""
    return sequence.replace(" ", "").upper()


def is_valid(sequence):
    """Return True if there is at least one letter and only A, T, G and C."""
    return len(sequence) > 0 and all(base in "ATGC" for base in sequence)


def count_bases(sequence):
    """Return a dictionary with the count of each base."""
    return {base: sequence.count(base) for base in "ATGC"}


def gc_percent(sequence, decimals=1):
    """Return the rounded percentage of bases that are G or C."""
    counts = count_bases(sequence)
    return round((counts["G"] + counts["C"]) / len(sequence) * 100, decimals)


def reverse_complement(sequence):
    """Return the complementary strand, read backwards."""
    pairs = {"A": "T", "T": "A", "G": "C", "C": "G"}
    result = ""
    for base in sequence:
        result = pairs[base] + result
    return result


assert clean(" at gc ") == "ATGC"
assert is_valid("ATGC")
assert not is_valid("ATXC")
assert not is_valid("")
assert count_bases("AATG") == {"A": 2, "T": 1, "G": 1, "C": 0}
assert gc_percent("ATG") == 33.3
assert gc_percent("ATG", decimals=0) == 33
assert reverse_complement("ATGC") == "GCAT"
assert reverse_complement("AAG") == "CTT"
print("All tests passed")
```

Output:

```text
All tests passed
```

In `reverse_complement`, each new base goes in **front**, which reverses the order. In `is_valid`, the length check is needed because `all()` of nothing is `True`.

**Extension**

```python
def find_all(sequence, pattern):
    """Return every position where the pattern starts."""
    positions = []
    for start in range(len(sequence) - len(pattern) + 1):
        if sequence[start : start + len(pattern)] == pattern:
            positions.append(start)
    return positions


print(find_all("ATGATGA", "ATG"))
```

Output:

```text
[0, 3]
```

</details>
