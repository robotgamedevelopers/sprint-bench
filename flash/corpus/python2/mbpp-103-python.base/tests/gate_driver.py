# canary: sprint-corpus-ba03eaac-3ddd-4706-9aa2-64a08b4c5596
# The gate driver: calls the functions in 103.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"eulerian_num": "int"}').items()}
CASES = json.loads('[["p000", "eulerian_num", [3, 1]], ["p001", "eulerian_num", [4, 1]], ["p002", "eulerian_num", [5, 3]], ["p003", "eulerian_num", [0, 0]], ["p004", "eulerian_num", [1, 1]], ["p005", "eulerian_num", [1, 2]], ["p006", "eulerian_num", [1, 0]], ["p007", "eulerian_num", [0, 2]], ["p008", "eulerian_num", [0, 1]], ["p009", "eulerian_num", [2, 1]], ["p010", "eulerian_num", [2, 0]], ["p011", "eulerian_num", [2, 2]], ["p012", "eulerian_num", [2, 3]], ["p013", "eulerian_num", [3, 2]], ["p014", "eulerian_num", [1, 3]], ["p015", "eulerian_num", [0, 3]], ["p016", "eulerian_num", [2, 4]], ["p017", "eulerian_num", [1, 4]], ["p018", "eulerian_num", [4, 4]], ["p019", "eulerian_num", [4, 0]], ["p020", "eulerian_num", [3, 0]], ["p021", "eulerian_num", [0, 4]], ["p022", "eulerian_num", [3, 4]], ["p023", "eulerian_num", [5, 4]], ["p024", "eulerian_num", [3, 3]], ["p025", "eulerian_num", [4, 5]], ["p026", "eulerian_num", [5, 0]]]')

try:
    M = __import__('103')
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
