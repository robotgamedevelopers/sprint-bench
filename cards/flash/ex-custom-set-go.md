# Custom Set (Go)

## The task

### Instructions

Create a custom set type.

Sometimes it is necessary to define a custom data structure of some type, like a set.
In this exercise you will define your own set.
How it works internally doesn't matter, as long as it behaves like a set of unique elements.

## Interface

Implement these functions in `customset.go`, package `customset` (Go 1.26 or newer, standard library only):

```go
// IsEmpty: whether the set has no elements; a set is given as a list of integers in any order; a value repeated in the list is the same single element
func IsEmpty(set []int) bool

// Contains: whether element is in the set; a set is given as a list of integers in any order; a value repeated in the list is the same single element
func Contains(set []int, element int) bool

// IsSubset: whether every element of set1 is in set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element
func IsSubset(set1 []int, set2 []int) bool

// IsDisjoint: whether set1 and set2 share no element; a set is given as a list of integers in any order; a value repeated in the list is the same single element
func IsDisjoint(set1 []int, set2 []int) bool

// IsEqual: whether set1 and set2 have the same elements; a set is given as a list of integers in any order; a value repeated in the list is the same single element
func IsEqual(set1 []int, set2 []int) bool

// AddElement: the set with element added; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
func AddElement(set []int, element int) []int

// Intersection: the elements in both set1 and set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
func Intersection(set1 []int, set2 []int) []int

// Difference: the elements of set1 that are not in set2; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
func Difference(set1 []int, set2 []int) []int

// UnionOf: the elements in set1 or set2 or both; a set is given as a list of integers in any order; a value repeated in the list is the same single element. The result is a list holding each element once, in any order.
func UnionOf(set1 []int, set2 []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/custom-set` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/go2/ex-custom-set-go.md) · [Starter files](../../extra/flash/corpus/go2/ex-custom-set-go.base/)
