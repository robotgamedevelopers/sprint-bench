## lua2/integer-bits (lua2@p02-int-bits): revision 2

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

**What it voids.** Every result for lua2/integer-bits on revision 1.

**Proof.** `perfection/receipts/lua2/integer-bits/`: the unmodified BASE is hold
(gate fail, referee hold): the gate fails, and the BASE stub gives the referee's driver nothing to call, so each case exits without a record, which this scorer holds as missing output; the ledger change does not touch this; a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate fail, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## lua2/integer-bits (lua2@p02-int-bits): revision 3

**Root cause.** Revision 2 scored one layout only, so a codec that ignored its `widths` argument
passed; no value at or above 2^63 (a negative Lua integer) reached a field narrower than 64 bits, so a
signed-only range check passed; the driver refused width 0, width 65 and a value count other than the
field count before calling the candidate, so the brief's width handling was never scored; and a Lua
error raised by the candidate made the driver exit with no record, which the public referee held
(missing output) and the private one failed, so the two referees disagreed and the unmodified BASE
was a hold, not a fail.

**The fix.** The slot's revision-3 suite (58 rows, shared by every p02 card) adds three more layouts
(BenchBits, the byte-aligned GaugeBits with widths under 8, EdgeBits), the 2^63 boundary rows
(`case-0024`, `case-0029`, `case-0034`, `case-0035`, `case-0040`..`case-0043`), value-text rows
(`case-0044`..`case-0051`), width 0 and width 65 on both calls (`case-0052`..`case-0055`) and
value-count rows (`case-0056`, `case-0057`). The lua2 driver (`scoring/lua2/driver_p02.lua`):
- passes every width, 0 and 65 included, and a value list whose count differs from the field count
  to `p02_decode` / `p02_encode`;
- reads decimal value text with leading zeros as the same number and passes values at or above 2^63
  as the negative Lua integer with those bits; it answers `invalid_value` itself only for text the
  integer surface cannot carry without aliasing such a value (a sign, a non-digit, empty text) and for
  a value above 2^64-1: `case-0004`, `case-0010`, `case-0039`, `case-0044`, `case-0045`,
  `case-0048`..`case-0051` are driver checks and score nothing about the solution;
- answers `raise` when loading the slot file or either call raises a Lua error (a missing function
  included), which both referees grade as a completed wrong answer, and answers a reply outside the
  contract as a malformed reply (red), never as a missing record.
The brief now states that a width outside 1..64 is refused with `invalid_value` on both calls, that
`#values ~= #widths` is refused on encode, how a value at or above 2^63 arrives, and that a Lua error
while the chunk loads also fails the case. The three wire faults stay one ledger token; each has rows
only its own check catches (`case-0002`, `case-0017`, `case-0028` exhaustion; `case-0003`,
`case-0018`, `case-0037` padding; `case-0006`, `case-0019`, `case-0027` trailing, `case-0027` on a
byte-aligned total). The lua2 card's decode returns no bit count, so no decode bit-count check applies.

**What it voids.** Every result for lua2/integer-bits on revision 2.

**Proof.** `perfection/receipts/lua2/integer-bits/`: the unmodified BASE is now fail (gate fail,
referee red: the missing functions are a raised Lua error, graded wrong on `case-0000`); a reference
is pass, green on all 58 rows and both hook cases (`case-hook-0` registration, `case-hook-1` the
assembled runtime loads). Hand mutants of the reference, each fail with a named row:
widths ignored and the first layout hard-coded (`case-0015`); the range check done as signed 64-bit,
so values at or above 2^63 pass in narrower fields (`case-0029`); no width check (gate pass, referee
red, `case-0052`); no value-count check (gate pass, referee red, `case-0056`); a Lua error raised in
place of the trailing-data refusal (referee red, `case-0006`, the reply graded as a raised error;
the private referee's bridge grades the same reply wrong); no exhaustion check (`case-0002`); no
padding check (`case-0003`); no trailing check (`case-0006`).
