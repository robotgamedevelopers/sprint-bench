---
family: corpus
slot: humaneval-82-goose
language: goose2
corpus_language: goose
revision: 1
base: 59f762ae56cbb2bd78a63cfb3e02b1d23935a617
base_files_sha256: ecfe33b103f7da72a395ca87d16e6ed6dcd9da503670dd89fa013e6e4d6c9985
cases_sha256: d5faa25e45deddf9df6883b943bff30250ce8184c525516d9a25eb3fc723fc8e
owned: solution.goose
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/goose2/humaneval-82-goose.base/NOTICE.md
---
tier: flash
PATHS: solution.goose
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=goose2 source=humaneval/82 kind=spec-impl

# prime length (Goose)

## The task

Write a function that takes a string and returns True if the string
length is a prime number or False otherwise
Examples
prime_length('Hello') == True
prime_length('abcdcba') == True
prime_length('kittens') == True
prime_length('orange') == False

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_prime_length(arg_string: const u8[]&) -> bool
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/82` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
