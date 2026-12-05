# canary: sprint-corpus-631514f5-0acb-484c-9b10-351c2d48797b
# The gate driver: calls the functions in 14.py with each case and prints the raw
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


PARAMS = json.loads('{"all_prefixes": ["string"]}')
CASES = json.loads('[["p000", "all_prefixes", [""]], ["p001", "all_prefixes", ["asdfgh"]], ["p002", "all_prefixes", ["WWW"]], ["p003", "all_prefixes", ["n"]], ["p004", "all_prefixes", ["r"]], ["p005", "all_prefixes", ["x"]], ["p006", "all_prefixes", ["s"]], ["p007", "all_prefixes", ["N"]], ["p008", "all_prefixes", ["a"]], ["p009", "all_prefixes", [" "]], ["p010", "all_prefixes", ["h"]], ["p011", "all_prefixes", ["Q"]], ["p012", "all_prefixes", ["m"]], ["p013", "all_prefixes", ["\\n"]], ["p014", "all_prefixes", ["\\t"]], ["p015", "all_prefixes", ["ra"]], ["p016", "all_prefixes", ["12"]], ["p017", "all_prefixes", ["90"]], ["p018", "all_prefixes", ["RL"]], ["p019", "all_prefixes", ["xx"]], ["p020", "all_prefixes", ["Ts"]], ["p021", "all_prefixes", ["y?"]], ["p022", "all_prefixes", ["aa"]], ["p023", "all_prefixes", ["uKB"]], ["p024", "all_prefixes", ["nbn"]], ["p025", "all_prefixes", ["   "]], ["p026", "all_prefixes", ["112"]]]')

try:
    M = __import__('14')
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
