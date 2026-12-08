---
family: corpus
slot: ex-rational-numbers-go
language: go2
corpus_language: go
revision: 1
base: 653bbb858ae72efb13095193c4aea86b9747d1a1
base_files_sha256: 04e5395b313eff370c96b53ca5c8cd13fabab0ec83eb94df0fc1335525377002
cases_sha256: bc12f05afc3bfd16f8edd97cbdb69067582bcafa25d8fd2a1af0ea725ccd9ba3
owned: rationalnumbers.go
licence: MIT
notice: extra/flash/corpus/go2/ex-rational-numbers-go.base/NOTICE.md
---
tier: flash
PATHS: rationalnumbers.go
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=go2 source=exercism/rational-numbers kind=spec-impl

# Rational Numbers (Go)

## The task

### Instructions

A rational number is defined as the quotient of two integers `a` and `b`, called the numerator and denominator, respectively, where `b != 0`.

~~~~exercism/note
Note that mathematically, the denominator can't be zero.
However in many implementations of rational numbers, you will find that the denominator is allowed to be zero with behaviour similar to positive or negative infinity in floating point numbers.
In those cases, the denominator and numerator generally still can't both be zero at once.
~~~~

The absolute value `|r|` of the rational number `r = a/b` is equal to `|a|/|b|`.

The sum of two rational numbers `r₁ = a₁/b₁` and `r₂ = a₂/b₂` is `r₁ + r₂ = a₁/b₁ + a₂/b₂ = (a₁ * b₂ + a₂ * b₁) / (b₁ * b₂)`.

The difference of two rational numbers `r₁ = a₁/b₁` and `r₂ = a₂/b₂` is `r₁ - r₂ = a₁/b₁ - a₂/b₂ = (a₁ * b₂ - a₂ * b₁) / (b₁ * b₂)`.

The product (multiplication) of two rational numbers `r₁ = a₁/b₁` and `r₂ = a₂/b₂` is `r₁ * r₂ = (a₁ * a₂) / (b₁ * b₂)`.

Dividing a rational number `r₁ = a₁/b₁` by another `r₂ = a₂/b₂` is `r₁ / r₂ = (a₁ * b₂) / (a₂ * b₁)` if `a₂` is not zero.

Exponentiation of a rational number `r = a/b` to a non-negative integer power `n` is `r^n = (a^n)/(b^n)`.

Exponentiation of a rational number `r = a/b` to a negative integer power `n` is `r^n = (b^m)/(a^m)`, where `m = |n|`.

Exponentiation of a rational number `r = a/b` to a real (floating-point) number `x` is the quotient `(a^x)/(b^x)`, which is a real number.

Exponentiation of a real number `x` to a rational number `r = a/b` is `x^(a/b) = root(x^a, b)`, where `root(p, q)` is the `q`th root of `p`.

Implement the following operations:

- addition, subtraction, multiplication and division of two rational numbers,
- absolute value, exponentiation of a given rational number to an integer power, exponentiation of a given rational number to a real (floating-point) power, exponentiation of a real number to a rational number.

Your implementation of rational numbers should always be reduced to lowest terms.
For example, `4/4` should reduce to `1/1`, `30/60` should reduce to `1/2`, `12/8` should reduce to `3/2`, etc.
To reduce a rational number `r = a/b`, divide `a` and `b` by the greatest common divisor (gcd) of `a` and `b`.
So, for example, `gcd(12, 8) = 4`, so `r = 12/8` can be reduced to `(12/4)/(8/4) = 3/2`.
The reduced form of a rational number should be in "standard form" (the denominator should always be a positive integer).
If a denominator with a negative integer is present, multiply both numerator and denominator by `-1` to ensure standard form is reached.
For example, `3/-4` should be reduced to `-3/4`.

Assume that the programming language you are using does not have an implementation of rational numbers.

## Interface

Implement these functions in `rationalnumbers.go`, package `rationalnumbers` (Go 1.26 or newer, standard library only):

```go
// Add: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 + r2
func Add(r1 []int, r2 []int) []int

// Sub: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 - r2
func Sub(r1 []int, r2 []int) []int

// Mul: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 * r2
func Mul(r1 []int, r2 []int) []int

// Divide: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r1 / r2 (r2 is never zero)
func Divide(r1 []int, r2 []int) []int

// Absolute: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. the absolute value of r
func Absolute(r []int) []int

// ExpRational: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r raised to the integer power n (n may be zero or negative: r^-m is 1/r^m; r is never zero when n is negative; anything to the power 0 is [1, 1])
func ExpRational(r []int, n int) []int

// ExpReal: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. the real number x (x > 0) raised to the rational power r, i.e. the (denominator)th root of x^numerator; compared to within 1e-6 (absolute or relative)
func ExpReal(x int, r []int) float64

// Reduce: A rational number is a list<int> [numerator, denominator] with a non-zero denominator; an argument need not be in lowest terms. Every rational result is reduced: numerator and denominator share no factor above 1, the denominator is positive, and zero is [0, 1]. r in lowest terms
func Reduce(r []int) []int
```

Types: `int` values fit in 64 bits; a nil slice and an empty slice are the same answer.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (cmd/gate/main.go) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from exercism/problem-specifications `exercises/rational-numbers` at `81954f930265` (MIT, Copyright (c) 2014, 2019, 2021 Exercism); see `NOTICE.md`.
