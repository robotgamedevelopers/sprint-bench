# canary: sprint-corpus-c0a7c96c-61d1-4758-9408-bd6336f031c9
# The gate driver: calls the functions in flower_field.py with each case and prints the raw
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


PARAMS = json.loads('{"annotate": [["list", "string"]]}')
CASES = json.loads('[["p001", "annotate", [[]]], ["p002", "annotate", [[""]]], ["p003", "annotate", [["   ", "   ", "   "]]], ["p004", "annotate", [["***", "***", "***"]]], ["p005", "annotate", [["   ", " * ", "   "]]], ["p006", "annotate", [["***", "* *", "***"]]], ["p007", "annotate", [[" * * "]]], ["p008", "annotate", [["*   *"]]], ["p009", "annotate", [[" ", "*", " ", "*", " "]]], ["p010", "annotate", [["*", " ", " ", " ", "*"]]], ["p011", "annotate", [["  *  ", "  *  ", "*****", "  *  ", "  *  "]]], ["p012", "annotate", [[" *  * ", "  *   ", "    * ", "   * *", " *  * ", "      "]]], ["p013", "annotate", [[" ** "]]]]')

try:
    import flower_field as M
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
