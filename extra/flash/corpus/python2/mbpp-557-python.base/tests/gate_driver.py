# canary: sprint-corpus-0ddcbe19-f14a-479b-9f1a-0df7094875e1
# The gate driver: calls the functions in 557.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"toggle_string": "string"}').items()}
CASES = json.loads('[["p000", "toggle_string", ["Python"]], ["p001", "toggle_string", ["Pangram"]], ["p002", "toggle_string", ["LIttLE"]], ["p003", "toggle_string", [""]], ["p004", "toggle_string", ["vE"]], ["p005", "toggle_string", ["uSB"]], ["p006", "toggle_string", ["BuSB"]], ["p007", "toggle_string", ["uBSBB"]], ["p008", "toggle_string", ["JuPAx"]], ["p009", "toggle_string", ["uBSBBB"]], ["p010", "toggle_string", ["BaeeBa"]], ["p011", "toggle_string", ["EzeJQlRM"]], ["p012", "toggle_string", ["BuBSBBBB"]], ["p013", "toggle_string", ["BeeBaaOMF"]], ["p014", "toggle_string", ["ABCDEFGHIJKLTMNOYZ"]], ["p015", "toggle_string", ["ABCDEFGHIJKLMSTUXYZ"]], ["p016", "toggle_string", ["ABCDEFGHIJKLMSTUVWXYZ"]], ["p017", "toggle_string", ["ABCDEFGHIJKLMNOPGQRYZ"]], ["p018", "toggle_string", ["ABCDEFGHIJKLMNOPQRSTUV"]], ["p019", "toggle_string", ["ABCDEFGHIJKLMNOPQRSTUVWXYZ"]], ["p020", "toggle_string", ["ABCDEFGHIJKLMNOPQRSTUVHWXYZ"]], ["p021", "toggle_string", ["ABCDEFGHIJKLMNOPGQRSTUVVHWXYZ"]], ["p022", "toggle_string", ["ABCODHIJKLMNOPQRSTUVSTUVHWXYYZ"]], ["p023", "toggle_string", ["BuSSABCODHIJKLMNOPQRSTUVHSTUVHWXYYZB"]], ["p024", "toggle_string", ["BuSSABCODHIJKDLMNOPQRSTUVHSTUVHWXYYZB"]], ["p025", "toggle_string", ["ABCDEFGHIJRABCDEFGHIJKLMNOPQRSTUVSTUVHWYX"]], ["p026", "toggle_string", ["ABCDEFGHIJRABCDEFGHIJKLMNOPQRSTUVSTURVHWYX"]]]')

try:
    M = __import__('557')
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
