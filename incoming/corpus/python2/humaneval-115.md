---
family: corpus
slot: humaneval-115
language: python2
corpus_language: python
revision: 1
base: ecfe10b2d31dfa928963c25535bd258318b7f266
base_files_sha256: d6b1d979ba56d4c5ec4d78420bb1d0f0dfd5da6e2585357bde074edf36413e48
cases_sha256: cb024b30ee60030e6494bf4cf1406190f93828c59c0ff27b976a42aa4c9aca16
owned: 115.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-115.base/NOTICE.md
admission: df8fdf3e87ab4f61b166975fcab63a691fc05d9e4a4de8152e6d90d4b809fbe0
---
tier: flash
PATHS: 115.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/115 kind=spec-impl

# max fill (Python)

## The task

You are given a rectangular grid of wells. Each row represents a single well,
and each 1 in a row represents a single unit of water.
Each well has a corresponding bucket that can be used to extract water from it, 
and all buckets have the same capacity.
Your task is to use the buckets to empty the wells.
Output the number of times you need to lower the buckets.

Example 1:
    Input: 
        grid : [[0,0,1,0], [0,1,0,0], [1,1,1,1]]
        bucket_capacity : 1
    Output: 6

Example 2:
    Input: 
        grid : [[0,0,1,1], [0,0,0,0], [1,1,1,1], [0,1,1,1]]
        bucket_capacity : 2
    Output: 5

Example 3:
    Input: 
        grid : [[0,0,0], [0,0,0]]
        bucket_capacity : 5
    Output: 0

Constraints:
    * all wells have the same length
    * 1 <= grid.length <= 10^2
    * 1 <= grid[:,1].length <= 10^2
    * grid[i][j] -> 0 | 1
    * 1 <= capacity <= 10

## Interface

Implement these functions in `115.py` (Python 3.11 or newer, standard library only):

```python
def max_fill(grid: list[list[int]], capacity: int) -> int:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/115` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
