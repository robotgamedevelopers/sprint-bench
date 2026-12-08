---
family: corpus
slot: mbpp-439-goose
language: goose2
corpus_language: goose
revision: 1
base: 81cc8f5c292073856958661f6a15140ab48334b2
base_files_sha256: ba9840bf95f94f73eb5edae0c27c7593936ef6659dd820bfce778e802c1a4ff1
cases_sha256: 0409345a8950a7e2c3adcce2587883440e9ea497813d090354096047fe66a890
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/goose2/mbpp-439-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/439 kind=spec-impl

# multiple to single (Goose)

## The task

Write a function to join a list of multiple integers into a single integer.

Concatenate decimal integers in input order. Only the leading integer may be negative, providing the sign of the concatenated result. The result fits signed 64-bit arithmetic.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_multiple_to_single(arg_l: const i64[]&) -> i64
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/439` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
