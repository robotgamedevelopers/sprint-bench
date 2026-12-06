# canary: sprint-corpus-e1a167e4-7b8d-4568-9e85-f9e85f1c7f8e
# The gate driver: calls the functions in 311.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"set_left_most_unset_bit": "int"}').items()}
CASES = json.loads('[["p000", "set_left_most_unset_bit", [10]], ["p001", "set_left_most_unset_bit", [12]], ["p002", "set_left_most_unset_bit", [15]], ["p003", "set_left_most_unset_bit", [1]], ["p004", "set_left_most_unset_bit", [3]], ["p005", "set_left_most_unset_bit", [5]], ["p006", "set_left_most_unset_bit", [7]], ["p007", "set_left_most_unset_bit", [0]], ["p008", "set_left_most_unset_bit", [2]], ["p009", "set_left_most_unset_bit", [6]], ["p010", "set_left_most_unset_bit", [4]], ["p011", "set_left_most_unset_bit", [9]], ["p012", "set_left_most_unset_bit", [8]], ["p013", "set_left_most_unset_bit", [67]], ["p014", "set_left_most_unset_bit", [11]], ["p015", "set_left_most_unset_bit", [31]], ["p016", "set_left_most_unset_bit", [66]], ["p017", "set_left_most_unset_bit", [28]], ["p018", "set_left_most_unset_bit", [29]], ["p019", "set_left_most_unset_bit", [30]], ["p020", "set_left_most_unset_bit", [32]], ["p021", "set_left_most_unset_bit", [33]], ["p022", "set_left_most_unset_bit", [46]], ["p023", "set_left_most_unset_bit", [47]], ["p024", "set_left_most_unset_bit", [49]], ["p025", "set_left_most_unset_bit", [27]], ["p026", "set_left_most_unset_bit", [50]]]')

try:
    M = __import__('311')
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
