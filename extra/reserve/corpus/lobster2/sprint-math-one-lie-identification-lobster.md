---
family: corpus
slot: sprint-math-one-lie-identification-lobster
language: lobster2
corpus_language: lobster
revision: 1
base: cc86a05a183ee00de839fa3b562bb9016b3b6370
base_files_sha256: 4e7c89ce241af1297949b91f422ab36abd639e290401bc023d60fe26fcc0ed9d
cases_sha256: 78570e41a4f148e995edae5ee0145785d1ebcae87b7f627967e534eacaa82ea1
owned: solution.lobster
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/lobster2/sprint-math-one-lie-identification-lobster.base/NOTICE.md
---
tier: beyond
PATHS: solution.lobster
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lobster2 source=sprint-math/one-lie-identification kind=spec-impl

# Adaptive identification with a lie and a budget

An instrument hides one fixed hypothesis numbered 0 through n−1. Test j has a binary answer. Its truthful answer for hypothesis i is bit i of masks[j]. Over the entire experiment at most one returned answer may be a lie. A test with cost zero is disabled. Every other test charges costs[j], may be chosen repeatedly, and reveals only its reported answer. Decide whether an adaptive policy can identify the hypothesis with certainty without exceeding the initial budget on any legal transcript. Return a verifiable certificate on either outcome.

Here 2 ≤ n ≤ 7, the initial budget is between 0 and 9 inclusive, and the two lists have the same length q between 1 and 8. Masks are integers from 0 through 2^n−1. Costs range from 0 through 5 inclusive. Distinct tests can have identical masks or costs.

A state is (b,C,D). The integer b is its remaining budget. Mask C contains the hypotheses consistent with zero lies so far. Mask D contains the hypotheses consistent with exactly one lie. Initially b=budget, C=2^n−1 and D=0. Let T be the hypotheses for which a test's truthful answer matches a received bit. The next C is C ∩ T. The next D is (D ∩ T) ∪ (C outside T), using the old C. Charge the chosen test's cost. Encode this state as b·2^(2n) + D·2^n + C.

The returned integer list begins with 1 for a winning policy or 0 for an impossibility counterstrategy. Following it are pairs of integers (state key, instruction), in any order, with no duplicate keys. Include exactly one pair for each reachable state that needs an instruction. Terminal states have no pair. A reachable state never needs two pairs even if multiple answer histories reach it.

For a winning policy, states with at most one possible hypothesis are terminal. Otherwise the instruction is the zero-based index of one enabled affordable test. Both possible reported answers must lead to winning continuations; a branch with no possible hypothesis is automatically terminal.

For an impossibility counterstrategy, every reachable state must retain at least two possible hypotheses. When no enabled test is affordable, the state is terminal. Otherwise the instruction is a nonnegative q-bit integer. For each enabled affordable test j the adversary will return bit j of the instruction. Include continuations for every such choice of test. Bits for unavailable tests may have either value.

The certificate has at most 1 + 2·(budget+1)·3^n integers. Each hypothesis can be absent, consistent with zero lies, or consistent with exactly one lie. All paid steps strictly reduce the remaining budget.

For example, two hypotheses separated by one test of cost 1 can be distinguished with budget 3 by repeating the test and taking a majority. With budget 2 the adversary can answer inconsistently and leave both hypotheses possible.


## Interface

Implement the following functions in `solution.lobster` using Lobster v2026.8 (compiler acc66d71). Import `card_types.lobster` for the supplied types.

```lobster
def solve_certify_identification(arg_n: int, arg_budget: int, arg_masks: [int], arg_costs: [int]) -> [int]
```

Integers are signed 64-bit, floats are binary64 and strings are UTF-8. Lists and sets use vectors. An optional is a vector containing zero or one element. Maps use the standard string-keyed dictionary. Tuple classes in `card_types.lobster` have fields item0, item1 and so on. A two-result function returns a success flag and its value. On a specified domain error, return false with a correctly typed placeholder. Print nothing.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Sprint Bench contributors. Original statement, witness format, examples and checker. See NOTICE.md for licence.
