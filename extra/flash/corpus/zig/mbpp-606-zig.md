---
family: corpus
slot: mbpp-606-zig
language: zig
corpus_language: zig
revision: 1
base: 236b74f89beb2eac788ca72b68609e24c32d24e2
base_files_sha256: 685de202c37cabf25f6e3fc6a8ae8db380e1f289db296ab86b3c664f19d834a6
cases_sha256: 6f956d8a8fa2d94ed9af67d1101c9f54bb01f08f71ebe7e070b5ce22e6c74cff
owned: solution.zig
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/zig/mbpp-606-zig.base/NOTICE.md
---
tier: flash
PATHS: solution.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=mbpp/606 kind=spec-impl

# radian degree (Zig)

## The task

Write a function to convert degrees to radians.

## Interface

Implement the following public functions in `solution.zig` using Zig 0.17.1.

```zig
pub fn @"radian_degree"(@"degree": i64) f64
```

Strings are UTF-8 byte slices. Lists and sets are slices. Set elements must be unique. Maps use UTF-8 string keys. Return an error from an error-union function when requested. Keep returned slices and map storage valid after the call. Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate_driver.zig) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/606` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
