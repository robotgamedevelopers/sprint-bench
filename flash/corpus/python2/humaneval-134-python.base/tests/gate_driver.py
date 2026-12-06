# canary: sprint-corpus-bdd6c148-2220-441f-9b09-e7c8ef247c34
# The gate driver: calls the functions in 134.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"check_if_last_char_is_a_letter": "bool"}').items()}
CASES = json.loads('[["p000", "check_if_last_char_is_a_letter", ["apple"]], ["p001", "check_if_last_char_is_a_letter", ["apple pi e"]], ["p002", "check_if_last_char_is_a_letter", ["eeeee"]], ["p003", "check_if_last_char_is_a_letter", ["A"]], ["p004", "check_if_last_char_is_a_letter", ["Pumpkin pie "]], ["p005", "check_if_last_char_is_a_letter", ["Pumpkin pie 1"]], ["p006", "check_if_last_char_is_a_letter", [""]], ["p007", "check_if_last_char_is_a_letter", ["eeeee e "]], ["p008", "check_if_last_char_is_a_letter", ["apple pie"]], ["p009", "check_if_last_char_is_a_letter", ["apple pi e "]], ["p010", "check_if_last_char_is_a_letter", ["p"]], ["p011", "check_if_last_char_is_a_letter", ["a"]], ["p012", "check_if_last_char_is_a_letter", ["n"]], ["p013", "check_if_last_char_is_a_letter", ["d"]], ["p014", "check_if_last_char_is_a_letter", ["t"]], ["p015", "check_if_last_char_is_a_letter", ["i"]], ["p016", "check_if_last_char_is_a_letter", ["Z"]], ["p017", "check_if_last_char_is_a_letter", ["e"]], ["p018", "check_if_last_char_is_a_letter", ["!"]], ["p019", "check_if_last_char_is_a_letter", ["."]], ["p020", "check_if_last_char_is_a_letter", [" "]], ["p021", "check_if_last_char_is_a_letter", ["1"]], ["p022", "check_if_last_char_is_a_letter", ["12"]], ["p023", "check_if_last_char_is_a_letter", ["21"]], ["p024", "check_if_last_char_is_a_letter", ["pi"]], ["p025", "check_if_last_char_is_a_letter", ["ap"]], ["p026", "check_if_last_char_is_a_letter", ["ff"]], ["p027", "check_if_last_char_is_a_letter", ["or"]], ["p028", "check_if_last_char_is_a_letter", ["ee"]], ["p029", "check_if_last_char_is_a_letter", ["jl"]], ["p030", "check_if_last_char_is_a_letter", ["id"]], ["p031", "check_if_last_char_is_a_letter", ["it"]], ["p032", "check_if_last_char_is_a_letter", ["t?"]], ["p033", "check_if_last_char_is_a_letter", ["pp"]]]')

try:
    M = __import__('134')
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
