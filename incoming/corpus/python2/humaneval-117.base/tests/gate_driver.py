# canary: sprint-corpus-2a3e6b29-4f34-470d-9e51-d486db513d52
# The gate driver: calls the functions in 117.py with each case and prints the raw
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


PARAMS = json.loads('{"select_words": ["string", "int"]}')
CASES = json.loads('[["p000", "select_words", ["Mary had a little lamb", 4]], ["p001", "select_words", ["Mary had a little lamb", 3]], ["p002", "select_words", ["simple white space", 2]], ["p003", "select_words", ["Hello world", 4]], ["p004", "select_words", ["Uncle sam", 3]], ["p005", "select_words", ["", 4]], ["p006", "select_words", ["a b c d e f", 1]], ["p007", "select_words", ["", 1]], ["p008", "select_words", ["", 2]], ["p009", "select_words", ["", 5]], ["p010", "select_words", ["", 3]], ["p011", "select_words", ["", 9]], ["p012", "select_words", ["", 0]], ["p013", "select_words", ["", 6]], ["p014", "select_words", ["u", 3]], ["p015", "select_words", ["u", 2]], ["p016", "select_words", ["g", 2]], ["p017", "select_words", ["c", 9]], ["p018", "select_words", ["", 11]], ["p019", "select_words", ["r", 8]], ["p020", "select_words", ["gh", 0]], ["p021", "select_words", ["ab", 4]], ["p022", "select_words", ["ij", 9]], ["p023", "select_words", ["ef", 9]], ["p024", "select_words", ["cd", 7]], ["p025", "select_words", ["uu", 3]], ["p026", "select_words", ["dh", 6]], ["p027", "select_words", ["uu", 5]], ["p028", "select_words", ["ga", 7]], ["p029", "select_words", ["uu", 7]], ["p030", "select_words", ["e", 12]]]')

try:
    M = __import__('117')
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
