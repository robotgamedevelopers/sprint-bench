---
family: corpus
slot: stella-bottleneck-shipment-lua
language: lua2
corpus_language: lua
revision: 1
base: 3de5a24d04a6007f051ff996a5b9162ab5c6f1db
base_files_sha256: adba9bb2e86fc32c1b36687a98bda11cd23122ba34846642f8288585b8e144d6
cases_sha256: e968d9ccf7e0e85fd54310d4188e8709cdfcd5b27c631654439a2e3a6b318072
owned: bottleneck_shipment.lua
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/lua2/stella-bottleneck-shipment-lua.base/NOTICE.md
---
tier: beyond
PATHS: bottleneck_shipment.lua
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=lua2 source=stella/bottleneck-shipment kind=spec-impl

# Bottleneck shipment with a scarcity certificate

A distribution network has L suppliers, R receivers, and E directed routes. Deliver exactly D units. Each supplier and receiver has a lower and upper quota for its total shipment. Each route has an integer capacity and a positive activation cost. At threshold T a route may carry at most its capacity if its cost is at most T, and zero otherwise. Parallel routes are separate. Find the smallest integer threshold permitting delivery, or establish that delivery is impossible even with every route active.

Implement dispatch(data), returning one integer vector. The input vector contains L, R, E, D, then the L supplier quota pairs followed by the R receiver quota pairs, each pair ordered [lower, upper]. Finally it contains E quadruples [supplier, receiver, capacity, cost] in shipment-vector order. Supplier and receiver indices each start at zero. The bounds are 1 ≤ L,R ≤ 32, 0 ≤ E ≤ 384, 1 ≤ D ≤ 32,000,000,000, 0 ≤ lower ≤ upper ≤ 1,000,000,000, 1 ≤ capacity ≤ 1,000,000,000, and 1 ≤ cost ≤ 100,000. All quantities and all shipments are integers.

A feasible answer has the form [T, f_0, ..., f_(E-1), bits...] where each f_i is the shipment on route i. Include a scarcity certificate for threshold T-1. An impossible answer has the form [-1, bits...] and certifies scarcity with every route active. Any valid shipment and any valid certificate are accepted.

A certificate contains L+R+2 bits specifying membership in a set S, in this order: origin, suppliers in input order, receivers in input order, terminus. Consider the following directed arcs at the threshold being certified:

* Origin to each supplier, with the supplier's lower and upper quota.
* Supplier to receiver for every route, with lower bound zero and upper bound given by the activation rule.
* Each receiver to the terminus, with its lower and upper quota.
* Terminus to origin, with lower and upper bound both D.

The sum of the lower bounds on arcs entering S from outside must be strictly greater than the sum of the upper bounds on arcs leaving S. Include every crossing arc, including parallel routes. This inequality proves that circulation at the certified threshold is impossible. Flow conservation would require the two crossing totals to agree.

For example dispatch([1,1,2,2, 0,2, 0,2, 0,0,2,7, 0,0,2,7]) may return [7,2,0, 1,1,0,0] or [7,1,1, 1,1,0,0]. With no routes, dispatch([1,1,0,1, 0,1, 0,1]) may return [-1, 1,1,0,0].


## Interface

Return a module table in `bottleneck_shipment.lua` with the following functions. Call each as a plain function, with positional arguments in the order shown.

- `dispatch(data: list<int>) -> list<int>` Return an integral shipment and a strict cut certificate as specified.

Use Lua 5.4 with 64-bit integers. Strings and map keys are UTF-8. Lists, tuples and sets are dense 1-based sequences; maps are string-keyed tables. An absent optional is nil at the call boundary. Inside a table, use `require("tests.fn_null")` as its absent-value sentinel. Return the value as a single result.

## Checking

Run python3 tests/check.py. Edit only the file listed in PATHS.

## Source

Original Sprint Bench problem by Stella Codex. See NOTICE.md for licence.
