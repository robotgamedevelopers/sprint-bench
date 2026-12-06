---
family: corpus
slot: mbpp-293-js
language: js2
corpus_language: js
revision: 1
base: 4c6848ddf1798094658e3c12ec578e70d459a07f
base_files_sha256: fe16a08e51e3f5bca7997692cf9c6952363bee25e976c12eeaedcaaa16d3a956
cases_sha256: 9bd4e9bd31f582bf9b9a85a40b39cab12e12f39c71ea28fe78831c47eb16cbf7
owned: solution.js
licence: Apache-2.0 AND CC-BY-4.0
notice: extra/reserve/corpus/js2/mbpp-293-js.base/NOTICE.md
---
tier: flash
PATHS: solution.js
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=js2 source=mbpp/293 kind=spec-impl

# otherside rightangle (JavaScript)

## The task

Given positive integer lengths w and h of the two perpendicular legs of a right triangle, return the length of its hypotenuse.

## Interface

Implement these CommonJS exports in `solution.js` (Node.js 26, no packages).

- `otherside_rightangle(w: int, h: int) -> float`

Use bigint for every signed 64-bit int (e.g. 1n), Number for finite floats, boolean and string for their scalar types. Lists and fixed-length tuples use Array, sets use Set, and string-keyed maps use Map. An empty optional is null.
Return your result synchronously. Keep standard output free of diagnostics.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.cjs) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/mbppplus `Mbpp/293` at `MBPP+ v0.2.0` (Apache-2.0 AND CC-BY-4.0, MBPP+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on MBPP (Austin et al. 2021), Copyright Google LLC, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed by EvalPlus and by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.
