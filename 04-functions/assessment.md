# Stage 04 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. What is the difference between `print` and `return`?
2. Why is `def f(items=[]):` a bad idea?
3. What does `*` do in a definition, and in a call?
4. Can a variable created inside a function be used outside it?
5. Why is there no `()` after `len` in `sorted(words, key=len)`?
6. What two parts does every recursive function need?

## Debugging

This should print `Mean: 5.0`. It has two mistakes.

```python exercise
def mean(values):
    total = 0
    for value in values:
        total += value
        return total / len(values)


def report(values):
    print(f"Mean: {mean}")


report([4, 5, 6])
```

## Mini-project: a DNA toolkit

**Problem.** You want a small set of tested tools for DNA sequences.

**Requirements.** Write these functions, each with a docstring:

| Function | Returns |
|---|---|
| `clean(sequence)` | The sequence in capitals, without spaces |
| `is_valid(sequence)` | `True` if it has at least one letter and only A, T, G and C |
| `count_bases(sequence)` | A dictionary with the count of A, T, G and C |
| `gc_percent(sequence, decimals=1)` | The rounded GC percentage |
| `reverse_complement(sequence)` | The complement, read backwards |

**Test it.** Your functions must pass these tests:

```python exercise
assert clean(" at gc ") == "ATGC"
assert is_valid("ATGC")
assert not is_valid("ATXC")
assert not is_valid("")
assert count_bases("AATG") == {"A": 2, "T": 1, "G": 1, "C": 0}
assert gc_percent("ATG") == 33.3
assert gc_percent("ATG", decimals=0) == 33
assert reverse_complement("ATGC") == "GCAT"
assert reverse_complement("AAG") == "CTT"
print("All tests passed")
```

**Expected output**

```text
All tests passed
```

**Extension.** Write `find_all(sequence, pattern)` that returns a list of every position where a short pattern starts.

**Ready to move on?** If your toolkit passes its tests, start the [beginner projects](../15-capstone-projects/README.md). See the [solutions](../solutions/04-functions.md) when you have tried it.
