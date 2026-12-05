# canary: sprint-corpus-0878759c-f0a6-4cf3-9e9a-7b16ce0fee0f
# The gate driver: calls the functions in 131.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"digits": "int"}').items()}
CASES = json.loads('[["p000", "digits", [5]], ["p001", "digits", [54]], ["p002", "digits", [120]], ["p003", "digits", [5014]], ["p004", "digits", [98765]], ["p005", "digits", [5576543]], ["p006", "digits", [2468]], ["p007", "digits", [3]], ["p008", "digits", [2]], ["p009", "digits", [4]], ["p010", "digits", [6]], ["p011", "digits", [7]], ["p012", "digits", [8]], ["p013", "digits", [9]], ["p014", "digits", [1]], ["p015", "digits", [25]], ["p016", "digits", [24]], ["p017", "digits", [23]], ["p018", "digits", [26]], ["p019", "digits", [22]], ["p020", "digits", [47]], ["p021", "digits", [27]], ["p022", "digits", [46]], ["p023", "digits", [45]], ["p024", "digits", [88]], ["p025", "digits", [11]], ["p026", "digits", [43]], ["p027", "digits", [71]], ["p028", "digits", [28]], ["p029", "digits", [10]], ["p030", "digits", [89]]]')

try:
    M = __import__('131')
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
