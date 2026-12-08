# Project 14: Biological sequence analysis

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/14-sequence-analysis.ipynb)

## Problem statement

You have the same short gene region from five sorghum lines. Find the differences, work out what they do to the protein, and group the lines by similarity. (The sequences are invented.)

## Learning objectives

- Compare sequences position by position.
- Tell silent changes from changes that matter.
- Build a distance table and group by it.

## Required concepts

Biopython (Stage 11), sets and dictionaries (Stage 03), clustering (Stage 11). In Colab, run `%pip install biopython` first.

## Requirements

1. `variants(sequences)` returns a dictionary from each variable position (counting from 1) to the base of each line.
2. `effect(reference, other)` returns a list of the amino acids that changed, such as `["A2V"]` (A at position 2 became V). Silent changes aren't listed.
3. `distances(sequences)` returns a DataFrame with the number of differences between every pair.
4. `groups(sequences, limit)` puts lines in the same group if they're linked by a distance up to the limit.
5. Write a short interpretation.

## Step-by-step guidance

1. The sequences have equal lengths, so `zip` is enough. No alignment is needed.
2. Translate both sequences, and compare the proteins.
3. For the distances, use two loops or a comprehension.
4. For the groups, use SciPy's `linkage(..., method="single")` and `fcluster`, or write a search with a stack (Stage 09).

```python exercise
SEQUENCES = {
    "Line1": "ATGGCTGAAAAATTTTGA",
    "Line2": "ATGGCCGAAAAATTTTGA",
    "Line3": "ATGGTTGAAAAATTTTGA",
    "Line4": "ATGGCTGAACGATACTGA",
    "Line5": "ATGGCTGAACGATATTGA",
}
```

## Expected output

```text
Line1 -> Line2: []
Line1 -> Line3: ['A2V']
Line1 -> Line4: ['K4R', 'F5Y']
```

## Your program

```python exercise
import pandas as pd
from Bio.Seq import Seq


def variants(sequences):
    """Return the bases at each variable position."""
    # Replace this line with your code
    return {}
```

## Testing

```python exercise
found = variants(SEQUENCES)
assert sorted(found) == [5, 6, 10, 11, 14, 15]
assert found[5]["Line3"] == "T"
assert effect(SEQUENCES["Line1"], SEQUENCES["Line2"]) == []
assert effect(SEQUENCES["Line1"], SEQUENCES["Line3"]) == ["A2V"]
assert effect(SEQUENCES["Line1"], SEQUENCES["Line5"]) == ["K4R", "F5Y"]
table = distances(SEQUENCES)
assert table.loc["Line1", "Line2"] == 1
assert table.loc["Line4", "Line5"] == 1
assert (table == table.T).all().all()
assert sorted(map(sorted, groups(SEQUENCES, limit=2))) == [["Line1", "Line2", "Line3"], ["Line4", "Line5"]]
print("All tests passed")
```

## Extension challenges

- Download real sequences of one gene from NCBI, and align them first.
- Draw a tree with `scipy.cluster.hierarchy.dendrogram`.
- Find restriction enzymes that cut only one of the two groups. Such a difference can be used as a simple marker (a CAPS marker).

[← Previous project](13-image-application.md) | [All projects](../README.md) | [Next project →](15-farm-survey-eda.md)
