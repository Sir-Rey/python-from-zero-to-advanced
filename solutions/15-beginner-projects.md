# Solutions: beginner projects

Finish your own version first. These are examples, not the only right answers.

## Project 1: Calculator

<details><summary>Show solution</summary>

<!-- stdin: 12|/|5|quit -->
```python
def calculate(first, operator, second):
    """Return the result, or a message if it can't be calculated."""
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            return "Cannot divide by zero"
        return first / second
    return "Unknown operator"


assert calculate(2, "+", 3) == 5
assert calculate(12, "/", 5) == 2.4
assert calculate(1, "/", 0) == "Cannot divide by zero"
assert calculate(1, "?", 2) == "Unknown operator"

while True:
    entry = input("First number (or quit): ")
    if entry == "quit":
        break
    operator = input("Operator (+ - * /): ")
    second = float(input("Second number: "))
    print(f"Result: {calculate(float(entry), operator, second)}")
print("Goodbye")
```

Output (including what the user typed):

```text
First number (or quit): 12
Operator (+ - * /): /
Second number: 5
Result: 2.4
First number (or quit): quit
Goodbye
```

**Why it's built this way.** `calculate` doesn't use `input` or `print`, so it can be tested in one line. The unknown operator needs no condition: if Python gets that far, nothing else matched.

</details>

## Project 2: Temperature converter

<details><summary>Show solution</summary>

```python
import math


def to_celsius(value, unit):
    """Convert a temperature in C, F or K to Celsius."""
    if unit == "F":
        return (value - 32) * 5 / 9
    if unit == "K":
        return value - 273.15
    return value


def from_celsius(celsius, unit):
    """Convert a temperature in Celsius to C, F or K."""
    if unit == "F":
        return celsius * 9 / 5 + 32
    if unit == "K":
        return celsius + 273.15
    return celsius


def convert(value, from_unit, to_unit):
    """Convert between any two units, by way of Celsius."""
    return from_celsius(to_celsius(value, from_unit), to_unit)


def print_table(start, stop, step=10):
    """Print a table in all three units. The stop value is included."""
    print(f"{'C':>6}{'F':>8}{'K':>8}")
    for celsius in range(start, stop + 1, step):
        fahrenheit = convert(celsius, "C", "F")
        kelvin = convert(celsius, "C", "K")
        print(f"{celsius:>6.1f}{fahrenheit:>8.1f}{kelvin:>8.1f}")


assert math.isclose(convert(100, "C", "F"), 212)
assert math.isclose(convert(32, "F", "C"), 0, abs_tol=0.000001)
assert math.isclose(convert(0, "C", "K"), 273.15)
assert math.isclose(convert(-40, "F", "C"), -40)
print_table(0, 30)
```

Output:

```text
     C       F       K
   0.0    32.0   273.1
  10.0    50.0   283.1
  20.0    68.0   293.1
  30.0    86.0   303.1
```

**Why it's built this way.** Three units make six possible conversions. Going through Celsius needs only four formulas, and a new unit would add just two more. `stop + 1` makes `range` include the last value.

</details>

## Project 3: Guessing game

<details><summary>Show solution</summary>

This version uses a fixed secret, so you can compare the output. For the real game, use the commented line instead.

<!-- stdin: 50|500|25|42 -->
```python
import random


def check_guess(guess, secret):
    """Return "low", "high" or "correct"."""
    if guess < secret:
        return "low"
    if guess > secret:
        return "high"
    return "correct"


def play(secret, max_guesses=7):
    """Play one round."""
    used = 0
    while used < max_guesses:
        guess = int(input("Guess a number from 1 to 100: "))
        if guess < 1 or guess > 100:
            print("Please stay between 1 and 100")
            continue
        used += 1
        result = check_guess(guess, secret)
        if result == "correct":
            print(f"Correct! You needed {used} guesses.")
            return
        print(f"Too {result}")
    print(f"Out of guesses. The number was {secret}.")


play(42)
# play(random.randint(1, 100))
```

Output (including what the user typed):

```text
Guess a number from 1 to 100: 50
Too high
Guess a number from 1 to 100: 500
Please stay between 1 and 100
Guess a number from 1 to 100: 25
Too low
Guess a number from 1 to 100: 42
Correct! You needed 3 guesses.
```

