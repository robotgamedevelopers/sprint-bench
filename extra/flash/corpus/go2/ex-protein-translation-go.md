---
family: corpus
slot: ex-protein-translation-go
language: go2
corpus_language: go
revision: 1
base: a7715a123223096c53ec9e4d38ae532bbc94d641
base_files_sha256: 0da5f66724959211ba9e9e8e589337a75a0f4b18ba32a9deb9f1544d6c50e3a9
cases_sha256: ca28db3ec25aa80173beb294c80a5f13032fed20d973e26d609d4df46169a06a
owned: proteintranslation.go
licence: MIT
notice: extra/flash/corpus/go2/ex-protein-translation-go.base/NOTICE.md
---
tier: flash
PATHS: proteintranslation.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/protein-translation kind=spec-impl

# Protein Translation (Go)

## The task

### Instructions

Your job is to translate RNA sequences into proteins.

RNA strands are made up of three-nucleotide sequences called **codons**.
Each codon translates to an **amino acid**.
When joined together, those amino acids make a protein.

In the real world, there are 64 codons, which in turn correspond to 20 amino acids.
However, for this exercise, you’ll only use a few of the possible 64.
They are listed below:

| Codon              | Amino Acid    |
| ------------------ | ------------- |
| AUG                | Methionine    |
| UUU, UUC           | Phenylalanine |
| UUA, UUG           | Leucine       |
| UCU, UCC, UCA, UCG | Serine        |
| UAU, UAC           | Tyrosine      |
| UGU, UGC           | Cysteine      |
| UGG                | Tryptophan    |
| UAA, UAG, UGA      | STOP          |

For example, the RNA string “AUGUUUUCU” has three codons: “AUG”, “UUU” and “UCU”.
These map to Methionine, Phenylalanine, and Serine.

### “STOP” Codons

You’ll note from the table above that there are three **“STOP” codons**.
If you encounter any of these codons, ignore the rest of the sequence — the protein is complete.

For example, “AUGUUUUCUUAAAUG” contains a STOP codon (“UAA”).
Once we reach that point, we stop processing.
We therefore only consider the part before it (i.e. “AUGUUUUCU”), not any further codons after it (i.e. “AUG”).

Learn more about [protein translation on Wikipedia][protein-translation].

[protein-translation]: https://en.wikipedia.org/wiki/Translation_(biology)

## Interface

Implement these functions in `proteintranslation.go`, package `proteintranslation` (Go 1.26 or newer, standard library only):

```go
// Proteins: the proteins of an RNA strand, read three letters (a codon) at a time from the start: AUG Methionine; UUU, UUC Phenylalanine; UUA, UUG Leucine; UCU, UCC, UCA, UCG Serine; UAU, UAC Tyrosine; UGU, UGC Cysteine; UGG Tryptophan; UAA, UAG, UGA STOP. Translation ends at the first STOP codon (which is not output) or at the end of the strand; an error when a codon read before that is not in the table, including an incomplete codon at the end
func Proteins(strand string) ([]string, error)
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Where the description calls for an error, return a non-nil `error` (its text is not checked) and any value; otherwise return a nil error. Do not panic.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/protein-translation` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
