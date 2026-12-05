"""Scorer-owned generator hook cases for the JVM (kotlin, scala) and GDScript families.

The interface is scoring/tools/hook_cases.py: applies(lang, slot) and
hook_rows(lang, slot) -> [{"request": ..., "expected": ...}], ids case-hook-0,
case-hook-1, ... in this list's order. The rows are never written to a ledger.

- kotlin, scala: every card's recipe already runs the tagged generator through
  the solver's hook and calls the emitted, compiled code through the trusted
  comparator (tools/trial_jvm.py), on a second independently compiled
  declaration where the card names one. Those are ledger cases that test
  behaviour, so no hook case is added.
- gdscript t07 (typed carrier): the brief requires a non-nil Carrier with a
  registered table:array TableCodec and a callable Default (table.go). Two
  observations, answered inside the card's normal launch (tools/trial_gd.py):
  0. registered-slot: the slot is in gdscript.Slots, Carry returns a carrier
     and no error, its table:array codec has a Default, and Default gives a
     nonempty expression for Basket's items and slots.
  1. carrier-default-values: Basket's two array members are emitted through
     that Default in their ordinary table module and a fresh Basket is built in
     headless Godot. The reply is each array's LOGICAL contents: storage is the
     slot's choice, so a {count, items} capacity reads as its live prefix and
     unused capacity is ignored. A wrong value is a completed mismatch; an
     expression that does not compile leaves no record (a hold).
- gdscript p02 (int bits): the brief requires the Carrier codegen hook for
  bits(N) and bare signed intN packet fields. The card's launch
  (tools/trial_gd.py) runs the solver's own generator (`schema generate
  --lang gdscript`) on the scorer's declaration gdscript/p02/P02Hook.schema
  (two packet types, SignedMix and WideMix), loads the emitted module in
  headless Godot and calls its generated New<T>, Encode<T> and Decode<T>.
  Encode replies {"encoded", "bytes"} (Encode<T> answers an empty array for a
  refused value), decode replies {"decoded", "fields"} with every member as
  GDScript's str() of it. A generator that refuses the declaration (the BASE
  hook's unimplemented error) replies {"generated": false}: a completed
  mismatch on every hook case. Expected replies come from the packing model
  below (SPEC §4.3: LSB-first, a signed intN is its N-bit two's complement
  pattern, read back sign-extended; a value outside its field is refused).
"""
from __future__ import annotations

REGISTERED = "registered-slot"
DEFAULTS = "carrier-default-values"
T07 = ("gdscript", "t07-table-fixed-counted-arrays")

# The referee's Basket declaration (scoring/jvm/t07/Basket.schema, the public
# tables/t07pilot/Basket.schema): items [2..4]int32 is born at its minimum
# count (ir.Field.BornCount), slots [3]int16 at its extent; every element zero.
BORN = {"items": 2, "slots": 3}
CARRIER_KEYS = ("registered", "returned_success", "default_callable",
                "items_default_expression", "slots_default_expression")


P02 = ("gdscript", "p02-int-bits")
P02_SCHEMA = "gdscript/p02/P02Hook.schema"
P02_ENCODE = "generated-encode"
P02_DECODE = "generated-decode"
# The packet types of P02_SCHEMA in declared order: (member, kind, width).
P02_TYPES = {
    "SignedMix": (("a", "int", 8), ("b", "bits", 5), ("c", "int", 32),
                  ("d", "int", 16), ("e", "bits", 40), ("f", "int", 64)),
    "WideMix": (("flag", "bool", 1), ("g", "bits", 1), ("h", "bits", 63),
                ("u", "uint", 16), ("s", "int", 64), ("k", "bits", 33)),
}


def _fits(kind: str, width: int, value) -> bool:
    if kind == "bool":
        return isinstance(value, bool)
    if isinstance(value, bool) or not isinstance(value, int):
        return False
    if kind == "int":
        return -(1 << (width - 1)) <= value < (1 << (width - 1))
    return 0 <= value < (1 << width)


def p02_pack(type_name: str, values: dict) -> bytes | None:
    """The packet of values (LSB-first, final byte zero-padded); None when a value is refused."""
    acc = pos = 0
    for name, kind, width in P02_TYPES[type_name]:
        value = values[name]
        if not _fits(kind, width, value):
            return None
        acc |= (int(value) & ((1 << width) - 1)) << pos
        pos += width
    return acc.to_bytes((pos + 7) // 8, "little")


def _text(value) -> str:
    return ("true" if value else "false") if isinstance(value, bool) else str(value)


# (op, type, values): encode rows send the values; decode rows send the packet
# of the values (cut by one byte when the last item is "truncated").
_P02_ROWS = (
    (P02_ENCODE, "SignedMix", dict(a=-1, b=17, c=-2, d=-32768, e=(1 << 40) - 1, f=-(1 << 63))),
    (P02_DECODE, "SignedMix", dict(a=-1, b=17, c=-2, d=-32768, e=(1 << 40) - 1, f=-(1 << 63))),
    (P02_DECODE, "SignedMix", dict(a=-128, b=31, c=(1 << 31) - 1, d=-1, e=0, f=(1 << 63) - 1)),
    (P02_ENCODE, "SignedMix", dict(a=128, b=1, c=0, d=0, e=0, f=0)),
    (P02_ENCODE, "SignedMix", dict(a=0, b=1, c=0, d=-32769, e=0, f=0)),
    (P02_ENCODE, "WideMix", dict(flag=True, g=1, h=(1 << 63) - 1, u=65535, s=-5, k=(1 << 33) - 1)),
    (P02_DECODE, "WideMix", dict(flag=False, g=0, h=4611686018427387905, u=4660, s=-6148914691236517206, k=1)),
    (P02_DECODE, "WideMix", dict(flag=True, g=0, h=12345, u=1, s=-1, k=4294967296), "truncated"),
)


def _p02_rows(slot: str) -> list[dict]:
    rows = []
    for op, type_name, values, *cut in _P02_ROWS:
        names = [name for name, _, _ in P02_TYPES[type_name]]
        params = {"type": type_name, "fields": names}
        packet = p02_pack(type_name, values)
        if op == P02_ENCODE:
            request_input = {"values": {name: _text(values[name]) for name in names}}
            value = {"encoded": packet is not None, "bytes": packet.hex() if packet is not None else ""}
        else:
            if cut:
                packet = packet[:-1]
            request_input = {"bytes": packet.hex()}
            value = ({"decoded": False, "fields": {}} if cut
                     else {"decoded": True, "fields": {name: _text(values[name]) for name in names}})
        rows.append({"request": {"v": 1, "slot": slot, "op": op, "params": params, "input": request_input},
                     "expected": {"ok": True, "value": value}})
    return rows


def applies(lang: str, slot: str) -> bool:
    return (lang, slot) in (T07, P02)


def _request(slot: str, op: str) -> dict:
    return {"v": 1, "slot": slot, "op": op, "params": {}, "input": {}}


def hook_rows(lang: str, slot: str) -> list[dict]:
    if not applies(lang, slot):
        raise ValueError(f"no hook contract for {lang}/{slot}")
    if (lang, slot) == P02:
        return _p02_rows(slot)
    zeros = {name: {"type": "integer-sequence", "elements": ["0"] * count} for name, count in BORN.items()}
    return [
        {"request": _request(slot, REGISTERED),
         "expected": {"ok": True, "value": dict.fromkeys(CARRIER_KEYS, True)}},
        {"request": _request(slot, DEFAULTS),
         "expected": {"ok": True, "value": zeros}},
    ]
