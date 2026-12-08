# Lesson 4: Special methods

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/04-special-methods.ipynb)

## Learning objectives

- Make an object print nicely.
- Make objects work with `==`, `len`, `+`, `in` and sorting.

## Introduction

`print([1, 2])` shows something useful. Printing your own object shows something like `<__main__.Plot object at 0x7f...>`, which isn't. **Special methods** fix that.

## The idea in plain English

When you write `len(x)`, Python secretly asks `x`: "Do you have a `__len__` method?" If so, it uses it. By adding such methods, you teach your objects to answer Python's standard questions.

The double underscores give them the nickname **dunder** methods.

## Why it matters

Your objects behave like built-in ones, so they are pleasant to use and easy to debug.

## Simple examples

### A readable print

```python
class Plot:
    def __init__(self, name, yield_t_ha):
        self.name = name
        self.yield_t_ha = yield_t_ha

    def __str__(self):
        return f"Plot {self.name}: {self.yield_t_ha} t/ha"

    def __repr__(self):
        return f"Plot({self.name!r}, {self.yield_t_ha})"


plot = Plot("A1", 4.2)
print(plot)
print([plot])
```

Output:

```text
Plot A1: 4.2 t/ha
[Plot('A1', 4.2)]
```

**Line by line:** `print` uses `__str__`, which is meant for **people**. Inside a list, Python uses `__repr__`, which is meant for **programmers**. A good `__repr__` looks like the code that would create the object. Both must **return** text, not print it.

If you write only one, choose `__repr__`. Python uses it for `print` too when there is no `__str__`.

## More examples

### Equality

By default, two objects are equal only if they are the very same object:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


print(Point(1, 2) == Point(1, 2))
```

Output:

```text
False
```

`__eq__` says what "equal" should mean:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)


print(Point(1, 2) == Point(1, 2))
print(Point(1, 2) == Point(1, 5))
```

Output:

```text
True
False
```

### Addition

```python
class Harvest:
    def __init__(self, kg):
        self.kg = kg

    def __add__(self, other):
        return Harvest(self.kg + other.kg)

    def __repr__(self):
        return f"Harvest({self.kg})"


print(Harvest(120) + Harvest(80))
```

Output:

```text
Harvest(200)
```

`a + b` becomes `a.__add__(b)`. It returns a **new** object and leaves the others alone.

### Sorting

```python
class Variety:
    def __init__(self, name, yield_t_ha):
        self.name = name
        self.yield_t_ha = yield_t_ha

    def __lt__(self, other):
        return self.yield_t_ha < other.yield_t_ha

    def __repr__(self):
        return self.name


varieties = [Variety("A", 4.2), Variety("B", 3.6), Variety("C", 5.0)]
print(sorted(varieties))
print(max(varieties))
```

Output:

```text
[B, A, C]
C
```

`__lt__` means "less than". It is all that `sorted` and `max` need.

### A container of your own

```python
class Trial:
    """A collection of yields by plot name."""

    def __init__(self):
        self.yields = {}

    def __setitem__(self, name, value):
        self.yields[name] = value

    def __getitem__(self, name):
        return self.yields[name]

    def __len__(self):
        return len(self.yields)

    def __contains__(self, name):
        return name in self.yields

    def __iter__(self):
        return iter(self.yields.items())


trial = Trial()
trial["A1"] = 4.2
trial["A2"] = 3.9
print(trial["A1"])
print(len(trial))
print("B7" in trial)
for name, value in trial:
    print(name, value)
```

Output:

```text
4.2
2
False
A1 4.2
A2 3.9
```

Now `trial` works with square brackets, `len`, `in` and `for`. (`iter` hands the looping over to the dictionary.)

### A DNA class

```python
class DNA:
    """A DNA sequence."""

    def __init__(self, bases):
        self.bases = bases.upper()

    def __len__(self):
        return len(self.bases)

    def __getitem__(self, position):
        return self.bases[position]

    def __eq__(self, other):
        return self.bases == other.bases

    def __repr__(self):
        return f"DNA({self.bases!r})"

    def gc_percent(self):
        return (self.bases.count("G") + self.bases.count("C")) / len(self) * 100


gene = DNA("atgcgg")
print(gene, len(gene), gene[0:3])
print(gene == DNA("ATGCGG"))
print(f"{gene.gc_percent():.1f}")
```

Output:

```text
DNA('ATGCGG') 6 ATG
True
66.7
```

Biopython's `Seq` class, which you'll meet in Stage 11, works much like this.

### Summary table

| You write | Python calls |
|---|---|
| `print(x)`, `str(x)` | `x.__str__()` |
| `x` in a list, `repr(x)` | `x.__repr__()` |
| `x == y` | `x.__eq__(y)` |
| `x < y`, `sorted` | `x.__lt__(y)` |
| `x + y` | `x.__add__(y)` |
| `len(x)` | `x.__len__()` |
| `x[key]` | `x.__getitem__(key)` |
| `item in x` | `x.__contains__(item)` |
| `for item in x` | `x.__iter__()` |

> **Coming from R?** This is like writing `print.plot` or `summary.plot` methods in S3.

## Common mistakes

**Printing instead of returning:**

```python error
class Crop:
    def __str__(self):
        print("maize")


print(Crop())
```

Output:

```text
maize
TypeError: __str__ returned non-string (type NoneType)
```

**Surprising meanings.** Use `+` only where adding makes sense.

## Practical applications

In PyTorch, a dataset is a class with `__len__` and `__getitem__`. You will write one in Stage 14.

## Exercises

**Level 1**

1. Which special method does `len(x)` use?
2. What is the difference between `__str__` and `__repr__`?

**Level 2**

3. Write a class `Temperature` with a value in Celsius. Make `print` show `25.0 C`, and make `<` and `==` work.
4. Write a class `Playlist` with a list of songs that supports `len`, `in` and `print`.

## Challenge

5. Write a class `Money` with an amount and a currency. Adding two amounts in the same currency gives a new `Money`. Adding different currencies raises a `ValueError`.

## Summary

Special methods connect your objects to Python's own tools. Start with `__repr__`, and add others when you need them.

## Further reading

- [Special method names](https://docs.python.org/3/reference/datamodel.html#special-method-names)

[← Previous](03-class-variables.md) | [Stage overview](../README.md) | [Next: Encapsulation →](05-encapsulation.md)
