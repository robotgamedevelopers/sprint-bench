"""Route one request: an emitter observation to the compiled declarations, anything else to the runtime slot.

A describe request with input {} lists the unit's whole emitted file."""
import json
import os
import subprocess
from pathlib import Path

here = Path(__file__).resolve().parent
path = os.environ["SPRINT_BENCH_REQUEST"]
request = json.loads(Path(path).read_bytes())
if request["op"] == "hook":
    # What the slot hook returned, observed once at build time.
    print((here / "hook.json").read_text(encoding="utf-8").strip())
    raise SystemExit(0)
if request["op"] == "describe" and request["input"] == {}:
    # Every declaration of the unit's emitted file: one struct per table, one per array field.
    unit = request["params"]["unit"]
    if not (isinstance(unit, str) and unit.isidentifier() and unit.isascii()):
        raise SystemExit(2)
    lines = subprocess.run([here / "describe", unit], capture_output=True, text=True, check=True).stdout
    tables, extra = {}, []
    for line in lines.splitlines():
        part = line.split("\t")
        if part[0] == "T":
            tables.setdefault(part[1], {})
        elif part[0] == "F":
            tables.setdefault(part[1], {})[part[2]] = {"min": int(part[3]), "max": int(part[4]), "fixed": part[5] == "true"}
        else:
            extra.append(part[-1])
    value = {"tables": tables}
    if extra:
        value["other_declarations"] = sorted(extra)
    print(json.dumps({"ok": True, "value": value}, separators=(",", ":")))
    raise SystemExit(0)
if request["op"] == "describe":
    names = [request["params"]["unit"], request["input"]["table"], request["input"]["field"]]
    if not all(isinstance(name, str) and name.isidentifier() and name.isascii() for name in names):
        raise SystemExit(2)
    os.execv(here / "describe", ["describe", *names])
os.dup2(os.open(path, os.O_RDONLY), 0)
os.execv(here / "driver", ["driver"])
