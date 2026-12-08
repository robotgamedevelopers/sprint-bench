---
family: corpus
slot: ex-binary-search-tree-go
language: go2
corpus_language: go
revision: 1
base: 4bac40c8352453bbcfe9471d53047cc8bdc9dc44
base_files_sha256: 223401b1d845c29ac42ec59665705669a9ea815e0bb27326cf7a8429395b51be
cases_sha256: d6d11887e0469057d4f5497d66876377d1a8a11391c6f0ea90e0ec3163171e81
owned: binarysearchtree.go
licence: MIT
notice: extra/flash/corpus/go2/ex-binary-search-tree-go.base/NOTICE.md
---
tier: flash
PATHS: binarysearchtree.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/binary-search-tree kind=spec-impl

# Binary Search Tree (Go)

## The task

### Instructions

Insert and search for numbers in a binary tree.

When we need to represent sorted data, an array does not make a good data structure.

Say we have the array `[1, 3, 4, 5]`, and we add 2 to it so it becomes `[1, 3, 4, 5, 2]`.
Now we must sort the entire array again!
We can improve on this by realizing that we only need to make space for the new item `[1, nil, 3, 4, 5]`, and then adding the item in the space we added.
But this still requires us to shift many elements down by one.

Binary Search Trees, however, can operate on sorted data much more efficiently.

A binary search tree consists of a series of connected nodes.
Each node contains a piece of data (e.g. the number 3), a variable named `left`, and a variable named `right`.
The `left` and `right` variables point at `nil`, or other nodes.
Since these other nodes in turn have other nodes beneath them, we say that the left and right variables are pointing at subtrees.
All data in the left subtree is less than or equal to the current node's data, and all data in the right subtree is greater than the current node's data.

For example, if we had a node containing the data 4, and we added the data 2, our tree would look like this:

![A graph with root node 4 and a single child node 2.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2.svg)

```text
      4
     /
    2
```

If we then added 6, it would look like this:

![A graph with root node 4 and two child nodes 2 and 6.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2-6.svg)

```text
      4
     / \
    2   6
```

If we then added 3, it would look like this

![A graph with root node 4, two child nodes 2 and 6, and a grandchild node 3.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2-6-3.svg)

```text
       4
     /   \
    2     6
     \
      3
```

And if we then added 1, 5, and 7, it would look like this

![A graph with root node 4, two child nodes 2 and 6, and four grandchild nodes 1, 3, 5 and 7.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2-6-1-3-5-7.svg)

```text
          4
        /   \
       /     \
      2       6
     / \     / \
    1   3   5   7
```

### Credit

The images were created by [habere-et-dispertire][habere-et-dispertire] using [PGF/TikZ][pgf-tikz] by Till Tantau.

[habere-et-dispertire]: https://exercism.org/profiles/habere-et-dispertire
[pgf-tikz]: https://en.wikipedia.org/wiki/PGF/TikZ

## Interface

Implement these functions in `binarysearchtree.go`, package `binarysearchtree` (Go 1.26 or newer, standard library only):

```go
// TreeShape: the binary search tree made by inserting tree_data (a non-empty list) in order into an empty tree: the first value is the root; each later value goes into the left subtree of a node when it is less than or equal to the node's value, else into the right subtree. Return the tree as a string: a node with no children is its value in decimal (e.g. "4"); any other node is value(left,right) where an empty child is written as nothing, e.g. "4(2,)" (left child 2 only), "4(,5)", "4(2(1,3),6(5,7))"
func TreeShape(treeData []int) string

// SortedData: the values of the same tree (built as tree_shape builds it from a non-empty tree_data) read in order, i.e. tree_data sorted ascending, duplicates kept
func SortedData(treeData []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/binary-search-tree` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
