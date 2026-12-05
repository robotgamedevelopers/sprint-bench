"""Build a public packet unit from the layouts requested by the scored observations."""
import re

from compare_cases import InfrastructureError, parse

# The adapter's own answer to a p02 request no compiled declaration can express.
RANGE = {"ok": False, "reason": "range"}


def p02_split(ledger, root):
    """p02-int-bits rows by packet declaration, each declaration compiled on its own.

    The declarations are the published ProbeBits unit and the further ones of
    tools/trial_jvm.py (_PACKET_ALTERNATES, jvm/p02/*.schema under root). Returns
    ([(unit text, rows)], answered): a row whose params.schema names a field
    width outside 1..64, or a value list (params.value_list), cannot be declared
    and is answered RANGE by the adapter itself, never reaching the candidate.
    """
    from trial_jvm import _PACKET_ALTERNATES, _PACKET_UNITS, packet_layout
    slot = "p02-int-bits"
    texts = [_PACKET_UNITS[slot], *((root / path).read_text(encoding="utf-8") for path in _PACKET_ALTERNATES[slot])]
    units = {}
    for text in texts:
        name, shape = packet_layout(text)
        units[name] = (text, shape, [])
    answered = []
    for payload, expected in ledger:
        params = parse(payload)["params"]
        if set(params) - {"schema", "value_list"}:
            raise InfrastructureError("unexpected p02 parameters")
        if "value_list" in params:
            if params["value_list"] is not True:
                raise InfrastructureError("invalid value_list")
            answered.append((payload, expected))
            continue
        fields = params["schema"]["fields"]
        if any(not isinstance(f["width"], str) or not re.fullmatch(r"[0-9]{1,4}", f["width"]) for f in fields):
            raise InfrastructureError("invalid p02 width")
        if any(not 1 <= int(f["width"]) <= 64 for f in fields):
            answered.append((payload, expected))
            continue
        unit = units.get(params["schema"]["type"])
        if unit is None or unit[1] != [[f["kind"], int(f["width"])] for f in fields]:
            raise InfrastructureError("unapproved p02 layout")
        unit[2].append((payload, expected))
    return [(text, rows) for text, _, rows in units.values() if rows], answered


def prepare(slot, ledger, build):
    declarations = {}
    for payload, _ in ledger:
        params = parse(payload)["params"]
        if slot == "p02-int-bits":
            # Each p02 declaration is its own unit: p02_split.
            raise InfrastructureError("p02 units come from p02_split")
        if slot == "p04-floats-compressed":
            layout = params["layout"]
            if layout in ("float32", "float64") and params == {"layout": layout}:
                declarations[layout.capitalize()] = ["value " + layout]
            elif params == {"layout":"compressed_float", "min":"0", "max":"10", "resolution":"0.1"}:
                # Decimal and binary32 division both give a ceiling of 100 for this triple.
                declarations["Compressed"] = ["value float32 | min = 0, max = 10, resolution = 0.1"]
            else:
                raise InfrastructureError("unqualified p04 layout or step count")
        else:
            kind = params["layout"]
            cap = int(params["max"])
            if kind not in ("string", "bytes") or not 1 <= cap <= 65535:
                raise InfrastructureError("unsupported bounded payload")
            declarations[kind.capitalize()+str(cap)] = [f"payload {kind}({cap})"]
    unit = build / "unit"
    unit.mkdir()
    (unit / "Trial.schema").write_text("package trial\n" + "".join(
        f"type {name}\n{{\n" + "\n".join(fields) + "\n}\n" for name, fields in declarations.items()))
