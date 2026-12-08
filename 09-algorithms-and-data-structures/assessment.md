# Stage 09 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. What is the Big O of a loop inside a loop over the same data?
2. Why must data be sorted for binary search?
3. Why is merge sort faster than bubble sort on large lists?
4. Which structure does an Undo button need?
5. How does a dictionary find a key without searching?
6. Why does recursion suit trees?

## Debugging

This binary search should print 3, but it never stops. Press ■ in a notebook, or `Ctrl+C` for a script. Find the mistake by reading the code first.

```text
def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            low = middle
        else:
            high = middle - 1

print(binary_search([1, 4, 6, 9], 9))
```

## Mini-project: a sequence search tool

**Problem.** You have a collection of DNA sequences, and want to find the ones most like a new sequence. Comparing every letter of every sequence is slow, so you first compare short pieces called **k-mers**. The 3-mers of `ATGCA` are `ATG`, `TGC` and `GCA`.

**Requirements**

1. `kmers(sequence, k)` returns the set of k-mers.
2. A class `SequenceIndex` with a dictionary from each k-mer to the names of the sequences that contain it.
3. `index.add(name, sequence)` adds a sequence.
4. `index.search(query, top=3)` returns a list of `(name, shared)`, where `shared` is the number of k-mers in common. Sort by the highest number first, then by name, and leave out sequences that share nothing.

**Test it**

```python exercise
assert kmers("ATGCA", 3) == {"ATG", "TGC", "GCA"}
assert kmers("AT", 3) == set()
index = SequenceIndex(k=3)
index.add("gene1", "ATGCATGCC")
index.add("gene2", "TTTTTTTT")
index.add("gene3", "ATGCCCGGG")
assert index.search("ATGCC") == [("gene1", 3), ("gene3", 3)]
assert index.search("GCATG") == [("gene1", 3), ("gene3", 1)]
assert index.search("AAAAA") == []
assert index.search("ATGCC", top=1) == [("gene1", 3)]
print("All tests passed")
```

**Think about it.** With an index, why don't you need to look at `gene2` at all? Tools such as BLAST start with the same idea.

**Extension.** Re-rank the results with the edit distance from Lesson 9.

**Ready to move on?** Continue to [Stage 10](../10-development-tools/README.md). See the [solutions](../solutions/09-algorithms-and-data-structures.md) when you have tried it.
