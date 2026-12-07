# Solutions: Stage 01

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Syntax and comments

<details><summary>Show answers</summary>

1. `B`. Everything after a `#` is ignored.
2. `print("Harvest complete")`, with a small p.
3. One answer:

```python
# 24 hours, each with 60 minutes of 60 seconds
print(24 * 60 * 60)
print("seconds in a day")
```

Output:

```text
86400
seconds in a day
```

4. It helps you find which line causes a problem. In finished work, old code confuses readers, and Git already keeps the old versions.

</details>

## Lesson 2: Variables

<details><summary>Show answers</summary>

1. `leaf_area` and `plot_2`. The others start with a digit, contain a hyphen, or are one of Python's own words.
2. `5`. `b = a` attached `b` to the value 5. Moving `a` to 9 later doesn't affect `b`.
3. Include the units in the names:

```python
plot_length_m = 8
plot_width_m = 5
print(plot_length_m * plot_width_m)
```

Output:

```text
40
```

4. Use a third name to hold one value, so it isn't lost:

```python
first = "A"
second = "B"
temporary = first
first = second
second = temporary
print(first, second)
```

Output:

```text
B A
```

Python also allows `first, second = second, first`. Stage 03 explains why that works.

</details>

## Lesson 3: Numbers

<details><summary>Show answers</summary>

1. `3.5`, `3`, `1`, `8`.
2. `(120 + 130 + 140) / 3`. Without brackets, only 140 is divided.
3. The brackets make the subtraction happen first:

```python
fahrenheit = 98.6
print(round((fahrenheit - 32) * 5 / 9, 1))
```

Output:

```text
37.0
```

4. Whole hours, then the remainder:

```python
minutes = 135
print(minutes // 60, "hours", minutes % 60, "minutes")
```

Output:

```text
2 hours 15 minutes
```

5. Find the growth first, then use it twice:

```python
start_cm = 12
end_cm = 30
growth_cm = end_cm - start_cm
print(growth_cm / 9)
print(growth_cm / start_cm * 100)
```

Output:

```text
2.0
150.0
```

</details>

## Lesson 4: Strings

<details><summary>Show answers</summary>

1. `S`, `u` and `Sorg`.
2. Methods return a new string. Nothing stored it. Write `name = name.strip()`.
3. `.capitalize()` makes the first letter large and the rest small:

```python
print("  soRGHum ".strip().capitalize())
```

Output:

```text
Sorghum
```

`.strip()` must come first. Otherwise the "first letter" is a space.

4. The year starts at index 3 and ends before 7:

```python
print("GH-2026-014"[3:7])
```

Output:

```text
2026
```

5. Count both letters and divide by the length:

```python
sequence = "ATTTGCAATA"
at_count = sequence.count("A") + sequence.count("T")
print(at_count / len(sequence) * 100)
```

Output:

```text
80.0
```

</details>

## Lesson 5: f-strings

<details><summary>Show answers</summary>

1. `2.718`.
2. Add the `f`: `print(f"The mean is {mean:.1f}")`.
3. The `%` format multiplies by 100 for you:

```python
germinated = 46
planted = 50
print(f"Germination: {germinated / planted:.1%}")
```

Output:

```text
Germination: 92.0%
```

4. Pad to four digits:

```python
image_number = 42
print(f"leaf_{image_number:04d}.png")
```

Output:

```text
leaf_0042.png
```

5. Use the same widths on every line:

```python
print(f"{'Crop':<10}{'Price':>8}{'Bags':>6}")
print(f"{'Maize':<10}{3.5:>8.2f}{12:>6}")
print(f"{'Sorghum':<10}{4.25:>8.2f}{8:>6}")
print(f"{'Rice':<10}{7:>8.2f}{20:>6}")
```

Output:

```text
Crop         Price  Bags
Maize         3.50    12
Sorghum       4.25     8
Rice          7.00    20
```

</details>

## Lesson 6: Input and conversion

<details><summary>Show answers</summary>

1. `str`. Input is always text.
2. `"45"`, then `9`.
3. Here the user typed 25:

