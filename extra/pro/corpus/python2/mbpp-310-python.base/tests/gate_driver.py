# canary: sprint-corpus-7e701639-07c5-48df-9c58-8933412820b2
# The gate driver: calls the functions in 310.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"string_to_tuple": ["list", "string"]}').items()}
CASES = json.loads('[["p000", "string_to_tuple", ["python 3.0"]], ["p001", "string_to_tuple", ["item1"]], ["p002", "string_to_tuple", ["15.10"]], ["p003", "string_to_tuple", [""]], ["p004", "string_to_tuple", ["   "]], ["p005", "string_to_tuple", ["\\n\\t"]], ["p006", "string_to_tuple", ["    "]], ["p007", "string_to_tuple", ["1"]], ["p008", "string_to_tuple", ["\\n\\n\\t"]], ["p009", "string_to_tuple", ["        "]], ["p010", "string_to_tuple", ["05"]], ["p011", "string_to_tuple", ["10"]], ["p012", "string_to_tuple", [" 10   "]], ["p013", "string_to_tuple", ["ite"]], ["p014", "string_to_tuple", ["çêë"]], ["p015", "string_to_tuple", ["055"]], ["p016", "string_to_tuple", ["100"]], ["p017", "string_to_tuple", [" 1 0   "]], ["p018", "string_to_tuple", [" 100   "]], ["p019", "string_to_tuple", [" 110   "]], ["p020", "string_to_tuple", ["çèêë"]], ["p021", "string_to_tuple", ["tite"]], ["p022", "string_to_tuple", ["5ite"]], ["p023", "string_to_tuple", ["it33"]], ["p024", "string_to_tuple", ["çêêë"]], ["p025", "string_to_tuple", ["tem3"]], ["p026", "string_to_tuple", ["worl"]]]')

try:
    M = __import__('310')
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
