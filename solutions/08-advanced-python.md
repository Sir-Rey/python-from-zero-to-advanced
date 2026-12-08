# Solutions: Stage 08

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Mutability

<details><summary>Show answers</summary>

1. The dictionary and the set.
2. `[[1, 9], [2]]`. The inner lists are shared, but the outer list is not.
3. Build a new list:

```python
def without_missing(readings):
    return [value for value in readings if value is not None]


original = [21, None, 24]
assert without_missing(original) == [21, 24]
assert original == [21, None, 24]
print("OK")
```

Output:

```text
OK
```

4. The comprehension makes a new row each time: `[[0] * 3 for _ in range(3)]`.
5. Copy first, then change the copy:

```python
import copy


def update_plot(plot, **changes):
    updated = copy.deepcopy(plot)
    updated.update(changes)
    return updated


plot = {"name": "A1", "yields": [4.2]}
changed = update_plot(plot, name="B1")
changed["yields"].append(9)
print(plot, changed)
```

Output:

```text
{'name': 'A1', 'yields': [4.2]} {'name': 'B1', 'yields': [4.2, 9]}
```

</details>

## Lesson 2: Unpacking and comprehensions

<details><summary>Show answers</summary>

1. `['T', 'G', 'C']`.
2. `{'x': 2}`.
3 and 4. The first chooses a value, and the second uses two loops:

```python
print([n if n > 0 else 0 for n in [3, -1, 4]])
print(len([a + b for a in "ATGC" for b in "ATGC"]))
```

Output:

```text
[3, 0, 4]
16
```

5. `zip(*grid)` spreads the rows out as separate arguments, then pairs up their items:

```python
grid = [[1, 2, 3], [4, 5, 6]]
print([[row[i] for row in grid] for i in range(3)])
print([list(column) for column in zip(*grid)])
```

Output:

```text
[[1, 4], [2, 5], [3, 6]]
[[1, 4], [2, 5], [3, 6]]
```

</details>

## Lesson 3: Iterators

<details><summary>Show answers</summary>

1. `next`.
2. `[]`. The zip object was already used up.
3 and 4. Let `itertools` do the work:

```python
from itertools import combinations, product

print(len(list(combinations("ABCD", 2))))
plots = list(product("ABC", ["none", "net"], range(1, 5)))
print(len(plots), plots[0])
```

Output:

```text
6
24 ('A', 'none', 1)
```

5. Move ahead by n each time:

```python
class EveryNth:
    def __init__(self, items, n):
        self.items = items
        self.n = n
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.items):
            raise StopIteration
        item = self.items[self.position]
        self.position += self.n
        return item


print(list(EveryNth([10, 20, 30, 40, 50], 2)))
```

Output:

```text
[10, 30, 50]
```

</details>

## Lesson 4: Generators

<details><summary>Show answers</summary>

1. `return` ends the function. `yield` gives a value and pauses.
2. No, it is a generator.
3 and 4. Don't forget the last FASTA sequence, which has no `>` after it:

```python
def evens(limit):
    for n in range(0, limit + 1, 2):
        yield n


def read_fasta(lines):
    name, parts = None, []
    for line in lines:
        line = line.strip()
        if line.startswith(">"):
            if name is not None:
                yield name, "".join(parts)
            name, parts = line[1:], []
        elif line:
            parts.append(line)
    if name is not None:
        yield name, "".join(parts)


print(list(evens(6)))
print(list(read_fasta([">g1", "ATG", "CC", ">g2", "TTA"])))
```

Output:

```text
[0, 2, 4, 6]
[('g1', 'ATGCC'), ('g2', 'TTA')]
```

5. A `deque` with `maxlen` drops the oldest value automatically (more in Stage 09):

```python
from collections import deque


def moving_average(values, size):
    window = deque(maxlen=size)
    for value in values:
        window.append(value)
        if len(window) == size:
            yield sum(window) / size


print(list(moving_average([3, 6, 9, 12], 3)))
```

Output:

```text
[6.0, 9.0]
```

</details>

## Lesson 5: Closures and functional tools

<details><summary>Show answers</summary>

1. The variables from the function in which it was created.
2. `[x + 1 for x in nums]`
3 and 4. `reduce` keeps whichever word is longer:

