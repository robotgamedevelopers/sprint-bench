# canary: sprint-corpus-a2f59f0c-1b09-4b7f-9e94-2eaf9374b147
# The gate driver: calls the functions in 82.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"prime_length": "bool"}').items()}
CASES = json.loads('[["p000", "prime_length", ["Hello"]], ["p001", "prime_length", ["abcdcba"]], ["p002", "prime_length", ["kittens"]], ["p003", "prime_length", ["orange"]], ["p004", "prime_length", ["wow"]], ["p005", "prime_length", ["world"]], ["p006", "prime_length", ["MadaM"]], ["p007", "prime_length", ["Wow"]], ["p008", "prime_length", [""]], ["p009", "prime_length", ["HI"]], ["p010", "prime_length", ["go"]], ["p011", "prime_length", ["gogo"]], ["p012", "prime_length", ["aaaaaaaaaaaaaaa"]], ["p013", "prime_length", ["Madam"]], ["p014", "prime_length", ["M"]], ["p015", "prime_length", ["0"]], ["p016", "prime_length", ["a"]], ["p017", "prime_length", ["ab"]], ["p018", "prime_length", ["Z"]], ["p019", "prime_length", ["pZ"]], ["p020", "prime_length", ["aa"]], ["p021", "prime_length", ["p"]], ["p022", "prime_length", ["x"]], ["p023", "prime_length", ["dD"]], ["p024", "prime_length", ["ss"]], ["p025", "prime_length", ["he"]], ["p026", "prime_length", ["C"]], ["p027", "prime_length", ["W"]], ["p028", "prime_length", ["is"]], ["p029", "prime_length", ["qu"]], ["p030", "prime_length", ["cO"]], ["p031", "prime_length", ["b"]], ["p032", "prime_length", ["eD"]], ["p033", "prime_length", [" "]], ["p034", "prime_length", ["A"]], ["p035", "prime_length", ["g"]], ["p036", "prime_length", ["y"]], ["p037", "prime_length", ["ma"]], ["p038", "prime_length", ["i"]], ["p039", "prime_length", ["ii"]]]')

try:
    M = __import__('82')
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
