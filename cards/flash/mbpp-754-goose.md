# extract index list (Goose)

## The task

Scan indices in increasing order up to the length of the shortest of the three lists. For each index where all three values agree, append that value to the result. Retain repeated values from different matching indices.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_extract_index_list(arg_l1: const i64[]&, arg_l2: const i64[]&, arg_l3: const i64[]&) -> i64[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/754` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/goose2/mbpp-754-goose.md) · [Starter files](../../extra/flash/corpus/goose2/mbpp-754-goose.base/)
