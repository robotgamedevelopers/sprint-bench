---
family: corpus
slot: humaneval-159-zig
language: zig
corpus_language: zig
revision: 1
base: 03bfbd617350ccd66b0be97959960464c75a7bf2
base_files_sha256: 07891d1a588b51e07e708e7956e007993670365c7559c45da418afb5ee8fb884
cases_sha256: 515ee778f0ac7fd606e52eb8853c7af582b12ec2ba073b109f86596d8bb21f2f
owned: solution.zig
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/zig/humaneval-159-zig.base/NOTICE.md
---
tier: flash
PATHS: solution.zig
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=zig source=humaneval/159 kind=spec-impl

# eat (Zig)

## The task

You're a hungry rabbit, and you already have eaten a certain number of carrots,
but now you need to eat more carrots to complete the day's meals.
you should return an array of [ total number of eaten carrots after your meals,
                                the number of carrots left after your meals ]
if there are not enough remaining carrots, you will eat all remaining carrots, but will still be hungry.

Example:
* eat(5, 6, 10) -> [11, 4]
* eat(4, 8, 9) -> [12, 1]
* eat(1, 10, 10) -> [11, 0]
* eat(2, 11, 5) -> [7, 0]

Variables:
@number : integer
    the number of carrots that you have eaten.
@need : integer
    the number of carrots that you need to eat.
@remaining : integer
    the number of remaining carrots thet exist in stock

Constrain:
* 0 <= number <= 1000
* 0 <= need <= 1000
* 0 <= remaining <= 1000

Have fun :)

## Interface

Implement the following public functions in `solution.zig` using Zig 0.17.1.

```zig
pub fn @"eat"(@"number": i64, @"need": i64, @"remaining": i64) []const i64
```

Strings are UTF-8 byte slices. Lists and sets are slices. Set elements must be unique. Maps use UTF-8 string keys. Return an error from an error-union function when requested. Keep returned slices and map storage valid after the call. Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate_driver.zig) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/159` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
