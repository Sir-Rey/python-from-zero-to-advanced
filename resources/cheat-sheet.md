# Cheat sheet: Stages 00 to 02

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

| Error | Usual cause |
|---|---|
| `SyntaxError` | Missing bracket, quotation mark or colon |
| `IndentationError` | Wrong spaces at the start of a line |
| `NameError` | Misspelled name, or used before it was set |
| `TypeError` | Mixing types, such as text + number |
| `ValueError` | Converting unsuitable text, such as `int("3.5")` |
| `IndexError` | Position doesn't exist |
| `ZeroDivisionError` | Dividing by zero |
