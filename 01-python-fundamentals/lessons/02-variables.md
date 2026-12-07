# Lesson 2: Variables and names

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/02-variables.ipynb)

## Learning objectives

- Store a value in a variable and change it.
- Choose clear, valid names.
- Find out a value's type.

## Introduction

So far your programs have forgotten every value as soon as they used it. A **variable** is a name attached to a value, so you can use the value again.

## The idea in plain English

Think of a label tied to a plant. The label is the name, and the plant is the value. You can move the label to another plant later.

## Why it matters

Compare `print(172 - 158)` with `print(height_july - height_june)`. The second explains itself. And if a value changes, you update it in one place.

## Syntax

```text
name = value
```

Read `=` as "**is set to**", not "equals". Python works out the right side first, then attaches the name on the left.

## Simple examples

```python
plant_height_cm = 158
print(plant_height_cm)

plant_height_cm = plant_height_cm + 14
print(plant_height_cm)
```

Output:

```text
158
172
```

**Line by line**

1. The name `plant_height_cm` is attached to 158.
2. No quotation marks, so Python prints the value and not the name.
3. Python works out the right side (158 + 14 = 172), then moves the name to 172. As algebra this would make no sense. As an instruction it does.
4. Prints the new value.

`plant_height_cm += 14` is a common shortcut for the third instruction.

## Data types

Every value has a **type**, which decides what you can do with it. `type()` tells you what it is.

```python
print(type(42))
print(type(6.5))
print(type("Sorghum"))
print(type(True))
```

Output:

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

| Type | Meaning | Example |
|---|---|---|
| `int` | Integer, a whole number | `42` |
| `float` | Number with a decimal point | `6.5` |
| `str` | String, meaning text | `"Sorghum"` |
| `bool` | Boolean, either true or false | `True` |

Read `class` as "type" for now.

## Naming rules and conventions

**Rules** (Python insists): use letters, digits and underscores. Don't start with a digit. Don't use Python's own words, such as `if` or `for`.

**Conventions** (people expect): use small letters with underscores, called `snake_case`. Include units where they help. Write fixed values in capitals: `SQUARE_METRES_PER_HECTARE = 10_000`. The underscore inside the number only makes it easier to read.

> **Coming from R?** Use `=` where R uses `<-`. Names can't contain dots, so `plant.height` becomes `plant_height`.

## Common mistakes

```python error
plant_height = 158
print(plant_heigth)
```

Output:

```text
NameError: name 'plant_heigth' is not defined. Did you mean: 'plant_height'?
```

Others: using a name before setting it, and calling a variable `print` or `type`, which hides the built-in tool of that name.

## Practical applications

Put all the settings of an analysis in named variables at the top of the script. Anyone can then see and change them.

## Exercises

**Level 1**

1. Which names are valid: `leaf_area`, `2nd_plot`, `plot-2`, `plot_2`, `for`?
2. What does this print?

```python exercise
a = 5
b = a
a = 9
print(b)
```

**Level 2**

3. Store a plot's length (8) and width (5) in well-named variables, then print its area.

## Challenge

4. Set `first = "A"` and `second = "B"`. Swap their values without typing `"A"` or `"B"` again.

## Summary

`name = value` attaches a name to a value. Use descriptive `snake_case` names. Every value has a type.

## Further reading

- [PEP 8: Naming conventions](https://peps.python.org/pep-0008/#naming-conventions)

[← Previous](01-syntax-and-comments.md) | [Stage overview](../README.md) | [Next: Numbers →](03-numbers.md)
