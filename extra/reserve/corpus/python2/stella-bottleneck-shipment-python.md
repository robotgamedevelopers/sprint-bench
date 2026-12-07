---
family: corpus
slot: stella-bottleneck-shipment-python
language: python2
corpus_language: python
revision: 1
base: 3cd84e59799016f651aa119034e5eb319bc8544f
base_files_sha256: b6f6067051aaa5cf61e88cdd5a648150a935f8757e34df934623fcb3b3cdecfd
cases_sha256: 93a8073b06bac7546eb63f0e75a708fa8f9a3749884454fd07e3cd5e742a2619
owned: bottleneck_shipment.py
licence: AGPL-3.0-or-later
notice: extra/reserve/corpus/python2/stella-bottleneck-shipment-python.base/NOTICE.md
---
tier: beyond
PATHS: bottleneck_shipment.py
NEEDS: none
TEST: python3 tests/check.py
DONE-WHEN: python3 tests/check.py
TAGS: lang=python2 source=stella/bottleneck-shipment kind=spec-impl

# Bottleneck Shipment (Python)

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

Implement these functions in `bottleneck_shipment.py` (Python 3.11 or newer, standard library only):

```python
def dispatch(data: list[int]) -> list[int]:
    """Return an integral shipment and a strict cut certificate as specified."""
```

Types: `int` is a Python `int` (every value fits in a signed 64-bit integer), `float` a `float`, lists are `list`, tuples are `tuple`, sets are `set`, and maps are `dict` with `str` keys.
Do not print to standard output.

## Checking

`python3 tests/check.py` (Python 3.11 or newer) builds and runs the public driver (tests/gate_driver.py) on every case in `tests/check.json` and prints `RESULT pass <n>/<n>` when every case is right. A referee with further cases of the same functions, not in this tree, also scores the work, so implement everything the description promises, not only what the public cases pin down.

Edit only the files in PATHS. Do not edit `tests/`, the other files, or the toolchain. Use the standard library only; nothing may use the network, the clock, or files outside the tree.

## Source

Adapted from Sprint Bench original problems `stella/bottleneck-shipment` at `c44a6eb9f667` (AGPL-3.0-or-later, Stella Codex for Sprint Bench); see `NOTICE.md`.
