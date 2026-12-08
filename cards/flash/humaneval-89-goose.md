# encrypt (Goose)

## The task

Create a function encrypt that takes a string as an argument and
returns a string encrypted with the alphabet being rotated. 
The alphabet should be rotated in a manner such that the letters 
shift forward by four places, wrapping from z to a. Apply this rotation to lowercase ASCII letters and preserve every other character.
For example:
encrypt('hi') returns 'lm'
encrypt('asdfghjkl') returns 'ewhjklnop'
encrypt('gf') returns 'kj'
encrypt('et') returns 'ix'

## Interface

Implement the functions in `solution.goose` using Goose v2026.2.

```goose
fn solve_encrypt(arg_s: const u8[]&) -> u8[]
```

Strings are UTF-8 byte arrays. Lists and sets use arrays. Set-valued results may use any order. Write no output to stdout.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (gate.goose) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/89` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/goose2/humaneval-89-goose.md) · [Starter files](../../extra/flash/corpus/goose2/humaneval-89-goose.base/)
