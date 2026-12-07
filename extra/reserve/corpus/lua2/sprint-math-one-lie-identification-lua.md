---
family: corpus
slot: sprint-math-one-lie-identification-lua
language: lua2
corpus_language: lua
revision: 1
base: 3bad1b62cbb1540894263c1fc649207781056369
base_files_sha256: d2d18a974d1cd1f1b2fa6c3d06e66bed39d499f25bb12b21ff10a7bf16be2cd2
cases_sha256: b3a68a2b01437b9a2a3eb6aa843f77392c93dccae9ee41b027bfa6622a368e19
owned: one_lie_identification.lua
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/lua2/sprint-math-one-lie-identification-lua.base/NOTICE.md
---
tier: beyond
PATHS: one_lie_identification.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=sprint-math/one-lie-identification kind=spec-impl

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

Return a module table in `one_lie_identification.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `certify_identification(n: int, budget: int, masks: list<int>, costs: list<int>) -> list<int>` 

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Sprint Bench contributors. Original statement, witness format, examples and checker. See NOTICE.md for licence.
