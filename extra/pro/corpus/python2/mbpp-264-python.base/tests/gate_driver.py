# canary: sprint-corpus-4e4a3ec6-75c4-4ff1-9570-fdb32fa582d6
# The gate driver: calls the functions in 264.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"dog_age": "int"}').items()}
CASES = json.loads('[["p000", "dog_age", [12]], ["p001", "dog_age", [15]], ["p002", "dog_age", [24]], ["p003", "dog_age", [3]], ["p004", "dog_age", [4]], ["p005", "dog_age", [5]], ["p006", "dog_age", [6]], ["p007", "dog_age", [7]], ["p008", "dog_age", [8]], ["p009", "dog_age", [9]], ["p010", "dog_age", [21]], ["p011", "dog_age", [20]], ["p012", "dog_age", [19]], ["p013", "dog_age", [18]], ["p014", "dog_age", [17]], ["p015", "dog_age", [16]], ["p016", "dog_age", [10]], ["p017", "dog_age", [11]], ["p018", "dog_age", [30]], ["p019", "dog_age", [29]], ["p020", "dog_age", [99]], ["p021", "dog_age", [28]], ["p022", "dog_age", [98]], ["p023", "dog_age", [27]], ["p024", "dog_age", [26]], ["p025", "dog_age", [97]], ["p026", "dog_age", [25]]]')

try:
    M = __import__('264')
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
