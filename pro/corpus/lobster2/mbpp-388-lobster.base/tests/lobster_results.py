# canary: sprint-corpus-6c4437e5-79f8-443b-990a-4fe3cea23780
import ctypes
import json
import math
import os
import signal
import subprocess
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

# The standalone Linux checker can kill the translator at its time limit.
bind_child = None
if sys.platform.startswith("linux"):
    parent_pid = os.getpid()
    libc = ctypes.CDLL(None, use_errno=True)
    def bind_child():
        pr_set_pdeathsig = 1
        if libc.prctl(pr_set_pdeathsig, signal.SIGKILL, 0, 0, 0) != 0:
            raise OSError(ctypes.get_errno(), "prctl")
        if os.getppid() != parent_pid:
            os._exit(1)

# Keep the translator in the foreground until it drains every result and waits for Lobster.
with subprocess.Popen(["lobster", "--"], stdout=subprocess.PIPE, preexec_fn=bind_child) as native:
    for line in native.stdout:
        if not line.startswith(b"@lobster "):
            continue
        _, cid, data = line.rstrip(b"\r\n").split(b" ", 2)
        try:
            raw = {"e": 1} if data == b"error" else {"v": json.loads(data, object_hook=unpack)}
        except (ValueError, TypeError, struct.error):
            raw = {"x": "invalid native return"}
        print("@@case", cid.decode("ascii"), json.dumps(raw, ensure_ascii=True, allow_nan=False))
status = native.returncode
sys.exit(status if status >= 0 else 128 - status)
