# Lesson 1: Why objects?

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/01-why-objects.ipynb)

## Learning objectives

- Explain the problem that OOP solves.
- Tell a class from an object.
- Create a simple class.

## Introduction

Before learning how to write a class, let's see why anyone would want one.

## The problem

Here is a plot as a dictionary, with functions that work on it:

```python
plot = {"name": "A1", "length_m": 5, "width_m": 3, "grain_kg": 6.3}


def area(plot):
    return plot["length_m"] * plot["width_m"]


print(area(plot))
```

Output:

```text
15
```

This works, and for a small program it's fine. But nothing connects the function to the data:

```python error continue
student = {"name": "Ama", "score": 71}
print(area(student))
```

Output:

```text
KeyError: 'length_m'
```

Nothing stops you from misspelling a key either:

```python continue
plot["lenght_m"] = 10
print(area(plot))
```

Output:

```text
15
```

You meant to change the length. Python quietly added a new key, and the area stayed the same. In a large program, such mistakes are hard to find.

## The idea in plain English

A **class** is a blueprint. An **object** is something built from it. One house plan can produce many houses, each with its own colour and owner.

You have been using objects all along. `"maize"` is an object of the class `str`, and `.upper()` is a function that belongs to it:

```python
crop = "maize"
print(type(crop))
print(crop.upper())
print(isinstance(crop, str))
```

Output:

```text
<class 'str'>
MAIZE
True
```

Now you will design your own types.

## Why it matters

A class says: "a plot has **these** facts, and can do **these** things." Everything about plots is in one place.

## Syntax

```text
class ClassName:
    contents of the class

my_object = ClassName()
```

Class names use `CapWords`: `Plot`, `SoilSample`.

## Simple examples

### An empty class

```python
class Plot:
    """One plot in a field trial."""


plot_1 = Plot()
plot_2 = Plot()
print(type(plot_1).__name__)
print(plot_1 is plot_2)
```

Output:

```text
Plot
False
```

**Line by line:** `class Plot:` defines the blueprint. `Plot()` builds an object from it. Calling it twice gives two separate objects. An object is also called an **instance** of its class.

### Objects hold values

```python continue
plot_1.name = "A1"
plot_1.length_m = 5
plot_2.name = "A2"
plot_2.length_m = 8

print(plot_1.name, plot_1.length_m)
print(plot_2.name, plot_2.length_m)
```

Output:

```text
A1 5
A2 8
```

A value stored on an object is an **attribute**. You reach it with a dot. Each object has its own. (The next lesson shows a better way to set them.)

### Objects can do things

```python
class Dog:
    """A dog that can bark."""

    def bark(self):
        print("Woof!")


rex = Dog()
rex.bark()
```

Output:

```text
Woof!
```

A function inside a class is a **method**. `self` means "this object". Python fills it in for you, so you write `rex.bark()` with nothing in the brackets.

## More examples

### self is the object before the dot

```python
class Plant:
    """A plant that can introduce itself."""

    def describe(self):
        print(f"I am {self.name}")


maize = Plant()
maize.name = "maize"
rice = Plant()
rice.name = "rice"

maize.describe()
rice.describe()
```

Output:

```text
I am maize
I am rice
```

In `maize.describe()`, `self` is `maize`. In `rice.describe()`, `self` is `rice`.

### What Python does behind the scenes

```python continue
maize.describe()
Plant.describe(maize)
```

Output:

```text
I am maize
I am maize
```

The two lines do the same. The first is the normal way to write it.

### A list of objects

```python continue
millet = Plant()
millet.name = "millet"
for plant in [maize, rice, millet]:
    plant.describe()
```

Output:

```text
I am maize
I am rice
I am millet
```

### A method that changes the object

```python
class Counter:
    """Counts things."""

    def start(self):
        self.count = 0

    def add(self):
        self.count += 1


birds = Counter()
birds.start()
birds.add()
birds.add()
birds.add()
print(birds.count)
```

Output:

```text
3
```

The object **remembers** its count between calls. A normal function forgets its local variables when it ends.

### Two counters don't interfere

```python continue
bees = Counter()
bees.start()
bees.add()
print(birds.count, bees.count)
```

Output:

```text
3 1
```

> **Coming from R?** R has several systems for this (S3, S4 and R6). R6 is the closest to Python, with `self$name` in place of `self.name`.

## Common mistakes

**Forgetting `self`:**

```python error
class Dog:
    def bark():
        print("Woof!")


Dog().bark()
```

Output:

```text
TypeError: Dog.bark() takes 0 positional arguments but 1 was given
```

Python passed the object in, but `bark` had no parameter to receive it.

**Using a class when a function would do.** If there's nothing to remember, write a function.

## When should I use a class?

| Use functions and dictionaries | Use a class |
|---|---|
| A short script or one-off analysis | Data and actions clearly belong together |
| Nothing needs to be remembered | Objects have a state that changes |
| | You need many similar things with rules |

## Practical applications

A field plot, a sensor, a bank account, a player in a game, or a machine learning model.

## Exercises

**Level 1**

1. Which is the blueprint: a class or an object?
2. In `sensor.read()`, what does `self` refer to inside `read`?

**Level 2**

3. Make a class `Cat` with a method `speak` that prints "Meow". Create two cats and make both speak.
4. Using `Counter`, count the vowels in `"agriculture"`.

## Challenge

5. Write a class `Light` with the methods `switch_on`, `switch_off` and `report`. `report` prints "on" or "off". Show that two lights work independently.

## Summary

A class is a blueprint, and objects are built from it. Attributes hold data, methods do things, and `self` is the object itself.

## Further reading

- [The Python Tutorial: A First Look at Classes](https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes)

[Stage overview](../README.md) | [Next: \_\_init\_\_ and methods →](02-init-and-methods.md)
