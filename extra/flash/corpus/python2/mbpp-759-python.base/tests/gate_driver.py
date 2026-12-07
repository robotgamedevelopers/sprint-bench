# canary: sprint-corpus-bddbf633-b1f7-41f6-9d11-0b3959928a6e
# The gate driver: calls the functions in 759.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"is_decimal": "bool"}').items()}
CASES = json.loads('[["p000", "is_decimal", ["123.11"]], ["p001", "is_decimal", ["e666.86"]], ["p002", "is_decimal", ["3.124587"]], ["p003", "is_decimal", ["1.11"]], ["p004", "is_decimal", ["1.1.11"]], ["p005", "is_decimal", [""]], ["p006", "is_decimal", ["1"]], ["p007", "is_decimal", ["."]], ["p008", "is_decimal", ["11"]], ["p009", "is_decimal", ["o"]], ["p010", "is_decimal", ["T"]], ["p011", "is_decimal", ["123"]], ["p012", "is_decimal", ["TD"]], ["p013", "is_decimal", [".."]], ["p014", "is_decimal", ["1."]], ["p015", "is_decimal", ["1.1"]], ["p016", "is_decimal", ["VJ"]], ["p017", "is_decimal", ["TDH"]], ["p018", "is_decimal", ["..."]], ["p019", "is_decimal", ["1231"]], ["p020", "is_decimal", ["1.."]], ["p021", "is_decimal", ["1..2"]], ["p022", "is_decimal", ["1.1$"]], ["p023", "is_decimal", ["123."]], ["p024", "is_decimal", ["TTDH"]], ["p025", "is_decimal", ["T..D"]], ["p026", "is_decimal", ["12311"]], ["p027", "is_decimal", ["21111"]], ["p028", "is_decimal", ["1.1.1"]]]')

try:
    M = __import__('759')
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
