# Solutions: Stage 09

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Big O

<details><summary>Show answers</summary>

1. O(n). The lookup is O(1).
2. About 100 seconds. Ten times more data means 100 times more work.
3. It is O(n²), because `.count()` hides a loop. Use the counting pattern: `counts[word] = counts.get(word, 0) + 1`.
4. `sorted(set(first) & set(second))`. The comparison is O(n). If you sort the result, that costs a little more.
5. For each number, the partner must be `target - number`:

```python
def pair_slow(values, target):
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] + values[j] == target:
                return values[i], values[j]
    return None


def pair_fast(values, target):
    seen = set()
    for value in values:
        if target - value in seen:
            return target - value, value
        seen.add(value)
    return None


print(pair_slow([4, 11, 7, 2], 9), pair_fast([4, 11, 7, 2], 9))
```

Output:

```text
(7, 2) (7, 2)
```

</details>

## Lesson 2: Searching

<details><summary>Show answers</summary>

1. About 10, because 2 to the power of 10 is 1,024.
2. It must be sorted.
3 and 4. A score equal to a limit goes into the higher grade, so use `bisect_right`:

```python
from bisect import bisect_right


def linear_search_all(values, target):
    return [i for i, value in enumerate(values) if value == target]


print(linear_search_all([5, 2, 5], 5))
print(["FDCBA"[bisect_right([50, 60, 70, 80], score)] for score in [45, 60, 79, 80]])
```

Output:

```text
[0, 2]
['F', 'C', 'B', 'A']
```

5. The nearest value is on one side or the other of the insertion point:

```python
from bisect import bisect_left


def nearest(ordered, target):
    position = bisect_left(ordered, target)
    neighbours = ordered[max(position - 1, 0) : position + 1]
    return min(neighbours, key=lambda value: abs(value - target))


print(nearest([10, 20, 30], 24), nearest([10, 20, 30], 99), nearest([10, 20, 30], 1))
```

Output:

```text
20 30 10
```

</details>

## Lesson 3: Simple sorting

<details><summary>Show answers</summary>

1. Two.
2. Insertion sort. Bubble sort with an early stop is also good if nothing is far out of place.
3. Change `>` to `<` in the comparison.
4. Compare `key(...)` of each item:

```python
def selection_sort(values, key):
    result = values.copy()
    for start in range(len(result)):
        smallest = start
        for i in range(start + 1, len(result)):
            if key(result[i]) < key(result[smallest]):
                smallest = i
        result[start], result[smallest] = result[smallest], result[start]
    return result


plots = [{"name": "A", "t": 4.2}, {"name": "B", "t": 3.6}]
print(selection_sort(plots, key=lambda plot: plot["t"]))
```

Output:

```text
[{'name': 'B', 't': 3.6}, {'name': 'A', 't': 4.2}]
```

5. It is O(n + 101), so O(n). It needs one counter for every possible value, and there are far too many possible decimals:

```python
def counting_sort(values):
    counts = [0] * 101
    for value in values:
        counts[value] += 1
    return [number for number, count in enumerate(counts) for _ in range(count)]


print(counting_sort([50, 3, 100, 3, 0]))
```

Output:

```text
[0, 3, 3, 50, 100]
```

</details>

## Lesson 4: Fast sorting

<details><summary>Show answers</summary>

1. A list with 0 or 1 items.
2. Being the smallest or largest value, because then one side is empty.
3. Change `left[i] <= right[j]` to `>=`.
4 and 5. While merging, when an item comes from the right, it jumps ahead of everything still waiting on the left. Each of those is an inversion:

```python
def maximum(values):
    if len(values) == 1:
        return values[0]
    middle = len(values) // 2
    left, right = maximum(values[:middle]), maximum(values[middle:])
    return left if left > right else right


def sort_and_count(values):
    if len(values) <= 1:
        return values, 0
    middle = len(values) // 2
    left, a = sort_and_count(values[:middle])
    right, b = sort_and_count(values[middle:])
    result, i, j, inversions = [], 0, 0, a + b
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            inversions += len(left) - i
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:], inversions


print(maximum([4, 9, 2]), sort_and_count([3, 1, 2]))
```

Output:

```text
9 ([1, 2, 3], 2)
```

</details>

## Lesson 5: Stacks and queues

<details><summary>Show answers</summary>

1. The stack gives 3, and the queue gives 1.
2. A `deque`.
3 and 4. `peek` looks without removing:

```python
from collections import deque


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def peek(self):
        return self._items[-1]

    def __len__(self):
        return len(self._items)


stack = Stack()
stack.push("a")
stack.push("b")
print(stack.peek(), stack.pop(), len(stack))

window = deque(maxlen=3)
for value in [3, 6, 9, 12]:
    window.append(value)
    if len(window) == 3:
        print(sum(window) / 3)
```

Output:

```text
b b 1
6.0
9.0
```

5. Numbers go on the stack. An operator takes the top two:

```python
def evaluate(text):
    operators = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
    }
    stack = []
    for part in text.split():
        if part in operators:
            second, first = stack.pop(), stack.pop()
            stack.append(operators[part](first, second))
        else:
            stack.append(float(part))
    return stack.pop()


print(evaluate("3 4 + 2 *"), evaluate("10 4 -"))
```

Output:

```text
14.0 6.0
```

The first value popped is the **second** number, which matters for `-` and `/`.

</details>

## Lesson 6: Linked lists

