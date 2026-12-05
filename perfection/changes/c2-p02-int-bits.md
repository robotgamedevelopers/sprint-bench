## c2/integer-bits (c2@p02-int-bits): revision 2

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

**What it voids.** Every result for c2/integer-bits on revision 1.

**Proof.** `perfection/receipts/c2/integer-bits/`: the unmodified BASE is fail
(gate fail, referee red); a reference is pass
on all 15 rows. Three hand mutants of the reference, each red only on a new row:
- trailing bytes accepted: fail (gate fail, referee red, `case-0006`);
- no width check on the `bits(N)` fields narrower than 64 (values masked): fail (gate fail, referee red, `case-0008`);
- the `uint64` field handled as signed (values at or above 2^63 refused): fail (gate fail, referee red, `case-0012`).

## c2/integer-bits (c2@p02-int-bits): revision 3

**Root cause.** The revision-2 suite scored one layout (ProbeBits), so a codec that ignored
`widths[]` passed; no accepted vector put a value at or above 2^63 in a field narrower than 64 bits
or exactly at 2^63 in a 64-bit one; the decode bit count `*bits` the brief requires was discarded
by the driver; widths outside [1, 64], which the brief says both calls refuse, were never sent; and
the driver exited without a record on value text with leading zeros, on a value count that differs
from the field count, on a return code outside the table and on a candidate that aborted, so those
outcomes were holds rather than completed answers.

**The fix.** The slot's revision-3 suite (58 rows, shared by every p02 card) adds three more
layouts (BenchBits, the byte-aligned GaugeBits with widths under 8, EdgeBits), the 2^63 boundary
rows (`case-0024`, `case-0029`, `case-0034`, `case-0035`, `case-0040`..`case-0043`), value-text
rows (`case-0044`..`case-0051`), width 0 and width 65 on both calls (`case-0052`..`case-0055`) and
value-count rows (`case-0056`, `case-0057`). The c2 driver (`scoring/c2/driver_p02.c`):
- passes every width, 0 and 65 included, to `p02_decode` / `p02_encode`;
- compares the decode `*bits` with the sum of the widths and answers a named mismatch when they differ;
- reads decimal value text with leading zeros as the same number; answers `invalid_value` itself only
  for what the `uint64_t` surface cannot carry (non-digit or signed text, a value above 2^64-1, a
  value count other than the field count, which one `count` cannot express);
- grades a return code outside the table, an impossible encode result, and a candidate abort or
  fault as completed wrong answers.
The brief states that every width reaches the codec, names what the referee answers itself, says the
decode bit count is checked, and cites SPEC.md §5.1 rows 2 and 11 for the write refusal. The three
wire faults stay one ledger token; each has rows only its own check catches (`case-0002`,
`case-0017`, `case-0028` exhaustion; `case-0003`, `case-0018`, `case-0037` padding; `case-0006`,
`case-0019`, `case-0027` trailing, `case-0027` on a byte-aligned total).

**What it voids.** Every result for c2/integer-bits on revision 2.

**Proof.** `perfection/receipts/c2/integer-bits/`: the unmodified BASE is fail (gate fail, referee
red); a reference is pass, green on all 58 rows and the hook case. Hand mutants of the reference,
each fail with a named row: widths hard-coded to the first layout (`case-0015`); the range check
done in signed 64-bit (`case-0024`); decode bit count reported as eight times the byte count
(`case-0000`); no width check (gate pass, referee red, `case-0052`); an assert in place of the write
refusal (`case-0005`); no padding check (`case-0003`); no trailing check (`case-0006`); no exhaustion
check (`case-0002`); a trailing byte missed only on a byte-aligned total (gate pass, referee red,
`case-0027`). A mutant that swaps two wire codes stays green on the referee, as the single wire token
intends.
