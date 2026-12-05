# canary: sprint-corpus-5d35c0a9-2e2d-4bce-9c8b-ae6282b920ed
# The gate driver: calls the functions in 108.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"count_nums": "int"}').items()}
CASES = json.loads('[["p000", "count_nums", [[]]], ["p001", "count_nums", [[-1, -2, 0]]], ["p002", "count_nums", [[1, 1, 2, -2, 3, 4, 5]]], ["p003", "count_nums", [[1, 6, 9, -6, 0, 1, 5]]], ["p004", "count_nums", [[1, 100, 98, -7, 1, -1]]], ["p005", "count_nums", [[12, 23, 34, -45, -56, 0]]], ["p006", "count_nums", [[0, 1]]], ["p007", "count_nums", [[1]]], ["p008", "count_nums", [[0]]], ["p009", "count_nums", [[-7]]], ["p010", "count_nums", [[42]]], ["p011", "count_nums", [[0, 0]]], ["p012", "count_nums", [[-30]]], ["p013", "count_nums", [[-2, 0]]], ["p014", "count_nums", [[0, 0, 0]]], ["p015", "count_nums", [[0, 666]]], ["p016", "count_nums", [[-1, 0, 1]]], ["p017", "count_nums", [[0, 0, 0, 0]]], ["p018", "count_nums", [[0, 1, -1, 0]]], ["p019", "count_nums", [[-1, 0, 1, -1]]], ["p020", "count_nums", [[0, 0, 0, 0, 0]]], ["p021", "count_nums", [[0, -1, -20, 30]]], ["p022", "count_nums", [[-1, 0, 1, -1, 0]]], ["p023", "count_nums", [[99, -250, 375]]], ["p024", "count_nums", [[0, 0, 0, 0, 0, 0]]], ["p025", "count_nums", [[123, -456, 789]]], ["p026", "count_nums", [[100, -250, 375]]], ["p027", "count_nums", [[303, -404, -606]]], ["p028", "count_nums", [[999, 666, -5555]]], ["p029", "count_nums", [[0, 0, 0, 0, 0, 0, 0]]], ["p030", "count_nums", [[-10, -20, -30, -40]]], ["p031", "count_nums", [[-1, 303, 1, -1, 0, 1]]]]')

try:
    M = __import__('108')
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
