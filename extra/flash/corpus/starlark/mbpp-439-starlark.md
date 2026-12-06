---
family: corpus
slot: mbpp-439-starlark
language: starlark
corpus_language: starlark
revision: 1
base: 78fc770837113284956e9025d3344c66b7ab0afa
base_files_sha256: af52c830653c5f85e76f1948e9361429f884b47ad2b3db5a83f0ebee968193c7
cases_sha256: 2000a952674c27b366ebf0d2f88e33aeece7a11ac4de59873ade75cf276f7dc3
owned: solution.star
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/flash/corpus/starlark/mbpp-439-starlark.base/NOTICE.md
---
tier: flash
PATHS: solution.star
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=starlark source=mbpp/439 kind=spec-impl

# multiple to single (Starlark)

## The task

Join the decimal representations of the nonnegative integers in order, and return the resulting integer (ignoring any leading zeros). The list is nonempty and its result fits in a signed 64-bit integer.

## Interface

Define these functions at the top level of `solution.star` (Starlark, as implemented by go.starlark.net; `while` loops, recursion and sets are enabled, `load` is not available):

- `multiple_to_single(l: list<int>) -> int`

Each call receives its arguments positionally and returns the result. Types: `int` is a Starlark int and a result must fit in signed 64 bits; `float` is a float (return a float such as `2.0` or `float(n)`, not an int); `string` is UTF-8 text, where `len` and indexing count bytes (use `.codepoints()` for characters); `list<T>` is a list; `tuple<...>` is a tuple of exactly that length; `set<T>` is a `set(...)`; `map<string,T>` is a dict with string keys; `optional<T>` is `None` or the value. A list, tuple, set or dict of the wrong kind is a wrong answer.

Top-level variables are frozen once the file has loaded: functions may read them but not change them. `print` writes to standard error and is not part of the result.
All strings are ASCII.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.calls, tests/gate/go.mod, tests/gate/go.sum, tests/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/439` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
