# canary: sprint-corpus-807d68d6-f14c-4bd9-9c3e-5debf431cea2
# The gate driver: calls the functions in 732.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"replace_specialchar": "string"}').items()}
CASES = json.loads('[["p000", "replace_specialchar", ["Python language, Programming language."]], ["p001", "replace_specialchar", ["a b c,d e f"]], ["p002", "replace_specialchar", ["ram reshma,ram rahim"]], ["p003", "replace_specialchar", [""]], ["p004", "replace_specialchar", ["c"]], ["p005", "replace_specialchar", ["It"]], ["p006", "replace_specialchar", ["is"]], ["p007", "replace_specialchar", ["No"]], ["p008", "replace_specialchar", ["..."]], ["p009", "replace_specialchar", ["5.6"]], ["p010", "replace_specialchar", ["has"]], ["p011", "replace_specialchar", ["and"]], ["p012", "replace_specialchar", ["1.2"]], ["p013", "replace_specialchar", ["dot."]], ["p014", "replace_specialchar", ["This"]], ["p015", "replace_specialchar", ["cond"]], ["p016", "replace_specialchar", ["VWtW"]], ["p017", "replace_specialchar", ["1,2d"]], ["p018", "replace_specialchar", ["...."]], ["p019", "replace_specialchar", ["55.6"]], ["p020", "replace_specialchar", ["coma"]], ["p021", "replace_specialchar", ["coond"]], ["p022", "replace_specialchar", ["comma"]], ["p023", "replace_specialchar", ["3,5.6"]], ["p024", "replace_specialchar", ["TThis"]], ["p025", "replace_specialchar", ["3,545"]], ["p026", "replace_specialchar", ["VWWtW"]]]')

try:
    M = __import__('732')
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
