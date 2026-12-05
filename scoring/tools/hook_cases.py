"""The one ordered case list of a (language, slot): the ledger's cases, then the scorer's hook cases.

Plan and stage, the staged judge and the parent comparison all call case_list and nothing else.

1. Ledger cases: exactly compare_cases.cases(slot, ledger, lang) in file order, ids case-0000, case-0001, ...
2. Hook cases: the first family module in FAMILIES whose applies(lang, slot) is true supplies
   hook_rows(lang, slot) -> [{"request": {...}, "expected": {...}}]; ids case-hook-0, case-hook-1, ...
   They are part of the scorer (bound by the scorer digest), never written into a ledger.
3. Ledgers are never edited or de-duplicated. A ledger row that names a scorer-owned id
   (any field whose value starts with "case-hook-" or "case-public-") is refused: InfrastructureError, a hold.
4. Public conformance checks: lobster2 t04 adds its seven public boundary decodes last, ids
   case-public-0 ... case-public-6, required on every run and counted apart from the ledger.
"""
from __future__ import annotations

import hashlib
import importlib
import json
from pathlib import Path
from typing import NamedTuple

import compare_cases

FAMILIES = ("hook_native", "hook_go_jvm_cs", "hook_scripting", "hook_jvm_gd")
HOOK_PREFIX = "case-hook-"
PUBLIC_PREFIX = "case-public-"


class Case(NamedTuple):
    id: str
    source: str  # "ledger" | "hook" | "public"
    payload: bytes
    expected: dict


def _family(lang: str, slot: str):
    for name in FAMILIES:
        try:
            module = importlib.import_module(name)
        except ModuleNotFoundError as exc:
            if exc.name != name:
                raise
            continue
        if module.applies(lang, slot):
            return module
    return None


def _names_hook_id(value) -> bool:
    if isinstance(value, str):
        return value.startswith((HOOK_PREFIX, PUBLIC_PREFIX))
    if isinstance(value, dict):
        return any(_names_hook_id(k) or _names_hook_id(v) for k, v in value.items())
    if isinstance(value, list):
        return any(_names_hook_id(v) for v in value)
    return False


def _hook_case(slot: str, index: int, row: dict) -> Case:
    request, expected = row["request"], row["expected"]
    if (set(request) != {"v", "slot", "op", "params", "input"} or request["slot"] != slot
            or request["v"] != 1 or not isinstance(request["op"], str)
            or not isinstance(request["params"], dict) or not isinstance(request["input"], dict)):
        raise compare_cases.InfrastructureError("invalid hook request")
    if not (expected.get("ok") is True and set(expected) == {"ok", "value"} and isinstance(expected["value"], dict)):
        raise compare_cases.InfrastructureError("invalid hook expectation")
    payload = json.dumps(request, separators=(",", ":"), allow_nan=False).encode() + b"\n"
    return Case(f"{HOOK_PREFIX}{index}", "hook", payload, expected)


def lobster_t04_conformance(slot: str) -> list[Case]:
    """Public boundary checks, required on every run and counted separately from the hidden ledger."""
    cases = []
    inputs = (("", "wire_damaged"), ("01", "wire_damaged"), ("02", "message_form_as_file"),
              ("00", "newer_form"), ("d7", "newer_form"), ("ff", "newer_form"),
              ("01000000000000000000", None))
    for index, (wire, refusal) in enumerate(inputs):
        payload = {"v": 1, "slot": slot, "op": "decode",
                   "params": {"unit": "t04pilot", "root": "Note", "lobster_return_bits": True},
                   "input": {"bytes": wire}}
        expected = ({"ok": False, "reason": refusal} if refusal else
                    {"ok": True, "value": {"title": "", "payload": "", "seq": 7, "bits": 80}})
        cases.append(Case(f"{PUBLIC_PREFIX}{index}", "public",
                          json.dumps(payload, separators=(",", ":")).encode() + b"\n", expected))
    return cases


def case_list(lang: str, slot: str, ledger_path: Path) -> list[Case]:
    ledger_path = Path(ledger_path)
    with ledger_path.open("rb") as source:
        for line in source:
            if line.strip() and _names_hook_id(compare_cases.parse(line)):
                raise compare_cases.InfrastructureError("ledger row names a scorer-owned hook case id")
    cases = [Case(f"case-{index:04d}", "ledger", payload, expected)
             for index, (payload, expected) in enumerate(compare_cases.cases(slot, ledger_path, lang))]
    family = _family(lang, slot)
    if family is not None:
        cases += [_hook_case(slot, index, row) for index, row in enumerate(family.hook_rows(lang, slot))]
    if lang == "lobster2" and slot == "t04-table-strings-bytes":
        cases.extend(lobster_t04_conformance(slot))
    return cases


def canonical_json(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def case_list_sha256(cases: list[Case]) -> str:
    text = "".join(f"{c.id}\t{c.source}\t{hashlib.sha256(c.payload).hexdigest()}\t{canonical_json(c.expected)}\n"
                   for c in cases)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
