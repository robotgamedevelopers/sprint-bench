# canary: sprint-corpus-1f975d0c-520e-4bb0-9c14-30ad1a753dfc
import json
import os
from pathlib import Path
import struct
import subprocess
import sys

def unpack(node):
    tag, data = node
    if tag == "float":
        return struct.unpack("<d", bytes.fromhex(data))[0]
    if tag == "array":
        return [unpack(item) for item in data]
    if tag == "map":
        return {k: unpack(item) for k, item in data.items()}
    if tag == "scalar":
        return data
    raise ValueError("unknown result type")


state = Path(".godot").resolve() / "check"
state.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, XDG_DATA_HOME=str(state), XDG_CONFIG_HOME=str(state), XDG_CACHE_HOME=str(state))
p = subprocess.run(["godot", "--headless", "--no-header", "--audio-driver", "Dummy",
                    "--path", ".", *sys.argv[1:-1], "--script", sys.argv[-1]], capture_output=True, env=env)
sys.stderr.buffer.write(p.stderr)
if p.returncode or b"SCRIPT ERROR:" in p.stderr:
    sys.exit(1)
for line in p.stdout.split(b"\n"):
    if line.startswith(b"@@gdcase "):
        _, cid, raw = line.split(b" ", 2)
        record = json.loads(raw)
        if "v" in record:
            record["v"] = unpack(record["v"])
        print("@@case", cid.decode("ascii"), json.dumps(record, allow_nan=False))
