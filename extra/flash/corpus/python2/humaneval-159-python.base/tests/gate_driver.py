# canary: sprint-corpus-0c015188-af32-440e-93eb-7274f50a4f69
# The gate driver: calls the functions in 159.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"eat": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "eat", [5, 6, 10]], ["p001", "eat", [4, 8, 9]], ["p002", "eat", [1, 10, 10]], ["p003", "eat", [2, 11, 5]], ["p004", "eat", [4, 5, 7]], ["p005", "eat", [4, 5, 1]], ["p006", "eat", [0, 0, 0]], ["p007", "eat", [5, 0, 5]], ["p008", "eat", [2, 2, 2]], ["p009", "eat", [0, 0, 5]], ["p010", "eat", [0, 0, 1]], ["p011", "eat", [1, 0, 1]], ["p012", "eat", [6, 0, 6]], ["p013", "eat", [0, 4, 0]], ["p014", "eat", [0, 5, 1]], ["p015", "eat", [3, 9, 4]], ["p016", "eat", [4, 5, 5]], ["p017", "eat", [0, 1, 1]], ["p018", "eat", [9, 0, 7]], ["p019", "eat", [1, 9, 0]], ["p020", "eat", [0, 6, 7]], ["p021", "eat", [0, 7, 7]], ["p022", "eat", [0, 5, 5]], ["p023", "eat", [6, 1, 7]], ["p024", "eat", [2, 3, 1]], ["p025", "eat", [0, 10, 5]], ["p026", "eat", [1, 10, 5]], ["p027", "eat", [5, 6, 6]], ["p028", "eat", [5, 5, 5]], ["p029", "eat", [7, 7, 6]]]')

try:
    M = __import__('159')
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
