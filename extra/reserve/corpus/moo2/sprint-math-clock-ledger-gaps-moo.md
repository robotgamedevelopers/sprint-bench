---
family: corpus
slot: sprint-math-clock-ledger-gaps-moo
language: moo2
corpus_language: moo
revision: 1
base: 68cd6e080b4fa49d98ac84ad76472c347819f310
base_files_sha256: e71248b1c1b394f5b24eab02205c2bc5d3905ea3eca6a78dccd0ca794f4dbb32
cases_sha256: 44042f39fd5ec32ec58147a88c34dfc536304d700d70fa060f1a86d41ee11934
owned: main.moo
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/moo2/sprint-math-clock-ledger-gaps-moo.base/NOTICE.md
---
tier: frontier
PATHS: main.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=sprint-math/clock-ledger-gaps kind=spec-impl

# Clock Ledger Gaps (Moo)

# Clock Ledger Gaps

A clock network has n labelled clocks. Each clock displays an unknown offset x_i in {0,...,71}. Clock 0 is the origin and x_0 = 0. A reading (a,b,d,w) says that x_b − x_a is congruent to w modulo d. The divisor d may differ between readings. Duplicate readings, self readings, inconsistent cycles and isolated clocks are allowed.

In each query (l,r,s,t) a log segment has been lost. Temporarily discard exactly readings l through r inclusive and trust every other reading. Queries are independent and never modify the log. A calibration is a full ordered vector of all n offsets satisfying the trusted readings and x_0=0.

* If no calibration exists, output 0 0 0.
* Otherwise let S be the set of possible residues of x_t − x_s modulo 72 across all calibrations. Output C D W. C is the number of calibrations modulo 1,000,003. D is the largest positive divisor of 72 for which all elements of S are congruent to one another modulo D; W is their shared residue in 0 through D−1. When D=1, W=0. A completely determined difference has D=72. If s=t its difference is zero even if the clock is isolated.

The first input line gives n m q. Each of the next m lines contains a b d w, followed by q query lines containing l r s t. Clocks and readings are zero-based. Bounds are 1 ≤ n,m,q ≤ 16,000, 0 ≤ a,b,s,t < n, 0 ≤ l ≤ r < m, d is a positive divisor of 72, and 0 ≤ w < d. Emit one triple per query.

## Interface

Write the whole Moo program in `main.moo`. It receives the complete input as one program vararg containing lower-case hexadecimal bytes. Print the answer to standard output. The judge compares whitespace-separated tokens. Use only the standard library. Edit only the file listed in PATHS.

## Checking

Run `python3 tests/check.py` to check the published examples.

## Source

Stella Codex for Sprint Bench contributors, 2026-12-06. Original evaluation-only problem, statement, cases and algorithm. See `NOTICE.md`.
