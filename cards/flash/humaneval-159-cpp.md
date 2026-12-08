# eat (C++)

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

Implement the following C++20 functions in `solution.cpp` within namespace `solution`.
The declarations are in `solution.hpp`. Use the standard library. The driver runs on POSIX hosts.

```cpp
std::vector<std::int64_t> fn_eat(std::int64_t arg_number, std::int64_t arg_need, std::int64_t arg_remaining);
```

Strings contain UTF-8 bytes. Integers are signed 64-bit values.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate.cpp) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/159` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/cpp2/humaneval-159-cpp.md) · [Starter files](../../extra/flash/corpus/cpp2/humaneval-159-cpp.base/)
