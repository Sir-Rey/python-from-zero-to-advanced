# Lesson 8: Trees

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/08-trees.ipynb)

## Learning objectives

- Represent branching data.
- Walk through a tree with recursion.
- Build a binary search tree.

## Introduction

Folders inside folders, family trees, the classification of species, decision keys: much of the world branches. Computer scientists call all of these **trees**.

## The idea in plain English

Turn a real tree upside down. The **root** is at the top. Each **node** can have **children** below it. A node without children is a **leaf**.

```text
        Poaceae            root
       /       \
  Sorghum      Zea
     |          |
S. bicolor   Z. mays       leaves
```

## Why it matters

Decision trees and random forests, which you'll meet in Stage 14, are exactly this. So are evolutionary trees.

## A simple tree

```python
class TreeNode:
    def __init__(self, name, children=None):
        self.name = name
        self.children = children or []


grasses = TreeNode(
    "Poaceae",
    [
        TreeNode("Sorghum", [TreeNode("S. bicolor")]),
        TreeNode("Zea", [TreeNode("Z. mays")]),
    ],
)
print([child.name for child in grasses.children])
```

Output:

```text
['Sorghum', 'Zea']
```

`children or []` gives an empty list when `children` is `None`.

### Print the whole tree

```python continue
def show(node, depth=0):
    print("  " * depth + node.name)
    for child in node.children:
        show(child, depth + 1)


show(grasses)
```

Output:

```text
Poaceae
  Sorghum
    S. bicolor
  Zea
    Z. mays
```

Recursion fits trees perfectly, because every child is itself the top of a smaller tree.

### Count, measure and list

```python continue
def count(node):
    return 1 + sum(count(child) for child in node.children)


def height(node):
    return 1 + max((height(child) for child in node.children), default=0)


def leaves(node):
    if not node.children:
        return [node.name]
    return [name for child in node.children for name in leaves(child)]


print(count(grasses), height(grasses), leaves(grasses))
```

Output:

```text
5 3 ['S. bicolor', 'Z. mays']
```

### Find the path to something

```python continue
def find_path(node, target):
    """Return the names from the root to the target, or None."""
    if node.name == target:
        return [node.name]
    for child in node.children:
        path = find_path(child, target)
        if path:
            return [node.name] + path
    return None


print(" > ".join(find_path(grasses, "Z. mays")))
```

Output:

```text
Poaceae > Zea > Z. mays
```

### Level by level

```python continue
from collections import deque

queue = deque([grasses])
while queue:
    node = queue.popleft()
    print(node.name)
    queue.extend(node.children)
```

Output:

```text
Poaceae
Sorghum
Zea
S. bicolor
Z. mays
```

A queue visits the nearest levels first. Recursion goes deep first.

## Binary search trees

In a **binary** tree, each node has at most two children. In a binary **search** tree, everything on the left is smaller and everything on the right is larger.

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(node, value):
    """Add a value and return the tree."""
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node


root = None
for height_cm in [158, 142, 171, 149, 165]:
    root = insert(root, height_cm)
print(root.value, root.left.value, root.right.value)
```

Output:

```text
158 142 171
```

### Search: go left or right

```python continue
def contains(node, value):
    if node is None:
        return False
    print("looking at", node.value)
    if value == node.value:
        return True
    return contains(node.left if value < node.value else node.right, value)


print(contains(root, 149))
```

Output:

```text
looking at 158
looking at 142
looking at 149
True
```

Each step drops one side, as in binary search: O(log n) if the tree is well balanced.

### In order means sorted

```python continue
def in_order(node):
    if node is not None:
        yield from in_order(node.left)
        yield node.value
        yield from in_order(node.right)


print(list(in_order(root)))
```

Output:

```text
[142, 149, 158, 165, 171]
```

### An unbalanced tree

```python continue
def depth(node):
    if node is None:
        return 0
    return 1 + max(depth(node.left), depth(node.right))


mixed = sorted_input = None
for value in [4, 2, 6, 1, 3, 5, 7]:
    mixed = insert(mixed, value)
for value in range(1, 8):
    sorted_input = insert(sorted_input, value)
print(depth(mixed), depth(sorted_input))
```

Output:

```text
3 7
```

Adding values in sorted order makes one long chain, and searching becomes O(n). Professional versions rebalance themselves.

## More examples

### A decision tree

```python
tree = {
    "question": "bird_damage_pct",
    "limit": 25,
    "below": "keep watching",
    "above": {
        "question": "days_to_harvest",
        "limit": 10,
        "below": "harvest early",
        "above": "put up nets",
    },
}


def decide(tree, plot):
    """Follow the questions until there is an answer."""
    if isinstance(tree, str):
        return tree
    branch = "below" if plot[tree["question"]] < tree["limit"] else "above"
    return decide(tree[branch], plot)


print(decide(tree, {"bird_damage_pct": 10, "days_to_harvest": 5}))
print(decide(tree, {"bird_damage_pct": 40, "days_to_harvest": 5}))
print(decide(tree, {"bird_damage_pct": 40, "days_to_harvest": 30}))
```

Output:

```text
keep watching
harvest early
put up nets
```

In Stage 14, scikit-learn will **learn** questions and limits like these from data.

### The total size of a folder

```python
folder = {"notes.txt": 5, "photos": {"a.jpg": 100, "b.jpg": 120, "old": {"c.jpg": 80}}}


def total_size(item):
    if isinstance(item, dict):
        return sum(total_size(inner) for inner in item.values())
    return item


print(total_size(folder))
```

Output:

```text
305
```

## Common mistakes

- **Forgetting the empty case.** Check for `None` first.
- **Forgetting to return** the result of the recursive call.
- **Expecting a plain search tree to stay balanced.**

## Practical applications

Species classification, evolutionary trees, folders, web pages and machine learning.

## Exercises

**Level 1**

1. What is a leaf?
2. In a binary search tree with 50 at the root, on which side is 30?

**Level 2**

3. Write `smallest(node)` for a binary search tree. Hint: keep going left.
4. Write `depth_of(node, target)` for the species tree, where the root has depth 0.

## Challenge

5. Write a species tree in Newick format, which is used for evolutionary trees. A leaf is its name, and a group is `(child1,child2)name`. Your function should turn the grass tree into text such as `((S. bicolor)Sorghum,(Z. mays)Zea)Poaceae;`.

## Summary

Trees represent branching data, and recursion walks through them naturally. Search trees keep values in order.

## Further reading

- [VisuAlgo: Binary search tree](https://visualgo.net/en/bst)

[← Previous](07-hash-tables.md) | [Stage overview](../README.md) | [Next: Problem-solving patterns →](09-problem-solving.md)
