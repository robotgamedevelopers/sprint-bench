# canary: sprint-corpus-dbdc8ef3-870d-49e8-91dd-de7eb3069065
# The gate driver: calls the functions in ledger.py with each case and prints the raw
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


PARAMS = json.loads('{"format_entries": ["string", "string", ["list", "string"], ["list", "string"], ["list", "int"]]}')
CASES = json.loads('[["p001", "format_entries", ["USD", "en_US", [], [], []]], ["p002", "format_entries", ["USD", "en_US", ["2015-01-01"], ["Buy present"], [-1000]]], ["p003", "format_entries", ["USD", "en_US", ["2015-01-02", "2015-01-01"], ["Get present", "Buy present"], [1000, -1000]]], ["p004", "format_entries", ["USD", "en_US", ["2015-01-01", "2015-01-01", "2015-01-01"], ["Something", "Something", "Something"], [0, -1, 1]]], ["p005", "format_entries", ["USD", "en_US", ["2015-01-01"], ["Freude schoner Gotterfunken"], [-123456]]], ["p006", "format_entries", ["EUR", "en_US", ["2015-01-01"], ["Buy present"], [-1000]]], ["p007", "format_entries", ["USD", "nl_NL", ["2015-03-12"], ["Buy present"], [123456]]], ["p008", "format_entries", ["EUR", "nl_NL", ["2015-03-12"], ["Buy present"], [123456]]], ["p009", "format_entries", ["USD", "nl_NL", ["2015-03-12"], ["Buy present"], [-12345]]], ["p010", "format_entries", ["USD", "en_US", ["2015-03-12"], ["Buy present"], [-12345]]], ["p011", "format_entries", ["USD", "en_US", ["2015-01-01", "2015-01-01"], ["Get present", "Buy present"], [1000, -1000]]]]')

try:
    import ledger as M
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
