# Solutions: Stage 02

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: if, elif and else

<details><summary>Show answers</summary>

1. `Warm`.
2. At most one. If there is an `else`, exactly one.
3. Here the user typed -4:

<!-- stdin: -4 -->
```python
number = int(input("Whole number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

Output:

```text
Whole number: -4
Negative
```

4 and 5. The validity check must come **first**. Otherwise a score of 150 would match `>= 80` and earn an A. Here the user typed 74:

<!-- stdin: 74 -->
```python
score = float(input("Score: "))
if score < 0 or score > 100:
    print("Invalid score")
elif score >= 80:
    print("A")
elif score >= 70:
    print("B")
elif score >= 60:
    print("C")
else:
    print("F")
```

Output:

```text
Score: 74
B
```

</details>

## Lesson 2: Nested conditions

<details><summary>Show answers</summary>

1. `No spots found`. The colour is never checked.
2. `if age_days > 21 and height_cm > 15:` followed by the indented `print("Transplant")`.
3. The second question is asked only when it makes sense. Here the user typed yes, then no:

<!-- stdin: yes|no -->
```python
feathers = input("Feathers? ")
if feathers == "yes":
    flies = input("Can it fly? ")
    if flies == "yes":
        print("Maybe a hawk")
    else:
        print("Maybe a chicken")
else:
    print("Not a bird")
```

Output:

```text
Feathers? yes
Can it fly? no
Maybe a chicken
```

4. The flat version first, then the nested one:

```python
moisture = 15
rain_expected = True

if moisture < 20 and rain_expected:
    print("Wait for rain")
elif moisture < 20:
    print("Irrigate now")
elif moisture <= 60:
    print("No action")
else:
    print("Check drainage")

if moisture < 20:
    if rain_expected:
        print("Wait for rain")
    else:
        print("Irrigate now")
elif moisture <= 60:
    print("No action")
else:
    print("Check drainage")
```

Output:

```text
Wait for rain
Wait for rain
```

Both are fine. The nested one checks `moisture < 20` once, and the flat one reads as a simple list of cases.

</details>

## Lesson 3: for loops

<details><summary>Show answers</summary>

1. 2, 6, 10.
2. Never. The start is already at the stop.
3. The stop number is left out, so use 13:

```python
for n in range(1, 13):
    print(f"7 x {n} = {7 * n}")
```

4. Total first, then divide after the loop:

```python
yields = [4.1, 3.8, 5.0, 4.5]
total = 0
for value in yields:
    total += value
print(f"{total / len(yields):.2f}")
```

Output:

```text
4.35
```

5. Add 1 whenever the base is G or C:

```python
gc_count = 0
for base in "ATGCGCTTAGC":
    if base == "G" or base == "C":
        gc_count += 1
print(gc_count)
```

Output:

```text
6
```

</details>

## Lesson 4: while loops

<details><summary>Show answers</summary>

1. `-2`. The values go 10, 6, 2, -2. The loop stops only once `n > 0` is false.
2. (a) `for`, (b) `while`.
3. Count down by subtracting:

```python
count = 5
while count > 0:
    print(count)
    count -= 1
print("Launch!")
```

Output:

```text
5
4
3
2
1
Launch!
```

4. Count the months as you go:

```python
savings = 0
months = 0
while savings < 2000:
    savings += 150
    months += 1
print(months)
```

Output:

```text
14
```

5. Check for `done` before converting to a number, and check the count before dividing. Here the user typed 150, 170 and done:

<!-- stdin: 150|170|done -->
```python
total = 0
count = 0
entry = input("Height or done: ")
while entry != "done":
    total += float(entry)
    count += 1
    entry = input("Height or done: ")

if count == 0:
    print("No heights entered")
else:
    print(f"{count} plants, mean {total / count:.1f} cm")
