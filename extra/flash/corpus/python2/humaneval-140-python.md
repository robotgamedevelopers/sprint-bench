---
family: corpus
slot: humaneval-140-python
language: python2
corpus_language: python
revision: 1
base: a9eb89d9eaacf92d4a3a29406a1d796819457c33
base_files_sha256: 2837ec5e1a41d4344a0d393685e9fb5cddd054fb7808dcfa724f1cd5c9e9cb57
cases_sha256: 36deebf759f7cb7aec9f0cc7a9d5f04562e356cf81f030eb91adc723943e1db2
owned: 140.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-140-python.base/NOTICE.md
---
tier: flash
PATHS: 140.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/140 kind=spec-impl

# fix spaces (Python)

## The task

Given a string text, replace all spaces in it with underscores, 
and if a string has more than 2 consecutive spaces, 
then replace all consecutive spaces with - 

fix_spaces("Example") == "Example"
fix_spaces("Example 1") == "Example_1"
fix_spaces(" Example 2") == "_Example_2"
fix_spaces(" Example   3") == "_Example-3"

## Interface

Implement these functions in `140.py` (Python 3.11 or newer, standard library only):

```python
def fix_spaces(text: str) -> str:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/140` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
