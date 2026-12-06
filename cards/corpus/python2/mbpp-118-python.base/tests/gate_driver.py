# canary: sprint-corpus-eadb3b6f-c59b-4461-9c98-e4d102cabf99
# The gate driver: calls the functions in 118.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"string_to_list": ["list", "string"]}').items()}
CASES = json.loads('[["p000", "string_to_list", ["python programming"]], ["p001", "string_to_list", ["lists tuples strings"]], ["p002", "string_to_list", ["write a program"]], ["p003", "string_to_list", [""]], ["p004", "string_to_list", ["l"]], ["p005", "string_to_list", ["My"]], ["p006", "string_to_list", ["56"]], ["p007", "string_to_list", ["is"]], ["p008", "string_to_list", ["te"]], ["p009", "string_to_list", ["st"]], ["p010", "string_to_list", ["tt"]], ["p011", "string_to_list", ["1234"]], ["p012", "string_to_list", ["5678"]], ["p013", "string_to_list", ["prog"]], ["p014", "string_to_list", ["gvZn"]], ["p015", "string_to_list", ["prol"]], ["p016", "string_to_list", ["12314"]], ["p017", "string_to_list", ["56678"]], ["p018", "string_to_list", ["porog"]], ["p019", "string_to_list", ["propg"]], ["p020", "string_to_list", ["python"]], ["p021", "string_to_list", ["Python"]], ["p022", "string_to_list", ["peMsMC"]], ["p023", "string_to_list", ["192314"]], ["p024", "string_to_list", ["lanage"]], ["p025", "string_to_list", ["favorit"]], ["p026", "string_to_list", ["556is78"]]]')

try:
    M = __import__('118')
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
