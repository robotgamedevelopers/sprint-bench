# canary: sprint-corpus-d96616b1-e22d-4eaa-9919-cef8a6ad4405
# The gate driver: calls the functions in 283.py with each case and prints the raw
# result; tests/check.py judges. Do not edit.
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_out = sys.stdout
sys.stdout = sys.stderr


def _norm(t, v):
    if t == "int":
        if isinstance(v, bool) or not isinstance(v, int):
            raise TypeError("want int, have %r" % (v,))
        return v
    if t == "float":
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            raise TypeError("want a finite float, have %r" % (v,))
        return float(v)
    if t == "bool":
        if not isinstance(v, bool):
            raise TypeError("want bool, have %r" % (v,))
        return v
    if t == "string":
        if not isinstance(v, str):
            raise TypeError("want str, have %r" % (v,))
        return v
    k = t[0]
    if k == "optional":
        return None if v is None else _norm(t[1], v)
    if k == "map":
        if not isinstance(v, dict) or not all(isinstance(x, str) for x in v):
            raise TypeError("want dict[str, ...], have %r" % (v,))
        return {x: _norm(t[1], y) for x, y in v.items()}
    if k == "tuple":
        if not isinstance(v, (tuple, list)) or len(v) != len(t) - 1:
            raise TypeError("want a %d-tuple, have %r" % (len(t) - 1, v))
        return [_norm(e, y) for e, y in zip(t[1:], v)]
    if not isinstance(v, (list, tuple, set, frozenset)):
        raise TypeError("want a sequence, have %r" % (v,))
    return [_norm(t[1], y) for y in v]


def _t(j):
    return j if isinstance(j, str) else tuple([j[0]] + [_t(x) for x in j[1:]])


RETURNS = {k: _t(v) for k, v in json.loads('{"validate": "bool"}').items()}
CASES = json.loads('[["p000", "validate", [1234]], ["p001", "validate", [51241]], ["p002", "validate", [321]], ["p003", "validate", [9]], ["p004", "validate", [8]], ["p005", "validate", [7]], ["p006", "validate", [6]], ["p007", "validate", [5]], ["p008", "validate", [4]], ["p009", "validate", [3]], ["p010", "validate", [2]], ["p011", "validate", [1]], ["p012", "validate", [12]], ["p013", "validate", [74]], ["p014", "validate", [0]], ["p015", "validate", [75]], ["p016", "validate", [76]], ["p017", "validate", [77]], ["p018", "validate", [72]], ["p019", "validate", [13]], ["p020", "validate", [73]], ["p021", "validate", [78]], ["p022", "validate", [79]], ["p023", "validate", [71]], ["p024", "validate", [14]], ["p025", "validate", [69]], ["p026", "validate", [29]]]')

try:
    M = __import__('283')
except BaseException as e:
    for cid, fn, args in CASES:
        _out.write("@@case %s %s\n" % (cid, json.dumps({"x": "import failed: %r" % (e,)})))
    sys.exit(0)

for cid, fn, args in CASES:
    try:
        v = getattr(M, fn)(*args)
        res = {"v": _norm(RETURNS[fn], v)}
    except ValueError:
        res = {"e": 1}
    except BaseException as e:
        res = {"x": "%s: %s" % (type(e).__name__, e)}
    _out.write("@@case %s %s\n" % (cid, json.dumps(res, ensure_ascii=False)))
    _out.flush()
