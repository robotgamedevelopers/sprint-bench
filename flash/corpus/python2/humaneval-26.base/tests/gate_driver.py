# canary: sprint-corpus-96de9df0-da81-4ada-9cea-f3ee5360f244
# The gate driver: calls the functions in 26.py with each case and prints the raw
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


PARAMS = json.loads('{"remove_duplicates": [["list", "int"]]}')
CASES = json.loads('[["p000", "remove_duplicates", [[]]], ["p001", "remove_duplicates", [[1, 2, 3, 4]]], ["p002", "remove_duplicates", [[1, 2, 3, 2, 4, 3, 5]]], ["p003", "remove_duplicates", [[1]]], ["p004", "remove_duplicates", [[1, 1]]], ["p005", "remove_duplicates", [[2, 2, 2]]], ["p006", "remove_duplicates", [[1, 1, 1]]], ["p007", "remove_duplicates", [[10, 10]]], ["p008", "remove_duplicates", [[2, 2, 4]]], ["p009", "remove_duplicates", [[2, 2, 2, 2]]], ["p010", "remove_duplicates", [[1, 1, 1, 1]]], ["p011", "remove_duplicates", [[1, 1, 1, 1, 1]]], ["p012", "remove_duplicates", [[2, 2, 2, 2, 2]]], ["p013", "remove_duplicates", [[2, 1, 2, 1, 1]]], ["p014", "remove_duplicates", [[2, 1, 1, 1, 1]]], ["p015", "remove_duplicates", [[20, 10, 10]]], ["p016", "remove_duplicates", [[1, 1, 1, 1, 1, 1]]], ["p017", "remove_duplicates", [[2, 1, 2, 1, 1, 1]]], ["p018", "remove_duplicates", [[0, 0, 0, 0, 0, 0]]], ["p019", "remove_duplicates", [[2, 1, 2, 3, 1, 1]]], ["p020", "remove_duplicates", [[-1, 0, 0, -1, 1]]], ["p021", "remove_duplicates", [[7, 10, 6]]], ["p022", "remove_duplicates", [[-1, 0, 1, 0, -1, 1]]], ["p023", "remove_duplicates", [[2, 1, 2, 2, 1, 1, 1]]], ["p024", "remove_duplicates", [[1, -1, 0, 1, -1, 0]]], ["p025", "remove_duplicates", [[10, 11, 10, 10]]], ["p026", "remove_duplicates", [[2, 2, 2, 2, 2, 2, 2]]]]')

try:
    M = __import__('26')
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
