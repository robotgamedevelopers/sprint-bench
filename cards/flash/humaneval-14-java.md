# all prefixes (Java)

## The task

Return list of all prefixes from shortest to longest of the input string
>>> all_prefixes('abc')
['a', 'ab', 'abc']

## Interface

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static List<String> solve_all_prefixes(String arg_string)
```


## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from evalplus/humanevalplus `HumanEval/14` at `HumanEval+ v` (Apache-2.0 AND MIT, HumanEval+ (EvalPlus), Copyright the EvalPlus Team (Jiawei Liu, Chunqiu Steven Xia, Yuyao Wang, Lingming Zhang), Apache-2.0; built on HumanEval, Copyright (c) OpenAI, MIT. Changed by sprint-corpus: recast as a language-neutral record with fresh referee cases.); see `NOTICE.md`.

[Full card](../../extra/flash/corpus/java2/humaneval-14-java.md) · [Starter files](../../extra/flash/corpus/java2/humaneval-14-java.base/)
