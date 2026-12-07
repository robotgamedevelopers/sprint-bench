---
family: corpus
slot: humaneval-101-python
language: python2
corpus_language: python
revision: 1
base: 8f6e127adb6f92daebced4f0bf692dd9dcedcbd4
base_files_sha256: e41570ec12b46fa27565e16867b94aa7eebaed0c1a53c97bff5f024daf84428a
cases_sha256: 397a1206db44fd2c492d0002240ee00637a5355bab4fb8a36bbd356cb224c950
owned: 101.py
licence: Apache-2.0 AND MIT
notice: extra/flash/corpus/python2/humaneval-101-python.base/NOTICE.md
---
tier: flash
PATHS: 101.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=humaneval/101 kind=spec-impl

# words string (Python)

## The task

Split the input into words separated by commas or whitespace (including spaces, tabs and newlines). Ignore empty fields and preserve the spelling and order of the words.

## Interface

Implement these functions in `101.py` (Python 3.11 or newer, standard library only):

```python
def words_string(s: str) -> list[str]:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/101` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