**Why it's built this way.** The range check comes **before** `used += 1`, so a bad guess costs nothing. Because `play` receives the secret, you can test it with a known number.

</details>

## Project 4: Grade calculator

<details><summary>Show solution</summary>

```python
WEIGHTS = {"assignment": 0.30, "midterm": 0.20, "exam": 0.50}

students = {
    "Kofi": {"assignment": 60, "midterm": 45, "exam": 40},
    "Ama": {"assignment": 80, "midterm": 70, "exam": 90},
    "Esi": {"assignment": 70, "midterm": 75, "exam": 60},
}


def final_score(scores):
    """Return the weighted score, rounded to 1 decimal place."""
    total = 0
    for part, weight in WEIGHTS.items():
        total += scores[part] * weight
    return round(total, 1)


def letter_grade(score):
    """Return the letter grade for a score out of 100."""
    for letter, minimum in [("A", 80), ("B", 70), ("C", 60), ("D", 50)]:
        if score >= minimum:
            return letter
    return "F"


def print_report(students):
    """Print the class from highest to lowest, with a summary."""
    results = [(name, final_score(scores)) for name, scores in students.items()]
    results.sort(key=lambda result: result[1], reverse=True)
    for name, score in results:
        print(f"{name:<8}{score:>7.1f}  {letter_grade(score)}")

    finals = [score for name, score in results]
    passed = [score for score in finals if score >= 50]
    print(f"Class average: {sum(finals) / len(finals):.1f}")
    print(f"Passed: {len(passed)} of {len(finals)}")


assert letter_grade(79.9) == "B"
assert letter_grade(49.9) == "F"
print_report(students)
```

Output:

```text
Ama        83.0  A
Esi        66.0  C
Kofi       47.0  F
Class average: 65.3
Passed: 2 of 3
```

**Why it's built this way.** The weights live in one dictionary, so changing the rules means changing one line. `letter_grade` loops through the limits from highest to lowest and returns the first that fits.

</details>

## Project 5: Data summary

<details><summary>Show solution</summary>

```python
import statistics

records = [
    ("A", 140), ("B", 170), ("C", 120),
    ("A", 150), ("B", -99), ("C", 122),
    ("A", 160), ("B", 190), ("C", 1500),
]


def clean(records):
    """Return only the records with a possible height."""
    return [(variety, height) for variety, height in records if 1 <= height <= 400]


def group_heights(records):
    """Return a dictionary with a list of heights for each variety."""
    groups = {}
    for variety, height in records:
        if variety not in groups:
            groups[variety] = []
        groups[variety].append(height)
    return groups


def summarise(values):
    """Return the count, mean, min, max and standard deviation."""
    sd = None
    if len(values) >= 2:
        sd = statistics.stdev(values)
    return {
        "count": len(values),
        "mean": statistics.mean(values),
        "min": min(values),
        "max": max(values),
        "sd": sd,
    }


def print_report(records):
    """Clean the records and print a summary for each variety."""
    valid = clean(records)
    print(f"Removed {len(records) - len(valid)} of {len(records)} records")
    print("Variety  n   Mean     SD")

    summaries = [(v, summarise(h)) for v, h in group_heights(valid).items()]
    summaries.sort(key=lambda item: item[1]["mean"], reverse=True)
    for variety, stats in summaries:
        sd_text = "-"
        if stats["sd"] is not None:
            sd_text = f"{stats['sd']:.1f}"
        bar = "#" * int(stats["mean"] / 10)
        print(f"{variety:<8}{stats['count']:>2}{stats['mean']:>7.1f}{sd_text:>7}  {bar}")


assert clean([("A", 140), ("B", -99), ("C", 1500)]) == [("A", 140)]
assert group_heights([("A", 1), ("B", 2), ("A", 3)]) == {"A": [1, 3], "B": [2]}
assert summarise([140, 150, 160])["sd"] == 10
assert summarise([140])["sd"] is None
print_report(records)
```

Output:

```text
Removed 2 of 9 records
Variety  n   Mean     SD
B        2  180.0   14.1  ##################
A        3  150.0   10.0  ###############
C        2  121.0    1.4  ############
```

**Why it's built this way.** Each function does one step: clean, group, summarise, report. The standard deviation needs at least two values, so a single plant shows `-` instead of causing an error. Remember that the height limits of 1 and 400 cm are a scientific decision. State them whenever you report the results.

</details>
