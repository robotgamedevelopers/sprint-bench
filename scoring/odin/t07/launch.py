"""Route one request: an emitter observation to the compiled declarations, anything else to the runtime slot."""
import json
import os
import subprocess
from pathlib import Path

here = Path(__file__).resolve().parent
path = os.environ["SPRINT_BENCH_REQUEST"]
request = json.loads(Path(path).read_bytes())
if request["op"] == "describe" and request["input"] == {}:
    # The whole of array_shapes: how many elements, and each one by table and field.
    unit = request["params"]["unit"]
    if unit not in ("t07pilot", "t07shape"):
        raise SystemExit(2)
    lines = subprocess.run([here / f"describe-{unit}"], capture_output=True, text=True, check=True).stdout.splitlines()
    shapes = {}
    for line in lines:
        _, table, field, low, high, fixed = line.split("\t")
        shapes[table + "." + field] = {"min": int(low), "max": int(high), "fixed": fixed == "true"}
    print(json.dumps({"ok": True, "value": {"count": len(lines), "shapes": shapes}}, separators=(",", ":")))
    raise SystemExit(0)
if request["op"] == "describe":
    unit = request["params"]["unit"]
    names = [request["input"]["table"], request["input"]["field"]]
    if unit not in ("t07pilot", "t07shape"):
        raise SystemExit(2)
    if not all(isinstance(name, str) and name.isidentifier() and name.isascii() for name in names):
        raise SystemExit(2)
    os.execv(here / f"describe-{unit}", [f"describe-{unit}", *names])
os.dup2(os.open(path, os.O_RDONLY), 0)
os.execv(here / "driver", ["driver"])
