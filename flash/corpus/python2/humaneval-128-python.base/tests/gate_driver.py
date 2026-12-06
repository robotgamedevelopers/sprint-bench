# canary: sprint-corpus-ae5abf5e-ea82-4235-9e58-32dfee4429f6
# The gate driver: calls the functions in 128.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"prod_signs": ["optional", "int"]}').items()}
CASES = json.loads('[["p000", "prod_signs", [[1, 2, 2, -4]]], ["p001", "prod_signs", [[0, 1]]], ["p002", "prod_signs", [[1, 1, 1, 2, 3, -1, 1]]], ["p003", "prod_signs", [[]]], ["p004", "prod_signs", [[2, 4, 1, 2, -1, -1, 9]]], ["p005", "prod_signs", [[-1, 1, -1, 1]]], ["p006", "prod_signs", [[-1, 1, 1, 1]]], ["p007", "prod_signs", [[-1, 1, 1, 0]]], ["p008", "prod_signs", [[1]]], ["p009", "prod_signs", [[0]]], ["p010", "prod_signs", [[7]]], ["p011", "prod_signs", [[0, 0]]], ["p012", "prod_signs", [[-1]]], ["p013", "prod_signs", [[0, 1, 0]]], ["p014", "prod_signs", [[1, 1, 0]]], ["p015", "prod_signs", [[0, 1, 1]]], ["p016", "prod_signs", [[-3, 1]]], ["p017", "prod_signs", [[0, 0, 0]]], ["p018", "prod_signs", [[-1, 0, 1]]], ["p019", "prod_signs", [[2, 2, 6]]], ["p020", "prod_signs", [[0, 0, 0, 0]]], ["p021", "prod_signs", [[1, 1, 1, 0]]], ["p022", "prod_signs", [[0, 1, 4, 0]]], ["p023", "prod_signs", [[0, 1, 1, 1]]], ["p024", "prod_signs", [[2, 5, 10]]], ["p025", "prod_signs", [[-1, 0, 1, 2]]], ["p026", "prod_signs", [[5, -3, 0, 4]]], ["p027", "prod_signs", [[-3, 5, -7]]], ["p028", "prod_signs", [[0, 0, 0, -1]]], ["p029", "prod_signs", [[4, -7, -7]]], ["p030", "prod_signs", [[0, 0, 13, 0]]], ["p031", "prod_signs", [[1, -4, -5]]]]')

try:
    M = __import__('128')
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
