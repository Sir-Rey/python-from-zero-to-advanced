# Lesson 5: Stacks and queues

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/05-stacks-and-queues.ipynb)

## Learning objectives

- Choose between last-in-first-out and first-in-first-out.
- Use a list as a stack and a `deque` as a queue.
- Process items by priority.

## Introduction

When several things wait to be processed, the order matters. Two simple structures cover most situations.

## The idea in plain English

- A **stack** is a pile of plates: you add to the top and take from the top. Last in, first out (LIFO).
- A **queue** is a line at the bank: first in, first out (FIFO).

## Why it matters

The Undo button, the Back button and function calls all use stacks. Printers and task lists use queues.

## Stacks

```python
pile = []
pile.append("plate 1")
pile.append("plate 2")
pile.append("plate 3")
print(pile.pop())
print(pile.pop())
print(pile)
```

Output:

```text
plate 3
plate 2
['plate 1']
```

A list already makes a fine stack. Both `append` and `pop` are O(1).

### Undo

```python
text = ""
history = []

for word in ["Rust ", "on ", "plott "]:
    history.append(text)
    text += word
print(text)

text = history.pop()
print(text)
```

Output:

```text
Rust on plott
Rust on
```

### Check brackets

```python
def brackets_match(text):
    """Return True if every bracket is closed in the right order."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in pairs:
            if not stack or stack.pop() != pairs[character]:
                return False
    return not stack


for code in ["print([1, 2])", "print([1, 2)]", "((1 + 2)"]:
    print(code, brackets_match(code))
```

Output:

```text
print([1, 2]) True
print([1, 2)] False
((1 + 2) False
```

**How it works:** push each opening bracket. A closing bracket must match the one on top. At the end, the stack must be empty. Code editors use the same idea.

### Reverse with a stack

```python
stack = list("ATGC")
result = ""
while stack:
    result += stack.pop()
print(result)
```

Output:

```text
CGTA
```

## Queues

```python
from collections import deque

line = deque(["Ama", "Kofi"])
line.append("Esi")
print(line.popleft())
print(line.popleft())
print(line)
```

Output:

```text
Ama
Kofi
deque(['Esi'])
```

`deque` (say "deck") stands for double-ended queue. `popleft` is O(1). On a list, `pop(0)` is O(n), because every other item has to move up.

### Keep the last few readings

```python
from collections import deque

recent = deque(maxlen=3)
for reading in [21, 22, 35, 36, 37]:
    recent.append(reading)
    if len(recent) == 3 and min(recent) > 34:
        print("Alert! Last three:", list(recent))
```

Output:

```text
Alert! Last three: [35, 36, 37]
```

With `maxlen`, the oldest item is dropped automatically.

### Take turns

```python
from collections import deque

plots = deque(["A", "B", "C"])
for day in range(1, 6):
    print(f"Day {day}: water {plots[0]}")
    plots.rotate(-1)
```

Output:

```text
Day 1: water A
Day 2: water B
Day 3: water C
Day 4: water A
Day 5: water B
```

### Simulate a lab queue

```python
from collections import deque

samples = deque([("S1", 2), ("S2", 5), ("S3", 1)])
minute = 0
while samples:
    name, duration = samples.popleft()
    minute += duration
    print(f"{name} finished at minute {minute}")
```

Output:

```text
S1 finished at minute 2
S2 finished at minute 7
S3 finished at minute 8
```

## Priority queues

In a clinic, the most urgent patient goes first, whoever arrived first.

```python
import heapq

tasks = []
heapq.heappush(tasks, (3, "update labels"))
heapq.heappush(tasks, (1, "repair the net"))
heapq.heappush(tasks, (2, "weigh panicles"))

while tasks:
    priority, task = heapq.heappop(tasks)
    print(priority, task)
```

Output:

```text
1 repair the net
2 weigh panicles
3 update labels
```

A **heap** always gives you the smallest item first. Adding and removing are O(log n).

## Searching a map with a queue

**Breadth-first search** explores the nearest places first, so it finds the shortest route. Here is a field, where `#` is blocked:

```python
from collections import deque

field = [
    "S.#.",
    "..#.",
    "...E",
]


def shortest_path(field):
    """Return the number of steps from S to E, or None."""
    start = next((r, row.index("S")) for r, row in enumerate(field) if "S" in row)
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        (row, column), steps = queue.popleft()
        if field[row][column] == "E":
            return steps
        for r, c in [(row + 1, column), (row - 1, column), (row, column + 1), (row, column - 1)]:
            inside = 0 <= r < len(field) and 0 <= c < len(field[0])
            if inside and field[r][c] != "#" and (r, c) not in seen:
                seen.add((r, c))
                queue.append(((r, c), steps + 1))
    return None


print(shortest_path(field))
```

Output:

```text
5
```

**How it works:** take a place from the queue. If it's the end, we're done. Otherwise, add its unvisited neighbours to the back of the queue. `seen` stops us from going round in circles.

### The same idea on an image

Counting separate blobs of damaged pixels (1) is a small step from here:

```python
image = [
    [1, 1, 0, 0],
    [0, 1, 0, 1],
    [0, 0, 0, 1],
]


def count_blobs(image):
    """Count groups of touching 1s."""
    seen = set()
    blobs = 0
    for start_row, row_values in enumerate(image):
        for start_column, value in enumerate(row_values):
            if value == 0 or (start_row, start_column) in seen:
                continue
            blobs += 1
            stack = [(start_row, start_column)]
            while stack:
                row, column = stack.pop()
                inside = 0 <= row < len(image) and 0 <= column < len(image[0])
                if not inside or (row, column) in seen or image[row][column] == 0:
                    continue
                seen.add((row, column))
                stack += [(row + 1, column), (row - 1, column), (row, column + 1), (row, column - 1)]
    return blobs


print(count_blobs(image))
```

Output:

```text
2
```

In image analysis this is called **connected components**. OpenCV does it for you in Stage 14.

## Common mistakes

- **Popping from an empty stack or queue.** Check `if stack:` first.
- **Using `list.pop(0)` for a long queue.** Use `deque`.
- **Forgetting the `seen` set** in a search, which then never ends.

## Practical applications

Undo, scheduling, sensor alerts, finding routes and counting objects in images.

## Exercises

**Level 1**

1. You push 1, 2 and 3 on a stack and pop once. What do you get? And from a queue?
2. Which is better for a queue: a list or a `deque`?

**Level 2**

3. Write a class `Stack` with `push`, `pop`, `peek` (look at the top) and `__len__`.
4. Use `deque(maxlen=3)` to print a three-point moving average of `[3, 6, 9, 12]`.

## Challenge

5. Evaluate sums written in postfix form, where the operator comes last: `"3 4 + 2 *"` means (3 + 4) x 2. Use a stack.

## Summary

Stacks are last in, first out, and queues are first in, first out. Use a list, a `deque` or `heapq`.

## Further reading

- [collections.deque](https://docs.python.org/3/library/collections.html#collections.deque)

[← Previous](04-fast-sorting.md) | [Stage overview](../README.md) | [Next: Linked lists →](06-linked-lists.md)
