---
family: corpus
slot: mbpp-308-starlark
language: starlark
corpus_language: starlark
revision: 1
base: d93376e5b7c6147b8f3fd6b26c257b3c2518e2ff
base_files_sha256: 4e15ff94b3c37fead13163b00e4368fd04a84ad3211acd68c51abb5687f502d8
cases_sha256: 992ce9323c7c755dab27132ad8b14b4193084f07780fc2f5fffdadc716c26d26
owned: solution.star
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/starlark/mbpp-308-starlark.base/NOTICE.md
---
tier: flash
PATHS: solution.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=mbpp/308 kind=spec-impl

# large product (Starlark)

## The task

Write a function to find the specified number of largest products from two given lists, selecting one factor from each list. Return up to `n` products in descending order. Count every pair of positions, one from each list, so equal products can appear more than once.

## Interface

Define these functions at the top level of `solution.star` (Starlark, as implemented by go.starlark.net; `while` loops, recursion and sets are enabled, `load` is not available):

- `large_product(nums1: list<int>, nums2: list<int>, n: int) -> list<int>`

Each call receives its arguments positionally and returns the result. Types: `int` is a Starlark int and a result must fit in signed 64 bits; `float` is a float (return a float such as `2.0` or `float(n)`, not an int); `string` is UTF-8 text, where `len` and indexing count bytes (use `.codepoints()` for characters); `list<T>` is a list; `tuple<...>` is a tuple of exactly that length; `set<T>` is a `set(...)`; `map<string,T>` is a dict with string keys; `optional<T>` is `None` or the value. A list, tuple, set or dict of the wrong kind is a wrong answer.

Top-level variables are frozen once the file has loaded: functions may read them but not change them. `print` writes to standard error and is not part of the result.
All strings are ASCII.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate/go.mod, tests/gate/go.sum, tests/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/308` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