```python
from functools import reduce


def make_greeter(greeting):
    return lambda name: f"{greeting}, {name}"


print(make_greeter("Hello")("Ama"))
print(reduce(lambda a, b: a if len(a) >= len(b) else b, ["rice", "sorghum", "maize"]))
```

Output:

```text
Hello, Ama
sorghum
```

5. The inner function remembers the list of functions:

```python
def compose(*functions):
    def combined(value):
        for function in functions:
            value = function(value)
        return value

    return combined


clean = compose(str.strip, str.lower, len)
print(clean("  Maize "))
```

Output:

```text
5
```

</details>

## Lesson 6: Decorators

<details><summary>Show answers</summary>

1. `f = timed(f)`, written after the function.
2. From the bottom up.
3 and 4. A dictionary or `nonlocal` can hold the count:

```python
from functools import wraps


def shout(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs).upper()

    return wrapper


def count_calls(function):
    count = 0

    @wraps(function)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"call {count}")
        return function(*args, **kwargs)

    return wrapper


@count_calls
@shout
def greet(name):
    return f"hello {name}"


print(greet("Ama"))
print(greet("Kofi"))
```

Output:

```text
call 1
HELLO AMA
call 2
HELLO KOFI
```

5. Three layers, because it has a setting:

```python
from functools import wraps


def round_result(decimals):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            return round(function(*args, **kwargs), decimals)

        return wrapper

    return decorator


@round_result(2)
def divide(a, b):
    return a / b


print(divide(10, 3))
```

Output:

```text
3.33
```

</details>

## Lesson 7: Context managers

<details><summary>Show answers</summary>

1. `__exit__`.
2. The setup from the clean-up.
3 and 4. Two ways to write the same thing:

```python
from contextlib import contextmanager


class Door:
    def __enter__(self):
        print("open")

    def __exit__(self, error_type, error, traceback):
        print("closed")


@contextmanager
def door():
    print("open")
    try:
        yield
    finally:
        print("closed")


with Door():
    print("walk in")
with door():
    print("walk in again")
```

Output:

```text
open
walk in
closed
open
walk in again
closed
```

5. If an error happens inside the block, the line after `yield` never runs, so the real file is untouched:

```python
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def safe_write(path):
    temporary = path.with_name(path.name + ".tmp")
    try:
        with open(temporary, "w", encoding="utf-8") as file:
            yield file
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


path = Path("results.txt")
path.write_text("old", encoding="utf-8")
try:
    with safe_write(path) as file:
        file.write("half finis")
        raise RuntimeError("power cut")
except RuntimeError:
    print(path.read_text(encoding="utf-8"))

with safe_write(path) as file:
    file.write("new")
print(path.read_text(encoding="utf-8"))
```

Output:

```text
old
new
```

</details>

## Lesson 8: Type hints and enums

<details><summary>Show answers</summary>

1. The function returns a list of strings.
2. No. Only a type checker warns you.
3. `def longest(words: list[str]) -> str:`
4. Loop over the enum:

```python
from enum import Enum


class GrowthStage(Enum):
    SEEDLING = 1
    VEGETATIVE = 2
    FLOWERING = 3
    MATURE = 4


print([stage.name for stage in GrowthStage])
```

Output:

```text
['SEEDLING', 'VEGETATIVE', 'FLOWERING', 'MATURE']
```

5. Creating the enum from text checks it at the same time:

```python
from dataclasses import dataclass
from enum import Enum


class Protection(Enum):
    NONE = "none"
    NET = "net"


@dataclass
class Plot:
    number: int
    protection: Protection


def load(rows: list[dict[str, str]]) -> tuple[list[Plot], list[dict[str, str]]]:
    plots, rejected = [], []
    for row in rows:
        try:
            plots.append(Plot(int(row["plot"]), Protection(row["protection"])))
        except ValueError:
            rejected.append(row)
    return plots, rejected


plots, rejected = load([{"plot": "1", "protection": "net"}, {"plot": "2", "protection": "nett"}])
print(len(plots), plots[0].protection.name, rejected)
```

Output:

```text
1 NET [{'plot': '2', 'protection': 'nett'}]
```

</details>

## Lesson 9: Regular expressions

<details><summary>Show answers</summary>

