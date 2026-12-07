---
family: corpus
slot: mbpp-99-goose
language: goose2
corpus_language: goose
revision: 1
base: 70fb35cb73f1cf9a6f7493217a1bf5b7b1a5c28c
base_files_sha256: 463ac7b58a52970b828973f6ea4757e63db53c3f579eead8b7e0d332be5d9b58
cases_sha256: 273e065014d60517e666ea1b0d1eb852951b7e510433bc3bcaf598358c678f79
owned: solution.goose
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/goose2/mbpp-99-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=mbpp/99 kind=spec-impl

# decimal to binary (Goose)

## The task

Write a function to convert the given decimal number to its binary equivalent, represented as a string with no leading zeros. Use only the binary digits of the magnitude, with a leading minus sign for negative inputs. Return `"0"` for zero and omit the `0b` prefix.

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_decimal_to_binary(arg_n: i64) -> u8[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/99` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
