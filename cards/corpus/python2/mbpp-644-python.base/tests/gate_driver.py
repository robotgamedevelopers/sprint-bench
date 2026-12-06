# canary: sprint-corpus-3d7f3a63-42c1-4d11-9043-36da00bd5fd2
# The gate driver: calls the functions in 644.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"reverse_array_upto_k": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "reverse_array_upto_k", [[1, 2, 3, 4, 5, 6], 4]], ["p001", "reverse_array_upto_k", [[4, 5, 6, 7], 2]], ["p002", "reverse_array_upto_k", [[9, 8, 7, 6, 5], 3]], ["p003", "reverse_array_upto_k", [[6, 5, 3, 2], 4]], ["p004", "reverse_array_upto_k", [[9, 2, 5, 3], 3]], ["p005", "reverse_array_upto_k", [[9, 2, 1, 5, 3], 4]], ["p006", "reverse_array_upto_k", [[6, 9, 2, 5, 3], 5]], ["p007", "reverse_array_upto_k", [[9, 2, 1, 5, 3], 1]], ["p008", "reverse_array_upto_k", [[6, 2, 1, 5, 3], 4]], ["p009", "reverse_array_upto_k", [[6, 9, 2, 5, 3], 2]], ["p010", "reverse_array_upto_k", [[5, 2, 1, 5, 3], 5]], ["p011", "reverse_array_upto_k", [[9, 2, 1, 5, 3], 3]], ["p012", "reverse_array_upto_k", [[6, 2, 5, 3, 2], 4]], ["p013", "reverse_array_upto_k", [[6, 9, 2, 5, 3], 1]], ["p014", "reverse_array_upto_k", [[6, 1, 6, 5, 3], 4]], ["p015", "reverse_array_upto_k", [[9, 2, 1, 5, 3], 2]], ["p016", "reverse_array_upto_k", [[6, 9, 2, 1, 5, 3], 4]], ["p017", "reverse_array_upto_k", [[6, 9, 2, 1, 5, 3], 5]], ["p018", "reverse_array_upto_k", [[9, 2, 9, 1, 5, 3], 4]], ["p019", "reverse_array_upto_k", [[9, 2, 9, 1, 5, 3], 1]], ["p020", "reverse_array_upto_k", [[6, 9, 2, 1, 5, 3], 3]], ["p021", "reverse_array_upto_k", [[6, 9, 2, 1, 5, 3], 2]], ["p022", "reverse_array_upto_k", [[6, 9, 2, 1, 5, 3], 1]], ["p023", "reverse_array_upto_k", [[9, 2, 1, 5, 3, 2], 1]], ["p024", "reverse_array_upto_k", [[6, 2, 1, 6, 5, 3], 4]], ["p025", "reverse_array_upto_k", [[5, 2, 1, 6, 5, 3], 5]], ["p026", "reverse_array_upto_k", [[9, 2, 9, 1, 5, 3], 3]]]')

try:
    M = __import__('644')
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
