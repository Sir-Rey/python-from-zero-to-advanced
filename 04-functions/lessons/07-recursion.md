# Lesson 7: Recursion

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/07-recursion.ipynb)

## Learning objectives

- Explain what a recursive function is.
- Identify its stopping point.
- Decide when a loop is better.

## Introduction

A function can call other functions. It can also call **itself**. That is **recursion**. It feels strange at first, so take this lesson slowly. You will return to it in Stage 09.

## The idea in plain English

You are in a queue and want to know your position, but can only talk to the person in front. You ask, "What's your position?" They ask the person in front of them, and so on. The first person says "1". The answer comes back along the line, and each person adds 1.

Every recursive function needs two parts:

1. A **base case**: the simplest situation, answered directly ("I'm first, so 1").
2. A **recursive case**: solve a slightly **smaller** version, then use its answer.

## Why it matters

Some data is naturally nested: folders inside folders, branches on a tree, family trees. Recursion fits these well.

## Simple example

```python
def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n)
    countdown(n - 1)


countdown(3)
```

Output:

```text
3
2
1
Go!
```

**Line by line:** the `if` is the base case. A `return` with no value simply ends the function. Otherwise, the function prints `n` and calls itself with a smaller number. Each call moves closer to 0, so it always ends.

## Using the returned answer

A factorial multiplies all whole numbers down to 1. For example, 4! = 4 x 3 x 2 x 1 = 24. Notice that 4! is simply 4 x 3!.

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(factorial(4))
```

Output:

```text
24
```

Each call waits for the one below it:

```text
factorial(4) = 4 * factorial(3)
factorial(3) = 3 * factorial(2)
factorial(2) = 2 * factorial(1)
factorial(1) = 1          the base case: now the answers travel back up
factorial(2) = 2 * 1 = 2
factorial(3) = 3 * 2 = 6
factorial(4) = 4 * 6 = 24
```

## Where recursion shines

This totals a list that may contain lists, to any depth:

```python
def total(items):
    result = 0
    for item in items:
        if isinstance(item, list):
            result += total(item)
        else:
            result += item
    return result


print(total([1, [2, 3], [4, [5]]]))
```

Output:

```text
15
```

`isinstance(item, list)` asks "is this item a list?" If so, the function calls itself on that smaller list.

## Common mistakes

- **No base case, or never reaching it.** Python stops after about 1,000 calls with a `RecursionError`.
- **Forgetting `return` before the recursive call.** The answer gets lost, and you receive `None`.
- **Using recursion where a loop is simpler.** For counting and totals of a plain list, use a loop.

## Practical applications

Searching every subfolder for images, and walking through a tree of related species.

## Exercises

**Level 1**

1. What is the base case in `factorial`?
2. What goes wrong with `factorial` if you delete the `if` and its `return 1`?

**Level 2**

3. Write a recursive `sum_to(n)` that returns 1 + 2 + ... + n. `sum_to(4)` is 10.
4. Write the same function with a loop. Which do you find clearer?

## Challenge

5. Write a recursive function that reverses a string. Hint: the reverse of `"ATG"` is the reverse of `"TG"` followed by `"A"`.

## Summary

A recursive function solves a smaller version of its own problem until it reaches a base case. Use it for nested data, and loops for most other things.

## Further reading

- [Python Tutor](https://pythontutor.com/) (paste in `factorial` and watch each call)

[← Previous](06-builtins-and-lambda.md) | [Stage overview](../README.md) | [Next: Modules →](08-modules.md)
