---
family: corpus
slot: mbpp-99-go
language: go2
corpus_language: go
revision: 1
base: b030b744140f593272737288577a71683db37aa4
base_files_sha256: 2389cfd7ea71cc0844c0d1802a565924fd74237f8aa037134b74c2ce96f91c68
cases_sha256: 8399894b96a906845c2c71141f3c4e526b3c00b25b53ff0b556888a5eda38948
owned: task99.go
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/go2/mbpp-99-go.base/NOTICE.md
---
tier: flash
PATHS: task99.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=mbpp/99 kind=spec-impl

# decimal to binary (Go)

## The task

Write a function to convert the given decimal number to its binary equivalent, represented as a string with no leading zeros. Use only the binary digits of the magnitude, with a leading minus sign for negative inputs. Return `"0"` for zero and omit the `0b` prefix.

## Interface

Implement these functions in `task99.go`, package `task99` (Go 1.26 or newer, standard library only):

```go
func DecimalToBinary(n int) string
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/99` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
