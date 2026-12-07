---
family: corpus
slot: stella-bottleneck-shipment-java
language: java2
corpus_language: java
revision: 1
base: 47602c04e7bd1e8b6ed7a2d4eb57269b98a5ca91
base_files_sha256: a94c52350c2eb4cdaba8fb431a2b787af8eb43d6845c8f95c2f1379d309e6a1b
cases_sha256: 4e2213224adebf7a8a823eb9a6ba75cca1aa081e699bc9eb35ddf7f080eb8a7f
owned: Solution.java
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/java2/stella-bottleneck-shipment-java.base/NOTICE.md
---
tier: beyond
PATHS: Solution.java
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=java2 source=stella/bottleneck-shipment kind=spec-impl

# Bottleneck Shipment (Java)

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

Implement these static methods in `Solution.java` using Java 21 and the standard library.

```java
public static List<Long> solve_dispatch(List<Long> arg_data)
```

solve_dispatch: Return an integral shipment and a strict cut certificate as specified.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate/CardDriver.java, tests/gate/inputs.tsv) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original problems `tier400/vm/beyond/contract.md` at `c44a6eb9f667` (AGPL-3.0-or-later, Stella Codex for Sprint Bench, 2026-12-06); see `NOTICE.md`.
