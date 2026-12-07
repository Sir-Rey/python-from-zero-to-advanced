# Lesson 4: \*args and \*\*kwargs

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/04-args-and-kwargs.ipynb)

## Learning objectives

- Accept any number of arguments.
- Read code that uses `*args` and `**kwargs`.
- Unpack a list or dictionary into a call.

## Introduction

`print` accepts one item or twenty. How? Its definition uses a star, which means "collect whatever is left".

## The idea in plain English

- `*args` gathers extra **positional** arguments into a tuple.
- `**kwargs` gathers extra **keyword** arguments into a dictionary.

The stars do the work. The names are only habits, short for "arguments" and "keyword arguments".

## Why it matters

You won't write these often at first, but you'll see them throughout library documentation. This lesson is mainly about being able to read them.

## Any number of positional arguments

```python
def mean_of(*values):
    print(values)
    return sum(values) / len(values)


print(mean_of(4, 6))
print(mean_of(3, 5, 10))
```

Output:

```text
(4, 6)
5.0
(3, 5, 10)
6.0
```

**Line by line:** the star collects all the arguments into one tuple called `values`. After that, it is an ordinary tuple.

## Any number of keyword arguments

```python
def describe_sample(name, **details):
    print(name)
    for key, value in details.items():
        print(f"  {key}: {value}")


describe_sample("S1", ph=6.4, site="North")
```

Output:

```text
S1
  ph: 6.4
  site: North
```

`name` takes the first argument as usual. `ph` and `site` match no parameter, so they go into the `details` dictionary.

## The other direction: unpacking into a call

In a **call**, stars do the opposite. They spread a container out into separate arguments.

```python
def plot_area(length_m, width_m):
    return length_m * width_m


size = [5, 3]
print(plot_area(*size))

settings = {"length_m": 10, "width_m": 2}
print(plot_area(**settings))
```

Output:

```text
15
20
```

`*size` becomes `5, 3`. `**settings` becomes `length_m=10, width_m=2`.

> **Coming from R?** `*args` and `**kwargs` together do the job of `...` in R.

## Common mistakes

- **Using `**kwargs` when you know the names.** Ordinary parameters catch spelling mistakes. `**kwargs` accepts them silently.
- **Passing a list to `mean_of` without the star.** `mean_of([4, 6])` receives one argument, a list, and fails.

## Practical applications

Keeping the settings of an analysis in a dictionary and passing them all at once with `**settings`.

## Exercises

**Level 1**

1. In `def f(first, *rest):`, what is `rest` after `f(1, 2, 3)`?
2. What type does `**details` create inside a function?

**Level 2**

3. Write `total(*numbers)` that returns the sum using a loop. It should return 0 when called with nothing.
4. Given `position = (4, 7)` and a function `show(x, y)`, call it without using indexes.

## Challenge

5. Write `make_record(sample_id, **measurements)` that returns one dictionary containing `"id"` and all the measurements.

## Summary

In a definition, stars **collect** arguments. In a call, they **spread** them out.

## Further reading

- [The Python Tutorial: Arbitrary Argument Lists](https://docs.python.org/3/tutorial/controlflow.html#arbitrary-argument-lists)

[← Previous](03-default-and-keyword-arguments.md) | [Stage overview](../README.md) | [Next: Scope →](05-scope.md)