```

Output:

```text
Height or done: 150
Height or done: 170
Height or done: done
2 plants, mean 160.0 cm
```

</details>

## Lesson 5: break and continue

<details><summary>Show answers</summary>

1. 1, 2 and 4, on separate lines. 3 is skipped, and 5 ends the loop before printing.
2. A multiple of 4 leaves no remainder:

```python
for n in range(1, 21):
    if n % 4 == 0:
        continue
    print(n, end=" ")
```

3. Start at 101 and stop at the first match:

```python
number = 101
while True:
    if number % 17 == 0:
        break
    number += 1
print(number)
```

Output:

```text
102
```

4. A Boolean remembers whether any attempt worked. Here the user typed corn, then seed42:

<!-- stdin: corn|seed42 -->
```python
is_correct = False
for attempt in range(3):
    if input("Code: ") == "seed42":
        is_correct = True
        break

if is_correct:
    print("Access granted")
else:
    print("Locked")
```

Output:

```text
Code: corn
Code: seed42
Access granted
```

This is loop practice only. Real passwords are never written in the code.

</details>

## Lesson 6: Nested loops and patterns

<details><summary>Show answers</summary>

1. 20.
2. All the wells would appear on one line.
3. Same pattern as "largest", with `<`:

```python
temperatures = [-2, 4, -7, 1]
lowest = temperatures[0]
for temperature in temperatures:
    if temperature < lowest:
        lowest = temperature
print(lowest)
```

Output:

```text
-7
```

4. Repeating a string replaces the inner loop:

```python
for row in range(1, 5):
    print("#" * row)
```

Output:

```text
#
##
###
####
```

5. `:>4` gives each number the same width:

```python
for row in range(1, 6):
    for column in range(1, 6):
        print(f"{row * column:>4}", end="")
    print()
```

Output:

```text
   1   2   3   4   5
   2   4   6   8  10
   3   6   9  12  15
   4   8  12  16  20
   5  10  15  20  25
```

6. Use the position to look at both strings:

```python
first = "GATTACA"
second = "GACTATA"
differences = 0
for position in range(len(first)):
    if first[position] != second[position]:
        differences += 1
print(differences)
```

Output:

```text
2
```

This needs one loop, not two, because we compare matching positions only.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. Its block runs, and the rest of the chain is skipped.
2. 3, 5, 7.
3. In Colab, click ■ beside the cell. In VS Code, press `Ctrl+C` in the terminal panel.
4. `break` ends the loop. `continue` skips to the next pass.
5. Inside the loop, it would be reset to 0 on every pass.

**Debugging.** `break` should be `continue`, or everything after the first missing value is ignored. And the total should be divided by the number of **valid** readings, not all of them:

```python
readings = [20, -99, 22, 24]
total = 0
count = 0
for reading in readings:
    if reading == -99:
        continue
    total += reading
    count += 1
print(total / count)
```

Output:

```text
22.0
```

**Mini-project**

<!-- stdin: 150|900|170|160|done -->
```python
count = 0
total = 0
tallest = 0
shortest = 0

while True:
    entry = input("Height in cm (or done): ")
    if entry == "done":
        break
    height = float(entry)
    if height < 1 or height > 500:
        print("Ignored")
        continue
    if count == 0:
        tallest = height
        shortest = height
    count += 1
    total += height
    if height > tallest:
        tallest = height
    if height < shortest:
        shortest = height

if count == 0:
    print("No data")
else:
    print(f"Plants: {count}")
    print(f"Mean: {total / count:.1f} cm")
    print(f"Tallest: {tallest:.1f} cm")
    print(f"Shortest: {shortest:.1f} cm")
```

Output (including what the user typed):

```text
Height in cm (or done): 150
Height in cm (or done): 900
Ignored
Height in cm (or done): 170
Height in cm (or done): 160
Height in cm (or done): done
Plants: 3
Mean: 160.0 cm
Tallest: 170.0 cm
Shortest: 150.0 cm
```

The first valid height sets both `tallest` and `shortest`. Starting `shortest` at 0 and leaving it there would be a bug, because no plant is shorter than 0 cm.

</details>
