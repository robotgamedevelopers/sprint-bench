# canary: sprint-corpus-d29468ce-a73a-4c55-94a4-d526fcc700f3
# The gate driver: calls the functions in 770.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"odd_num_sum": "int"}').items()}
CASES = json.loads('[["p000", "odd_num_sum", [2]], ["p001", "odd_num_sum", [3]], ["p002", "odd_num_sum", [4]], ["p003", "odd_num_sum", [1]], ["p004", "odd_num_sum", [5]], ["p005", "odd_num_sum", [6]], ["p006", "odd_num_sum", [7]], ["p007", "odd_num_sum", [8]], ["p008", "odd_num_sum", [9]], ["p009", "odd_num_sum", [10]], ["p010", "odd_num_sum", [11]], ["p011", "odd_num_sum", [12]], ["p012", "odd_num_sum", [18]], ["p013", "odd_num_sum", [17]], ["p014", "odd_num_sum", [16]], ["p015", "odd_num_sum", [15]], ["p016", "odd_num_sum", [13]], ["p017", "odd_num_sum", [14]], ["p018", "odd_num_sum", [19]], ["p019", "odd_num_sum", [30]], ["p020", "odd_num_sum", [29]], ["p021", "odd_num_sum", [28]], ["p022", "odd_num_sum", [31]], ["p023", "odd_num_sum", [20]], ["p024", "odd_num_sum", [27]], ["p025", "odd_num_sum", [21]], ["p026", "odd_num_sum", [26]]]')

try:
    M = __import__('770')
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
