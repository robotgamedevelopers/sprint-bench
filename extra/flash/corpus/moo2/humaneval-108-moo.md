---
family: corpus
slot: humaneval-108-moo
language: moo2
corpus_language: moo
revision: 1
base: 7ca77c8790826b327121a9621c211cb7e4a2debf
base_files_sha256: 9452bbc4dbc5db83943a822dbbab47e070516efcd91f20e61c6b535bf148f7d1
cases_sha256: 99c9672e6e439daa5d37925574cdc8b3cd45f3f1497251af962daecec2a19c8a
owned: solution.moo
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/moo2/humaneval-108-moo.base/NOTICE.md
---
tier: flash
PATHS: solution.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=humaneval/108 kind=spec-impl

# count nums (Moo)

## The task

Write a function count_nums which takes an array of integers and returns
the number of elements which has a sum of digits > 0.
If a number is negative, then its first signed digit will be negative:
e.g. -123 has signed digits -1, 2, and 3.
>>> count_nums([]) == 0
>>> count_nums([-1, 11, -11]) == 1
>>> count_nums([1, 1, 2]) == 3

## Interface

Implement the following functions in the table returned by `solution.moo` (Moo 1.3).

```luau
type Integer = number | string
solution["count_nums"] = function(arg_arr: {Integer}): Integer
```

Use a native integral number for magnitudes up to 140737488355327 and a canonical decimal string for larger signed 64-bit magnitudes. Strings are UTF-8 byte strings. Lists and sets are dense one-based arrays; set elements must be unique. Maps use string keys. A tuple uses fields v1, v2, and so on. An optional is {} for absent or {value=x} for present.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.moo) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/108` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
