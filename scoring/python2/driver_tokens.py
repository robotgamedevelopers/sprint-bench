"""Python secondary-port adapter for slots exposing run(tokens) -> one reply."""
import importlib.machinery
import importlib.util
import sys


def main(path, tokens):
    if sys.stdin.buffer.read() != (" ".join(tokens) + "\n").encode("ascii"):
        return 1
    loader = importlib.machinery.SourceFileLoader("candidate_slot", path)
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    try:
        reply = module.run(tokens)
    except Exception:
        # the solver was called and raised: a completed observation, a named mismatch
        # (tools/compare_cases.py SOLVER_FAULTS), never a missing reply
        reply = "refuse solver_exception"
    else:
        if type(reply) is not str or not reply.isascii() or any(c in reply for c in "\r\n"):
            reply = "refuse solver_wrong_shape"
    print(reply)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2:]))
