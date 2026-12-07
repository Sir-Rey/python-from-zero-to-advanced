# Cheat sheet: Stages 00 to 04

| Task | Colab or notebook | Script in VS Code |
|---|---|---|
| Run | `Shift+Enter` | ▷ at the top right |
| Stop | ■ beside the cell | `Ctrl+C` in the terminal panel |
| Save | File > Save a copy in Drive (Colab) | `Ctrl+S` |

```python
# Values
count = 12
height_cm = 158.5
crop = "Sorghum"
is_ready = True

# Arithmetic
print(17 / 5, 17 // 5, 17 % 5, 2 ** 3)

# Text
print(crop[0], crop[-1], crop[0:4], len(crop))
print(crop.upper(), crop.count("o"), crop.replace("S", "s"))
print(f"{crop}: {height_cm:.1f} cm")

# Convert
print(int("12"), float("3.5"), str(12))

# Decide
if count > 10 and is_ready:
    print("Go")
elif count == 10:
    print("Almost")
else:
    print("Wait")

# Repeat
for number in range(1, 4):
    print(number)

while count > 10:
    count -= 1
```

Output:

```text
3.4 3 2 8
S m Sorg 7
SORGHUM 1 sorghum
Sorghum: 158.5 cm
12 3.5 12
Go
1
2
3
```

## Collections and functions

```python
# Containers
heights = [142, 165, 158]
location = (5.65, -0.19)
yields = {"A": 4.2, "B": 3.6}
species = {"aphid", "moth"}

heights.append(171)
yields["C"] = 5.0
print(heights[:2], yields.get("Z", 0), "moth" in species)
print(sorted(heights, reverse=True), sum(heights), max(heights))
print([height / 100 for height in heights if height > 160])

for number, height in enumerate(heights[:2], start=1):
    print(number, height)
for variety, value in yields.items():
    print(variety, value)


# Functions
def plot_area(length_m, width_m=3):
    """Return the area in square metres."""
    return length_m * width_m


assert plot_area(5) == 15
print(plot_area(5, width_m=2))
print(max(yields.items(), key=lambda pair: pair[1]))
```

Output:

```text
[142, 165] 0 True
[171, 165, 158, 142] 636 171
[1.65, 1.71]
1 142
2 165
A 4.2
B 3.6
C 5.0
10
('C', 5.0)
```

## Errors

| Error | Usual cause |
|---|---|
| `SyntaxError` | Missing bracket, quotation mark or colon |
| `IndentationError` | Wrong spaces at the start of a line |
| `NameError` | Misspelled name, or used before it was set |
| `TypeError` | Mixing types, such as text + number |
| `ValueError` | Converting unsuitable text, such as `int("3.5")` |
| `IndexError` | Position doesn't exist |
| `KeyError` | Key isn't in the dictionary |
| `AssertionError` | An `assert` test failed |
| `ZeroDivisionError` | Dividing by zero |
