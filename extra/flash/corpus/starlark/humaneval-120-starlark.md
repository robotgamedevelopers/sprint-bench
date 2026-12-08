---
family: corpus
slot: humaneval-120-starlark
language: starlark
corpus_language: starlark
revision: 1
base: de913b462b09ac42565e5ac8326549e8686bfd48
base_files_sha256: 440b77efde2bd061f137241b935f3713d544520501d1655ecbaafc8a2e47a4fc
cases_sha256: cbdb0c7719758ef9e89cd3de92b44a16c0715d82930eeea0f0dd64976217d634
owned: solution.star
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/starlark/humaneval-120-starlark.base/NOTICE.md
---
tier: flash
PATHS: solution.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=humaneval/120 kind=spec-impl

# maximum (Starlark)

## The task

Given an array arr of integers and a nonnegative integer k, return a sorted list 
of length k with the maximum k numbers in arr.

Example 1:

    Input: arr = [-3, -4, 5], k = 3
    Output: [-4, -3, 5]

Example 2:

    Input: arr = [4, -4, 4], k = 2
    Output: [4, 4]

Example 3:

    Input: arr = [-3, 2, 1, 2, -1, -2, 1], k = 1
    Output: [2]

Note:
    1. The length of the array will be in the range of [1, 1000].
    2. The elements in the array will be in the range of [-1000, 1000].
    3. 0 <= k <= len(arr)

## Interface

Define these functions at the top level of `solution.star` (Starlark, as implemented by go.starlark.net; `while` loops, recursion and sets are enabled, `load` is not available):

- `maximum(arr: list<int>, k: int) -> list<int>`

Each call receives its arguments positionally and returns the result. Types: `int` is a Starlark int and a result must fit in signed 64 bits; `float` is a float (return a float such as `2.0` or `float(n)`, not an int); `string` is UTF-8 text, where `len` and indexing count bytes (use `.codepoints()` for characters); `list<T>` is a list; `tuple<...>` is a tuple of exactly that length; `set<T>` is a `set(...)`; `map<string,T>` is a dict with string keys; `optional<T>` is `None` or the value. A list, tuple, set or dict of the wrong kind is a wrong answer.

Top-level variables are frozen once the file has loaded: functions may read them but not change them. `print` writes to standard error and is not part of the result.
All strings are ASCII.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate/go.mod, tests/gate/go.sum, tests/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/120` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
