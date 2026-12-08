# canary: sprint-corpus-66b3e418-1aba-4539-9daf-d94c6d25bbeb
# The gate driver: calls the functions in 120.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"maximum": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "maximum", [[-3, -4, 5], 3]], ["p001", "maximum", [[4, -4, 4], 2]], ["p002", "maximum", [[-3, 2, 1, 2, -1, -2, 1], 1]], ["p003", "maximum", [[123, -123, 20, 0, 1, 2, -3], 3]], ["p004", "maximum", [[-123, 20, 0, 1, 2, -3], 4]], ["p005", "maximum", [[5, 15, 0, 3, -13, -8, 0], 7]], ["p006", "maximum", [[-1, 0, 2, 5, 3, -10], 2]], ["p007", "maximum", [[1, 0, 5, -7], 1]], ["p008", "maximum", [[4, -4], 2]], ["p009", "maximum", [[-10, 10], 2]], ["p010", "maximum", [[1, 2, 3, -23, 243, -400, 0], 0]], ["p011", "maximum", [[1], 0]], ["p012", "maximum", [[0], 0]], ["p013", "maximum", [[0], 1]], ["p014", "maximum", [[-3], 0]], ["p015", "maximum", [[1], 1]], ["p016", "maximum", [[7], 1]], ["p017", "maximum", [[11], 0]], ["p018", "maximum", [[4], 1]], ["p019", "maximum", [[-1], 0]], ["p020", "maximum", [[1, 1], 0]], ["p021", "maximum", [[0, 0], 0]], ["p022", "maximum", [[1, 4], 0]], ["p023", "maximum", [[9, 0], 0]], ["p024", "maximum", [[244], 0]], ["p025", "maximum", [[-3, 1], 0]], ["p026", "maximum", [[1, 1], 1]], ["p027", "maximum", [[0, 0], 1]], ["p028", "maximum", [[1, 4], 1]], ["p029", "maximum", [[11], 1]], ["p030", "maximum", [[-1, 0], 0]], ["p031", "maximum", [[1, 0], 1]], ["p032", "maximum", [[-1], 1]], ["p033", "maximum", [[-5], 1]], ["p034", "maximum", [[49], 1]]]')

try:
    M = __import__('120')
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
