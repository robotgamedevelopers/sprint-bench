# canary: sprint-corpus-38efe9b3-082f-42bd-972d-7f2626409de2
# The gate driver: calls the functions in 158.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"find_max": "string"}').items()}
CASES = json.loads('[["p000", "find_max", [["name", "of", "string"]]], ["p001", "find_max", [["name", "enam", "game"]]], ["p002", "find_max", [["aaaaaaa", "bb", "cc"]]], ["p003", "find_max", [["abc", "cba"]]], ["p004", "find_max", [["play", "this", "game", "of", "footbott"]]], ["p005", "find_max", [["we", "are", "gonna", "rock"]]], ["p006", "find_max", [["we", "are", "a", "mad", "nation"]]], ["p007", "find_max", [["this", "is", "a", "prrk"]]], ["p008", "find_max", [["b"]]], ["p009", "find_max", [["play", "play", "play"]]], ["p010", "find_max", [[""]]], ["p011", "find_max", [["f"]]], ["p012", "find_max", [["q"]]], ["p013", "find_max", [["c"]]], ["p014", "find_max", [["c", ""]]], ["p015", "find_max", [["llo"]]], ["p016", "find_max", [["cat"]]], ["p017", "find_max", [["cba"]]], ["p018", "find_max", [["kiw"]]], ["p019", "find_max", [["q", "q"]]], ["p020", "find_max", [["ff", ""]]], ["p021", "find_max", [["f", "ff"]]], ["p022", "find_max", [["defg"]]], ["p023", "find_max", [["hello"]]], ["p024", "find_max", [["o", "xyx"]]], ["p025", "find_max", [["a", "b", "c"]]], ["p026", "find_max", [["f", "ff", ""]]], ["p027", "find_max", [["cc", "c", ""]]], ["p028", "find_max", [["ff", "", ""]]], ["p029", "find_max", [["qr", "pqr"]]], ["p030", "find_max", [["xyz", "pqr"]]], ["p031", "find_max", [["xyx", "wyx"]]], ["p032", "find_max", [["cat", "act"]]], ["p033", "find_max", [["tac", "act"]]]]')

try:
    M = __import__('158')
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
