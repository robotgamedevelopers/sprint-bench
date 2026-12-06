# canary: sprint-corpus-4dd4002f-1e11-475e-9ac2-3ff5506b1d08
# The gate driver: calls the functions in 99.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"closest_integer": "int"}').items()}
CASES = json.loads('[["p000", "closest_integer", ["10"]], ["p001", "closest_integer", ["14.5"]], ["p002", "closest_integer", ["-15.5"]], ["p003", "closest_integer", ["15.3"]], ["p004", "closest_integer", ["0"]], ["p005", "closest_integer", ["6"]], ["p006", "closest_integer", ["5"]], ["p007", "closest_integer", ["1"]], ["p008", "closest_integer", ["9"]], ["p009", "closest_integer", ["00"]], ["p010", "closest_integer", ["1."]], ["p011", "closest_integer", ["0."]], ["p012", "closest_integer", ["01"]], ["p013", "closest_integer", ["-0"]], ["p014", "closest_integer", [".5"]], ["p015", "closest_integer", ["3.6"]], ["p016", "closest_integer", ["5.5"]], ["p017", "closest_integer", ["0.5"]], ["p018", "closest_integer", ["1.6"]], ["p019", "closest_integer", ["000"]], ["p020", "closest_integer", ["-5"]], ["p021", "closest_integer", ["99"]], ["p022", "closest_integer", ["0.9"]], ["p023", "closest_integer", ["11"]], ["p024", "closest_integer", ["1.0"]], ["p025", "closest_integer", ["-9"]], ["p026", "closest_integer", ["001"]], ["p027", "closest_integer", ["0.0"]], ["p028", "closest_integer", ["00."]]]')

try:
    M = __import__('99')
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