1. Exactly two digits.
2. `fullmatch`.
3 and 4. The hours are 00 to 19 or 20 to 23:

```python
import re

print([int(n) for n in re.findall(r"\d+", "Plots 3, 12 and 7 were flooded")])
for text in ["08:30", "23:59", "24:00", "8:30"]:
    print(text, bool(re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", text)))
```

Output:

```text
[3, 12, 7]
08:30 True
23:59 True
24:00 False
8:30 False
```

5. `\s*` allows the extra space:

```python
import re

records, problems = [], []
for line in ["A1: 4.2 t/ha", "B12 : 3 t/ha", "broken line"]:
    match = re.fullmatch(r"([A-Z]\d+)\s*:\s*(\d+\.?\d*) t/ha", line)
    if match:
        records.append((match[1], float(match[2])))
    else:
        problems.append(line)
print(records, problems)
```

Output:

```text
[('A1', 4.2), ('B12', 3.0)] ['broken line']
```

</details>

## Lesson 10: Dates and times

<details><summary>Show answers</summary>

1. A `timedelta`.
2. `%B`.
3 and 4. Convert before you sort:

```python
from datetime import date, datetime, timedelta

print(f"{date(2026, 6, 20) + timedelta(days=115):%d %B %Y}")
days = [datetime.strptime(text, "%d/%m/%Y").date() for text in ["14/06/2026", "02/10/2025"]]
print([str(day) for day in sorted(days)])
```

Output:

```text
13 October 2026
['2025-10-02', '2026-06-14']
```

5. The first ten characters are the date:

```python
from datetime import date

names = ["2026-06-14_plot3.jpg", "2026-07-01_plot1.jpg", "2026-06-20_plot2.jpg"]
counts = {}
for name in names:
    month = f"{date.fromisoformat(name[:10]):%B %Y}"
    counts[month] = counts.get(month, 0) + 1
print(counts)
```

Output:

```text
{'June 2026': 2, 'July 2026': 1}
```

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. When the data is nested, because the inner objects are still shared.
2. It is an iterator, and it has run out.
3. The list is built in full at once. The generator gives one item at a time.
4. It replaces the function with a wrapped version.
5. No.
6. It is unambiguous, and it sorts correctly even as text.

**Debugging.** The wrapper needs `*args` as a parameter, and must return the result:

```python
def doubled(function):
    def wrapper(*args):
        return function(*args) * 2

    return wrapper


@doubled
def add(a, b):
    return a + b


print(add(2, 3))
```

Output:

```text
10
```

**Mini-project**

```python
import re
from dataclasses import dataclass
from datetime import datetime
from enum import Enum

PATTERN = re.compile(r"(\d{4}-\d{2}-\d{2}_\d{4})_plot(\d+)_(none|net)\.jpg")


class Protection(Enum):
    NONE = "none"
    NET = "net"


@dataclass
class Photo:
    taken: datetime
    plot: int
    protection: Protection


def parse_name(name: str) -> Photo | None:
    """Return the details in a file name, or None."""
    match = PATTERN.fullmatch(name)
    if match is None:
        return None
    try:
        taken = datetime.strptime(match[1], "%Y-%m-%d_%H%M")
    except ValueError:
        return None
    return Photo(taken, int(match[2]), Protection(match[3]))


def read_photos(names):
    """Yield a Photo for each valid name."""
    for name in names:
        photo = parse_name(name)
        if photo is not None:
            yield photo


def days_covered(photos: list[Photo]) -> int:
    """Return the days from the first photo to the last."""
    days = [photo.taken.date() for photo in photos]
    return (max(days) - min(days)).days


names = [
    "2026-06-14_0830_plot3_net.jpg",
    "2026-06-20_1715_plot12_none.jpg",
    "holiday.jpg",
    "2026-13-40_0830_plot3_net.jpg",
]
photos = list(read_photos(names))
assert len(photos) == 2
assert days_covered(photos) == 6
print(photos[0].plot, photos[0].protection.name, photos[0].taken)
```

Output:

```text
3 NET 2026-06-14 08:30:00
```

The fourth name fits the pattern, but month 13 doesn't exist. The regex checks the **shape**, and `strptime` checks the **meaning**.

</details>
