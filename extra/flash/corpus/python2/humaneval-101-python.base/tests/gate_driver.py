# canary: sprint-corpus-a4d1a833-6f3e-4575-9794-43dea7a60bff
# The gate driver: calls the functions in 101.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"words_string": ["list", "string"]}').items()}
CASES = json.loads('[["p000", "words_string", ["Hi, my name is John"]], ["p001", "words_string", ["One, two, three, four, five, six"]], ["p002", "words_string", ["Hi, my name"]], ["p003", "words_string", ["One,, two, three, four, five, six,"]], ["p004", "words_string", [""]], ["p005", "words_string", ["ahmed     , gamal"]], ["p006", "words_string", [" "]], ["p007", "words_string", [","]], ["p008", "words_string", [",,"]], ["p009", "words_string", ["  "]], ["p010", "words_string", ["   "]], ["p011", "words_string", [",,,"]], ["p012", "words_string", [",,,,"]], ["p013", "words_string", ["B"]], ["p014", "words_string", ["H"]], ["p015", "words_string", ["s"]], ["p016", "words_string", ["i"]], ["p017", "words_string", ["o"]], ["p018", "words_string", ["n"]], ["p019", "words_string", ["?"]], ["p020", "words_string", ["e"]], ["p021", "words_string", ["b"]], ["p022", "words_string", ["h"]], ["p023", "words_string", ["y"]], ["p024", "words_string", ["a"]], ["p025", "words_string", ["m"]], ["p026", "words_string", ["d"]], ["p027", "words_string", ["S"]], ["p028", "words_string", ["A"]], ["p029", "words_string", ["r"]]]')

try:
    M = __import__('101')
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
