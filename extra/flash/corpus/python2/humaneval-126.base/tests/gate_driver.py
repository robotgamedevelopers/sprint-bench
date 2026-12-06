# canary: sprint-corpus-15ac0579-d802-4d4e-972c-8a5785e72832
# The gate driver: calls the functions in 126.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"is_sorted": "bool"}').items()}
CASES = json.loads('[["p000", "is_sorted", [[5]]], ["p001", "is_sorted", [[1, 2, 3, 4, 5]]], ["p002", "is_sorted", [[1, 3, 2, 4, 5]]], ["p003", "is_sorted", [[1, 2, 3, 4, 5, 6]]], ["p004", "is_sorted", [[1, 2, 3, 4, 5, 6, 7]]], ["p005", "is_sorted", [[1, 3, 2, 4, 5, 6, 7]]], ["p006", "is_sorted", [[]]], ["p007", "is_sorted", [[1]]], ["p008", "is_sorted", [[3, 2, 1]]], ["p009", "is_sorted", [[1, 2, 2, 2, 3, 4]]], ["p010", "is_sorted", [[1, 2, 3, 3, 3, 4]]], ["p011", "is_sorted", [[1, 2, 2, 3, 3, 4]]], ["p012", "is_sorted", [[1, 2, 3, 4]]], ["p013", "is_sorted", [[2]]], ["p014", "is_sorted", [[0, 3]]], ["p015", "is_sorted", [[1, 9]]], ["p016", "is_sorted", [[1, 8]]], ["p017", "is_sorted", [[1, 1]]], ["p018", "is_sorted", [[1, 4, 4]]], ["p019", "is_sorted", [[1, 1, 9]]], ["p020", "is_sorted", [[0, 2, 4]]], ["p021", "is_sorted", [[1, 3, 9]]], ["p022", "is_sorted", [[0, 0, 2]]], ["p023", "is_sorted", [[4, 3, 2]]], ["p024", "is_sorted", [[5, 3, 2]]], ["p025", "is_sorted", [[0, 3, 2]]], ["p026", "is_sorted", [[1, 6, 4]]], ["p027", "is_sorted", [[1, 7, 5]]], ["p028", "is_sorted", [[0, 2, 3, 4]]], ["p029", "is_sorted", [[0, 2, 4, 4]]], ["p030", "is_sorted", [[1, 1, 2, 9]]], ["p031", "is_sorted", [[0, 1, 4, 4]]], ["p032", "is_sorted", [[0, 0, 2, 2]]], ["p033", "is_sorted", [[10, 8, 9]]], ["p034", "is_sorted", [[4, 3, 2, 1]]], ["p035", "is_sorted", [[4, 1, 3, 2]]], ["p036", "is_sorted", [[1, 0, 2, 3]]]]')

try:
    M = __import__('126')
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
