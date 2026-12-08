# canary: sprint-corpus-2b9f0654-67e7-4708-9298-5119cab1e01d
# The gate driver: calls the functions in 18.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"how_many_times": "int"}').items()}
CASES = json.loads('[["p000", "how_many_times", ["", "x"]], ["p001", "how_many_times", ["xyxyxyx", "x"]], ["p002", "how_many_times", ["cacacacac", "cac"]], ["p003", "how_many_times", ["john doe", "john"]], ["p004", "how_many_times", ["e", "e"]], ["p005", "how_many_times", ["b", "b"]], ["p006", "how_many_times", ["x", "x"]], ["p007", "how_many_times", ["x", "y"]], ["p008", "how_many_times", [" ", " "]], ["p009", "how_many_times", ["p", "p"]], ["p010", "how_many_times", ["", "xyz"]], ["p011", "how_many_times", ["o", "of"]], ["p012", "how_many_times", ["bb", "bb"]], ["p013", "how_many_times", ["zz", "zz"]], ["p014", "how_many_times", ["eg", "eg"]], ["p015", "how_many_times", ["zzz", "z"]], ["p016", "how_many_times", ["ap", "of"]], ["p017", "how_many_times", ["c", "cac"]], ["p018", "how_many_times", ["b", "cac"]], ["p019", "how_many_times", ["ba", "ba"]], ["p020", "how_many_times", ["dol", "a"]], ["p021", "how_many_times", ["AA", "AA"]], ["p022", "how_many_times", ["ab", "ba"]], ["p023", "how_many_times", ["ap", "ap"]], ["p024", "how_many_times", ["of", "of"]], ["p025", "how_many_times", ["ba", "of"]], ["p026", "how_many_times", ["ba", "an"]], ["p027", "how_many_times", ["an", "an"]]]')

try:
    M = __import__('18')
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
