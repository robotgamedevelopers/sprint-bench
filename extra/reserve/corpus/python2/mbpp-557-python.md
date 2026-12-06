---
family: corpus
slot: mbpp-557-python
language: python2
corpus_language: python
revision: 1
base: 329f9ea4001cf5389e59660671612a4fd2fd67af
base_files_sha256: c4bf07845bd9c7f92cfc1edff21e879b9fd40885119657ff54dbbaa370464df2
cases_sha256: 14eb3e0a312b1772b4acf6b5bb779c912b5a2d7ad36752175625ae510150fcf4
owned: 557.py
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/python2/mbpp-557-python.base/NOTICE.md
---
tier: flash
PATHS: 557.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=mbpp/557 kind=spec-impl

# toggle string (Python)

## The task

Write a function to toggle the case of all characters in a string.

## Interface

Implement these functions in `557.py` (Python 3.11 or newer, standard library only):

```python
def toggle_string(string: str) -> str:
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/557` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
