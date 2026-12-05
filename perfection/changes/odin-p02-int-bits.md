## odin/integer-bits (odin@p02-int-bits): revision 2

**Root cause.** The slot's shared ledger `scoring/cases/p02-int-bits.jsonl` had six rows. None
decoded a packet with a trailing byte, although the brief makes a whole byte after the last field a
wire refusal; the write-side width refusal was scored on two of the five fields only (`bits64` at
2^64 and `uint32` at 2^32), so a missing width check on `bits(9)` or `bits(33)` passed; and no
accepted vector carried any field at its maximum, so an off-by-one bound or signed handling of the
`uint64` field (its one accepted value is below 2^63) passed.

**The fix.** Ledger only; the brief, the driver and the scorer are unchanged. Nine rows are
appended to the shared ledger (the six existing case ids keep their numbers):
- `case-0006`, `case-0007`: decode of the canonical 26-byte packet plus one `00` byte, and plus
  one `ff` byte: wire refusal.
- `case-0008`, `case-0009`, `case-0010`: encode with `bits9` = 512, `bits33` = 2^33 and
  `uint64` = 2^64, each alone with the other fields valid: range refusal.
- `case-0011`, `case-0012`: decode and encode with every field at its maximum (25 `ff` bytes then
  `03`, 202 bits).
- `case-0013`, `case-0014`: decode and encode with every field zero.
Each expected value was derived twice: by an independent LSB-first packing of the brief's
layout, and by green references through this scorer. `revision: 2`, and the card now pins the
ledger's digest (`cases_sha256:`).

**What it voids.** Every result for odin/integer-bits on revision 1.

**Proof.** `perfection/receipts/odin/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate fail, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## odin/integer-bits (odin@p02-int-bits): revision 3

**Root cause.** Revision 2 scored one layout only (every row used the same five-field schema), so a
runtime that ignored `params.schema` passed; no row put a value at or above 2^63 into a field
narrower than 64 bits, gave a width of 0 or 65, gave value text other than plain digits, or left a
field out of the encode input; and the generator hook `emitIntBits(u *ir.Unit) error` was asked for
("emit this construct") with no observable output and was reached by nothing outside the solver's
own test, so an untouched hook passed. The brief also asked for signed intN and bool fields that no
row can carry, and did not say that `kind` is informational. THE STANDARD named three distinct runtime errors while the trial reply has one decode reason (`wire`) for all three decode faults, and the card did not say it supersedes the older in-tree brief copy `docs/briefs/odin/odin-p02-int-bits.md`, whose refusal names differ.

**The fix.**
- Suite: the slot's shared revision 3 suite (58 rows, the `cases_sha256:` pin). The trial passes
  each request line to the candidate unchanged, so every row (other layouts, values at and above
  2^63 in narrower fields, widths 0 and 65, value text with leading zeros, empty, signed, or
  non-digit, and value-list rows) reaches `run_p02` itself; nothing is answered by the driver.
- Hook case: the scorer now exercises `emitIntBits` through its native hook case
  (`scoring/tools/hook_native.py` `TYPED_RETURN`, built by `scoring/tools/trial_native.py`), as it
  already does for the odin ranged-integers hook: an observer compiled into the card's own package
  under `-tags schema_leg_odin` calls the hook with a non-nil unit and with a nil unit, and
  `case-hook-0` requires nil and an error respectively. BASE's hook (its named unimplemented error)
  is red on `case-hook-0`.
- Brief: the hook's callable contract is stated (nil for a non-nil unit, an error for a nil unit);
  the task asks only for unsigned `bits`/`uint` fields, with `kind` informational; the contract
  states the value text rule (digits only, leading zeros allowed), that a width outside [1,64] is
  refused `range` on both calls, and that a field missing from the encode input is refused `range`
  (the value-list rows carry their values under another key, so they reach this rule). THE STANDARD now says that inside the runtime the three errors stay distinct while the trial reply reports every decode fault as `wire` and every value or width refusal as `range`, so only those two reasons are scored; the card supersedes the older in-tree brief copy.
  Unit tests: `scoring/test_hook_native.py` (no real time or network).

**What it voids.** Every result for odin/integer-bits on revision 2.

**Proof.** Receipts under `perfection/receipts/odin/integer-bits/`. The unmodified BASE is fail (gate
fail, referee red at `case-0000`). A reference is pass: gate pass, referee green on all 58 rows and
on `case-hook-0`. Hand mutants of the reference, each fail with a named case:
- hook left as at BASE (named unimplemented error): gate fail, referee red, `case-hook-0`;
- widths and order hard-coded to the first layout: gate fail, referee red, `case-0015`;
- range check done as signed 64-bit (values at or above 2^63 fit any width): gate pass, referee red, `case-0029`;
- no width refusal (widths 0 and 65 reach the codec): gate pass, referee red, `case-0052`;
- a missing encode field read as zero: gate pass, referee red, `case-0056`;
- lax value parse (empty, a sign, trailing letters accepted): gate fail, referee red, `case-0044`;
- leading zeros refused: gate pass, referee red, `case-0046`.
The wire collapse is kept by ruling; each decode fault still has rows only its own check catches
(short input `case-0002`, `case-0017`, `case-0028`; nonzero padding `case-0003`, `case-0018`,
`case-0037`; trailing byte `case-0006`, `case-0007`, `case-0019`, `case-0027`).
