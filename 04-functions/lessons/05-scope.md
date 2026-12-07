# Lesson 5: Scope

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/05-scope.ipynb)

## Learning objectives

- Explain local and global variables.
- Predict which value a name refers to.
- Write functions that don't depend on outside variables.

## Introduction

You create a variable inside a function, then try to print it outside, and Python says it doesn't exist. That isn't a fault. It is **scope**: the part of a program where a name can be used.

## The idea in plain English

A function is a room with a one-way window. From inside, you can see out. From outside, you can't see in. When the function ends, the room is emptied.

- A **local** variable is created inside a function.
- A **global** variable is created outside all functions.

## Why it matters

Scope lets you use a simple name like `total` in ten functions without them interfering with each other.

## Local variables

```python error
def count_seeds():
    total = 50


count_seeds()
print(total)
```

Output:

```text
NameError: name 'total' is not defined
```

`total` existed only while the function ran. To get the value out, `return` it.

## Same name, different variables

```python
total = 100


def count_seeds():
    total = 50
    return total


print(count_seeds())
print(total)
```

Output:

```text
50
100
```

Assigning inside the function creates a new local `total`. The global one is untouched.

## Reading a global

```python
SQUARE_METRES_PER_HECTARE = 10_000


def to_hectares(area_m2):
    return area_m2 / SQUARE_METRES_PER_HECTARE


print(to_hectares(2500))
```

Output:

```text
0.25
```

Functions can read globals. That's fine for constants, which never change and are written in capitals.

> There is a `global` keyword that lets a function change a global variable. Avoid it. It makes programs hard to follow, because any function might have changed the value.

> **Coming from R?** R functions behave the same way. Python's `global` is similar to `<<-`, and both are best avoided.

## Common mistakes

**Reading and then assigning the same name:**

```python error
count = 0


def add_one():
    count = count + 1


add_one()
```

Output:

```text
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

Because the function assigns to `count`, Python treats it as local everywhere in that function. It has no value yet when the line tries to read it. The fix is to pass the value in and return the new one:

```python
def add_one(count):
    return count + 1


count = 0
count = add_one(count)
print(count)
```

Output:

```text
1
```

**Changing a list that was passed in.** A list isn't copied on the way in, so changes inside the function are visible outside:

```python
def remove_first(values):
    values.pop(0)


heights = [142, 165, 158]
remove_first(heights)
print(heights)
```

Output:

```text
[165, 158]
```

`.pop(0)` removes the first item. If you don't want this side effect, work on `values.copy()`.

**Relying on old notebook variables.** In a notebook, a function may work only because of a variable from an earlier cell. Pass in everything it needs.

## Practical applications

A function that uses only its parameters can be moved to another project and will still work.

## Exercises

**Level 1**

1. What does this print?

```python exercise
x = 1


def change():
    x = 2


change()
print(x)
```

2. Which variables can a function see: local, global or both?

**Level 2**

3. Rewrite this so that the function uses no global variables:

```python exercise
price = 4
weight = 10


def cost():
    return price * weight


print(cost())
```

## Challenge

4. Write `without_lowest(values)` that returns the list without its smallest value and leaves the original list unchanged. Show that it does.

## Summary

Variables made inside a function stay inside. Pass values in and return results out. Keep globals for constants.

## Further reading

- [Python FAQ: Rules for local and global variables](https://docs.python.org/3/faq/programming.html#what-are-the-rules-for-local-and-global-variables-in-python)

[← Previous](04-args-and-kwargs.md) | [Stage overview](../README.md) | [Next: Built-in functions and lambda →](06-builtins-and-lambda.md)
