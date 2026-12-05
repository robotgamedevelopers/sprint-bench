---
family: corpus
slot: humaneval-82
language: python2
corpus_language: python
revision: 1
base: c054a68bccfb096f732c0b101697b41de07a3f37
base_files_sha256: c4961316d7adadda5cd165e57dc8fdcd084220de91d213a67c090fba9ab4fe4a
cases_sha256: 0a4f2da080dbb1fce44919044e635b58660338e1eb0f85a53f47f64e30d4e456
owned: 82.py
licence: Apache-2.0 AND MIT
notice: incoming/corpus/python2/humaneval-82.base/NOTICE.md
admission: 5c79922df17b82d46e485ec4d2ecf3f38c787978345a32347d9566cd4728b180
---
tier: flash
PATHS: 82.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/82 kind=spec-impl

# prime length (Python)

## The task

Write a function that takes a string and returns True if the string
length is a prime number or False otherwise
Examples
prime_length('Hello') == True
prime_length('abcdcba') == True
prime_length('kittens') == True
prime_length('orange') == False

## Interface

Implement these functions in `82.py` (Python 3.11 or newer, standard library only):

```python
def prime_length(string: str) -> bool:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/82` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
