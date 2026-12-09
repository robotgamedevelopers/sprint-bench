# canary: sprint-corpus-e1272208-0b23-568e-ab77-1509b3230a97
"""The public driver. It builds the program (build.sh, in a directory of its own with run.sh), starts it
(run.sh) once for each case in tests/check.json, writes the case's calls to its standard input and prints
the answers it gives; tests/check.py judges them. Do not edit."""
import json
import os
import selectors
import shutil
import signal
import subprocess
import sys
import tempfile
import time

WAIT = 10.0  # seconds this driver waits for one answer before it gives up on the case


def emit(case, result):
    sys.stdout.write("@@case %s %s\n" % (case, json.dumps(result)))
    sys.stdout.flush()


class Program:
    def __init__(self, work):
        self.p = subprocess.Popen(["sh", "run.sh"], cwd=work, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=sys.stderr, start_new_session=True)
        self.fd = self.p.stdout.fileno()
        self.sel = selectors.DefaultSelector()
        self.sel.register(self.fd, selectors.EVENT_READ)
        self.buf = b""

    def send(self, line):
        self.p.stdin.write(line.encode() + b"\n")

    def answer(self):
        """One line of the program's standard output, or why there is none."""
        self.p.stdin.flush()
        end = time.monotonic() + WAIT
        while b"\n" not in self.buf:
            left = end - time.monotonic()
            if left <= 0 or not self.sel.select(left):
                return None, "no answer within %g seconds (is each answer flushed?)" % WAIT
            chunk = os.read(self.fd, 1 << 16)
            if not chunk:
                return None, "the program ended without answering"
            self.buf += chunk
        line, self.buf = self.buf.split(b"\n", 1)
        return " ".join(line.decode("utf-8", "replace").split()), None

    def stop(self):
        try:
            self.p.stdin.close()
        except OSError:
            pass
        try:
            self.p.wait(2)
        except subprocess.TimeoutExpired:
            pass
        try:
            os.killpg(self.p.pid, signal.SIGKILL)
        except OSError:
            pass
        self.p.wait()


def play(work, calls):
    prog = Program(work)
    answers = []
    try:
        for call in calls:
            prog.send(call)
            if not call.startswith("request "):
                got, why = prog.answer()
                if why:
                    return {"x": "after %r: %s" % (call, why)}
                answers.append(got)
        return {"v": answers}
    except OSError as e:
        return {"x": "the program stopped reading its input (%s)" % e}
    finally:
        prog.stop()


def main():
    root = os.getcwd()
    with open(os.path.join(root, "tests", "check.json")) as f:
        cases = json.load(f)["cases"]
    work = tempfile.mkdtemp(prefix="solution-")
    try:
        for name in ("build.sh", "run.sh"):
            shutil.copy(os.path.join(root, name), os.path.join(work, name))
        built = subprocess.run(["sh", "build.sh"], cwd=work, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT)
        if built.returncode != 0:
            sys.stderr.write(built.stdout.decode("utf-8", "replace")[-4000:])
            sys.stderr.write("\nbuild.sh ended with status %d\n" % built.returncode)
            for c in cases:
                emit(c["id"], {"x": "build.sh ended with status %d" % built.returncode})
            return 1
        for c in cases:
            emit(c["id"], play(work, c["args"][0]))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
