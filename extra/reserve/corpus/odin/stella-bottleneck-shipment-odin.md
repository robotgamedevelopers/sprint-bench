---
family: corpus
slot: stella-bottleneck-shipment-odin
language: odin
corpus_language: odin
revision: 1
base: 019e7f03f41c7a8654a0ca54ef6cbefc2daf19dd
base_files_sha256: 1a801e32e0357ff8a814eb941df89c8dbf88d74f87d969a279de3f9ee26f0fbe
cases_sha256: 97f8c53127bb1156a03dc97409dbc202d6d59806e1a00985364ef9389f8c6746
owned: solution/solution.odin
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/odin/stella-bottleneck-shipment-odin.base/NOTICE.md
---
tier: beyond
PATHS: solution/solution.odin
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=odin source=stella/bottleneck-shipment kind=spec-impl

# Bottleneck Shipment (Odin)

## The task

### Bottleneck shipment with a scarcity certificate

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

Implement these procedures in `solution/solution.odin`, package `solution`,
using Odin dev-2026-11 or newer and its standard library.

```odin
// Return an integral shipment and a strict cut certificate as specified.
dispatch :: proc(data: []i64) -> []i64
```

Integers are signed 64-bit. Lists and sets use slices. Set members must be unique. optional values use the built-in Maybe(T) union (nil means absent).
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (driver_gate/main.odin) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench `stella/bottleneck-shipment` at `c44a6eb9f667` (AGPL-3.0-or-later, Stella Codex for Sprint Bench, 2026-12-06); see `NOTICE.md`.
