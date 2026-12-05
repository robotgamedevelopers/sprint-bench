## gdscript/integer-bits (gdscript@p02-int-bits): revision 2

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

**What it voids.** Every result for gdscript/integer-bits on revision 1.

**Proof.** `perfection/receipts/gdscript/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate pass, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## gdscript/integer-bits (gdscript@p02-int-bits): revision 3

**Root cause.** Three holes. (1) Every scored row carried the brief's own example layout, so a
runtime that ignored `params.schema` and hard-coded that layout passed. (2) The first hook the
brief requires, `slotP02IntBits() (*Carrier, error)`, was reached by nothing outside the solver's
own tests: an empty Carrier, or generated code that sign-extends a bare signed `intN`, passed the
referee, although the brief names that rule. (3) The brief did not say which refusal a malformed
value text, a width outside [1, 64] or a value list of the wrong length earns.

**The fix.** The card pins the shared revision-3 suite (58 rows: three further layouts, values at
and above 2^63 in narrower fields, value text, widths 0 and 65, value lists); on this route every
request reaches the candidate's runtime surface unchanged, so no row is answered by the driver.
The scorer adds eight hook cases for this card (`scoring/tools/hook_jvm_gd.py`,
`scoring/tools/trial_gd.py`, declaration `scoring/gdscript/p02/P02Hook.schema`): the build compiles
the solver's generator, and each hook case runs `schema generate --lang gdscript` on two packet
types of `bits(N)`, bare signed `intN`, `bool` and bare `uintN` fields, loads the emitted module in
headless Godot and calls the generated `New<T>`, `Encode<T>` and `Decode<T>` (accepted encodes and
decodes, out-of-field writes, a truncated packet). A generator that refuses the declaration is a
completed mismatch on every hook case. The brief now states the hook's contract (codecs for
`bits` and `int-signed`; two's complement pattern written, sign-extended read; an out-of-field
value refused), that the referee runs it, which faults are `wire` and which are `range` (value
text, widths outside [1, 64] on both operations), and the value-list form.

**What it voids.** Every result for gdscript/integer-bits on revision 2.

**Proof.** The unmodified BASE is fail (gate fail, referee red, `case-0000`); a reference is pass
(gate pass, referee green on all 58 rows and the 8 hook cases); the trusted runtime control is
green on all 66 cases. Hand mutants of the reference, each fail with a named case:
- the BASE hook (unimplemented error) with the reference runtime: `case-hook-0` (every ledger row green);
- signed values written without the same-width cast: `case-hook-0`;
- signed values read without sign extension: `case-hook-1`;
- signed values masked without a range check: `case-hook-3`;
- the example layout hard-coded: `case-0015`;
- the value range checked as a signed 64-bit integer: `case-0033` (gate pass);
- no width check: `case-0052` (gate pass);
- leading zeros refused: `case-0046` (gate pass);
- a leading sign accepted: `case-0049` (gate pass);
- a value list taken without a count check: `case-0057` (gate pass);
- a trailing byte accepted: `case-0006` (gate pass); padding unchecked: `case-0003` (gate pass);
- a short packet read as zeros: `case-0002`.
