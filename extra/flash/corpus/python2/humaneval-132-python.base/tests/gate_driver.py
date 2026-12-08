# canary: sprint-corpus-9875d01c-42ed-47da-9bc2-73a3f178aa6a
# The gate driver: calls the functions in 132.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"is_nested": "bool"}').items()}
CASES = json.loads('[["p000", "is_nested", ["[[]]"]], ["p001", "is_nested", ["[]]]]]]][[[[[]"]], ["p002", "is_nested", ["[][]"]], ["p003", "is_nested", ["[]"]], ["p004", "is_nested", ["[[[[]]]]"]], ["p005", "is_nested", ["[]]]]]]]]]]"]], ["p006", "is_nested", ["[][][[]]"]], ["p007", "is_nested", ["[[]"]], ["p008", "is_nested", ["[]]"]], ["p009", "is_nested", ["[[]][["]], ["p010", "is_nested", ["[[][]]"]], ["p011", "is_nested", [""]], ["p012", "is_nested", ["[[[[[[[["]], ["p013", "is_nested", ["]]]]]]]]"]], ["p014", "is_nested", ["]"]], ["p015", "is_nested", ["["]], ["p016", "is_nested", ["]]"]], ["p017", "is_nested", ["]["]], ["p018", "is_nested", ["[["]], ["p019", "is_nested", ["]]]"]], ["p020", "is_nested", ["][["]], ["p021", "is_nested", ["]]["]], ["p022", "is_nested", ["[]["]], ["p023", "is_nested", ["[[]]]"]], ["p024", "is_nested", ["][[["]], ["p025", "is_nested", ["[[[["]], ["p026", "is_nested", ["][]["]], ["p027", "is_nested", ["]]]["]], ["p028", "is_nested", ["[[[]"]], ["p029", "is_nested", ["[[[]]"]], ["p030", "is_nested", ["]][["]], ["p031", "is_nested", ["]][]"]], ["p032", "is_nested", ["[]]["]], ["p033", "is_nested", ["[[]][]"]], ["p034", "is_nested", ["[[[]]]"]], ["p035", "is_nested", ["][[]["]], ["p036", "is_nested", ["]][[["]], ["p037", "is_nested", ["[[[[]"]]]')

try:
    M = __import__('132')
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
