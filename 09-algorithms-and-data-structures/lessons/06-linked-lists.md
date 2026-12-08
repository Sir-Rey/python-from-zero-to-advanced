# Lesson 6: Linked lists

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/06-linked-lists.ipynb)

## Learning objectives

- Build a chain of connected nodes.
- Add, find, remove and reverse.
- Compare a linked list with a Python list.

## Introduction

You'll rarely write a linked list in real Python. But it teaches a powerful idea, objects that point to other objects, which you need for trees.

## The idea in plain English

A Python list is like numbered seats in a row. A **linked list** is a treasure hunt: each clue holds something and tells you where the next clue is. Each clue is called a **node**.

```text
[maize | next] -> [rice | next] -> [millet | None]
```

## Why it matters

Inserting at the front takes one step, however long the chain is. Finding the 500th item, though, means following 499 clues.

## Nodes

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


third = Node("millet")
second = Node("rice", third)
first = Node("maize", second)
print(first.value, first.next.value, first.next.next.value)
print(third.next)
```

Output:

```text
maize rice millet
None
```

### Walk along the chain

```python continue
node = first
while node is not None:
    print(node.value)
    node = node.next
```

Output:

```text
maize
rice
millet
```

`node = node.next` means "move to the next clue". Every linked-list algorithm is built on this loop.

## A LinkedList class

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    """A chain of nodes."""

    def __init__(self):
        self.head = None

    def add_first(self, value):
        self.head = Node(value, self.head)

    def __iter__(self):
        node = self.head
        while node is not None:
            yield node.value
            node = node.next


crops = LinkedList()
for name in ["millet", "rice", "maize"]:
    crops.add_first(name)
print(list(crops))
```

Output:

```text
['maize', 'rice', 'millet']
```

`head` is the first node. The new node points to the old head, then becomes the head: O(1). With `__iter__` as a generator, our list works with `for` and `list()`.

### Add at the end

```python continue
def add_last(chain, value):
    """Walk to the last node and attach a new one."""
    if chain.head is None:
        chain.head = Node(value)
        return
    node = chain.head
    while node.next is not None:
        node = node.next
    node.next = Node(value)


add_last(crops, "sorghum")
print(list(crops))
```

Output:

```text
['maize', 'rice', 'millet', 'sorghum']
```

### Find

```python continue
print("rice" in crops, "wheat" in crops)
```

Output:

```text
True False
```

Python uses `__iter__` for `in` when there is no `__contains__`.

### Insert after an item

```python continue
def insert_after(chain, target, value):
    node = chain.head
    while node is not None:
        if node.value == target:
            node.next = Node(value, node.next)
            return True
        node = node.next
    return False


insert_after(crops, "maize", "wheat")
print(list(crops))
```

Output:

```text
['maize', 'wheat', 'rice', 'millet', 'sorghum']
```

Nothing has to move. Only one link changes.

### Remove

```python continue
def remove(chain, target):
    """Remove the first node with this value."""
    previous = None
    node = chain.head
    while node is not None:
        if node.value == target:
            if previous is None:
                chain.head = node.next
            else:
                previous.next = node.next
            return True
        previous, node = node, node.next
    return False


print(remove(crops, "maize"), remove(crops, "banana"))
print(list(crops))
```

Output:

```text
True False
['wheat', 'rice', 'millet', 'sorghum']
```

To remove a node, make the one before it skip over it. Removing the head is a special case, because nothing comes before it.

### Reverse

```python continue
def reverse(chain):
    """Turn every link around."""
    previous = None
    node = chain.head
    while node is not None:
        following = node.next
        node.next = previous
        previous, node = node, following
    chain.head = previous


reverse(crops)
print(list(crops))
```

Output:

```text
['sorghum', 'millet', 'rice', 'wheat']
```

Draw this one on paper. We save the next node first, because we are about to overwrite the link to it.

### Find the middle in one pass

```python continue
slow = fast = crops.head
while fast is not None and fast.next is not None:
    slow = slow.next
    fast = fast.next.next
print(slow.value)
```

Output:

```text
rice
```

`fast` moves two steps for each step of `slow`. When `fast` reaches the end, `slow` is in the middle.

## Compare

| Task | Python list | Linked list |
|---|---|---|
| Get item number i | O(1) | O(n) |
| Add at the front | O(n) | O(1) |
| Add at the end | O(1) | O(n), or O(1) if you remember the last node |
| Search | O(n) | O(n) |

In Python, use a list, or a `deque` if you often add at the front.

## Common mistakes

- **Losing the rest of the chain** by changing a link before saving the next node.
- **Calling `.next` on `None`.** You get an `AttributeError`. Check for the end first.
- **Making a circle** by accident, so that the loop never ends.

## Practical applications

The idea lives on in trees, in graphs, and in Git, where each commit points to the one before it.

## Exercises

**Level 1**

1. What does the last node's `next` hold?
2. Why is getting item 500 slow?

**Level 2**

3. Add a `__len__` method to `LinkedList`.
4. Write a function that returns the last value in the chain.

## Challenge

5. Write a function that detects whether a chain contains a circle. Hint: slow and fast again.

## Summary

Each node holds a value and a link to the next one. Adding at the front is fast, and finding by position is slow.

## Further reading

- [VisuAlgo: Linked list](https://visualgo.net/en/list)

[← Previous](05-stacks-and-queues.md) | [Stage overview](../README.md) | [Next: Hash tables →](07-hash-tables.md)
