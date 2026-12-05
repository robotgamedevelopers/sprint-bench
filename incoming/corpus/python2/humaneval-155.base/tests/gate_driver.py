# canary: sprint-corpus-713503d3-cce9-48d0-9d6f-abd15cd14b5c
# The gate driver: calls the functions in 155.py with each case and prints the raw
# result; tests/check.py judges. Do not edit.
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_out = sys.stdout
sys.stdout = sys.stderr


def _record_native(t, v):
    if isinstance(t, str) or v is None:
        return v
    kind = t[0]
    if kind == "optional":
        return _record_native(t[1], v)
    if kind == "map":
        return {key: _record_native(t[1], item) for key, item in v.items()}
    if kind == "tuple":
        return tuple(_record_native(member, item) for member, item in zip(t[1:], v, strict=True))
    items = [_record_native(t[1], item) for item in v]
    return set(items) if kind == "set" else items


def _wire(v):
    if isinstance(v, dict):
        if not all(isinstance(key, str) for key in v):
            raise TypeError("map keys must be strings")
        return {"map": {key: _wire(item) for key, item in v.items()}}
    if isinstance(v, (tuple, list, set)):
        items = [_wire(item) for item in v]
        if isinstance(v, set):
            return {"set": sorted(items, key=lambda item: json.dumps(item, sort_keys=True))}
        return {("tuple" if isinstance(v, tuple) else "list"): items}
    if v is None or isinstance(v, (bool, int, float, str)):
        return v
    raise TypeError("unsupported return type")


PARAMS = json.loads('{"even_odd_count": ["int"]}')
CASES = json.loads('[["p000", "even_odd_count", [7]], ["p001", "even_odd_count", [-78]], ["p002", "even_odd_count", [3452]], ["p003", "even_odd_count", [346211]], ["p004", "even_odd_count", [-345821]], ["p005", "even_odd_count", [-2]], ["p006", "even_odd_count", [-45347]], ["p007", "even_odd_count", [0]], ["p008", "even_odd_count", [3]], ["p009", "even_odd_count", [4]], ["p010", "even_odd_count", [5]], ["p011", "even_odd_count", [2]], ["p012", "even_odd_count", [1]], ["p013", "even_odd_count", [6]], ["p014", "even_odd_count", [-7]], ["p015", "even_odd_count", [-9]], ["p016", "even_odd_count", [11]], ["p017", "even_odd_count", [-6]], ["p018", "even_odd_count", [12]], ["p019", "even_odd_count", [13]], ["p020", "even_odd_count", [37]], ["p021", "even_odd_count", [-1]], ["p022", "even_odd_count", [36]], ["p023", "even_odd_count", [14]], ["p024", "even_odd_count", [15]], ["p025", "even_odd_count", [34]], ["p026", "even_odd_count", [35]], ["p027", "even_odd_count", [10]], ["p028", "even_odd_count", [33]], ["p029", "even_odd_count", [-5]], ["p030", "even_odd_count", [-8]], ["p031", "even_odd_count", [46]]]')

try:
    M = __import__('155')
except BaseException as e:
    for cid, fn, args in CASES:
        _out.write("@@case %s %s\n" % (cid, json.dumps({"x": "import failed: %r" % (e,)})))
    sys.exit(0)

for cid, fn, args in CASES:
    try:
        args = [_record_native(t, value) for t, value in zip(PARAMS[fn], args, strict=True)]
        v = getattr(M, fn)(*args)
    except ValueError:
        res = {"e": 1}
    except BaseException as e:
        res = {"x": "%s: %s" % (type(e).__name__, e)}
    else:
        try:
            res = {"v": _wire(v)}
        except (TypeError, ValueError, RecursionError):
            res = {"v": {"invalid": True}}
    _out.write("@@case %s %s\n" % (cid, json.dumps(res, ensure_ascii=False)))
    _out.flush()
