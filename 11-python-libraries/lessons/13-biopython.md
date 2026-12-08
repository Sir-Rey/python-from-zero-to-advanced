# Lesson 13: Biopython

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/13-biopython.ipynb)

## Learning objectives

- Work with DNA, RNA and protein sequences.
- Read and write FASTA files.
- Compare two sequences.

## At a glance

| | |
|---|---|
| **What it is** | Tools for biological data |
| **Why it exists** | Biology has its own file formats, databases and methods |
| **Install** | `python -m pip install biopython` (in Colab: `%pip install biopython`) |
| **Import** | `from Bio import SeqIO` |
| **Main objects** | `Seq` (a sequence) and `SeqRecord` (a sequence with its name and notes) |
| **Limits** | For millions of reads, use specialised programs |
| **Use it when** | You work with sequences, GenBank or NCBI |

## The idea in plain English

In Stage 04 you built a small DNA toolkit. Biopython is the professional version: the same ideas, with all the special cases handled.

## Why it matters

Primers, gene annotation and phylogenetics all start with reading sequences correctly.

## Simple examples

### A sequence

```python
from Bio.Seq import Seq

gene = Seq("ATGGCCATTGTAATGGGCCGCTGA")
print(len(gene), gene[0:3], gene.count("G"))
print(gene.complement())
print(gene.reverse_complement())
```

Output:

```text
24 ATG 8
TACCGGTAACATTACCCGGCGACT
TCAGCGGCCCATTACAATGGCCAT
```

A `Seq` behaves like a string, with biology added.

### From DNA to protein

```python continue
print(gene.transcribe())
print(gene.translate())
print(gene.translate(to_stop=True))
```

Output:

```text
AUGGCCAUUGUAAUGGGCCGCUGA
MAIVMGR*
MAIVMGR
```

The star marks a stop codon. `to_stop=True` ends the protein there.

### GC content

```python
from Bio.SeqUtils import gc_fraction

print(gc_fraction("ATGC"))
print(f"{gc_fraction('GGGCAT'):.1%}")
```

Output:

```text
0.5
66.7%
```

## Files

### Read FASTA

```python
from pathlib import Path

from Bio import SeqIO

Path("genes.fasta").write_text(
    ">gene1 drought response\nATGGCCATTGTA\nATGGGCTGA\n>gene2 unknown\nATGAAATAG\n", encoding="utf-8"
)

for record in SeqIO.parse("genes.fasta", "fasta"):
    print(record.id, len(record.seq), record.description)
```

Output:

```text
gene1 21 gene1 drought response
gene2 9 gene2 unknown
```

`parse` is a generator, so it can handle huge files.

### A dictionary of sequences

```python continue
records = SeqIO.to_dict(SeqIO.parse("genes.fasta", "fasta"))
print(sorted(records))
print(records["gene2"].seq.translate(to_stop=True))
```

Output:

```text
['gene1', 'gene2']
MK
```

### Filter and write

```python continue
long_records = [record for record in records.values() if len(record.seq) > 10]
print(SeqIO.write(long_records, "long.fasta", "fasta"), "saved")
print(Path("long.fasta").read_text(encoding="utf-8").splitlines()[0])
```

Output:

```text
1 saved
>gene1 drought response
```

### Make a record

```python
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

record = SeqRecord(Seq("ATGAAATAG"), id="demo1", description="a tiny gene")
print(record.format("fasta"))
```

Output:

```text
>demo1 a tiny gene
ATGAAATAG
```

## More examples

### Find a pattern

```python
from Bio.Seq import Seq

sequence = Seq("CCGAATTCGGGAATTCAA")
site = "GAATTC"
print(sequence.find(site), sequence.count(site))
print([i for i in range(len(sequence)) if sequence[i:].startswith(site)])
```

Output:

```text
2 2
[2, 10]
```

`GAATTC` is where the enzyme EcoRI cuts.

### Restriction enzymes

```python
from Bio.Restriction import EcoRI
from Bio.Seq import Seq

sequence = Seq("CCGAATTCGGGAATTCAA")
print(EcoRI.site, EcoRI.search(sequence))
print([len(fragment) for fragment in EcoRI.catalyse(sequence)])
```

Output:

```text
GAATTC [4, 12]
[3, 8, 7]
```

`search` gives the position of the first base after each cut, counting from 1. Two cuts make three fragments.

### Primer melting temperature

```python
from Bio.SeqUtils import MeltingTemp

print(MeltingTemp.Tm_Wallace("ACGTTGCATGCA"))
```

Output:

```text
36.0
```

The Wallace rule (2 x AT + 4 x GC) is a rough guide for short primers. `Tm_NN` is more accurate.

### Align two sequences

```python
from Bio.Align import PairwiseAligner

aligner = PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 1
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -2
print(aligner.score("GATTACA", "GATTACA"))
print(aligner.score("GATTACA", "GACTACA"))
print(aligner.score("GATTACA", "GATACA"))
```

Output:

```text
7.0
5.0
4.0
```

Seven matches give 7. One mismatch gives 6 - 1 = 5. One gap gives 6 - 2 = 4. To see an alignment, use `print(aligner.align(a, b)[0])`.

### Proteins

```python
from Bio.SeqUtils.ProtParam import ProteinAnalysis

protein = ProteinAnalysis("MAIVMGR")
print(protein.count_amino_acids()["M"])
print(round(protein.molecular_weight()))
```

Output:

```text
2
777
```

### All three reading frames

```python
from Bio.Seq import Seq

sequence = Seq("CATGGCCTGAA")
for frame in range(3):
    length = 3 * ((len(sequence) - frame) // 3)
    print(frame, sequence[frame : frame + length].translate())
```

Output:

```text
0 HGL
1 MA*
2 WPE
```

A protein can start at any of three positions. Frame 1 looks like a tiny gene: a start (M) and a stop (*).

## Download from NCBI

```python download
from Bio import Entrez, SeqIO

Entrez.email = "you@example.com"  # use your own address: NCBI requires it
with Entrez.efetch(db="nucleotide", id="NM_001111984", rettype="gb", retmode="text") as handle:
    record = SeqIO.read(handle, "genbank")
print(record.id, record.annotations["organism"], len(record.seq))
```

Send at most three requests per second, and save what you download. The GenBank format includes **features**, such as where each coding region lies: look at `record.features`.

> **Coming from R?** Bioconductor's `Biostrings` is the closest match.

## Common mistakes

- Translating a sequence whose length isn't a multiple of three. You get a warning, and the last bases are ignored.
- Forgetting the other strand. Genes lie on both, so check the reverse complement too.
- Mixing up DNA (T) and RNA (U).

## Practical applications

Checking primers, preparing sequences for BLAST and studying drought or disease genes in sorghum.

## Exercises

**Level 1**

1. What does `*` mean in a translated sequence?
2. Why is `SeqIO.parse` safe for very large files?

**Level 2**

3. Write a FASTA file with three sequences. Read it, and print them sorted by GC content.
4. Find all three reading frames of the **reverse complement** of `CATGGCCTGAA`.

## Challenge

5. Write `longest_orf(sequence)`. It searches all six reading frames for the longest protein that starts with M and ends at a stop codon.

## Summary

`Seq` handles sequences, and `SeqIO` reads and writes files. Restriction, alignment and NCBI tools are included.

## Further reading

- [Biopython documentation](https://biopython.org/wiki/Documentation)

[← Previous](12-requests.md) | [Stage overview](../README.md) | [Next: Stage 11 assessment →](../assessment.md)
