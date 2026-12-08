# canary: sprint-corpus-995ece25-8e5a-4442-9f82-3770299ccac7
# The gate driver: calls the functions in 388.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"highest_power_of_2": "int"}').items()}
CASES = json.loads('[["p000", "highest_power_of_2", [10]], ["p001", "highest_power_of_2", [19]], ["p002", "highest_power_of_2", [32]], ["p003", "highest_power_of_2", [1]], ["p004", "highest_power_of_2", [2]], ["p005", "highest_power_of_2", [4]], ["p006", "highest_power_of_2", [3]], ["p007", "highest_power_of_2", [9]], ["p008", "highest_power_of_2", [8]], ["p009", "highest_power_of_2", [7]], ["p010", "highest_power_of_2", [5]], ["p011", "highest_power_of_2", [6]], ["p012", "highest_power_of_2", [11]], ["p013", "highest_power_of_2", [12]], ["p014", "highest_power_of_2", [13]], ["p015", "highest_power_of_2", [14]], ["p016", "highest_power_of_2", [15]], ["p017", "highest_power_of_2", [40]], ["p018", "highest_power_of_2", [39]], ["p019", "highest_power_of_2", [42]], ["p020", "highest_power_of_2", [38]], ["p021", "highest_power_of_2", [70]], ["p022", "highest_power_of_2", [37]], ["p023", "highest_power_of_2", [69]], ["p024", "highest_power_of_2", [36]], ["p025", "highest_power_of_2", [35]], ["p026", "highest_power_of_2", [34]]]')

try:
    M = __import__('388')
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
