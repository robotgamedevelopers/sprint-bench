# canary: sprint-corpus-829ac04f-cacd-4e3b-950c-32e0292fcd38
# The gate driver: calls the functions in 753.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"min_k": ["list", ["tuple", "string", "int"]]}').items()}
CASES = json.loads('[["p000", "min_k", [[["Manjeet", 10], ["Akshat", 4], ["Akash", 2], ["Nikhil", 8]], 2]], ["p001", "min_k", [[["Sanjeev", 11], ["Angat", 5], ["Akash", 3], ["Nepin", 9]], 3]], ["p002", "min_k", [[["tanmay", 14], ["Amer", 11], ["Ayesha", 9], ["SKD", 16]], 1]], ["p003", "min_k", [[], 0]], ["p004", "min_k", [[], -1]], ["p005", "min_k", [[], -5]], ["p006", "min_k", [[["John", 20]], 0]], ["p007", "min_k", [[["John", 20]], -1]], ["p008", "min_k", [[["John", 20]], 1]], ["p009", "min_k", [[["John", 20], ["John", 20]], 0]], ["p010", "min_k", [[["John", 20], ["John", 20]], -2]], ["p011", "min_k", [[["John", 20], ["John", 20]], -3]], ["p012", "min_k", [[["John", -4], ["John", 20]], -5]], ["p013", "min_k", [[["John", 20], ["John", 20]], 1]], ["p014", "min_k", [[["John", -2], ["John", 20]], 1]], ["p015", "min_k", [[["John", 20], ["John", 20]], -1]], ["p016", "min_k", [[["John", -4], ["John", 20]], -1]], ["p017", "min_k", [[["John", -4], ["John", 20], ["John", 20]], -5]], ["p018", "min_k", [[["John", 20], ["John", 20], ["John", 20]], 1]], ["p019", "min_k", [[["John", 20], ["John", 20]], 2]], ["p020", "min_k", [[["John", 20], ["John", 20], ["John", 20]], -2]], ["p021", "min_k", [[["John", 20], ["John", 20], ["John", 20], ["John", 20]], -5]], ["p022", "min_k", [[["Manjeet", 10], ["Akshat", 10], ["Akash", 10], ["Nikhil", 10]], 0]], ["p023", "min_k", [[["Manjeet", 10], ["Akshat", 10], ["Akash", 10], ["Nikhil", 10]], -4]], ["p024", "min_k", [[["John", 20], ["John", 20], ["John", 20], ["John", 20]], 1]], ["p025", "min_k", [[["John", 20], ["John", 20], ["John", 20]], 2]], ["p026", "min_k", [[["John", 20], ["John", 20], ["John", 20]], -1]]]')

try:
    M = __import__('753')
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
