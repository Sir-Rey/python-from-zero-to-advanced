# Lesson 2: Nested conditions

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/02-control-flow/02-nested-conditions.ipynb)

## Learning objectives

- Place one `if` inside another.
- Recognise when nesting is unnecessary.

## Introduction

Some questions only make sense after another has been answered. You ask "which pest?" only if there **is** a pest.

## The idea in plain English

A **nested** condition is an `if` inside another `if`, like a box inside a box. Python opens the inner box only if it has opened the outer one.

## Why it matters

Identification keys in biology work this way: each answer leads to the next question. But deep nesting is hard to read, so it helps to know when to avoid it.

## Syntax and simple example

```python
has_spots = True
spot_colour = "orange"

if has_spots:
    if spot_colour == "orange":
        print("Possible rust: send a sample")
    else:
        print("Other leaf spot: keep watching")
else:
    print("No spots found")
```

Output:

```text
Possible rust: send a sample
```

**Line by line:** `has_spots` is already a Boolean, so there is no need for `== True`. The inner `if` is indented 4 spaces, and its block 8. The inner `else` lines up with the inner `if`, and the outer `else` with the outer one. **Alignment decides which `else` belongs to which `if`.**

## Flattening

If the inner `if` has nothing beside it, `and` is simpler. These two do the same:

```python
temp = 28
humidity = 85

if temp > 25:
    if humidity > 80:
        print("Disease risk")

if temp > 25 and humidity > 80:
    print("Disease risk")
```

Output:

```text
Disease risk
Disease risk
```

You can also deal with problems first, so that the main case isn't buried:

```python
moisture = 140

if moisture < 0 or moisture > 100:
    print("Sensor error")
elif moisture < 20:
    print("Irrigate")
else:
    print("Wait")
```

Output:

```text
Sensor error
```

## Common mistakes

- **An `else` at the wrong indentation.** The program runs, but the `else` answers the wrong question.
- **More than two or three levels.** Try `and`, `elif` or handling problems first.
- **Writing `if has_spots == True:`.** It works, but `if has_spots:` is clearer.

## Practical applications

Simple diagnosis guides, equipment checks and sorting samples by several features.

## Exercises

**Level 1**

1. In the first example, what prints if `has_spots = False` and `spot_colour = "orange"`?
2. Rewrite this without nesting:

```python exercise
if age_days > 21:
    if height_cm > 15:
        print("Transplant")
```

**Level 2**

3. Ask whether an animal has feathers (yes or no). If yes, ask whether it can fly and print "Maybe a hawk" or "Maybe a chicken". If no, print "Not a bird".

## Challenge

4. Write irrigation advice using `moisture` and `rain_expected`. Below 20 with no rain: "Irrigate now". Below 20 with rain: "Wait for rain". 20 to 60: "No action". Above 60: "Check drainage". Write it once nested and once flat. Which is clearer?

## Summary

Nest when the second question depends on the first. Otherwise, combine conditions with `and`.

## Further reading

- [The Zen of Python](https://peps.python.org/pep-0020/) (look for "Flat is better than nested")

[← Previous](01-if-elif-else.md) | [Stage overview](../README.md) | [Next: for loops →](03-for-loops.md)