<details><summary>Show answers</summary>

1. `None`.
2. You must follow every link from the start.
3. `return sum(1 for _ in self)`, which uses `__iter__`.
4 and 5. If there's a circle, the fast pointer eventually meets the slow one:

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


def last_value(node):
    while node.next is not None:
        node = node.next
    return node.value


def has_circle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


end = Node("c")
head = Node("a", Node("b", end))
print(last_value(head), has_circle(head))
end.next = head
print(has_circle(head))
```

Output:

```text
c False
True
```

</details>

## Lesson 7: Hash tables

<details><summary>Show answers</summary>

1. Two different keys in the same bucket.
2. A tuple can't change, so its hash stays the same. (Everything inside it must be unchangeable too.)
3. Look in one bucket only: `return any(existing == key for existing, _ in self._bucket(key))`.
4 and 5. Words with the same letters are the same when their letters are sorted:

```python
from collections import Counter, defaultdict

sequence = "ATGATGCCATG"
print(Counter(sequence[i : i + 3] for i in range(len(sequence) - 2)).most_common(1))

groups = defaultdict(list)
for word in ["listen", "maize", "silent", "enlist"]:
    groups["".join(sorted(word))].append(word)
print(list(groups.values()))
```

Output:

```text
[('ATG', 3)]
[['listen', 'silent', 'enlist'], ['maize']]
```

</details>

## Lesson 8: Trees

<details><summary>Show answers</summary>

1. A node without children.
2. The left.
3. `return node.value if node.left is None else smallest(node.left)`.
4 and 5. Both follow the shape of the tree:

```python
class TreeNode:
    def __init__(self, name, children=None):
        self.name = name
        self.children = children or []


def depth_of(node, target, depth=0):
    if node.name == target:
        return depth
    for child in node.children:
        found = depth_of(child, target, depth + 1)
        if found is not None:
            return found
    return None


def newick(node):
    if not node.children:
        return node.name
    return f"({','.join(newick(child) for child in node.children)}){node.name}"


grasses = TreeNode(
    "Poaceae",
    [TreeNode("Sorghum", [TreeNode("S. bicolor")]), TreeNode("Zea", [TreeNode("Z. mays")])],
)
print(depth_of(grasses, "Z. mays"))
print(newick(grasses) + ";")
```

Output:

```text
2
((S. bicolor)Sorghum,(Z. mays)Zea)Poaceae;
```

`if found is not None` matters, because a depth of 0 counts as false.

</details>

## Lesson 9: Problem solving

<details><summary>Show answers</summary>

1. A sliding window.
2. Each value is worked out once and then remembered.
3 and 4. Reset the count whenever it rains:

```python
def longest_dry_run(rain):
    best = current = 0
    for value in rain:
        current = current + 1 if value == 0 else 0
        best = max(best, current)
    return best


def make_rain_lookup(rain):
    totals = [0]
    for value in rain:
        totals.append(totals[-1] + value)
    return lambda first, last: totals[last] - totals[first - 1]


print(longest_dry_run([0, 0, 5, 0, 0, 0, 2]))
rain_between = make_rain_lookup([0, 12, 5, 0, 30])
print(rain_between(2, 3), rain_between(1, 5))
```

Output:

```text
3
17 47
```

5. When a base repeats, move the start of the window past its last position:

```python
def longest_unique(sequence):
    last_seen = {}
    start = best = 0
    for position, base in enumerate(sequence):
        if last_seen.get(base, -1) >= start:
            start = last_seen[base] + 1
        last_seen[base] = position
        best = max(best, position - start + 1)
    return best


print(longest_unique("ATGCATG"), longest_unique("AAAA"))
```

Output:

```text
4 1
```

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. O(n²).
2. It throws away half of the data based on order. Without order, that half might contain the target.
3. It divides the list, so it needs O(n log n) comparisons and not O(n²).
4. A stack.
5. It hashes the key to get a bucket number.
6. Every branch is itself a smaller tree.

**Debugging.** `low = middle` should be `low = middle + 1`. When `low` is 2 and `high` is 3, the middle is 2 again and again, so nothing moves.

**Mini-project**

```python
from collections import Counter, defaultdict


def kmers(sequence, k):
    """Return the set of pieces of length k."""
    return {sequence[i : i + k] for i in range(len(sequence) - k + 1)}


class SequenceIndex:
    """Find sequences that share short pieces with a query."""

    def __init__(self, k):
        self.k = k
        self.names_by_kmer = defaultdict(set)

    def add(self, name, sequence):
        for kmer in kmers(sequence, self.k):
            self.names_by_kmer[kmer].add(name)

    def search(self, query, top=3):
        shared = Counter()
        for kmer in kmers(query, self.k):
            shared.update(self.names_by_kmer.get(kmer, ()))
        return sorted(shared.items(), key=lambda item: (-item[1], item[0]))[:top]


index = SequenceIndex(k=3)
index.add("gene1", "ATGCATGCC")
index.add("gene2", "TTTTTTTT")
index.add("gene3", "ATGCCCGGG")
print(index.search("ATGCC"))
print(index.search("AAAAA"))
```

Output:

```text
[('gene1', 3), ('gene3', 3)]
[]
```

`gene2` shares no 3-mer with the query, so its name never comes up. The search only touches sequences that have something in common. We use `.get` so that searching doesn't add empty entries to the `defaultdict`.

</details>
