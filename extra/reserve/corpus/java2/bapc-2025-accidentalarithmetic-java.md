---
family: corpus
slot: bapc-2025-accidentalarithmetic-java
language: java2
corpus_language: java
revision: 1
base: 865a001f9977dce7fc3e5b541163d8b3f8fecdb5
base_files_sha256: 53f1f8fd5d977811c1a2670ceb44c673b49710918284cf48f518c044515d077c
cases_sha256: b03830f52ee27239adab28fd1b73470f4f5c842a68098dbee4a78c65f604aae7
owned: Main.java
licence: CC-BY-SA-4.0
notice: extra/reserve/corpus/java2/bapc-2025-accidentalarithmetic-java.base/NOTICE.md
---
tier: pro
PATHS: Main.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=bapc/2025-accidentalarithmetic kind=spec-impl

# Accidental Arithmetic (Java)

## The task

*[Figure omitted: Your trusted Brittle Arithmetic Portable Calculator.
Drawing by Freek Henstra]*



It is the 25th of January, 2025.
You are working on your final report for the statistics class.
However, when you enter the calculations into your trusted Brittle Arithmetic Portable Calculator, you notice that the
`+`
and
`-`
buttons have malfunctioned.
Whenever you press a numeric button (a button from
`0`
through
`9`
\,),
an additional button press may be registered immediately after:
either the
`+`
button, or the
`-`
button, or neither (but never both).
"Ugh," you think to yourself, "why did I not buy a Backup Arithmetic Portable Calculator..."
But then you get an idea to save yourself from getting a low grade.

After some experimentation, you statistically determined that pressing a numeric button results in an additional
`+`
input $45%$ of the time, and the same holds for the
`-`
button
(and never both at the same time).
You decide that you should write your report about your findings.
In addition to statistical analysis, the teacher requires you to perform some probabilistic predictions based on a statistical model.
You decide to investigate what your calculator does when you try to simply input a natural number.

Given a natural number $n$, you consider entering the number into the calculator by pressing the numeric buttons corresponding to the standard base $10$ representation of $n$.
The calculator may register a
`+`
or
`-`
button press in between the digits of $n$, which results in an arithmetic expression.
You wonder what happens if you press
`=`
to evaluate the expression.
Luckily, if your expression ends with a
`+`
or
`-`
\,, the calculator ignores this, such that this evaluation always results in an integer.
To finish your report, you decide to write a program that determines the expected value of this result for any given value of $n$.

### Input

The input consists of:

- One line with an integer $n$ ($0 \leq n < 10^{1000}$), the number that you will enter into the calculator.

### Output

Output the expected value of the result.

Your answer should have an absolute or relative error of at most $10^{-6}$.

## Interface

Write the whole program in `Main.java` (Java 21 (javac --release 21), standard library only). It reads the input from standard input and writes the answer to standard output.
The output is compared as whitespace-separated tokens; numbers within 1e-06 (absolute or relative) are equal.
The source's time limit is 1000 ms per test (C speed); the check allows more and reports an overrun as a timeout. Use an algorithm that fits the limits in the statement.
Exit with status 0. Print nothing but the answer.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver () on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from BAPC `accidentalarithmetic` at `sha256:e7ee1` (CC-BY-SA-4.0, "Accidental Arithmetic" by Freek Henstra, BAPC 2025; rights holder: The BAPC 2025 Jury; licence CC-BY-SA-4.0 (problem.yaml license: 'cc by-sa') In this adaptation, calculator-key artwork is rendered as text.); see `NOTICE.md`.