<!-- stdin: 25 -->
```python
celsius = float(input("Celsius: "))
print(f"{celsius * 9 / 5 + 32:.1f} F")
```

Output:

```text
Celsius: 25
77.0 F
```

4. Both inputs are text, and Python can't multiply text by text. Convert each one. Here the user typed 2.50 and 4:

<!-- stdin: 2.50|4 -->
```python
price = float(input("Price per kg: "))
weight = float(input("Weight in kg: "))
print(f"Cost: {price * weight:.2f}")
```

Output:

```text
Price per kg: 2.50
Weight in kg: 4
Cost: 10.00
```

5. Here the user typed 80 and 71:

<!-- stdin: 80|71 -->
```python
planted = int(input("Seeds planted: "))
germinated = int(input("Seeds germinated: "))
print(f"Germination: {germinated / planted:.1%}")
```

Output:

```text
Seeds planted: 80
Seeds germinated: 71
Germination: 88.8%
```

Entering 0 seeds planted gives a `ZeroDivisionError`. In Stage 02 you will use `if` to prevent it.

</details>

## Lesson 7: Booleans and comparisons

<details><summary>Show answers</summary>

1. `True`, `False`, `True`, `False`.
2. The first sets x to 3. The second asks whether x is 3.
3. Here the user typed 5.8:

<!-- stdin: 5.8 -->
```python
ph = float(input("Soil pH: "))
print(f"Acidic: {ph < 7}")
```

Output:

```text
Soil pH: 5.8
Acidic: True
```

4. An even number leaves no remainder when divided by 2. Here the user typed 14:

<!-- stdin: 14 -->
```python
number = int(input("Whole number: "))
print(number % 2 == 0)
```

Output:

```text
Whole number: 14
True
```

</details>

## Lesson 8: Logical operators

<details><summary>Show answers</summary>

1. `False`, `True`, `False`.
2. `15 < temp < 30`.
3. "At least" and "including" both mean `>=` or `<=`:

```python
age_days = 24
height_cm = 18
print(age_days >= 21 and 15 <= height_cm <= 25)
```

Output:

```text
True
```

4. At least one is true, but not both:

```python
a = True
b = False
print((a or b) and not (a and b))
```

Output:

```text
True
```

Change `a` and `b` to test the rest. Both true or both false should give `False`.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. It is an instruction to attach a name to a value, not a statement that two things are equal.
2. `float`. The value is `2.0`.
3. `BCD`.
4. It is always text, and arithmetic needs numbers.
5. Decimals are stored approximately. Use `math.isclose`.
6. `"blue"` is treated as a condition of its own, and it always counts as true.

**Debugging.** The input isn't converted, `bag` should be `bags`, and the f-string has no `f`. Here the user typed 3:

<!-- stdin: 3 -->
```python
bags = int(input("Bags: "))
price = 12.50
total = bags * price
print(f"Total: {total:.2f}")
```

Output:

```text
Bags: 3
Total: 37.50
```

**Mini-project**

<!-- stdin: sorghum|5|3|6.3 -->
```python
variety = input("Variety: ").strip().capitalize()
length_m = float(input("Plot length (m): "))
width_m = float(input("Plot width (m): "))
grain_kg = float(input("Grain (kg): "))

area_m2 = length_m * width_m
yield_t_ha = (grain_kg / 1000) / (area_m2 / 10_000)

print(f"Variety: {variety}")
print(f"Area: {area_m2:.1f} m2")
print(f"Yield: {yield_t_ha:.2f} t/ha")
print(f"Within expected range: {1 <= yield_t_ha <= 10}")
```

Output (including what the user typed):

```text
Variety: sorghum
Plot length (m): 5
Plot width (m): 3
Grain (kg): 6.3
Variety: Sorghum
Area: 15.0 m2
Yield: 4.20 t/ha
Within expected range: True
```

**Extension.** `print(int(yield_t_ha * 1000 // 50))` converts tonnes to kg, then counts full bags.

</details>
