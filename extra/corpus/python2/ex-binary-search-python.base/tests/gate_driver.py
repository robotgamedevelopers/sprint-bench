# canary: sprint-corpus-2ef5d306-4761-4887-94a3-573a1138e059
# The gate driver: calls the functions in binary_search.py with each case and prints the raw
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


PARAMS = json.loads('{"find": [["list", "int"], "int"]}')
CASES = json.loads('[["p001", "find", [[6], 6]], ["p002", "find", [[1, 3, 4, 6, 8, 9, 11], 6]], ["p003", "find", [[1, 3, 4, 6, 8, 9, 11], 1]], ["p004", "find", [[1, 3, 4, 6, 8, 9, 11], 11]], ["p005", "find", [[1, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 634], 144]], ["p006", "find", [[1, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377], 21]], ["p007", "find", [[1, 3, 4, 6, 8, 9, 11], 7]], ["p008", "find", [[1, 3, 4, 6, 8, 9, 11], 0]], ["p009", "find", [[1, 3, 4, 6, 8, 9, 11], 13]], ["p010", "find", [[], 1]], ["p011", "find", [[1, 2], 0]]]')

try:
    import binary_search as M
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
