# canary: sprint-corpus-ee9d76d8-a75b-40a0-9658-ca436d744af8
import json
import math
import os
import struct
import sys

def unpack(obj):
    if set(obj) == {"s"}:
        return bytes.fromhex(obj["s"]).decode("utf-8")
    if set(obj) == {"f"}:
        n, = struct.unpack("<d", bytes.fromhex(obj["f"]))
        if not math.isfinite(n):
            raise ValueError("nonfinite result")
        return n
    if set(obj) == {"m"}:
        return {bytes.fromhex(key).decode("utf-8"): val for key, val in obj["m"]}
    raise ValueError("unrecognized native value")

# The judge waits on (and can stop) the native process itself. The translator exits at EOF.
read_fd, write_fd = os.pipe()
if os.fork():
    os.close(read_fd)
    os.dup2(write_fd, 1)
    os.close(write_fd)
    os.execvp("lobster", ["lobster", "--"])
os.close(write_fd)
with os.fdopen(read_fd, "rb") as stream:
    for line in stream:
        if not line.startswith(b"@lobster "):
            continue
        _, cid, data = line.rstrip(b"\r\n").split(b" ", 2)
        try:
            raw = {"e": 1} if data == b"error" else {"v": json.loads(data, object_hook=unpack)}
        except (ValueError, TypeError, struct.error):
            raw = {"x": "invalid native return"}
        print("@@case", cid.decode("ascii"), json.dumps(raw, ensure_ascii=True, allow_nan=False))
