---
family: corpus
slot: sprint-math-one-lie-identification-moo
language: moo2
corpus_language: moo
revision: 1
base: 2d0da5c72a0597df28142748c39bc6ce1b3605df
base_files_sha256: 497e874564a0ce7cd100f133b9483df7d82b41a0c6021e45ae597b58048fea4b
cases_sha256: d1532f3e8780f7a2e295c57297a7c7cbf1f1c5096aa57447cb47bd3b423479b8
owned: solution.moo
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/moo2/sprint-math-one-lie-identification-moo.base/NOTICE.md
---
tier: beyond
PATHS: solution.moo
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=moo2 source=sprint-math/one-lie-identification kind=spec-impl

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

Implement the following functions in the table returned by `solution.moo` (Moo 1.3).

```luau
type Integer = number | string
solution["certify_identification"] = function(arg_n: Integer, arg_budget: Integer, arg_masks: {Integer}, arg_costs: {Integer}): {Integer}
```

Use a native integral number for magnitudes up to 140737488355327 and a canonical decimal string for larger signed 64-bit magnitudes. Strings are UTF-8 byte strings. Lists and sets are dense one-based arrays; set elements must be unique. Maps use string keys. A tuple uses fields v1, v2, and so on. An optional is {} for absent or {value=x} for present.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Sprint Bench contributors. Original statement, witness format, examples and checker. See NOTICE.md for licence.
