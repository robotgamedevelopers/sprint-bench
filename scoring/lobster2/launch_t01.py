"""Run one previously compiled application with only the public token ABI."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

programs = {"t01pilot": "primary.lpak", "t01alternate": "alternate.lpak"}
archive = Path(programs[sys.argv[1]])
env = {key: value for key, value in os.environ.items()
       if key not in ("NOVA_SPRINT_REQUEST", "SPRINT_BENCH_REQUEST", "PWD", "OLDPWD")}
with tempfile.TemporaryDirectory() as directory:
    shutil.copyfile(archive, Path(directory) / "default.lpak")
    result = subprocess.run(["lobster", "--", *sys.argv[2:]], cwd=directory, env=env)
if result.returncode < 0:
    os.kill(os.getpid(), -result.returncode)
sys.exit(result.returncode)
