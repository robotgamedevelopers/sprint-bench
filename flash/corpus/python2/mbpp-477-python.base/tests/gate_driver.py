# canary: sprint-corpus-a8c80f3b-eb23-4342-93d1-3018c711e4bd
# The gate driver: calls the functions in 477.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"is_lower": "string"}').items()}
CASES = json.loads('[["p000", "is_lower", ["InValid"]], ["p001", "is_lower", ["TruE"]], ["p002", "is_lower", ["SenTenCE"]], ["p003", "is_lower", [""]], ["p004", "is_lower", ["X"]], ["p005", "is_lower", ["C"]], ["p006", "is_lower", ["g"]], ["p007", "is_lower", ["SE"]], ["p008", "is_lower", ["oa"]], ["p009", "is_lower", ["123"]], ["p010", "is_lower", ["oaa"]], ["p011", "is_lower", ["SSE"]], ["p012", "is_lower", ["Tre"]], ["p013", "is_lower", ["True"]], ["p014", "is_lower", ["1123"]], ["p015", "is_lower", ["CASE"]], ["p016", "is_lower", ["FALSE"]], ["p017", "is_lower", ["11123"]], ["p018", "is_lower", ["extra"]], ["p019", "is_lower", ["Trrue"]], ["p020", "is_lower", ["LOWER"]], ["p021", "is_lower", ["CASCE"]], ["p022", "is_lower", ["CAROE"]], ["p023", "is_lower", ["Trueg"]], ["p024", "is_lower", ["StRiNg"]], ["p025", "is_lower", ["spaces"]], ["p026", "is_lower", ["exxtra"]]]')

try:
    M = __import__('477')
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
