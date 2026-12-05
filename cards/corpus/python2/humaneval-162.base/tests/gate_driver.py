# canary: sprint-corpus-303546c7-d954-4035-9881-c93566b50af2
# The gate driver: calls the functions in 162.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"string_to_md5": ["optional", "string"]}').items()}
CASES = json.loads('[["p000", "string_to_md5", ["Hello world"]], ["p001", "string_to_md5", [""]], ["p002", "string_to_md5", ["A B C"]], ["p003", "string_to_md5", ["password"]], ["p004", "string_to_md5", ["a"]], ["p005", "string_to_md5", [" "]], ["p006", "string_to_md5", ["t"]], ["p007", "string_to_md5", ["s"]], ["p008", "string_to_md5", ["l"]], ["p009", "string_to_md5", ["I"]], ["p010", "string_to_md5", ["e"]], ["p011", "string_to_md5", ["i"]], ["p012", "string_to_md5", ["d"]], ["p013", "string_to_md5", ["h"]], ["p014", "string_to_md5", ["m"]], ["p015", "string_to_md5", ["o"]], ["p016", "string_to_md5", ["ab"]], ["p017", "string_to_md5", ["Ze"]], ["p018", "string_to_md5", ["ts"]], ["p019", "string_to_md5", ["of"]], ["p020", "string_to_md5", ["it"]], ["p021", "string_to_md5", ["eu"]], ["p022", "string_to_md5", ["yy"]], ["p023", "string_to_md5", ["on"]], ["p024", "string_to_md5", ["  "]], ["p025", "string_to_md5", ["ot"]], ["p026", "string_to_md5", ["at"]], ["p027", "string_to_md5", ["Tl"]]]')

try:
    M = __import__('162')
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
