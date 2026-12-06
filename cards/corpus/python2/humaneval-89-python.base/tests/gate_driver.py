# canary: sprint-corpus-a66e2f13-1e5f-4a56-9f7e-2e7b91a789a1
# The gate driver: calls the functions in 89.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"encrypt": "string"}').items()}
CASES = json.loads('[["p000", "encrypt", ["hi"]], ["p001", "encrypt", ["asdfghjkl"]], ["p002", "encrypt", ["gf"]], ["p003", "encrypt", ["et"]], ["p004", "encrypt", ["faewfawefaewg"]], ["p005", "encrypt", ["hellomyfriend"]], ["p006", "encrypt", ["dxzdlmnilfuhmilufhlihufnmlimnufhlimnufhfucufh"]], ["p007", "encrypt", ["a"]], ["p008", "encrypt", [""]], ["p009", "encrypt", ["t"]], ["p010", "encrypt", ["d"]], ["p011", "encrypt", ["e"]], ["p012", "encrypt", ["f"]], ["p013", "encrypt", ["s"]], ["p014", "encrypt", ["r"]], ["p015", "encrypt", ["at"]], ["p016", "encrypt", ["zz"]], ["p017", "encrypt", ["ho"]], ["p018", "encrypt", ["aa"]], ["p019", "encrypt", ["ef"]], ["p020", "encrypt", ["ft"]], ["p021", "encrypt", ["df"]], ["p022", "encrypt", ["hl"]], ["p023", "encrypt", ["ld"]], ["p024", "encrypt", ["bb"]], ["p025", "encrypt", ["abc"]], ["p026", "encrypt", ["kmt"]], ["p027", "encrypt", ["uvz"]], ["p028", "encrypt", ["zzz"]], ["p029", "encrypt", ["wxy"]], ["p030", "encrypt", ["rgf"]], ["p031", "encrypt", ["hel"]]]')

try:
    M = __import__('89')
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
